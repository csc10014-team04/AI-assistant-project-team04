import os   # at the top of the file
import json
import base64
import hashlib
import uuid
from datetime import datetime, timezone
from kivy.network.urlrequest import UrlRequest
from kivy.storage.jsonstore import JsonStore

import app_paths
import secure_store
from fallback import AI_TIMEOUT_SECONDS

FE_DIR = app_paths.get_resource_dir()
FE_DATA_DIR = app_paths.get_data_dir()
FE_DEBUG_LOG_PATH = FE_DATA_DIR / "fe_http_debug.log"  # local diagnostic log on user/tester machine
FE_DEBUG_LOG_MAX_BYTES = 1024 * 1024
# values of these keys never reach the log: credentials, OAuth exchange values and what the student typed
_SENSITIVE_KEYS = {
    "password", "current_password", "new_password", "access_token", "refresh_token", "token", "client_secret",
    "authorization", "authorize_url", "code", "state", "prompt", "raw_content", "raw_text", "input",
    "natural_language_preference",
}


def redact(value):
    """copy of a payload or response body that is safe to log. Text that is not JSON is replaced entirely."""
    if isinstance(value, dict):
        return {key: "***" if str(key).lower() in _SENSITIVE_KEYS and item not in (None, "") else redact(item)
                for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact(item) for item in value]
    if isinstance(value, (bytes, str)):
        try:
            parsed = json.loads(value)
        except ValueError:
            return value if isinstance(value, str) and len(value) <= 80 else f"*** ({len(value)} characters)"
        return redact(parsed) if isinstance(parsed, (dict, list)) else "***"
    return value


def format_api_error(res, fallback="Request failed."):
    """extract a clean human-readable message from FastAPI str, list (422), or dict detail payloads."""
    if isinstance(res, str):
        return res.strip() or fallback
    if isinstance(res, list):
        parts = []
        for item in res:
            if isinstance(item, dict) and item.get("msg"):
                loc = [str(p) for p in (item.get("loc") or ()) if p not in ("body", "query", "path")]
                prefix = f"{'.'.join(loc)}: " if loc else ""
                parts.append(f"{prefix}{item['msg']}")
            elif item:
                parts.append(str(item))
        return "; ".join(parts) or fallback
    if isinstance(res, dict):
        detail = res.get("detail")
        if isinstance(detail, str):
            return detail.strip() or fallback
        if isinstance(detail, list):
            return format_api_error(detail, fallback=fallback)
        if isinstance(detail, dict):
            msg = str(detail.get("message") or "").strip()
            conflicts = detail.get("conflicts") or detail.get("still_invalid_rows")
            if isinstance(conflicts, list) and conflicts:
                joined = "; ".join(str(x) for x in conflicts[:3])
                return f"{msg}: {joined}" if msg else joined
            if msg:
                return msg
        if res.get("message"):
            return str(res["message"])
    return fallback


"""
FILE: api_client.py
CHỨC NĂNG: 
- Là cầu nối duy nhất giữa Frontend (Kivy) và Backend (FastAPI/Django/...).
- Quản lý phiên đăng nhập (Session) bằng cách lưu trữ Access Token (JWT) vào bộ nhớ thiết bị.
- Cung cấp các hàm gọi API chuẩn hóa, tự động gắn Header xác thực.

CÁCH HOẠT ĐỘNG:
- Dùng Kivy `UrlRequest` để gọi HTTP bất đồng bộ (không làm đơ giao diện).
- Lưu token vào file `auth_session.json` qua Kivy `JsonStore`.
- Lớp APIClient được khởi tạo thành một instance duy nhất (Singleton) ở cuối file tên là `api` để các file giao diện có thể import và dùng chung.
"""

class APIClient:
    # Hằng số mặc định
    BASE_URL = "http://100.75.23.71:8080"
    ANDROID_DEFAULT_BASE_URL = "http://100.75.23.71:8080"

    @classmethod
    def _default_base_url(cls) -> str:
        try:
            from kivy.utils import platform
            if platform == "android":
                return cls.ANDROID_DEFAULT_BASE_URL
        except Exception:
            pass
        return cls.BASE_URL

    def __init__(self):
        # Thuộc tính instance giúp truy cập qua self.base_url
        # in APIClient.__init__ replace the hard-coded address (8000 is the AI engine, the backend is 8080):
        self.store = JsonStore(os.getenv("FE_SESSION_FILE") or str(app_paths.data_path("auth_session.json")))
        # order: environment variable (desktop) > address saved in the app (phones have no env vars) > platform default
        saved = self.store.get("settings").get("base_url") if self.store.exists("settings") else None
        self.base_url = (os.getenv("ASSISTANT_API_URL") or saved or self._default_base_url()).rstrip("/")

        # Phục hồi token từ bộ nhớ cục bộ nếu có
        self.access_token = None
        self.refresh_token = None
        self.user_id = None
        self.display_name = None
        self.username = None
        self._refreshing_auth = False
        self._refresh_waiters = []
        self.debug_http = os.getenv("FE_DEBUG_HTTP", "0") == "1"  # off unless a developer asks for diagnostics
        self._load_session()

    @property
    def token(self):
        """Thuộc tính tương thích alias cho access_token"""
        return self.access_token
    
    def set_base_url(self, url):
        """remember the backend address on the device (settings screen / first-run prompt)."""
        self.base_url = url.strip().rstrip("/")
        self.store.put("settings", base_url=self.base_url)

    # Tiền tố nhận diện token đã được mã hóa trong auth_session.json
    _TOKEN_ENC_PREFIX = "enc:v1:"

    @staticmethod
    def _derive_token_key() -> bytes:
        """
        Tạo khóa đối xứng 32-byte gắn với thiết bị bằng Python thuần (hashlib + uuid).
        CÁCH HOẠT ĐỘNG:
        - Lấy định danh thiết bị qua uuid.getnode() kết hợp với salt cố định của ứng dụng.
        - Băm SHA-256 để tạo khóa gốc 32-byte dùng cho quá trình XOR keystream.
        """
        device_id = str(uuid.getnode()).encode("utf-8")
        return hashlib.sha256(b"ula-fe-session-v1:" + device_id).digest()

    @classmethod
    def _xor_keystream(cls, data: bytes, key: bytes) -> bytes:
        """
        Mã hóa/giải mã đối xứng bằng XOR với dòng khóa (keystream) mở rộng từ SHA-256.
        CÁCH HOẠT ĐỘNG:
        - Chia dữ liệu thành từng khối 32-byte; mỗi khối thứ i dùng keystream = SHA-256(key + i).
        - Phép XOR có tính đối xứng: áp dụng cùng hàm này lần thứ 2 sẽ khôi phục đúng dữ liệu gốc.
        """
        out = bytearray(len(data))
        for offset in range(0, len(data), 32):
            block_idx = (offset // 32).to_bytes(4, "big")
            stream = hashlib.sha256(key + block_idx).digest()
            chunk = data[offset:offset + 32]
            for i, b in enumerate(chunk):
                out[offset + i] = b ^ stream[i]
        return bytes(out)

    @classmethod
    def _encrypt_token(cls, token: str | None) -> str | None:
        """Mã hóa access_token sang chuỗi có tiền tố 'enc:v1:' trước khi lưu vào JsonStore."""
        return secure_store.seal(token) if token else token

    @classmethod
    def _decrypt_token(cls, stored_value: str | None) -> tuple[str | None, bool]:
        """
        Giải mã access_token đọc từ JsonStore.
        Trả về (token_gốc, cần_nâng_cấp_lại_file):
        - Nếu có tiền tố 'enc:v1:', giải mã bằng khóa thiết bị. Trả về (None, False) nếu dữ liệu lỗi.
        - Nếu chưa có tiền tố (file JSON cũ dạng plaintext), giữ nguyên token và báo cần mã hóa lại.
        """
        if not stored_value or not isinstance(stored_value, str):
            return None, False
        if stored_value.startswith(secure_store.KEYSTORE_PREFIX):
            return secure_store.unseal(stored_value), False
        if stored_value.startswith(secure_store.PREFIX):
            return secure_store.unseal(stored_value), secure_store.keystore_active()
        if not stored_value.startswith(cls._TOKEN_ENC_PREFIX):
            return stored_value, True
        try:
            b64_part = stored_value[len(cls._TOKEN_ENC_PREFIX):]
            cipher_bytes = base64.urlsafe_b64decode(b64_part.encode("ascii"))
            plain_bytes = cls._xor_keystream(cipher_bytes, cls._derive_token_key())
            return plain_bytes.decode("utf-8"), True  # legacy format: re-encrypt
        except Exception:
            return None, False

    def _load_session(self):
        """Khôi phục token (tự động giải mã) và thông tin người dùng từ lần đăng nhập trước"""
        if self.store.exists("auth"):
            data = self.store.get("auth")
            raw_token = data.get("access_token")
            token, needs_migration = self._decrypt_token(raw_token)
            raw_refresh = data.get("refresh_token")
            refresh_tok, ref_migr = self._decrypt_token(raw_refresh) if raw_refresh else (None, False)
            self.access_token = token
            self.refresh_token = refresh_tok
            self.user_id = data.get("user_id")
            self.display_name = data.get("display_name")
            self.username = data.get("username")
            # Tự động mã hóa lại nếu file auth_session.json cũ đang lưu token dạng plaintext
            if (needs_migration or ref_migr) and token:
                self.store.put(
                    "auth",
                    access_token=self._encrypt_token(token),
                    refresh_token=self._encrypt_token(refresh_tok) if refresh_tok else None,
                    user_id=self.user_id,
                    display_name=self.display_name,
                    username=self.username,
                )

    def save_session(self, token, user_id, display_name, username=None, refresh_token=None):
        """Lưu token (đã mã hóa) và thông tin tài khoản (display_name, username) sau khi đăng nhập thành công"""
        self.access_token = token
        if refresh_token is not None:
            self.refresh_token = refresh_token
        self.user_id = user_id
        self.display_name = display_name
        self.username = username
        self.store.put(
            "auth",
            access_token=self._encrypt_token(token),
            refresh_token=self._encrypt_token(self.refresh_token) if self.refresh_token else None,
            user_id=user_id,
            display_name=display_name,
            username=username,
        )

    def clear_session(self):
        """Xóa token và thông tin người dùng khi đăng xuất"""
        self.access_token = None
        self.refresh_token = None
        self.user_id = None
        self.display_name = None
        self.username = None
        if self.store.exists("auth"):
            self.store.delete("auth")

    def get_headers(self):
        """Tự động gắn thẻ Authorization Bearer Token"""
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        return headers

    @staticmethod
    def _header_ci(headers, target_name):
        """case-insensitive lookup on UrlRequest response headers."""
        if not isinstance(headers, dict):
            return None
        target_lower = target_name.lower()
        for key, value in headers.items():
            if str(key).lower() == target_lower:
                return value
        return None

    @staticmethod
    def _infer_http_error_source(status_code, result, header_source):
        """use server X-Error-Source header when present, else classify locally."""
        if header_source:
            return header_source
        if status_code == 404 and isinstance(result, dict) and result.get("detail") == "Not Found":
            return "FASTAPI_ROUTER_URL_NOT_FOUND: FE requested an unknown route"
        if status_code == 422:
            return "PYDANTIC_VALIDATION_ERROR: FE payload did not match BE schema"
        if status_code in (401, 403):
            return "BE_AUTH_GUARD: Authentication failed or token expired"
        if status_code is not None and status_code >= 500:
            return "BE_UNHANDLED_EXCEPTION: Internal BE or database error"
        return "BE_BUSINESS_RULE_REJECTION: Rejected by BE business rules"

    @staticmethod
    def _safe_payload_preview(payload):
        """serialize a payload for debug printing with every sensitive value removed."""
        if payload is None:
            return "None"
        return json.dumps(redact(payload), ensure_ascii=False, default=str)

    def _emit_diagnostic_block(self, block):
        """print diagnostic block to console and append it to the local log file (rotated at 1 MB)."""
        print(block, flush=True)
        try:
            if FE_DEBUG_LOG_PATH.exists() and FE_DEBUG_LOG_PATH.stat().st_size > FE_DEBUG_LOG_MAX_BYTES:
                os.replace(FE_DEBUG_LOG_PATH, FE_DEBUG_LOG_PATH.with_suffix(".old.log"))
            with open(FE_DEBUG_LOG_PATH, "a", encoding="utf-8") as log_file:
                log_file.write(block + "\n")
        except Exception:
            pass

    def _print_http_failure(
        self,
        method,
        url,
        payload=None,
        req=None,
        result=None,
        status_code=None,
        resp_headers=None,
        raw_body=None,
    ):
        """print and persist diagnostic box when backend returns 4xx or 5xx."""
        if not self.debug_http:
            return
        if resp_headers is None and req is not None:
            resp_headers = getattr(req, "resp_headers", None)
        if status_code is None and req is not None:
            status_code = getattr(req, "resp_status", None)
        url = url.split("?", 1)[0]  # query strings carry search text and redirect addresses
        response_data = redact(result if result is not None else raw_body)
        req_id = self._header_ci(resp_headers, "X-Request-ID") or "N/A"
        elapsed_ms = self._header_ci(resp_headers, "X-Process-Time-Ms") or "N/A"
        hdr_src = self._header_ci(resp_headers, "X-Error-Source")
        source_label = self._infer_http_error_source(status_code, response_data, hdr_src)
        timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        block = (
            "\n" + "=" * 70 + "\n"
            f"[FE-BE HTTP FAILURE] {method} {url} -> HTTP {status_code}\n"
            f"- Timestamp (UTC) : {timestamp}\n"
            f"- Request         : {method} {url}\n"
            f"- HTTP Status     : {status_code}\n"
            f"- Request ID (BE) : {req_id}\n"
            f"- Elapsed (BE ms) : {elapsed_ms}\n"
            f"- Error Origin    : {source_label}\n"
            f"- Sent Payload    : {self._safe_payload_preview(payload)}\n"
            f"- BE Response Body: {response_data}\n"
            f"- Local Log File  : {FE_DEBUG_LOG_PATH}\n"
            f"- Debug Endpoint  : {self.base_url}/api/v1/debug/logs\n"
            + "=" * 70
        )
        self._emit_diagnostic_block(block)

    def _print_network_error(self, method, url, payload=None, error=None, exc=None):
        """print and persist diagnostic box when client cannot reach backend or times out."""
        if not self.debug_http:
            return
        url = url.split("?", 1)[0]
        err_obj = exc if exc is not None else error
        exc_type = type(err_obj).__name__ if err_obj is not None else "UnknownError"
        timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        block = (
            "\n" + "=" * 70 + "\n"
            f"[FE-BE NETWORK ERROR] {method} {url}\n"
            f"- Timestamp (UTC) : {timestamp}\n"
            f"- Request         : {method} {url}\n"
            f"- Exception Type  : {exc_type}\n"
            "- Error Origin    : NETWORK / CONNECTION (request did not reach BE server or timed out)\n"
            f"- Error Details   : {err_obj}\n"
            f"- Sent Payload    : {self._safe_payload_preview(payload)}\n"
            f"- Local Log File  : {FE_DEBUG_LOG_PATH}\n"
            f"- Debug Endpoint  : {self.base_url}/api/v1/debug/logs\n"
            + "=" * 70
        )
        self._emit_diagnostic_block(block)

    _UNREFRESHED_AUTH_PATHS = (
        "/api/v1/auth/login",
        "/api/v1/auth/register",
        "/api/v1/auth/refresh",
        "/api/v1/auth/logout",
        "/api/v1/auth/oauth/",
    )

    def _refresh_and_replay(
        self,
        endpoint,
        method,
        payload,
        on_success,
        on_failure,
        on_error,
        timeout,
        orig_req,
        orig_result,
    ):
        """Dùng refresh_token xin access_token mới khi gặp 401 rồi chạy lại request gốc một lần."""
        waiter = (endpoint, method, payload, on_success, on_failure, on_error, timeout, orig_req, orig_result)
        self._refresh_waiters.append(waiter)
        if self._refreshing_auth:
            return
        self._refreshing_auth = True

        def _drain(refreshed_ok, req_err=None, err_body=None):
            pending = list(self._refresh_waiters)
            self._refresh_waiters.clear()
            self._refreshing_auth = False
            for ep, m, pl, ok_cb, fail_cb, err_cb, to, o_req, o_res in pending:
                if refreshed_ok:
                    self._request(
                        ep, method=m, payload=pl, on_success=ok_cb,
                        on_failure=fail_cb, on_error=err_cb, timeout=to, _retried_auth=True,
                    )
                elif fail_cb:
                    fail_cb(o_req, o_res)

        def _after_refresh(_req, res):
            if isinstance(res, dict) and res.get("access_token"):
                self.save_session(
                    token=res["access_token"],
                    user_id=res.get("user_id", self.user_id),
                    display_name=res.get("display_name", self.display_name),
                    username=res.get("username", self.username),
                    refresh_token=res.get("refresh_token") or self.refresh_token,
                )
                _drain(True)
                return
            self.clear_session()
            _drain(False)

        def _refresh_failed(req, err):
            if req is not None and getattr(req, "resp_status", None) in (401, 403):
                self.clear_session()
            _drain(False, req, err)

        self._request(
            "/api/v1/auth/refresh",
            method="POST",
            payload={"refresh_token": self.refresh_token},
            on_success=_after_refresh,
            on_failure=_refresh_failed,
            on_error=_refresh_failed,
            timeout=10,
            _retried_auth=True,
        )

    def _request(self, endpoint, method="GET", payload=None, on_success=None, on_failure=None, on_error=None, timeout=None, _retried_auth=False, extra_headers=None):
        """Hàm cốt lõi xử lý gửi HTTP Request"""
        url = f"{self.base_url}{endpoint}"
        req_body = json.dumps(payload) if payload is not None else None
        headers = self.get_headers()
        if extra_headers:
            headers.update(extra_headers)
        # Bỏ header Content-Type nếu request không có body (GET, DELETE) để tránh lỗi một số HTTP server
        if req_body is None and "Content-Type" in headers:
            del headers["Content-Type"]

        def default_cb(req, result):
            pass

        def wrapped_failure(req, result):
            if (
                not _retried_auth
                and getattr(req, "resp_status", None) == 401
                and self.refresh_token
                and not any(endpoint.startswith(p) for p in self._UNREFRESHED_AUTH_PATHS)
            ):
                self._refresh_and_replay(
                    endpoint, method, payload, on_success, on_failure, on_error, timeout, req, result
                )
                return
            self._print_http_failure(method, url, payload, req, result)
            if on_failure:
                on_failure(req, result)

        def wrapped_error(req, error):
            self._print_network_error(method, url, payload, error)
            if on_error:
                on_error(req, error)

        return UrlRequest(
            url,
            req_body=req_body,
            req_headers=headers,
            method=method,
            on_success=on_success or default_cb,
            on_failure=wrapped_failure,
            on_error=wrapped_error,
            timeout=timeout,
        )

    def logout(self, on_done=None):
        """Thu hồi token hiện tại phía backend rồi xóa phiên đăng nhập cục bộ."""
        has_token = bool(self.access_token)
        if has_token:
            payload = {"refresh_token": self.refresh_token} if self.refresh_token else {}
            self._request(
                "/api/v1/auth/logout",
                method="POST",
                payload=payload,
                on_success=lambda *_: on_done() if on_done else None,
                on_failure=lambda *_: on_done() if on_done else None,
                on_error=lambda *_: on_done() if on_done else None,
                timeout=5,
                _retried_auth=True,
            )
        self.clear_session()
        if not has_token and on_done:
            on_done()


    def get_debug_logs(self, on_success, on_failure=None, on_error=None, limit=30, debug_key=None):
        """fetch recent BE HTTP errors and AI errors for self-service debugging (requires X-Debug-Key when enabled)."""
        url = f"{self.base_url}/api/v1/debug/logs?limit={int(limit)}"
        headers = self.get_headers()
        headers.pop("Content-Type", None)
        if debug_key:
            headers["X-Debug-Key"] = debug_key
        return UrlRequest(
            url,
            req_headers=headers,
            method="GET",
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    # =========================================================================
    # 1. AUTHENTICATION & ACCOUNT MANAGEMENT
    # =========================================================================
    def change_password(self, current_password, new_password, on_success, on_failure, on_error):
        """Change password and receive rotated access/refresh tokens."""
        payload = {"current_password": current_password, "new_password": new_password}
        self._request(
            "/api/v1/auth/change-password",
            method="POST",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def update_username(self, new_username, current_password, on_success, on_failure, on_error):
        """Update username via PATCH /api/v1/auth/username."""
        payload = {"new_username": new_username, "current_password": current_password}
        self._request(
            "/api/v1/auth/username",
            method="PATCH",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def delete_account(self, current_password=None, confirm=False, on_success=None, on_failure=None, on_error=None):
        """Permanently delete user account and all owned data via DELETE /api/v1/auth/me."""
        payload = {"current_password": current_password, "confirm": bool(confirm)}
        self._request(
            "/api/v1/auth/me",
            method="DELETE",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )
    def register(self, username, display_name, password, on_success, on_failure, on_error, study_program="CLC"):
        """Đăng ký tài khoản mới bằng username, display_name và password."""
        payload = {
            "username": username,
            "password": password,
            "display_name": display_name,
            "study_program": study_program,
        }
        self._request("/api/v1/auth/register", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def login(self, username, password, on_success, on_failure, on_error):
        payload = {"username": username, "password": password}
        self._request("/api/v1/auth/login", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def oauth_start(self, provider, redirect_uri, on_success, on_failure, on_error):
        """provider = "google" | "github". Success body: {"authorize_url", "state"}; open the URL in a browser."""
        from urllib.parse import quote
        self._request(f"/api/v1/auth/oauth/{provider}/start?redirect_uri={quote(redirect_uri, safe='')}",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def oauth_exchange(self, provider, code, redirect_uri, state, on_success, on_failure, on_error):
        """Send the code the provider gave back; success body has access_token / user_id / display_name."""
        payload = {"code": code, "redirect_uri": redirect_uri, "state": state}
        self._request(f"/api/v1/auth/oauth/{provider}/exchange", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    # =========================================================================
    # 2. INGESTION
    # =========================================================================
    def upload_timetable_file(self, file_path, on_success=None, on_failure=None, on_error=None, default_first_date=None, default_last_date=None):
        """Upload a timetable file (.csv, .txt, .md, .png, .jpg, .jpeg, .pdf) asynchronously via multipart/form-data."""
        import os
        import threading
        import requests
        from kivy.clock import Clock

        def _worker():
            url = f"{self.base_url}/api/v1/ingestion/parse-preview"
            filename = os.path.basename(file_path)
            payload_info = {"filename": filename}
            try:
                headers = {}
                if self.access_token:
                    headers["Authorization"] = f"Bearer {self.access_token}"

                with open(file_path, "rb") as f:
                    file_bytes = f.read()

                ext = os.path.splitext(filename)[1].lower()
                mime_map = {
                    ".png": "image/png",
                    ".jpg": "image/jpeg",
                    ".jpeg": "image/jpeg",
                    ".webp": "image/webp",
                    ".bmp": "image/bmp",
                    ".tif": "image/tiff",
                    ".tiff": "image/tiff",
                    ".csv": "text/csv",
                    ".txt": "text/plain",
                    ".md": "text/markdown",
                    ".pdf": "application/pdf",
                }
                mime_type = mime_map.get(ext, "application/octet-stream")

                files = {"file": (filename, file_bytes, mime_type)}
                form_data = {}
                if default_first_date:
                    form_data["default_first_date"] = str(default_first_date)
                if default_last_date:
                    form_data["default_last_date"] = str(default_last_date)
                resp = requests.post(url, headers=headers, files=files, data=form_data or None, timeout=(10, 30))
                try:
                    data = resp.json()
                except Exception:
                    data = {"detail": resp.text}

                if 200 <= resp.status_code < 300:
                    if on_success:
                        Clock.schedule_once(lambda dt: on_success(None, data), 0)
                else:
                    self._print_http_failure(
                        method="POST",
                        url=url,
                        payload=payload_info,
                        result=data,
                        status_code=resp.status_code,
                        resp_headers=dict(resp.headers),
                        raw_body=resp.text,
                    )
                    if on_failure:
                        Clock.schedule_once(lambda dt: on_failure(None, data), 0)
            except requests.exceptions.Timeout as e:
                self._print_network_error(method="POST", url=url, payload=payload_info, exc=e)
                if on_error:
                    Clock.schedule_once(lambda dt: on_error(None, "Connection timed out (Timeout 30s)"), 0)
            except requests.exceptions.ConnectionError as e:
                self._print_network_error(method="POST", url=url, payload=payload_info, exc=e)
                if on_error:
                    Clock.schedule_once(lambda dt: on_error(None, "Cannot connect to server (check network or VPN)"), 0)
            except Exception as e:
                self._print_network_error(method="POST", url=url, payload=payload_info, exc=e)
                msg = str(e)  # copy now: Python deletes e when this block ends
                if on_error:
                    Clock.schedule_once(lambda dt, m=msg: on_error(None, m), 0)

        threading.Thread(target=_worker, daemon=True).start()

    def parse_preview(self, text_data=None, file_path=None, on_success=None, on_failure=None, on_error=None, default_first_date=None, default_last_date=None):
        """Preview parsed timetable rows. Accepts either file_path or raw text_data."""
        if file_path:
            return self.upload_timetable_file(
                file_path,
                on_success,
                on_failure,
                on_error,
                default_first_date=default_first_date,
                default_last_date=default_last_date,
            )

        import threading
        import requests
        from kivy.clock import Clock

        def _worker():
            url = f"{self.base_url}/api/v1/ingestion/parse-preview"
            raw_content = text_data or ""
            payload_info = {"raw_content": raw_content[:300]}
            try:
                headers = {}
                if self.access_token:
                    headers["Authorization"] = f"Bearer {self.access_token}"

                form_data = {"raw_content": raw_content}
                if default_first_date:
                    form_data["default_first_date"] = str(default_first_date)
                if default_last_date:
                    form_data["default_last_date"] = str(default_last_date)
                resp = requests.post(
                    url,
                    headers=headers,
                    data=form_data,
                    timeout=30,
                )
                try:
                    data = resp.json()
                except Exception:
                    data = {"detail": resp.text}

                if 200 <= resp.status_code < 300:
                    if on_success:
                        Clock.schedule_once(lambda dt: on_success(None, data), 0)
                else:
                    self._print_http_failure(
                        method="POST",
                        url=url,
                        payload=payload_info,
                        result=data,
                        status_code=resp.status_code,
                        resp_headers=dict(resp.headers),
                        raw_body=resp.text,
                    )
                    if on_failure:
                        Clock.schedule_once(lambda dt: on_failure(None, data), 0)
            except Exception as e:
                self._print_network_error(method="POST", url=url, payload=payload_info, exc=e)
                msg = str(e)  # copy now: Python deletes e when this block ends
                if on_error:
                    Clock.schedule_once(lambda dt, m=msg: on_error(None, m), 0)

        threading.Thread(target=_worker, daemon=True).start()

    def resolve_preview(self, import_batch_id, valid_rows, corrected_rows, skipped_line_numbers, on_success=None, on_failure=None, on_error=None):
        """Send corrected rows and skipped lines to resolve preview into all_valid_rows."""
        payload = {
            "import_batch_id": import_batch_id,
            "valid_rows": valid_rows,
            "corrected_rows": corrected_rows,
            "skipped_line_numbers": skipped_line_numbers,
        }
        self._request(
            "/api/v1/ingestion/resolve-preview",
            method="POST",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def check_conflicts(self, incoming_rows, on_success=None, on_failure=None, on_error=None, replace_previous_imports=False):
        """Check conflicts for parsed timetable rows."""
        payload = {
            "incoming_rows": incoming_rows,
            "replace_previous_imports": replace_previous_imports,
        }
        self._request(
            "/api/v1/ingestion/check-conflicts",
            method="POST",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def commit_import(self, import_batch_id, resolved_rows, on_success=None, on_failure=None, on_error=None, replace_previous_imports=False, allow_conflicts=False):
        """Commit resolved timetable rows into MySQL."""
        payload = {
            "import_batch_id": import_batch_id,
            "resolved_rows": resolved_rows,
            "replace_previous_imports": replace_previous_imports,
        }
        if allow_conflicts:
            payload["allow_conflicts"] = True
        self._request(
            "/api/v1/ingestion/commit",
            method="POST",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def commit_events(self, events=None, on_success=None, on_failure=None, on_error=None, import_batch_id=None):
        """Backward-compatibility wrapper."""
        batch_id = import_batch_id or ""
        resolved = events or []
        self.commit_import(
            import_batch_id=batch_id,
            resolved_rows=resolved,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    # =========================================================================
    # 3. SEARCH & PROPOSALS
    # =========================================================================
    def list_events(self, start_from, end_until, on_success, on_failure, on_error, top_k=200):
        """all of the logged-in user's events between two ISO datetimes (empty query = no text filter)."""
        from urllib.parse import quote
        endpoint = (f"/api/v1/search/events?q=&top_k={int(top_k)}"
                    f"&start_from={quote(start_from, safe='')}&end_until={quote(end_until, safe='')}")
        self._request(endpoint, method="GET", on_success=on_success, on_failure=on_failure, on_error=on_error)

    def search_events(self, query, start_date, end_date, on_success, on_failure, on_error):
        from urllib.parse import urlencode
        params = {"q": query or ""}
        if start_date:
            params["start_from"] = start_date
        if end_date:
            params["end_until"] = end_date
        self._request(
            f"/api/v1/search/events?{urlencode(params)}",
            method="GET",
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def search_events_query(self, query_text, on_success, on_failure=None, on_error=None, top_k=50, kind=None, room=None, start_from=None, end_until=None):
        """Schedule Search: Hybrid SQL + Vector search over user's events."""
        from urllib.parse import urlencode
        query_dict = {"q": query_text or "", "top_k": int(top_k)}
        if kind:
            query_dict["kind"] = kind
        if room:
            query_dict["room"] = room
        if start_from:
            query_dict["start_from"] = start_from
        if end_until:
            query_dict["end_until"] = end_until
        params = urlencode(query_dict)
        self._request(
            f"/api/v1/search/events?{params}",
            method="GET",
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def ask_academic_kb(self, query_text, on_success, on_failure=None, on_error=None, top_k=3):
        """Academic Knowledge Base RAG: Ask questions about courses, lecturers, requirements."""
        payload = {"query": query_text, "top_k": top_k}
        self._request(
            "/api/v1/search/academic/ask",
            method="POST",
            payload=payload,
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
            timeout=max(20, int(AI_TIMEOUT_SECONDS)),
        )


    # new method, next to the other calls:
    def understand(self, prompt, on_success, on_failure, on_error, reschedule_proposal_id=None, reset_context=False, target_slot_indices=None):
        payload = {
            "prompt": prompt,
            "reschedule_proposal_id": reschedule_proposal_id,
            "reset_context": bool(reset_context),
        }
        if target_slot_indices is not None:
            payload["target_slot_indices"] = list(target_slot_indices)
        # strict client-side timeout (P1-9): on expiry on_error is called and the chat opens the manual picker
        self._request("/api/v1/assistant/understand", method="POST", payload=payload,
                on_success=on_success, on_failure=on_failure, on_error=on_error, timeout=AI_TIMEOUT_SECONDS)

    def reset_assistant_context(self, on_success=None, on_failure=None, on_error=None):
        """clear server-side pending scheduling state for the current user."""
        self._request("/api/v1/assistant/reset", method="POST", payload={},
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def get_preferences(self, on_success=None, on_failure=None, on_error=None):
        self._request("/api/v1/user/preferences", method="GET",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def save_preferences(self, payload, on_success=None, on_failure=None, on_error=None):
        self._request("/api/v1/user/preferences", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)
    def get_free_slots(self, window_start, window_end, duration_minutes, on_success, on_failure, on_error,
                   respect_preferences=True):
        payload = {"window_start": window_start, "window_end": window_end,
               "duration_minutes": duration_minutes, "respect_preferences": respect_preferences}
        self._request("/api/v1/search/free-slots", method="POST", payload=payload,
                  on_success=on_success, on_failure=on_failure, on_error=on_error)

    def create_event(self, title, start_time, end_time, kind="TASK", room=None, is_important=False, priority=None, is_hard=None, allow_conflict=False, recurrence_rule=None, recurrence_end_date=None, conflict_resolutions=None, on_success=None, on_failure=None, on_error=None):
        """Tạo một sự kiện lịch thủ công trên server (POST /api/v1/events)."""
        payload = {
            "title": title,
            "start_time": start_time,
            "end_time": end_time,
            "kind": kind,
            "room": room,
            "is_important": is_important,
        }
        if priority is not None:
            payload["priority"] = int(priority)
        if is_hard is not None:
            payload["is_hard"] = bool(is_hard)
        if allow_conflict:
            payload["allow_conflict"] = True
        if recurrence_rule:
            payload["recurrence_rule"] = recurrence_rule
        if recurrence_end_date:
            payload["recurrence_end_date"] = recurrence_end_date
        if conflict_resolutions is not None:
            payload["conflict_resolutions"] = conflict_resolutions
        self._request("/api/v1/events", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def patch_event(self, event_id, payload, on_success=None, on_failure=None, on_error=None):
        """Update event details (start_time, end_time, is_important, title, room)."""
        self._request(f"/api/v1/events/{event_id}", method="PATCH", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def delete_event(self, event_id, on_success=None, on_failure=None, on_error=None):
        """Soft delete event."""
        self._request(f"/api/v1/events/{event_id}", method="DELETE",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def upsert_reminder(self, event_id, offset_minutes, on_success=None, on_failure=None, on_error=None):
        """Tạo hoặc cập nhật thời gian báo trước nhắc hẹn lên Backend (PUT /api/v1/reminders/{event_id})."""
        payload = {"offset_minutes": int(offset_minutes)}
        self._request(f"/api/v1/reminders/{event_id}", method="PUT", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def get_reminders(self, on_success, on_failure=None, on_error=None):
        """Lấy danh sách nhắc hẹn của người dùng hiện tại từ Backend (GET /api/v1/reminders/audit)."""
        self._request("/api/v1/reminders/audit", method="GET",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def audit_reminder(self, event_id, offset_minutes=30, scheduled_on_device_at=None, on_success=None, on_failure=None, on_error=None):
        """Post reminder audit log to backend."""
        payload = {
            "offset_minutes": offset_minutes,
            "scheduled_on_device_at": scheduled_on_device_at,
        }
        self._request(f"/api/v1/events/{event_id}/reminder-audit", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    # =========================================================================
    # 3b. REMINDER AUDIT (used by notifier.ReminderScheduler)
    # =========================================================================
    @staticmethod
    def _device_time():
        """aware ISO timestamp from the phone's clock (the body of these two calls is required by the server)."""
        from datetime import datetime
        return {"at": datetime.now().astimezone().isoformat()}

    def report_reminder_scheduled(self, event_id):
        self._request(f"/api/v1/reminders/{event_id}/scheduled", method="POST", payload=self._device_time())

    def report_reminder_delivered(self, event_id, at=None, on_done=None):
        """`at` = when the notification was shown (ISO 8601); `on_done` runs once the server has settled it."""
        payload = {"at": at} if at else self._device_time()
        on_success = on_failure = None
        if on_done is not None:
            def on_success(_req, _res):
                on_done()

            def on_failure(req, _res):
                if getattr(req, "resp_status", None) == 404:  # event or reminder is gone: nothing left to report
                    on_done()

        self._request(f"/api/v1/reminders/{event_id}/delivered", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure)

    # =========================================================================
    # 4. PROPOSAL LIFECYCLE (Accept / Reject buttons) AND MANUAL PICKER
    # =========================================================================
    def list_pending_proposals(self, on_success, on_failure=None, on_error=None):
        """suggested slots still waiting for Accept / Reject (the calendar draws them)."""
        self._request("/api/v1/proposals", method="GET",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def get_proposal(self, proposal_id, on_success, on_failure=None, on_error=None):
        self._request(f"/api/v1/proposals/{proposal_id}", method="GET",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def confirm_proposal(self, proposal_id, on_success, on_failure, on_error, idempotency_key=None):
        import uuid
        key = str(idempotency_key or uuid.uuid4().hex)
        self._request(
            f"/api/v1/proposals/{proposal_id}/confirm",
            method="POST",
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
            extra_headers={"Idempotency-Key": key},
        )

    def reject_proposal(self, proposal_id, on_success, on_failure, on_error):
        self._request(f"/api/v1/proposals/{proposal_id}/reject", method="POST",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def update_proposal(self, proposal_id, payload, on_success, on_failure, on_error):
        self._request(f"/api/v1/proposals/{proposal_id}", method="PATCH", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def request_proposal_slot(self, proposal_id, payload, on_success, on_failure, on_error):
        self._request(f"/api/v1/proposals/{proposal_id}/request-slot", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def unsplit_proposal(self, proposal_id, on_success, on_failure, on_error):
        self._request(f"/api/v1/proposals/{proposal_id}/unsplit", method="POST",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def abandon_pending_proposals(self, on_success=None, on_failure=None, on_error=None):
        self._request("/api/v1/proposals/abandon-pending", method="POST", payload={},
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def create_manual_event(self, title, duration_minutes, slot_start, slot_end, on_success, on_failure, on_error):
        payload = {"title": title, "duration_minutes": duration_minutes,
                   "slot_start": slot_start, "slot_end": slot_end}
        self._request("/api/v1/proposals/manual", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    # =========================================================================
    # 5. FLEXIBLE TASKS & PRIORITY QUEUE
    # =========================================================================
    def list_tasks(self, on_success, on_failure=None, on_error=None):
        self._request("/api/v1/tasks", method="GET",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def create_task(self, title, duration_minutes, priority=None, description=None, deadline=None, on_success=None, on_failure=None, on_error=None):
        payload = {"title": title, "duration_minutes": int(duration_minutes)}
        if priority is not None:
            payload["priority"] = int(priority)
        if description is not None:
            payload["description"] = description
        if deadline:
            payload["deadline"] = str(deadline)
        self._request("/api/v1/tasks", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def update_task_priority(self, task_id, priority, on_success=None, on_failure=None, on_error=None):
        self._request(f"/api/v1/tasks/{task_id}", method="PATCH", payload={"priority": int(priority)},
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def update_task_deadline(self, task_id, deadline, on_success=None, on_failure=None, on_error=None):
        self._request(
            f"/api/v1/tasks/{task_id}",
            method="PATCH",
            payload={"deadline": str(deadline) if deadline else None},
            on_success=on_success,
            on_failure=on_failure,
            on_error=on_error,
        )

    def delete_task(self, task_id, on_success=None, on_failure=None, on_error=None):
        self._request(f"/api/v1/tasks/{task_id}", method="DELETE",
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

    def schedule_tasks(self, window_start=None, window_end=None, on_success=None, on_failure=None, on_error=None):
        payload = {}
        if window_start:
            payload["window_start"] = window_start
        if window_end:
            payload["window_end"] = window_end
        self._request("/api/v1/tasks/schedule", method="POST", payload=payload,
                      on_success=on_success, on_failure=on_failure, on_error=on_error)

# Khởi tạo instance duy nhất
api = APIClient()
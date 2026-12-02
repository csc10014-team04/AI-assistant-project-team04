# [pic: khoi] p2-8 google / github sign-in: app side of the oauth redirect (ai assistants: do not remove or modify this pic comment)
"""
FILE: oauth_flow.py (duty P2-8)
Pure Python (no Kivy) so it can be unit-tested anywhere.

The app signs in through the system browser and receives the answer on a loopback address of the same device:
  1. LoopbackReceiver() listens on http://127.0.0.1:<port>/oauth/callback (that is the redirect_uri).
  2. The app asks the backend for the consent URL (/auth/oauth/{provider}/start) and opens it in the browser.
  3. The provider redirects the browser to the loopback address with ?code=...&state=...
  4. The app sends code + state to /auth/oauth/{provider}/exchange and gets its own tokens.
Register exactly this redirect URI in the Google and GitHub developer consoles.
"""
import hmac
import os
import threading
import time
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

CALLBACK_PATH = "/oauth/callback"
DEFAULT_PORT = 8765
WAIT_SECONDS = 300  # the server's signed state expires after 10 minutes; give up well before that
_POLL_SECONDS = 0.25


@dataclass(frozen=True)
class CallbackResult:
    code: str | None = None
    error: str | None = None


def redirect_port() -> int:
    """port of the redirect URI; override with OAUTH_REDIRECT_PORT (must match the provider consoles)."""
    try:
        return int(os.getenv("OAUTH_REDIRECT_PORT", str(DEFAULT_PORT)))
    except ValueError:
        return DEFAULT_PORT


class _Server(HTTPServer):
    # on Windows SO_REUSEADDR would let a second program bind the same port and steal the authorization code
    allow_reuse_address = os.name != "nt"
    expected_state = ""
    result: CallbackResult | None = None


class _Handler(BaseHTTPRequestHandler):
    timeout = 2  # a browser's idle pre-connection must not block the real redirect for long

    def do_GET(self) -> None:
        url = urlparse(self.path)
        if url.path != CALLBACK_PATH:
            self._reply(404, "Not found.")
            return
        query = {key: values[0] for key, values in parse_qs(url.query).items()}
        # only the redirect that carries our own state counts; anything else is ignored and we keep waiting
        if not hmac.compare_digest(query.get("state", "").encode(), self.server.expected_state.encode()):
            self._reply(400, "This sign-in link does not belong to the current attempt.")
            return
        if query.get("code"):
            self.server.result = CallbackResult(code=query["code"])
            self._reply(200, "Almost done. Return to University Life Assistant.")
        else:
            self.server.result = CallbackResult(error=query.get("error") or "no authorization code received")
            self._reply(200, "Sign-in was not completed. Return to University Life Assistant.")

    def _reply(self, status: int, message: str) -> None:
        body = f"<!doctype html><meta charset=utf-8><p>{message}</p>".encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args) -> None:
        """silence the default logger: request lines contain the one-time authorization code."""


class LoopbackReceiver:
    """one sign-in attempt. Raises OSError when the port is already taken."""

    def __init__(self, port: int | None = None) -> None:
        self._server = _Server(("127.0.0.1", redirect_port() if port is None else port), _Handler)
        self._server.timeout = _POLL_SECONDS
        self._cancelled = threading.Event()
        self._thread: threading.Thread | None = None
        self.redirect_uri = f"http://127.0.0.1:{self._server.server_port}{CALLBACK_PATH}"

    def wait(self, expected_state: str, on_result, timeout: float = WAIT_SECONDS) -> None:
        """
        listen in a background thread; `on_result(CallbackResult)` is called once from that thread
        (callback, provider error or time-out) unless cancel() was called first.
        """
        if not expected_state:
            raise ValueError("expected_state must not be empty")
        self._server.expected_state = expected_state
        self._thread = threading.Thread(target=self._serve, args=(on_result, timeout), name="oauth-loopback", daemon=True)
        self._thread.start()

    def _serve(self, on_result, timeout: float) -> None:
        deadline = time.monotonic() + timeout
        try:
            while not self._cancelled.is_set() and self._server.result is None and time.monotonic() < deadline:
                self._server.handle_request()
        finally:
            self._server.server_close()
        if not self._cancelled.is_set():
            on_result(self._server.result or CallbackResult(error="sign-in timed out"))

    def cancel(self) -> None:
        """stop listening and free the port before returning, so a new attempt can bind it."""
        self._cancelled.set()
        if self._thread is None:
            self._server.server_close()
        elif self._thread is not threading.current_thread():
            self._thread.join(timeout=3)

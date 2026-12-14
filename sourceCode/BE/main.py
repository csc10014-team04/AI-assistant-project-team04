# [pic: lam] fastapi server entrypoint, cors, router registration & health checks (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
from collections import deque
from contextlib import asynccontextmanager
from datetime import datetime
import json
import logging
import os
from pathlib import Path
import secrets
import threading
import time
import traceback
import uuid

from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from database import UTC_TZ, engine, ensure_schema_compatibility, get_db
from models import Base
from services.kb_models import KbBase, KbLecturer
from services.llm_config import describe_runtime_ai_config, load_be_dotenv

load_be_dotenv()  # load .env values before router/telemetry/privacy modules read env vars

from routers import assistant, auth, events, ingestion, oauth, proposals, reminders, search, tasks
from services import ai_logging
from services.ai_logging import read_recent_ai_calls
from services.security import validate_security_config
from services.telemetry import collector

AI_ERROR_LOG_PATH = ai_logging.LOG_PATH

_DEBUG_RING_BUFFER: deque[dict] = deque(maxlen=100)  # in-memory buffer for recent http errors
_DEBUG_LOCK = threading.Lock()
_logger = logging.getLogger(__name__)
BE_HTTP_ERROR_LOG_PATH = Path(
    os.getenv(
        "BE_HTTP_ERROR_LOG_PATH",
        str(Path(__file__).resolve().parent / "logs" / "be_http_errors.jsonl"),
    )
)


def _classify_error_source(status_code: int, payload: object) -> str:
    """classify http error origin so fe/be/testers know which layer raised it."""
    if status_code == 404 and isinstance(payload, dict) and payload.get("detail") == "Not Found":
        return "FASTAPI_ROUTER_URL_NOT_FOUND: Invalid request path or HTTP method"
    if status_code == 422:
        return "PYDANTIC_VALIDATION_ERROR: Request body or query failed schema validation"
    if status_code in (401, 403):
        return "BE_AUTH_GUARD: Authentication failed or token missing/expired"
    if status_code >= 500:
        return "BE_UNHANDLED_EXCEPTION: Unhandled backend exception or database connection failure"
    return "BE_BUSINESS_RULE_REJECTION: Request rejected by backend business rules"


def _record_be_error(entry: dict) -> None:
    """store an error record in memory and append it as jsonl; disk errors must not break responses."""
    with _DEBUG_LOCK:
        _DEBUG_RING_BUFFER.append(entry)
        try:
            BE_HTTP_ERROR_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
            with BE_HTTP_ERROR_LOG_PATH.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
        except OSError:
            pass


def _read_recent_ai_errors(limit: int) -> list[dict]:
    """read up to `limit` newest ai failure records from ai_errors.jsonl."""
    err_path = ai_logging.LOG_PATH
    if not err_path.exists():
        return []
    try:
        lines = err_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    parsed: list[dict] = []
    for raw_line in lines[-limit:]:
        if not raw_line.strip():
            continue
        try:
            parsed.append(json.loads(raw_line))
        except json.JSONDecodeError:
            parsed.append({"raw_line": raw_line})
    parsed.reverse()
    return parsed


def _extract_be_origin(exc: Exception) -> str:
    """find the deepest traceback frame inside sourceCode/BE for quick fault localization."""
    frames = traceback.extract_tb(exc.__traceback__)
    be_root = str(Path(__file__).resolve().parent)
    for frame in reversed(frames):
        if frame.filename.startswith(be_root):
            return f"{Path(frame.filename).name}:{frame.lineno} in {frame.name}"
    if frames:
        last = frames[-1]
        return f"{Path(last.filename).name}:{last.lineno} in {last.name}"
    return "unknown"

def _academic_seed_dirs(main_file: Path) -> tuple[Path | None, Path | None]:
    """
    input: the path of this file. output: (UniInfo data dir, crawler dir).
    ACADEMIC_KB_DATA_DIR / ACADEMIC_KB_CRAWLER_DIR win (docker mounts them); otherwise the repository layout is
    used. None when the file does not live in a repository checkout, e.g. /app/main.py in the container.
    """
    repo_root = main_file.parents[2] if len(main_file.parents) > 2 else None
    defaults = (("ACADEMIC_KB_DATA_DIR", ("database", "UniInfo")),
                ("ACADEMIC_KB_CRAWLER_DIR", ("sourceCode", "Database", "knowledgebase", "crawler")))
    found: list[Path | None] = []
    for variable, parts in defaults:
        override = os.getenv(variable, "").strip()
        found.append(Path(override) if override else (repo_root.joinpath(*parts) if repo_root else None))
    return found[0], found[1]


def _bootstrap_academic_kb_if_empty() -> None:
    """auto-populate empty kb_* tables and academic vector index from database/UniInfo on first startup."""
    if os.getenv("PYTEST_CURRENT_TEST") or os.getenv("AUTO_SEED_ACADEMIC_KB", "1").strip().lower() in {"0", "false", "no"}:
        return
    uniinfo_dir, crawler_dir = _academic_seed_dirs(Path(__file__).resolve())
    if uniinfo_dir is None or crawler_dir is None or not uniinfo_dir.is_dir() or not crawler_dir.is_dir():
        print(f"[ACADEMIC KB BOOTSTRAP] skipped: data not found (data={uniinfo_dir}, crawler={crawler_dir})")
        return

    import importlib.util

    def _load_script(script_name: str):
        spec = importlib.util.spec_from_file_location(f"_kb_bootstrap_{script_name}", crawler_dir / f"{script_name}.py")
        if spec is None or spec.loader is None:
            return None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    try:
        KbBase.metadata.create_all(bind=engine, checkfirst=True)
        with Session(engine) as db:
            lec_count = db.scalar(select(func.count(KbLecturer.id))) or 0
            if lec_count == 0:
                kb_load_mod = _load_script("kb_load")
                if kb_load_mod is not None:
                    counts = kb_load_mod.load(db, uniinfo_dir, approve=True)
                    db.commit()
                    print("[ACADEMIC KB BOOTSTRAP] Loaded structured kb_* tables:", counts)
    except Exception as exc:
        print(f"[ACADEMIC KB BOOTSTRAP] Structured kb_* auto-seed skipped: {type(exc).__name__}: {exc}")

    try:
        from services import rag as rag_svc
        from services import search_engine as search_engine_svc

        kb_dir = search_engine_svc._get_academic_kb_dir()
        idx_path = kb_dir / f"owner_{search_engine_svc.ACADEMIC_KB_OWNER_ID}.idx"
        needs_vec_upgrade = not idx_path.is_file()
        if not needs_vec_upgrade:
            existing_idx = rag_svc.VectorIndex(search_engine_svc.ACADEMIC_KB_OWNER_ID, directory=kb_dir)
            # also rebuild when an unreadable/legacy-encrypted or empty file reset to 0 items
            needs_vec_upgrade = len(existing_idx) == 0 or existing_idx.has_sources_matching(
                lambda s: not s.startswith(("http://", "https://")) and s.endswith(".md")
            )
        if needs_vec_upgrade:
            vec_mod = _load_script("load_into_backend_kb")
            if vec_mod is not None:
                out = vec_mod.load(uniinfo_dir, rebuild=True)
                print(
                    f"[ACADEMIC KB BOOTSTRAP] Indexed academic vector store: "
                    f"{out['pages']} pages, {out['chunks']} chunks (failed={len(out['failed'])})"
                )
    except Exception as exc:
        print(f"[ACADEMIC KB BOOTSTRAP] Vector index auto-seed skipped: {type(exc).__name__}: {exc}")


def _startup_academic_kb_and_warmup() -> None:
    """seed/rebuild academic KB if needed, then preload index and CPU models into RAM."""
    _bootstrap_academic_kb_if_empty()
    if os.getenv("PYTEST_CURRENT_TEST") or os.getenv("AUTO_WARMUP_ACADEMIC_MODELS", "1").strip().lower() in {"0", "false", "no"}:
        return
    try:
        from services import rag as rag_svc
        from services import search_engine as search_engine_svc

        info = rag_svc.warmup_academic_models(
            search_engine_svc.ACADEMIC_KB_OWNER_ID,
            directory=search_engine_svc._get_academic_kb_dir(),
        )
        print(f"[ACADEMIC KB WARMUP] ready: {info}")
    except Exception as exc:
        print(f"[ACADEMIC KB WARMUP] skipped: {type(exc).__name__}: {exc}")


@asynccontextmanager
async def lifespan(_: FastAPI):
    validate_security_config()
    # create any newly added orm tables before serving requests (existing docker mysql volumes do not re-run init.sql)
    try:
        Base.metadata.create_all(bind=engine, checkfirst=True)
    except Exception:
        pass  # offline / sqlite unit tests initialize tables via conftest.py
    try:
        ensure_schema_compatibility(engine)
    except Exception as exc:
        logging.getLogger(__name__).warning("Schema compatibility check skipped: %s", exc)
    if not os.getenv("PYTEST_CURRENT_TEST"):
        threading.Thread(
            target=_startup_academic_kb_and_warmup,
            name="academic-kb-bootstrap",
            daemon=True,
        ).start()
    collector.start()  # no-op unless TELEMETRY_INTERVAL_SECONDS > 0
    try:
        yield
    finally:
        collector.stop()


app = FastAPI(
    lifespan=lifespan,
    title="University Life Assistant API",
    version="1.0.0",
    description="Backend API for schedule ingestion, conflict validation, and local search",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o for o in os.getenv("CORS_ORIGINS", "").split(",") if o],  # native app needs no CORS; never "*" with credentials
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Request-ID", "X-Error-Source", "X-Process-Time-Ms"],
)


@app.middleware("http")
async def diagnostic_error_middleware(request: Request, call_next):
    """capture 4xx/5xx http errors, exceptions, and process time header for fe/be/qa diagnostics."""
    request_id = uuid.uuid4().hex[:8]
    started = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception as exc:
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        origin = _extract_be_origin(exc)
        tb_text = traceback.format_exc()
        error_source = _classify_error_source(500, None)
        entry = {
            "ts": datetime.now(UTC_TZ).isoformat(),
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "query": request.url.query,
            "status_code": 500,
            "error_source": error_source,
            "origin": origin,
            "detail": f"{type(exc).__name__}: {exc}",
            "traceback": tb_text,
            "duration_ms": duration_ms,
        }
        _record_be_error(entry)
        _logger.error(
            "Unhandled exception on %s %s [request_id=%s origin=%s]: %s: %s\n%s",
            request.method,
            request.url.path,
            request_id,
            origin,
            type(exc).__name__,
            exc,
            tb_text,
        )
        return JSONResponse(
            status_code=500,
            content={
                "detail": "Internal Server Error",
                "request_id": request_id,
            },
            headers={
                "X-Request-ID": request_id,
                "X-Error-Source": error_source,
                "X-Process-Time-Ms": str(duration_ms),
            },
        )

    duration_ms = round((time.perf_counter() - started) * 1000, 2)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time-Ms"] = str(duration_ms)
    if response.status_code >= 400 and request.url.path != "/api/v1/debug/logs":
        body_chunks = [chunk async for chunk in response.body_iterator]
        body_bytes = b"".join(body_chunks)
        parsed_body: object = None
        if body_bytes:
            try:
                parsed_body = json.loads(body_bytes.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                parsed_body = body_bytes.decode("utf-8", errors="replace")
        error_source = _classify_error_source(response.status_code, parsed_body)
        detail = parsed_body.get("detail", parsed_body) if isinstance(parsed_body, dict) else parsed_body
        _record_be_error(
            {
                "ts": datetime.now(UTC_TZ).isoformat(),
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "query": request.url.query,
                "status_code": response.status_code,
                "error_source": error_source,
                "origin": "http_response",
                "detail": detail,
                "duration_ms": duration_ms,
            }
        )
        headers = {
            k: v
            for k, v in response.headers.items()
            if k.lower() not in {"content-length", "x-request-id", "x-error-source", "x-process-time-ms"}
        }
        headers["X-Request-ID"] = request_id
        headers["X-Error-Source"] = error_source
        headers["X-Process-Time-Ms"] = str(duration_ms)
        return Response(
            content=body_bytes,
            status_code=response.status_code,
            headers=headers,
            media_type=response.media_type,
        )
    return response


app.include_router(auth.router)
app.include_router(oauth.router)
app.include_router(assistant.router)
app.include_router(proposals.router)
app.include_router(tasks.router)
app.include_router(reminders.router)
app.include_router(ingestion.router)
app.include_router(search.router)
app.include_router(events.router)
app.include_router(events.user_router)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health/db", tags=["system"])
def health_db(db: Session = Depends(get_db)) -> dict[str, str]:
    """unlike /health this really talks to MySQL: 200 when `SELECT 1` works, 503 when the database is down."""
    try:
        db.execute(text("SELECT 1"))
    except Exception as exc:
        raise HTTPException(503, f"database unreachable: {type(exc).__name__}") from exc
    return {"status": "ok", "database": "ok"}


def _sanitize_debug_http_entry(entry: dict) -> dict:
    clean = dict(entry)
    clean.pop("traceback", None)
    return clean


def _sanitize_debug_ai_entry(entry: dict) -> dict:
    clean = dict(entry)
    if clean.get("user_id") is not None:
        clean["user_id"] = "redacted"
    for field in ("prompt", "raw_output", "retrieved_context", "raw_line"):
        if clean.get(field):
            clean[field] = "[redacted]"
    return clean


@app.get("/api/v1/debug/logs", tags=["system"])
def get_diagnostic_logs(
    limit: int = Query(default=30, ge=1, le=100, description="maximum number of recent error records to return"),
    x_debug_key: str | None = Header(default=None, alias="X-Debug-Key"),
) -> dict:
    """self-service diagnostics endpoint gated by ENABLE_DEBUG_API=1 and X-Debug-Key with redacted prompts/user_id."""
    if os.getenv("ENABLE_DEBUG_API", "0").strip() != "1":
        raise HTTPException(status_code=404, detail="Not Found")
    expected_key = os.getenv("DEBUG_API_KEY", "").strip()
    if not expected_key or not x_debug_key or not secrets.compare_digest(x_debug_key, expected_key):
        raise HTTPException(status_code=403, detail="Forbidden")

    with _DEBUG_LOCK:
        recent_http = [_sanitize_debug_http_entry(e) for e in list(_DEBUG_RING_BUFFER)[-limit:]]
    recent_http.reverse()
    recent_ai = [_sanitize_debug_ai_entry(e) for e in _read_recent_ai_errors(limit)]
    recent_ai_calls = [_sanitize_debug_ai_entry(e) for e in read_recent_ai_calls(limit)]
    return {
        "summary": (
            "Quick legend: "
            "FASTAPI_ROUTER_URL_NOT_FOUND = wrong endpoint URL/method; "
            "PYDANTIC_VALIDATION_ERROR = missing/invalid request field; "
            "BE_BUSINESS_RULE_REJECTION = rejected by backend business rule; "
            "BE_UNHANDLED_EXCEPTION = unhandled backend error (see server logs by request_id)."
        ),
        "ai_runtime_config": describe_runtime_ai_config(),
        "http_error_count": len(recent_http),
        "ai_error_count": len(recent_ai),
        "ai_call_count": len(recent_ai_calls),
        "recent_http_errors": recent_http,
        "recent_ai_errors": recent_ai,
        "recent_ai_calls": recent_ai_calls,
    }

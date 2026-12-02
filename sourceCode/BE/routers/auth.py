# [pic: khoi] p1-3 authentication & session management endpoints (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import os
import threading
import time as py_time

from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session

from database import get_db
from models import (
    AiErrorLog,
    AuthIdentity,
    AuthProvider,
    Course,
    Event,
    InferenceQueueLog,
    PendingClarification,
    Proposal,
    Reminder,
    StudyProgram,
    Task,
    User,
    UserPreference,
)
from services import rag
from services.ai_logging import scrub_user_ai_logs
from routers.reminders import scrub_user_reminder_audit
from services.security import (
    MAX_BCRYPT_PASSWORD_BYTES,
    create_access_token,
    create_refresh_token,
    decode_access_token_claims,
    decode_refresh_token,
    get_current_user,
    hash_password,
    oauth2_scheme,
    revoke_token,
    revoke_user_tokens,
    verify_password,
)

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])
_HTTP_422_UNPROCESSABLE = getattr(status, "HTTP_422_UNPROCESSABLE_CONTENT", 422)

_WEAK_PASSWORDS = {
    "password", "password1", "password123", "12345678", "123456789", "1234567890",
    "qwertyui", "qwerty123", "admin123", "00000000", "11111111", "aaaaaaaa",
    "iloveyou", "letmein1", "welcome1", "abcdef12", "passw0rd", "abc12345", "student123",
}
_DUMMY_PASSWORD_HASH = hash_password("DummyTimingEqualizer#2026")

_LOGIN_LOCK = threading.Lock()
_LOGIN_FAILURES: dict[str, list[float]] = {}
_LOGIN_LOCKED_UNTIL: dict[str, float] = {}


def reset_login_rate_limiter() -> None:
    """clear in-memory failed login counters (for test isolation)."""
    with _LOGIN_LOCK:
        _LOGIN_FAILURES.clear()
        _LOGIN_LOCKED_UNTIL.clear()


def _login_rate_limit_config() -> tuple[int, float, float]:
    max_attempts = max(1, int(os.getenv("LOGIN_MAX_ATTEMPTS", "5")))
    window_sec = max(1.0, float(os.getenv("LOGIN_WINDOW_SECONDS", "300")))
    lockout_sec = max(1.0, float(os.getenv("LOGIN_LOCKOUT_SECONDS", "300")))
    return max_attempts, window_sec, lockout_sec


def _validate_password_strength(password: str, username: str | None = None) -> str:
    """enforce >=8 chars, <=72 UTF-8 bytes, diversity of character classes, and block common weak passwords."""
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters long.")
    if len(password.encode("utf-8")) > MAX_BCRYPT_PASSWORD_BYTES:
        raise ValueError(f"Password must not exceed {MAX_BCRYPT_PASSWORD_BYTES} UTF-8 bytes.")
    lowered = password.lower()
    if lowered in _WEAK_PASSWORDS:
        raise ValueError("Password is too common; please choose a stronger password.")
    if len(set(password)) < 3:
        raise ValueError("Password is too repetitive; please use more distinct characters.")
    if username and lowered == username.strip().lower():
        raise ValueError("Password must not be the same as the username.")
    classes = sum([
        any("a" <= c <= "z" for c in password),
        any("A" <= c <= "Z" for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
    ])
    if classes < 2:
        raise ValueError("Password must combine at least two character types (letters, digits, or symbols).")
    return password


class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=8, max_length=128)
    display_name: str = Field(..., min_length=1, max_length=100)
    study_program: StudyProgram = StudyProgram.CLC  # chosen on the registration screen

    @field_validator("password")
    @classmethod
    def _check_password(cls, value: str) -> str:
        return _validate_password_strength(value)


class RegisterResponse(BaseModel):
    user_id: int
    username: str
    display_name: str
    access_token: str
    refresh_token: str | None = None
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=1, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str | None = None
    token_type: str = "bearer"
    user_id: int
    username: str | None = None
    display_name: str | None = None


class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., min_length=1, max_length=2048)


class LogoutRequest(BaseModel):
    refresh_token: str | None = Field(default=None, max_length=2048)


class UpdateUsernameRequest(BaseModel):
    new_username: str = Field(..., min_length=3, max_length=255)
    current_password: str = Field(..., min_length=1, max_length=128)


class UpdateUsernameResponse(BaseModel):
    user_id: int
    username: str
    message: str = "username updated successfully"


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(..., min_length=1, max_length=128)
    new_password: str = Field(..., min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def _check_new_password(cls, value: str) -> str:
        return _validate_password_strength(value)


class DeleteAccountRequest(BaseModel):
    current_password: str | None = Field(default=None, max_length=128)
    confirm: bool = Field(default=False)


class DeleteAccountResponse(BaseModel):
    user_id: int
    status: str = "deleted"
    message: str = "account and associated data permanently deleted"


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    payload: RegisterRequest,
    db: Session = Depends(get_db),
) -> RegisterResponse:
    """
    input: payload (RegisterRequest: username, password, display_name) and db (Session).
    core logic: check password vs username, reject duplicate username, insert User + AuthIdentity + UserPreference, issue tokens.
    output: RegisterResponse (HTTP 201) with user_id, access_token, and refresh_token, or HTTP 409/422 on rejection.
    typical flow: new username -> insert 3 linked rows -> commit -> issue access & refresh tokens.
    """
    if payload.password.strip().lower() == payload.username.strip().lower():
        raise HTTPException(
            status_code=_HTTP_422_UNPROCESSABLE,
            detail="Password must not be the same as the username.",
        )

    existing_identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.provider == AuthProvider.PASSWORD,
            AuthIdentity.provider_user_id == payload.username,
        )
    )
    if existing_identity is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="username is already registered",
        )

    user = User(display_name=payload.display_name)
    db.add(user)
    db.flush()  # obtain auto-generated user.id before committing transaction

    identity = AuthIdentity(
        user_id=user.id,
        provider=AuthProvider.PASSWORD,
        provider_user_id=payload.username,
        hashed_password=hash_password(payload.password),  # store bcrypt hash only
    )
    # initialize 23:30-06:30 sleep & 15m grid defaults, plus the chosen study program
    preference = UserPreference(user_id=user.id, study_program=payload.study_program)
    db.add_all([identity, preference])
    db.commit()
    db.refresh(user)

    token = create_access_token(user.id, db=db)
    refresh = create_refresh_token(user.id, db=db)
    return RegisterResponse(
        user_id=user.id,
        username=payload.username,
        display_name=user.display_name,
        access_token=token,
        refresh_token=refresh,
        token_type="bearer",
    )


@router.post("/login", response_model=TokenResponse)
def login_user(
    payload: LoginRequest,
    request: Request,
    db: Session = Depends(get_db),
) -> TokenResponse:
    """
    input: payload (LoginRequest: username, password), request, and db (Session).
    core logic: enforce sliding-window rate limit/lockout, run constant-time bcrypt check, and issue access + refresh tokens.
    output: TokenResponse (HTTP 200), HTTP 401 on invalid credentials, or HTTP 429 when locked out.
    typical flow: valid credentials -> clear failures & issue tokens; repeated failures -> HTTP 429 lockout.
    """
    client_host = request.client.host if request.client else "unknown"
    bucket_key = f"{payload.username.strip().lower()}|{client_host}"
    max_attempts, window_sec, lockout_sec = _login_rate_limit_config()
    now_mono = py_time.monotonic()
    with _LOGIN_LOCK:
        locked_until = _LOGIN_LOCKED_UNTIL.get(bucket_key, 0.0)
        if locked_until > now_mono:
            retry_after = max(1, int(locked_until - now_mono))
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="too many failed login attempts; please try again later",
                headers={"Retry-After": str(retry_after)},
            )

    identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.provider == AuthProvider.PASSWORD,
            AuthIdentity.provider_user_id == payload.username,
        )
    )
    # run constant-time bcrypt work even for missing usernames to prevent user-enumeration timing leaks
    candidate_hash = identity.hashed_password if (identity is not None and identity.hashed_password) else _DUMMY_PASSWORD_HASH
    password_ok = verify_password(payload.password, candidate_hash)
    if identity is None or identity.hashed_password is None or not password_ok:
        with _LOGIN_LOCK:
            recent = [ts for ts in _LOGIN_FAILURES.get(bucket_key, []) if now_mono - ts <= window_sec]
            recent.append(now_mono)
            if len(recent) >= max_attempts:
                _LOGIN_LOCKED_UNTIL[bucket_key] = now_mono + lockout_sec
                _LOGIN_FAILURES.pop(bucket_key, None)
            else:
                _LOGIN_FAILURES[bucket_key] = recent
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    with _LOGIN_LOCK:
        _LOGIN_FAILURES.pop(bucket_key, None)
        _LOGIN_LOCKED_UNTIL.pop(bucket_key, None)

    token = create_access_token(identity.user_id, db=db)  # sign fresh session token for user
    refresh = create_refresh_token(identity.user_id, db=db)
    user = db.scalar(select(User).where(User.id == identity.user_id))
    display_name = user.display_name if user is not None else None
    return TokenResponse(
        access_token=token,
        refresh_token=refresh,
        token_type="bearer",
        user_id=identity.user_id,
        username=identity.provider_user_id,
        display_name=display_name,
    )


@router.post("/refresh", response_model=TokenResponse)
def refresh_session_token(
    payload: RefreshTokenRequest,
    db: Session = Depends(get_db),
) -> TokenResponse:
    """exchange a valid, unrevoked refresh token for a rotated access + refresh token pair."""
    user_id, old_jti, old_exp = decode_refresh_token(payload.refresh_token, db)
    user = db.scalar(select(User).where(User.id == user_id))
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="user account not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    revoke_token(old_jti, old_exp, db)  # rotate refresh token so replaying the old one fails
    identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.user_id == user.id,
            AuthIdentity.provider == AuthProvider.PASSWORD,
        )
    )
    return TokenResponse(
        access_token=create_access_token(user.id, db=db),
        refresh_token=create_refresh_token(user.id, db=db),
        token_type="bearer",
        user_id=user.id,
        username=identity.provider_user_id if identity is not None else None,
        display_name=user.display_name,
    )


@router.post("/logout")
def logout_user(
    payload: LogoutRequest | None = None,
    token: str = Depends(oauth2_scheme),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, str]:
    """revoke the caller's active access token (and optional refresh token) immediately."""
    user_id = current_user.id  # read before revoke_token commits and expires the instance
    claims = decode_access_token_claims(token, db)
    revoke_token(str(claims.get("jti") or ""), float(claims.get("exp") or 0.0) or None, db)
    if payload is not None and payload.refresh_token:
        try:
            ref_uid, ref_jti, ref_exp = decode_refresh_token(payload.refresh_token, db)
            if ref_uid == user_id:
                revoke_token(ref_jti, ref_exp, db)
        except HTTPException:
            pass
    return {"status": "ok", "message": "logged out"}


@router.post("/change-password", response_model=TokenResponse)
def change_password(
    payload: ChangePasswordRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TokenResponse:
    """verify current_password, enforce password strength, update hash, revoke prior tokens, and issue fresh tokens."""
    identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.user_id == current_user.id,
            AuthIdentity.provider == AuthProvider.PASSWORD,
        )
    )
    if identity is None or identity.hashed_password is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="password identity not found for current user",
        )
    if not verify_password(payload.current_password, identity.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="current password is incorrect",
        )
    if payload.new_password == payload.current_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="new password must differ from current password",
        )
    try:
        _validate_password_strength(payload.new_password, identity.provider_user_id)
    except ValueError as exc:
        raise HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail=str(exc)) from exc

    identity.hashed_password = hash_password(payload.new_password)
    db.commit()
    revoke_user_tokens(current_user.id, db)
    return TokenResponse(
        access_token=create_access_token(current_user.id, db=db),
        refresh_token=create_refresh_token(current_user.id, db=db),
        token_type="bearer",
        user_id=current_user.id,
        username=identity.provider_user_id,
        display_name=current_user.display_name,
    )


@router.patch("/username", response_model=UpdateUsernameResponse)
def update_username(
    payload: UpdateUsernameRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> UpdateUsernameResponse:
    """
    input: payload (UpdateUsernameRequest: new_username, current_password), db (Session), current_user (User).
    core logic: verify current_password, ensure new_username is unique, then update auth_identity.
    output: UpdateUsernameResponse on success, HTTP 401 if password invalid, or HTTP 409 if username taken.
    typical flow: verify password -> check duplicate across users -> update provider_user_id -> commit -> return.
    """
    user_identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.user_id == current_user.id,
            AuthIdentity.provider == AuthProvider.PASSWORD,
        )
    )
    if user_identity is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="password identity not found for current user",
        )
    if user_identity.hashed_password is None or not verify_password(payload.current_password, user_identity.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="current password is incorrect",
        )

    existing_identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.provider == AuthProvider.PASSWORD,
            AuthIdentity.provider_user_id == payload.new_username,
            AuthIdentity.user_id != current_user.id,
        )
    )
    if existing_identity is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="username is already taken by another account",
        )

    user_identity.provider_user_id = payload.new_username
    db.commit()
    db.refresh(user_identity)

    return UpdateUsernameResponse(
        user_id=current_user.id,
        username=user_identity.provider_user_id,
        message="username updated successfully",
    )


@router.delete("/me", response_model=DeleteAccountResponse)
def delete_account(
    payload: DeleteAccountRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DeleteAccountResponse:
    """
    input: payload (DeleteAccountRequest), db (Session), authenticated current_user (User).
    core logic: verify password identity (or confirm=True for OAuth-only accounts), hard-delete all owned DB
                records inside one transaction, revoke active/refresh JWTs, and remove personal vector index.
    output: DeleteAccountResponse confirming permanent deletion, or HTTP 400/401 on failed verification.
    """
    uid = current_user.id
    pwd_identity = db.scalar(
        select(AuthIdentity).where(
            AuthIdentity.user_id == uid,
            AuthIdentity.provider == AuthProvider.PASSWORD,
        )
    )
    if pwd_identity is not None and pwd_identity.hashed_password is not None:
        if not payload.current_password or not verify_password(
            payload.current_password, pwd_identity.hashed_password
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="current password is incorrect",
            )
    elif not payload.confirm:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="set confirm=true to delete an OAuth-only account",
        )

    db.execute(delete(Reminder).where(Reminder.owner_id == uid))
    db.execute(delete(Event).where(Event.owner_id == uid))
    db.execute(update(Proposal).where(Proposal.owner_id == uid).values(parent_id=None))
    db.execute(delete(Proposal).where(Proposal.owner_id == uid))
    db.execute(delete(Task).where(Task.owner_id == uid))
    db.execute(delete(Course).where(Course.owner_id == uid))
    db.execute(delete(PendingClarification).where(PendingClarification.user_id == uid))
    db.execute(delete(UserPreference).where(UserPreference.user_id == uid))
    db.execute(delete(AuthIdentity).where(AuthIdentity.user_id == uid))
    db.execute(delete(AiErrorLog).where(AiErrorLog.user_id == uid))
    db.execute(delete(InferenceQueueLog).where(InferenceQueueLog.user_id == uid))
    db.execute(delete(User).where(User.id == uid))
    db.commit()

    revoke_user_tokens(uid, db)
    try:
        rag.VectorIndex(uid).clear()
    except OSError:
        pass
    scrub_user_ai_logs(uid)
    scrub_user_reminder_audit(uid)

    return DeleteAccountResponse(user_id=uid)

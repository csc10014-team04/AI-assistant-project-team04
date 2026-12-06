# [pic: khoi] p1-3 password hashing, jwt & current user guard (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import logging
import os
import threading
import uuid
from datetime import datetime, timedelta

import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import UTC_TZ, get_db
from models import RevokedToken, User, UserTokenState
from services.privacy import _DEFAULT_ENCRYPTION_KEY

_DEFAULT_JWT_SECRET = "dev-secret-key-change-in-production-32b"
_logger = logging.getLogger(__name__)
_warned_default_jwt = False

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY") or _DEFAULT_JWT_SECRET  # compose passes "" when unset
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
REFRESH_TOKEN_EXPIRE_MINUTES = int(os.getenv("REFRESH_TOKEN_EXPIRE_MINUTES", "10080"))
MAX_BCRYPT_PASSWORD_BYTES = 72

_REVOKE_LOCK = threading.Lock()
_REVOKED_JTIS: dict[str, float] = {}
_USER_TOKEN_GEN: dict[int, int] = {}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def validate_security_config() -> None:
    """enforce strong non-default secrets outside dev/test and warn once in local development."""
    global _warned_default_jwt
    app_env = os.getenv("APP_ENV", "").strip().lower()
    in_dev_or_test = bool(os.getenv("PYTEST_CURRENT_TEST")) or app_env in {"development", "dev", "test", ""}
    is_strict_env = app_env in {"production", "prod", "staging"} or not in_dev_or_test
    # an empty value counts as unset: the development default, which strict environments reject below
    jwt_secret = os.getenv("JWT_SECRET_KEY", JWT_SECRET_KEY) or _DEFAULT_JWT_SECRET
    enc_secret = os.getenv("DATA_ENCRYPTION_KEY") or _DEFAULT_ENCRYPTION_KEY

    if is_strict_env:
        gen_cmd = 'python -c "import secrets; print(secrets.token_urlsafe(48))"'
        if not jwt_secret or jwt_secret == _DEFAULT_JWT_SECRET or len(jwt_secret) < 32:
            raise RuntimeError(
                "JWT_SECRET_KEY must be set to a non-default secret (>= 32 chars) outside development/test. "
                f"Generate one with: {gen_cmd} (or set APP_ENV=development / use docker-compose.dev.yml locally)."
            )
        if not enc_secret or enc_secret == _DEFAULT_ENCRYPTION_KEY or len(enc_secret) < 32:
            raise RuntimeError(
                "DATA_ENCRYPTION_KEY must be set to a non-default secret (>= 32 chars) outside development/test. "
                f"Generate one with: {gen_cmd} (or set APP_ENV=development / use docker-compose.dev.yml locally)."
            )
    elif (jwt_secret == _DEFAULT_JWT_SECRET or len(jwt_secret) < 32) and not _warned_default_jwt:
        _warned_default_jwt = True
        _logger.warning("Using weak or default JWT_SECRET_KEY; set a >= 32-char secret before deployment.")


def hash_password(plain_password: str) -> str:
    """
    input: plain_password (str) submitted during account registration.
    core logic: enforce bcrypt 72-byte UTF-8 ceiling, generate per-password salt, and compute digest.
    output: str containing utf-8 bcrypt hash string safe for mysql storage.
    typical flow: plain str -> validate <= 72 bytes -> bcrypt.hashpw with salt -> decode utf-8.
    """
    raw_bytes = plain_password.encode("utf-8")
    if len(raw_bytes) > MAX_BCRYPT_PASSWORD_BYTES:
        raise ValueError("password must not exceed 72 UTF-8 bytes")
    salt = bcrypt.gensalt()  # random 16-byte salt prevents rainbow-table attacks
    hashed = bcrypt.hashpw(raw_bytes, salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    input: plain_password (str) from login attempt and hashed_password (str) from db.
    core logic: guard bcrypt 72-byte ceiling and run constant-time comparison while catching bad hashes.
    output: bool (True when password matches digest, False on mismatch, oversize input, or bad hash).
    typical flow: valid password -> True; wrong or >72B password -> False; invalid salt -> False.
    """
    try:
        raw_bytes = plain_password.encode("utf-8")
        if len(raw_bytes) > MAX_BCRYPT_PASSWORD_BYTES:
            return False  # reject >72-byte input cleanly without crashing bcrypt 5
        return bcrypt.checkpw(raw_bytes, hashed_password.encode("utf-8"))
    except ValueError:
        return False  # avoid 500 crash if stored hash format is corrupted


def _utc_naive(timestamp: float) -> datetime:
    return datetime.fromtimestamp(timestamp, UTC_TZ).replace(tzinfo=None)


def revoke_token(jti: str, exp_timestamp: float | None = None, db: Session | None = None) -> None:
    """
    mark a specific token jti as revoked until its expiry timestamp. With `db` the revocation is committed to the
    database so it survives a restart; every API endpoint passes it.
    """
    if not jti:
        return
    now_ts = datetime.now(UTC_TZ).timestamp()
    exp_ts = float(exp_timestamp) if exp_timestamp is not None else (now_ts + REFRESH_TOKEN_EXPIRE_MINUTES * 60)
    with _REVOKE_LOCK:
        stale = [k for k, v in _REVOKED_JTIS.items() if v <= now_ts]
        for k in stale:
            del _REVOKED_JTIS[k]
        _REVOKED_JTIS[jti] = exp_ts
    if db is None:
        return
    db.execute(delete(RevokedToken).where(RevokedToken.expires_at <= _utc_naive(now_ts)))
    if db.get(RevokedToken, jti) is None:
        db.add(RevokedToken(jti=jti, expires_at=_utc_naive(exp_ts)))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()  # a parallel request revoked the same token first


def _current_generation(user_id: int, db: Session | None) -> int:
    with _REVOKE_LOCK:
        generation = _USER_TOKEN_GEN.get(int(user_id), 0)
    if db is not None:
        stored = db.scalar(select(UserTokenState.generation).where(UserTokenState.user_id == int(user_id)))
        generation = max(generation, stored or 0)
    return generation


def revoke_user_tokens(user_id: int, db: Session | None = None) -> int:
    """advance per-user token generation so all previously issued access/refresh tokens become invalid."""
    next_gen = _current_generation(user_id, db) + 1
    with _REVOKE_LOCK:
        _USER_TOKEN_GEN[int(user_id)] = next_gen
    if db is not None:
        state = db.get(UserTokenState, int(user_id))
        if state is None:
            db.add(UserTokenState(user_id=int(user_id), generation=next_gen))
        else:
            state.generation = max(state.generation, next_gen)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()  # concurrent password change or deletion inserted the row first
            state = db.get(UserTokenState, int(user_id))
            if state is not None and state.generation < next_gen:
                state.generation = next_gen
                db.commit()
    return next_gen


def clear_revoked_tokens() -> None:
    """reset in-memory revocation tables (for test isolation)."""
    with _REVOKE_LOCK:
        _REVOKED_JTIS.clear()
        _USER_TOKEN_GEN.clear()


def _is_token_revoked(user_id: int, jti: str | None, gen: int, db: Session | None = None) -> bool:
    now_ts = datetime.now(UTC_TZ).timestamp()
    with _REVOKE_LOCK:
        if jti and _REVOKED_JTIS.get(jti, 0.0) > now_ts:
            return True
    if gen < _current_generation(user_id, db):
        return True
    return db is not None and bool(jti) and db.scalar(
        select(RevokedToken.jti).where(RevokedToken.jti == jti)
    ) is not None


def create_access_token(user_id: int, expires_delta: timedelta | None = None, db: Session | None = None) -> str:
    """
    input: user_id (int) and optional custom lifetime expires_delta (timedelta | None).
    core logic: build jwt claims (sub, type='access', jti, gen, iat, exp) in utc and sign with HS256.
    output: str containing compact signed jwt access token.
    typical flow: compute utc now & exp -> pack claims -> jwt.encode -> token str.
    """
    now = datetime.now(UTC_TZ)
    expire = now + (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    gen = _current_generation(user_id, db)
    payload = {
        "sub": str(user_id),  # rfc 7519 requires subject claim as string
        "type": "access",
        "jti": uuid.uuid4().hex,
        "gen": gen,
        "iat": now,
        "exp": expire,
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def create_refresh_token(user_id: int, expires_delta: timedelta | None = None, db: Session | None = None) -> str:
    """issue a longer-lived refresh JWT bound to user_id and current revocation generation."""
    now = datetime.now(UTC_TZ)
    expire = now + (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=REFRESH_TOKEN_EXPIRE_MINUTES)
    )
    gen = _current_generation(user_id, db)
    payload = {
        "sub": str(user_id),
        "type": "refresh",
        "jti": uuid.uuid4().hex,
        "gen": gen,
        "iat": now,
        "exp": expire,
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def decode_access_token_claims(token: str, db: Session | None = None) -> dict:
    """decode and verify access JWT claims including signature, expiry, token type, and revocation."""
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="invalid or expired authentication token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        sub = payload.get("sub")
        if sub is None:
            raise credentials_error  # reject token missing subject claim
        tok_type = payload.get("type")
        if tok_type is not None and tok_type != "access":
            raise credentials_error  # never accept refresh token as bearer access token
        user_id = int(sub)
        jti = str(payload.get("jti") or "")
        gen = int(payload.get("gen") or 0)
        if _is_token_revoked(user_id, jti or None, gen, db):
            raise credentials_error
        return payload
    except HTTPException:
        raise
    except (jwt.PyJWTError, ValueError, TypeError) as exc:
        raise credentials_error from exc


def decode_access_token(token: str, db: Session | None = None) -> int:
    """
    input: token (str) extracted from HTTP Authorization Bearer header.
    core logic: verify HS256 signature, expiration, type, and revocation, then parse integer user_id.
    output: int representing authenticated user_id (or raises HTTP 401 on any token flaw).
    typical flow: valid token -> int(sub); expired/tampered/revoked -> raise 401.
    """
    return int(decode_access_token_claims(token, db)["sub"])


def decode_refresh_token(token: str, db: Session | None = None) -> tuple[int, str, float]:
    """verify a refresh JWT and return (user_id, jti, exp_timestamp) or raise HTTP 401."""
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="invalid or expired refresh token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        if payload.get("type") != "refresh":
            raise credentials_error
        user_id = int(payload["sub"])
        jti = str(payload.get("jti") or "")
        if not jti:
            raise credentials_error
        gen = int(payload.get("gen") or 0)
        if _is_token_revoked(user_id, jti, gen, db):
            raise credentials_error
        exp_ts = float(payload.get("exp") or 0.0)
        return user_id, jti, exp_ts
    except HTTPException:
        raise
    except (jwt.PyJWTError, KeyError, ValueError, TypeError) as exc:
        raise credentials_error from exc


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
) -> User:
    """
    input: db (Session) and bearer token (str) injected by fastapi dependencies.
    core logic: decode token to user_id and fetch corresponding User row from mysql.
    output: User orm instance for the caller (or raises HTTP 401 if token/account invalid).
    typical flow: request with Bearer token -> decode user_id -> query users table -> return User.
    """
    user_id = decode_access_token(token, db)
    user = db.scalar(select(User).where(User.id == user_id))
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="user account not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

"""
FILE: secure_store.py (used by api_client.py for tokens and chat_screen.py for chat history)
Authenticated encryption of what the app writes to disk, with a random key created on first use.
Format: "sec:v1:" + base64(nonce 16 bytes | ciphertext | HMAC-SHA256 tag 32 bytes). The key stream is
SHA-256 in counter mode; pure Python, so it runs unchanged inside the Android build.

Limit: the key file sits in the app's private directory next to the data. Copying or reading only the JSON files
reveals nothing, but someone who can read the whole app directory can decrypt them. Android Keystore would be the
next step.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
from pathlib import Path

KEY_PATH = Path(os.getenv("FE_DEVICE_KEY_FILE") or Path(__file__).resolve().parent / ".device_key")
PREFIX = "sec:v1:"
UNREADABLE_SUFFIX = "__unreadable"


def _device_key() -> bytes:
    try:
        key = KEY_PATH.read_bytes()
        if len(key) == 32:
            return key
    except OSError:
        pass
    key = os.urandom(32)
    KEY_PATH.parent.mkdir(parents=True, exist_ok=True)
    handle = os.open(str(KEY_PATH), os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_BINARY", 0), 0o600)
    try:
        os.write(handle, key)
    finally:
        os.close(handle)
    return key


def _keys() -> tuple[bytes, bytes]:
    master = _device_key()
    return (hmac.new(master, b"encrypt", hashlib.sha256).digest(),
            hmac.new(master, b"authenticate", hashlib.sha256).digest())


def _xor(data: bytes, key: bytes, nonce: bytes) -> bytes:
    stream = bytearray()
    for counter in range((len(data) + 31) // 32):
        stream += hashlib.sha256(key + nonce + counter.to_bytes(8, "big")).digest()
    size = len(data)
    return (int.from_bytes(data, "big") ^ int.from_bytes(bytes(stream[:size]), "big")).to_bytes(size, "big")


def seal(text: str) -> str:
    encrypt_key, mac_key = _keys()
    nonce = os.urandom(16)
    body = nonce + _xor(text.encode("utf-8"), encrypt_key, nonce)
    tag = hmac.new(mac_key, body, hashlib.sha256).digest()
    return PREFIX + base64.urlsafe_b64encode(body + tag).decode("ascii")


def unseal(value: str) -> str | None:
    """the original text, or None when the value is damaged or was sealed with another key."""
    if not isinstance(value, str) or not value.startswith(PREFIX):
        return None
    try:
        raw = base64.urlsafe_b64decode(value[len(PREFIX):].encode("ascii"))
        body, tag = raw[:-32], raw[-32:]
        encrypt_key, mac_key = _keys()
        if len(body) < 16 or not hmac.compare_digest(tag, hmac.new(mac_key, body, hashlib.sha256).digest()):
            return None
        return _xor(body[16:], encrypt_key, body[:16]).decode("utf-8")
    except (ValueError, OSError):
        return None


# ---- chat history (a Kivy JsonStore, or anything with exists / get / put / keys) -------------
def save_sessions(store, key: str, sessions: list) -> None:
    store.put(key, sealed=seal(json.dumps(sessions, ensure_ascii=False)))


def load_sessions(store, key: str) -> list:
    """
    the saved chat sessions of `key`. A record that cannot be decrypted is moved aside instead of being
    overwritten by the next save.
    """
    if not store.exists(key):
        return []
    record = store.get(key)
    if "sealed" not in record:
        return list(record.get("sessions", []))
    text = unseal(record["sealed"])
    if text is not None:
        try:
            return list(json.loads(text))
        except ValueError:
            pass
    store.put(key + UNREADABLE_SUFFIX, **record)
    return []


def seal_plaintext_history(store) -> int:
    """encrypt every record an older version of the app wrote in clear text; returns how many."""
    changed = 0
    for key in list(store.keys()):
        record = store.get(key)
        if "sessions" in record:
            save_sessions(store, key, record["sessions"])
            changed += 1
    return changed

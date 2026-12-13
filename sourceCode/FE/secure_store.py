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

import app_paths

KEY_PATH = Path(os.getenv("FE_DEVICE_KEY_FILE") or app_paths.data_path(".device_key"))
PREFIX = "sec:v1:"
KEYSTORE_PREFIX = "ak:v1:"
KEYSTORE_ALIAS = "org.team04.universityassistant.device_key"
UNREADABLE_SUFFIX = "__unreadable"
_KEY_CACHE: tuple[str, int, int, bytes, bytes] | None = None


def _is_android() -> bool:
    try:
        from kivy.utils import platform
        return platform == "android"
    except Exception:
        return False


def keystore_active() -> bool:
    """True when Android Keystore AES-GCM is available on the current device."""
    return _is_android() and _get_or_create_keystore_key() is not None


def _get_or_create_keystore_key():
    """Return the AES-256 SecretKey from AndroidKeyStore, creating it on first use."""
    try:
        from jnius import autoclass  # type: ignore

        KeyStore = autoclass("java.security.KeyStore")
        ks = KeyStore.getInstance("AndroidKeyStore")
        ks.load(None)
        if ks.containsAlias(KEYSTORE_ALIAS):
            entry = ks.getEntry(KEYSTORE_ALIAS, None)
            if entry is not None:
                return entry.getSecretKey()

        KeyGenerator = autoclass("javax.crypto.KeyGenerator")
        KeyProperties = autoclass("android.security.keystore.KeyProperties")
        Builder = autoclass("android.security.keystore.KeyGenParameterSpec$Builder")

        spec = (
            Builder(
                KEYSTORE_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT,
            )
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
            .setKeySize(256)
            .build()
        )
        kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
        kg.init(spec)
        return kg.generateKey()
    except Exception:
        return None


def _keystore_seal(text: str) -> str | None:
    if not _is_android():
        return None
    key = _get_or_create_keystore_key()
    if key is None:
        return None
    try:
        from jnius import autoclass  # type: ignore

        Cipher = autoclass("javax.crypto.Cipher")
        cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.ENCRYPT_MODE, key)
        iv = bytes(b & 0xFF for b in cipher.getIV())
        ct = bytes(b & 0xFF for b in cipher.doFinal(text.encode("utf-8")))
        return KEYSTORE_PREFIX + base64.urlsafe_b64encode(iv + ct).decode("ascii")
    except Exception:
        return None


def _keystore_unseal(value: str) -> str | None:
    if not isinstance(value, str) or not value.startswith(KEYSTORE_PREFIX):
        return None
    key = _get_or_create_keystore_key()
    if key is None:
        return None
    try:
        from jnius import autoclass  # type: ignore

        raw = base64.urlsafe_b64decode(value[len(KEYSTORE_PREFIX):].encode("ascii"))
        if len(raw) < 13:
            return None
        iv, ct = raw[:12], raw[12:]
        Cipher = autoclass("javax.crypto.Cipher")
        GCMParameterSpec = autoclass("javax.crypto.spec.GCMParameterSpec")
        cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(128, iv))
        plain = bytes(b & 0xFF for b in cipher.doFinal(ct))
        return plain.decode("utf-8")
    except Exception:
        return None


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
    global _KEY_CACHE
    key_str = str(KEY_PATH)
    try:
        st = KEY_PATH.stat()
        if _KEY_CACHE is not None and _KEY_CACHE[0] == key_str and _KEY_CACHE[1] == st.st_mtime_ns and _KEY_CACHE[2] == st.st_size:
            return _KEY_CACHE[3], _KEY_CACHE[4]
    except OSError:
        pass
    master = _device_key()
    enc_key = hmac.new(master, b"encrypt", hashlib.sha256).digest()
    mac_key = hmac.new(master, b"authenticate", hashlib.sha256).digest()
    try:
        st = KEY_PATH.stat()
        _KEY_CACHE = (key_str, st.st_mtime_ns, st.st_size, enc_key, mac_key)
    except OSError:
        _KEY_CACHE = None
    return enc_key, mac_key


def _xor(data: bytes, key: bytes, nonce: bytes) -> bytes:
    stream = bytearray()
    for counter in range((len(data) + 31) // 32):
        stream += hashlib.sha256(key + nonce + counter.to_bytes(8, "big")).digest()
    size = len(data)
    return (int.from_bytes(data, "big") ^ int.from_bytes(bytes(stream[:size]), "big")).to_bytes(size, "big")


def seal(text: str) -> str:
    ks_sealed = _keystore_seal(text)
    if ks_sealed is not None:
        return ks_sealed
    encrypt_key, mac_key = _keys()
    nonce = os.urandom(16)
    body = nonce + _xor(text.encode("utf-8"), encrypt_key, nonce)
    tag = hmac.new(mac_key, body, hashlib.sha256).digest()
    return PREFIX + base64.urlsafe_b64encode(body + tag).decode("ascii")


def unseal(value: str) -> str | None:
    """the original text, or None when the value is damaged or was sealed with another key."""
    if not isinstance(value, str):
        return None
    if value.startswith(KEYSTORE_PREFIX):
        return _keystore_unseal(value)
    if not value.startswith(PREFIX):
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

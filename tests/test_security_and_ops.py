"""SO-01..11: token revocation that survives a restart, app logs and local storage without secrets, resuming a
session, avoiding the evening for real and deployment settings."""
import json
import sys
from datetime import datetime, timedelta

import pytest

from conftest import DEPLOY_DIR, FE_DIR, REPO_ROOT
from database import VN_TZ
from models import RevokedToken, TimeSlot, UserTokenState
from services import inference_queue, security
from services.proposals import _score

sys.path.append(str(FE_DIR))
import secure_store  # noqa: E402

AUTH = "/api/v1/auth"


def _account(client, name):
    body = client.post(f"{AUTH}/register", json={"username": name, "password": "secret123", "display_name": name}).json()
    return {"Authorization": f"Bearer {body['access_token']}"}, body["refresh_token"]


def _restart():
    security.clear_revoked_tokens()  # everything the old process held in memory is gone


def test_SO01_logout_stays_in_force_after_a_restart(client, db):
    headers, refresh = _account(client, "so_logout")
    assert client.post(f"{AUTH}/logout", headers=headers, json={"refresh_token": refresh}).status_code == 200
    _restart()
    assert client.get("/api/v1/user/preferences", headers=headers).status_code == 401
    assert client.post(f"{AUTH}/refresh", json={"refresh_token": refresh}).status_code == 401
    assert db.query(RevokedToken).count() == 2


def test_SO02_a_rotated_refresh_token_cannot_be_replayed_after_a_restart(client):
    _, refresh = _account(client, "so_rotate")
    fresh = client.post(f"{AUTH}/refresh", json={"refresh_token": refresh}).json()
    _restart()
    assert client.post(f"{AUTH}/refresh", json={"refresh_token": refresh}).status_code == 401
    assert client.post(f"{AUTH}/refresh", json={"refresh_token": fresh["refresh_token"]}).status_code == 200


def test_SO03_a_password_change_invalidates_old_tokens_but_not_the_new_ones(client, db):
    headers, refresh = _account(client, "so_pwd")
    changed = client.post(f"{AUTH}/change-password", headers=headers,
                          json={"current_password": "secret123", "new_password": "another-Pass-9"})
    assert changed.status_code == 200, changed.text
    _restart()
    assert client.get("/api/v1/user/preferences", headers=headers).status_code == 401
    assert client.post(f"{AUTH}/refresh", json={"refresh_token": refresh}).status_code == 401
    new = {"Authorization": f"Bearer {changed.json()['access_token']}"}
    assert client.get("/api/v1/user/preferences", headers=new).status_code == 200
    login = client.post(f"{AUTH}/login", json={"username": "so_pwd", "password": "another-Pass-9"}).json()
    ok = client.get("/api/v1/user/preferences", headers={"Authorization": f"Bearer {login['access_token']}"})
    assert ok.status_code == 200 and db.query(UserTokenState).count() == 1


def test_SO04_old_databases_get_the_two_new_tables():
    migration = (DEPLOY_DIR / "migrations" / "002_add_token_revocation.sql").read_text(encoding="utf-8")
    for table in ("revoked_tokens", "user_token_state"):
        assert f"CREATE TABLE IF NOT EXISTS {table}" in migration
        assert f"CREATE TABLE {table} (" in (DEPLOY_DIR / "init.sql").read_text(encoding="utf-8")


def _api_client():
    pytest.importorskip("kivy")
    import api_client

    return api_client


def test_SO05_the_app_log_never_contains_secrets_or_chat_text():
    api_client = _api_client()
    payload = {"username": "an", "password": "p@ss", "code": "oauth-code", "state": "s1", "prompt": "hen bac si",
               "nested": [{"refresh_token": "r"}], "course_code": "CSC1"}
    safe = api_client.redact(payload)
    text = json.dumps(safe)
    for secret in ("p@ss", "oauth-code", "s1", "hen bac si", '"r"'):
        assert secret not in text
    assert safe["username"] == "an" and safe["course_code"] == "CSC1"
    assert "hen bac si" not in str(api_client.redact('{"detail": [{"input": "hen bac si"}]}'))
    assert "x" * 200 not in str(api_client.redact("x" * 200))


def test_SO05b_tests_never_touch_the_developers_saved_session():
    api_client = _api_client()
    assert str(FE_DIR) not in str(api_client.api.store.filename)
    assert FE_DIR not in secure_store.KEY_PATH.parents


def test_SO06_http_diagnostics_are_off_unless_asked_for():
    source = (FE_DIR / "api_client.py").read_text(encoding="utf-8")
    assert 'os.getenv("FE_DEBUG_HTTP", "0") == "1"' in source


class FakeStore(dict):
    def exists(self, key):
        return key in self

    def get(self, key):
        return self[key]

    def put(self, key, **record):
        self[key] = record

    def keys(self):
        return list(super().keys())


def test_SO07_chat_history_is_encrypted_and_old_files_are_converted(tmp_path, monkeypatch):
    monkeypatch.setattr(secure_store, "KEY_PATH", tmp_path / ".device_key")
    sessions = [{"title": "Lịch khám bệnh", "messages": ["bí mật"]}]
    store = FakeStore(user_1={"sessions": sessions})
    assert secure_store.seal_plaintext_history(store) == 1
    assert "sessions" not in store["user_1"] and "khám" not in json.dumps(store, ensure_ascii=False)
    assert secure_store.load_sessions(store, "user_1") == sessions
    sealed = store["user_1"]["sealed"]
    assert secure_store.unseal(sealed[:-6] + ("AAAAAA" if sealed[-6:] != "AAAAAA" else "BBBBBB")) is None
    (tmp_path / ".device_key").write_bytes(b"k" * 32)  # another device / lost key
    monkeypatch.setattr(secure_store, "_KEY_CACHE", None)  # same size + same mtime tick would keep the old key
    assert secure_store.load_sessions(store, "user_1") == []
    assert store["user_1__unreadable"]["sealed"] == sealed  # kept, not overwritten


def test_SO08_a_saved_session_is_resumed_at_start():
    source = (FE_DIR / "auth_screen.py").read_text(encoding="utf-8")
    assert "self.resume_session()" in source and "api.get_preferences(on_success=self._on_session_restored" in source


@pytest.mark.parametrize("start, minutes, in_evening", [((17, 30), 90, True), ((16, 0), 120, False),
                                                        ((18, 0), 60, True), ((23, 0), 60, False)])
def test_SO09_avoiding_the_evening_counts_any_overlap(start, minutes, in_evening):
    begin = datetime(2026, 12, 10, *start, tzinfo=VN_TZ)
    score = _score(TimeSlot(begin, begin + timedelta(minutes=minutes)), None, "evening")
    assert (score == 3.0) is in_evening


@pytest.mark.parametrize("raw, expected", [("", 1.0), ("2.5", 2.5), ("0", 0.0), ("abc", 1.0), ("999", 1.0), ("nan", 1.0)])
def test_SO10_the_queue_wait_is_configurable_within_limits(monkeypatch, raw, expected):
    monkeypatch.setenv("INFERENCE_QUEUE_MAX_WAIT_SECONDS", raw)
    assert inference_queue.read_queue_wait_seconds() == expected


def test_SO11_docker_keeps_data_and_finds_the_academic_files(monkeypatch):
    from pathlib import Path

    from main import _academic_seed_dirs

    compose = (DEPLOY_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    for line in ("backend_rag:/app/data/rag", "backend_logs:/app/logs",
                 "ACADEMIC_KB_DATA_DIR: /app/seed/repo/database/UniInfo",
                 "../../../database/UniInfo:/app/seed/repo/database/UniInfo:ro"):
        assert line in compose
    ignored = (REPO_ROOT / "sourceCode" / "BE" / ".dockerignore").read_text(encoding="utf-8").split()
    assert "data/rag/" in ignored and "logs/" in ignored  # a developer's own indexes and logs stay out of the image
    assert _academic_seed_dirs(Path("/app/main.py")) == (None, None)  # used to raise IndexError in the container
    monkeypatch.setenv("ACADEMIC_KB_DATA_DIR", "/app/seed/UniInfo")
    assert _academic_seed_dirs(Path("/app/main.py"))[0] == Path("/app/seed/UniInfo")

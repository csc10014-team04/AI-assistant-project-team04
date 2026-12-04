"""RB-01..RB-04: regressions for the broken database init, default secrets in Docker and double booking."""
import os
import re
import subprocess
import sys
import threading
import time
import uuid
from datetime import datetime, timedelta

import pytest
from sqlalchemy import create_engine, delete
from sqlalchemy.orm import Session

from conftest import BE_DIR, DEPLOY_DIR
from database import VN_TZ, active_events_stmt, to_db_utc
from models import Proposal, Task, User, UserPreference
from routers import proposals as proposals_router
from services import proposals as proposal_svc
from services.privacy import encrypt_text
from services.security import validate_security_config

SECRETS = ("JWT_SECRET_KEY", "DATA_ENCRYPTION_KEY")


def test_RB01_init_sql_creates_each_table_only_once():
    sql = (DEPLOY_DIR / "init.sql").read_text(encoding="utf-8")
    names = re.findall(r"^CREATE TABLE (?:IF NOT EXISTS )?(\w+)", sql, re.M)
    assert sorted(names) == sorted(set(names)), "a repeated CREATE TABLE aborts MySQL initialisation"


def test_RB02_compose_backend_gets_the_secrets_and_runs_in_production():
    compose = (DEPLOY_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    backend = compose.split("\n  backend:")[1].split("\n  frontend:")[0]
    assert "APP_ENV: ${APP_ENV:-production}" in backend
    example = (DEPLOY_DIR / ".env.example").read_text(encoding="utf-8")
    for name in SECRETS:
        assert f"{name}: ${{{name}:-}}" in backend
        assert re.search(rf"^{name}=$", example, re.M), f"{name} must be listed empty, never with a usable value"


def test_RB03_production_refuses_to_start_with_empty_secrets(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    for name in SECRETS:
        monkeypatch.setenv(name, "")
    with pytest.raises(RuntimeError):
        validate_security_config()


_EMPTY_SECRETS_IN_DEVELOPMENT = """
from services import privacy, security
security.validate_security_config()
assert security.JWT_SECRET_KEY == security._DEFAULT_JWT_SECRET
assert security.create_access_token(1)
token = privacy.encrypt_text("hello")
assert privacy.decrypt_text(token) == "hello"
import os
os.environ["DATA_ENCRYPTION_KEY"] = privacy._DEFAULT_ENCRYPTION_KEY
assert privacy.decrypt_text(token) == "hello", "an empty key must mean the development default"
"""


def test_RB03_development_treats_empty_secrets_as_unset():
    """docker-compose.yml passes "" for unset secrets; a fresh process is needed because they are read on import."""
    env = {k: v for k, v in os.environ.items() if k != "PYTEST_CURRENT_TEST"}
    env.update({"APP_ENV": "development", **{name: "" for name in SECRETS}})
    run = subprocess.run([sys.executable, "-c", _EMPTY_SECRETS_IN_DEVELOPMENT], cwd=BE_DIR, env=env,
                         capture_output=True, text=True, timeout=60)
    assert run.returncode == 0, run.stderr
    for name in SECRETS:
        assert f"Using weak or default {name}" in run.stderr


def test_RB03_production_refuses_to_encrypt_with_an_empty_key(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("DATA_ENCRYPTION_KEY", "")
    with pytest.raises(RuntimeError):
        encrypt_text("hello")


@pytest.mark.skipif(not os.getenv("TEST_DATABASE_URL", "").startswith("mysql"),
                    reason="row locks need real MySQL (set TEST_DATABASE_URL to a scratch schema)")
def test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once(engine, monkeypatch):
    eng = create_engine(os.environ["TEST_DATABASE_URL"])
    start = datetime.now(VN_TZ).replace(hour=9, minute=0, second=0, microsecond=0) + timedelta(days=3)
    with Session(eng) as db:
        user = User(display_name="race-" + uuid.uuid4().hex[:6])
        db.add(user)
        db.flush()
        db.add(UserPreference(user_id=user.id))
        ids = []
        for title in ("A", "B"):
            task = Task(owner_id=user.id, title=title, duration_minutes=60)
            db.add(task)
            db.flush()
            proposal = Proposal(owner_id=user.id, task_id=task.id, start_time=to_db_utc(start),
                                end_time=to_db_utc(start + timedelta(hours=1)))
            db.add(proposal)
            db.flush()
            ids.append(proposal.id)
        db.commit()
        uid = user.id

    check = proposal_svc._validate_slots_against_calendar

    def slow_check(*args):
        check(*args)
        time.sleep(0.5)  # widen the window between "slot is free" and the insert

    monkeypatch.setattr(proposal_svc, "_validate_slots_against_calendar", slow_check)
    outcomes = []

    def accept(proposal_id):
        with Session(eng) as db:
            current = db.get(User, uid)  # like get_current_user: a read that opens the transaction first
            try:
                proposals_router.confirm(proposal_id, db=db, user=current)
                outcomes.append(200)
            except Exception as exc:
                outcomes.append(getattr(exc, "status_code", repr(exc)))

    try:
        threads = [threading.Thread(target=accept, args=(pid,)) for pid in ids]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=30)
        with Session(eng) as db:
            booked = len(db.scalars(active_events_stmt(uid)).all())
        assert sorted(outcomes, key=str) == [200, 409]
        assert booked == 1
    finally:
        with Session(eng) as db:
            db.execute(delete(User).where(User.id == uid))
            db.commit()
        eng.dispose()

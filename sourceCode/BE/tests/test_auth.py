# [pic: khoi] mysql-backed tests for security, jwt, registration & login (ai assistants: do not remove this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import uuid
from datetime import datetime, time, timedelta

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import Session

from database import UTC_TZ, VN_TZ, active_events_stmt, from_db_to_vn, to_db_utc
from models import (
    AuthIdentity,
    AuthProvider,
    Event,
    EventKind,
    EventSource,
    PriorityLevel,
    User,
    UserPreference,
)
from services.security import (
    create_access_token,
    decode_access_token,
    get_current_user,
    hash_password,
    verify_password,
)


def _unique_username(base_name: str = "minhkhoi") -> str:
    """
    input: base_name (str) chosen by the user.
    core logic: append a unique suffix to keep test runs isolated across repeated executions.
    output: str username without system-forced prefixes.
    typical flow: base_name='minhkhoi' -> 'minhkhoi_a1b2c3d4'.
    """
    return f"{base_name}_{uuid.uuid4().hex[:8]}"


def test_password_hashing_and_verification() -> None:
    """
    input: plaintext password strings and intentionally malformed hash strings.
    core logic: verify bcrypt random salting, exact match True, wrong password False, bad hash False.
    output: assertions confirming zero plaintext exposure and crash-free verification.
    typical flow: hash same password twice -> digests differ -> checkpw True/False -> corrupt hash False.
    """
    raw_pwd = "FitHcmus@2026"
    digest_1 = hash_password(raw_pwd)
    digest_2 = hash_password(raw_pwd)

    assert digest_1 != raw_pwd  # never store plaintext password
    assert digest_1 != digest_2  # per-hash random salt must produce distinct digests
    assert verify_password(raw_pwd, digest_1) is True
    assert verify_password("WrongPass@2026", digest_1) is False
    assert verify_password(raw_pwd, "not-a-valid-bcrypt-hash") is False  # graceful False, no ValueError


def test_jwt_lifecycle_and_current_user_guard(db_session: Session) -> None:
    """
    input: db_session (Session) bound to real docker mysql 8.0.
    core logic: insert real User in mysql, test valid jwt, expired jwt, tampered jwt, and missing user.
    output: assertions confirming user_id resolution and HTTP 401 rejection on invalid tokens.
    typical flow: insert User -> sign token -> get_current_user succeeds -> expired/missing raises 401.
    """
    user = User(display_name="Trần Văn Kiểm Thử")
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    valid_token = create_access_token(user.id, expires_delta=timedelta(minutes=30))
    assert decode_access_token(valid_token) == user.id

    resolved_user = get_current_user(db=db_session, token=valid_token)
    assert resolved_user.id == user.id
    assert resolved_user.display_name == "Trần Văn Kiểm Thử"  # utf8mb4 diacritics preserved in mysql

    expired_token = create_access_token(user.id, expires_delta=timedelta(seconds=-10))
    with pytest.raises(HTTPException) as exp_err:
        decode_access_token(expired_token)
    assert exp_err.value.status_code == 401  # expired token must be rejected

    with pytest.raises(HTTPException) as bad_err:
        decode_access_token(valid_token + "tampered")
    assert bad_err.value.status_code == 401  # modified signature must be rejected

    ghost_token = create_access_token(user_id=999_999_999)
    with pytest.raises(HTTPException) as ghost_err:
        get_current_user(db=db_session, token=ghost_token)
    assert ghost_err.value.status_code == 401  # valid jwt for missing user must raise 401


def test_register_login_and_mysql_three_table_atomicity(
    client: TestClient, db_session: Session
) -> None:
    """
    input: client (TestClient) and db_session (Session) connected to docker mysql 8.0.
    core logic: register user without prefixes, verify 3 mysql tables + 409 on duplicate + login 200/401.
    output: assertions proving atomic 3-table creation and strict duplicate rejection on mysql.
    typical flow: POST /register (201) -> query 3 tables -> duplicate (409) -> POST /login (200 & 401).
    """
    # user chooses natural username without any application-forced prefix
    chosen_username = _unique_username("minhkhoi")
    reg_res = client.post(
        "/api/v1/auth/register",
        json={
            "username": chosen_username,
            "password": "MyStrongPassword123",
            "display_name": "Nguyễn Minh Khôi",
        },
    )
    assert reg_res.status_code == 201
    reg_data = reg_res.json()
    uid = reg_data["user_id"]
    assert reg_data["username"] == chosen_username  # username preserved exactly as entered

    # verify all 3 user-related tables in mysql innodb were populated atomically
    user_row = db_session.scalar(select(User).where(User.id == uid))
    identity_row = db_session.scalar(select(AuthIdentity).where(AuthIdentity.user_id == uid))
    pref_row = db_session.scalar(select(UserPreference).where(UserPreference.user_id == uid))

    assert user_row is not None and user_row.display_name == "Nguyễn Minh Khôi"
    assert identity_row is not None and identity_row.provider == AuthProvider.PASSWORD
    assert identity_row.provider_user_id == chosen_username  # stored without any prefix
    assert identity_row.hashed_password != "MyStrongPassword123"
    assert pref_row is not None
    assert pref_row.sleep_start == time(23, 30)
    assert pref_row.sleep_end == time(6, 30)
    assert pref_row.slot_step_minutes == 15

    # registering duplicate username must return HTTP 409 Conflict
    dup_res = client.post(
        "/api/v1/auth/register",
        json={
            "username": chosen_username,
            "password": "AnotherPassword456",
            "display_name": "Bản Sao",
        },
    )
    assert dup_res.status_code == 409
    assert "already registered" in dup_res.json()["detail"]

    # valid login returns HTTP 200 and a working bearer token
    login_ok = client.post(
        "/api/v1/auth/login",
        json={"username": chosen_username, "password": "MyStrongPassword123"},
    )
    assert login_ok.status_code == 200
    assert login_ok.json()["user_id"] == uid
    assert decode_access_token(login_ok.json()["access_token"]) == uid

    # wrong password returns HTTP 401 Unauthorized
    login_bad = client.post(
        "/api/v1/auth/login",
        json={"username": chosen_username, "password": "WrongPassword999"},
    )
    assert login_bad.status_code == 401


def test_update_username_and_uniqueness(
    client: TestClient, db_session: Session
) -> None:
    """
    input: client (TestClient) and db_session (Session) with two distinct registered users.
    core logic: change username via PATCH /username, reject collision with existing user, allow unique change.
    output: assertions proving username can be updated and uniqueness is enforced across all accounts.
    typical flow: user_a updates to unused name -> 200; user_a updates to user_b name -> 409 Conflict.
    """
    user_a_name = _unique_username("user_alpha")
    user_b_name = _unique_username("user_beta")

    # register user A
    res_a = client.post(
        "/api/v1/auth/register",
        json={"username": user_a_name, "password": "Password123!", "display_name": "User Alpha"},
    )
    assert res_a.status_code == 201
    headers_a = {"Authorization": f"Bearer {res_a.json()['access_token']}"}

    # register user B
    res_b = client.post(
        "/api/v1/auth/register",
        json={"username": user_b_name, "password": "Password123!", "display_name": "User Beta"},
    )
    assert res_b.status_code == 201

    # case 1: user A tries to change username to user B's username -> must fail with 409 Conflict
    conflict_res = client.patch(
        "/api/v1/auth/username",
        json={"new_username": user_b_name, "current_password": "Password123!"},
        headers=headers_a,
    )
    assert conflict_res.status_code == 409
    assert "already taken" in conflict_res.json()["detail"]

    # case 2: wrong current_password is rejected with 401
    bad_pw_res = client.patch(
        "/api/v1/auth/username",
        json={"new_username": _unique_username("user_alpha_denied"), "current_password": "WrongPassword!"},
        headers=headers_a,
    )
    assert bad_pw_res.status_code == 401

    # case 3: user A changes username to an unused name -> succeeds with 200
    updated_name = _unique_username("user_alpha_renamed")
    ok_res = client.patch(
        "/api/v1/auth/username",
        json={"new_username": updated_name, "current_password": "Password123!"},
        headers=headers_a,
    )
    assert ok_res.status_code == 200
    assert ok_res.json()["username"] == updated_name

    # verify database reflection in mysql
    identity = db_session.scalar(
        select(AuthIdentity).where(AuthIdentity.user_id == res_a.json()["user_id"])
    )
    assert identity is not None and identity.provider_user_id == updated_name


def test_mysql_utc_roundtrip_check_constraints_and_owner_isolation(
    db_session: Session,
) -> None:
    """
    input: db_session (Session) executing directly against mysql 8.0 innodb engine.
    core logic: verify +07:00 -> utc storage roundtrip, owner_id isolation, and mysql CHECK constraints.
    output: assertions confirming exact timezone conversion, anti-idor filtering, and error on bad priority.
    typical flow: create 2 users -> save +07:00 event as 00:30 utc -> query per owner -> test invalid priority=9.
    """
    user_a = User(display_name="Sinh Viên A")
    user_b = User(display_name="Sinh Viên B")
    db_session.add_all([user_a, user_b])
    db_session.commit()

    # 07:30 +07:00 on 2026-11-09 must be stored as 00:30 naive utc in mysql DATETIME
    vn_start = datetime(2026, 11, 9, 7, 30, tzinfo=VN_TZ)
    vn_end = datetime(2026, 11, 9, 9, 30, tzinfo=VN_TZ)
    ev_a = Event(
        owner_id=user_a.id,
        title="Cấu trúc dữ liệu và giải thuật",
        room="E201",
        kind=EventKind.CLASS,
        source=EventSource.IMPORTED,
        start_time=to_db_utc(vn_start),
        end_time=to_db_utc(vn_end),
        is_hard=True,
        priority=int(PriorityLevel.HIGH),
    )
    db_session.add(ev_a)
    db_session.commit()
    db_session.refresh(ev_a)

    assert ev_a.start_time == datetime(2026, 11, 9, 0, 30)  # stored as naive utc in mysql
    assert from_db_to_vn(ev_a.start_time) == vn_start  # restored to exact +07:00

    # anti-idor check: user_b must see zero events from user_a
    events_for_a = db_session.scalars(active_events_stmt(user_a.id)).all()
    events_for_b = db_session.scalars(active_events_stmt(user_b.id)).all()
    assert len(events_for_a) == 1
    assert len(events_for_b) == 0

    # mysql 8.0 native CHECK constraint chk_event_priority (priority BETWEEN 1 AND 3)
    nested = db_session.begin_nested()
    bad_event = Event(
        owner_id=user_a.id,
        title="Sự kiện sai độ ưu tiên",
        kind=EventKind.EVENT,
        source=EventSource.MANUAL,
        start_time=to_db_utc(vn_start),
        end_time=to_db_utc(vn_end),
        is_hard=False,
        priority=9,  # violates chk_event_priority on real mysql 8.0
    )
    db_session.add(bad_event)
    with pytest.raises((IntegrityError, OperationalError)):
        db_session.flush()
    nested.rollback()


def test_security_password_policy_lockout_refresh_logout_and_change_password(
    client: TestClient,
) -> None:
    """verify S7 (lockout), S8/S12 (password strength + >72B safety), S9 (refresh/logout), S11 (change-password)."""
    from routers.auth import reset_login_rate_limiter
    from services.security import ACCESS_TOKEN_EXPIRE_MINUTES, clear_revoked_tokens

    reset_login_rate_limiter()
    clear_revoked_tokens()
    assert ACCESS_TOKEN_EXPIRE_MINUTES <= 60

    uname = _unique_username("sec_hard")

    # S8 & S12: short, common-weak, repetitive, single-class, username-matching, and >72-byte passwords rejected (422)
    for bad_pw in ("Abc123!", "password123", "12345678", "aaaaaaaa", uname, "A" * 73 + "1"):
        res_bad = client.post(
            "/api/v1/auth/register",
            json={"username": uname, "password": bad_pw, "display_name": "Sec User"},
        )
        assert res_bad.status_code == 422, f"expected 422 for weak/invalid password {bad_pw!r}"

    strong_pw = "StrongSec#2026"
    reg = client.post(
        "/api/v1/auth/register",
        json={"username": uname, "password": strong_pw, "display_name": "Sec User"},
    )
    assert reg.status_code == 201
    reg_body = reg.json()
    access_1 = reg_body["access_token"]
    refresh_1 = reg_body["refresh_token"]
    assert refresh_1

    # S9: refresh token must not be accepted as a Bearer access token
    assert client.get("/api/v1/reminders/audit", headers={"Authorization": f"Bearer {refresh_1}"}).status_code == 401

    # S12: login with >72-byte password returns clean 401, never HTTP 500
    overlong_login = client.post("/api/v1/auth/login", json={"username": uname, "password": "A" * 80})
    assert overlong_login.status_code == 401

    # S9: refresh rotates tokens cleanly and revokes the old refresh token
    ref = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_1})
    assert ref.status_code == 200
    ref_body = ref.json()
    access_2 = ref_body["access_token"]
    refresh_2 = ref_body["refresh_token"]
    assert access_2 and refresh_2 and refresh_2 != refresh_1
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_1}).status_code == 401

    # S11: change-password revokes old tokens and issues working new tokens
    new_pw = "NewStrongSec#2027"
    chg = client.post(
        "/api/v1/auth/change-password",
        json={"current_password": strong_pw, "new_password": new_pw},
        headers={"Authorization": f"Bearer {access_2}"},
    )
    assert chg.status_code == 200
    access_3 = chg.json()["access_token"]
    refresh_3 = chg.json()["refresh_token"]
    assert client.get("/api/v1/reminders/audit", headers={"Authorization": f"Bearer {access_1}"}).status_code == 401
    assert client.get("/api/v1/reminders/audit", headers={"Authorization": f"Bearer {access_2}"}).status_code == 401
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_2}).status_code == 401
    assert client.get("/api/v1/reminders/audit", headers={"Authorization": f"Bearer {access_3}"}).status_code == 200

    # S9: logout revokes active access and refresh tokens immediately
    out = client.post(
        "/api/v1/auth/logout",
        json={"refresh_token": refresh_3},
        headers={"Authorization": f"Bearer {access_3}"},
    )
    assert out.status_code == 200
    assert client.get("/api/v1/reminders/audit", headers={"Authorization": f"Bearer {access_3}"}).status_code == 401
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_3}).status_code == 401

    # S7: 5 consecutive failed logins trigger HTTP 429 lockout
    reset_login_rate_limiter()
    for _ in range(5):
        r_fail = client.post("/api/v1/auth/login", json={"username": uname, "password": "WrongPassword#1"})
        assert r_fail.status_code == 401
    r_locked = client.post("/api/v1/auth/login", json={"username": uname, "password": new_pw})
    assert r_locked.status_code == 429
    reset_login_rate_limiter()


def test_delete_account_hard_deletes_all_user_data_and_revokes_tokens(
    client: TestClient,
    db_session: Session,
    tmp_path,
    monkeypatch,
) -> None:
    """verify S29 Option A: DELETE /me requires password (or confirm=True for OAuth), purges all owned data, and revokes tokens."""
    from models import (
        AiErrorLog,
        AiErrorType,
        Course,
        PendingClarification,
        Proposal,
        ProposalStatus,
        Reminder,
        Task,
        TaskStatus,
    )
    from services import rag

    monkeypatch.setattr(rag, "RAG_DIR", tmp_path)

    # 1. password account with rich child graph (course, task, chained proposals, event, reminder, clarification, ai error, vector index)
    uname = _unique_username("del_user")
    pw = "DeleteStrong#2026"
    reg = client.post(
        "/api/v1/auth/register",
        json={"username": uname, "password": pw, "display_name": "Delete Me"},
    )
    assert reg.status_code == 201
    uid = reg.json()["user_id"]
    access_tok = reg.json()["access_token"]
    refresh_tok = reg.json()["refresh_token"]
    headers = {"Authorization": f"Bearer {access_tok}"}

    crs = Course(owner_id=uid, course_code="CSC10004", title="CTDL")
    db_session.add(crs)
    db_session.flush()
    tsk = Task(owner_id=uid, title="Ôn tập", duration_minutes=60, priority=2, status=TaskStatus.SCHEDULED)
    db_session.add(tsk)
    db_session.flush()
    start_utc = datetime(2026, 12, 1, 2, 0)
    end_utc = datetime(2026, 12, 1, 3, 0)
    p1 = Proposal(
        owner_id=uid, task_id=tsk.id, start_time=start_utc, end_time=end_utc,
        rationale="r1", source_prompt="p1", status=ProposalStatus.RESCHEDULED,
    )
    db_session.add(p1)
    db_session.flush()
    p2 = Proposal(
        owner_id=uid, task_id=tsk.id, parent_id=p1.id, start_time=start_utc, end_time=end_utc,
        rationale="r2", source_prompt="p2", status=ProposalStatus.CONFIRMED,
    )
    db_session.add(p2)
    db_session.flush()
    ev = Event(
        owner_id=uid, course_id=crs.id, task_id=tsk.id, proposal_id=p2.id,
        title="Ôn tập", kind=EventKind.TASK, source=EventSource.AI_CREATED,
        start_time=start_utc, end_time=end_utc, is_hard=False, priority=2,
    )
    db_session.add(ev)
    db_session.flush()
    db_session.add_all([
        Reminder(owner_id=uid, event_id=ev.id, offset_minutes=30),
        PendingClarification(user_id=uid, context_json={"original_prompt": "test"}),
        AiErrorLog(user_id=uid, prompt_text="test", error_type=AiErrorType.TIMEOUT),
    ])
    db_session.commit()

    idx = rag.VectorIndex(uid)
    idx.replace_source("personal.txt", ["my personal note"])
    assert idx.path.is_file()

    # wrong password -> 401 and data preserved
    bad_del = client.request(
        "DELETE", "/api/v1/auth/me", headers=headers, json={"current_password": "WrongPassword#1"}
    )
    assert bad_del.status_code == 401
    assert db_session.get(User, uid) is not None

    # right password -> 200 and complete hard delete + token revocation + vector file removal
    ok_del = client.request(
        "DELETE", "/api/v1/auth/me", headers=headers, json={"current_password": pw}
    )
    assert ok_del.status_code == 200 and ok_del.json()["status"] == "deleted"
    db_session.expire_all()
    for model_cls, col in (
        (User, User.id),
        (AuthIdentity, AuthIdentity.user_id),
        (UserPreference, UserPreference.user_id),
        (Course, Course.owner_id),
        (Task, Task.owner_id),
        (Proposal, Proposal.owner_id),
        (Event, Event.owner_id),
        (Reminder, Reminder.owner_id),
        (PendingClarification, PendingClarification.user_id),
        (AiErrorLog, AiErrorLog.user_id),
    ):
        assert db_session.scalar(select(model_cls).where(col == uid)) is None

    assert not idx.path.exists()
    assert client.get("/api/v1/reminders/audit", headers=headers).status_code == 401
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_tok}).status_code == 401

    # 2. OAuth-only user requires explicit confirm=True
    oauth_user = User(display_name="OAuth User")
    db_session.add(oauth_user)
    db_session.flush()
    db_session.add_all([
        AuthIdentity(user_id=oauth_user.id, provider=AuthProvider.GOOGLE, provider_user_id=f"sub_{uuid.uuid4().hex[:8]}"),
        UserPreference(user_id=oauth_user.id),
    ])
    db_session.commit()
    oauth_hdr = {"Authorization": f"Bearer {create_access_token(oauth_user.id)}"}
    assert client.request("DELETE", "/api/v1/auth/me", headers=oauth_hdr, json={"confirm": False}).status_code == 400
    assert client.request("DELETE", "/api/v1/auth/me", headers=oauth_hdr, json={"confirm": True}).status_code == 200
    db_session.expire_all()
    assert db_session.get(User, oauth_user.id) is None

"""OA2-01..OA2-09: OAuth state hardening and account separation (P2-8). Complements test_be_oauth.py."""
import time

import jwt
import pytest
from fastapi import HTTPException
from routers import oauth
from services.security import JWT_ALGORITHM, JWT_SECRET_KEY
from test_be_oauth import exchange, fake_provider, start


@pytest.fixture(autouse=True)
def _creds(monkeypatch):
    for p in ("GOOGLE", "GITHUB"):
        monkeypatch.setenv(f"{p}_CLIENT_ID", f"{p.lower()}-id")
        monkeypatch.setenv(f"{p}_CLIENT_SECRET", f"{p.lower()}-secret")


def _claims(**overrides):
    return {"purpose": "oauth", "provider": "google", "exp": int(time.time()) + 600, **overrides}


def _assert_rejected(state: str, provider: str = "google"):
    with pytest.raises(HTTPException) as err:
        oauth.check_state(state, provider)
    assert err.value.status_code == 400


def test_OA2_01_state_carries_purpose_provider_and_a_ten_minute_expiry():
    before = int(time.time())
    claims = jwt.decode(oauth.make_state("github"), JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
    assert claims["purpose"] == "oauth" and claims["provider"] == "github"
    assert oauth.STATE_TTL_SECONDS == 600
    assert before + 600 <= claims["exp"] <= int(time.time()) + 600


@pytest.mark.parametrize("provider", ["google", "github"])
def test_OA2_02_a_fresh_state_is_accepted_for_its_own_provider(provider):
    oauth.check_state(oauth.make_state(provider), provider)


def test_OA2_03_a_tampered_signature_is_rejected():
    header, payload, signature = oauth.make_state("google").split(".")
    first = "B" if signature[0] == "A" else "A"
    _assert_rejected(f"{header}.{payload}.{first}{signature[1:]}")


def test_OA2_04_an_unsigned_state_is_rejected():
    _assert_rejected(jwt.encode(_claims(), None, algorithm="none"))


def test_OA2_05_a_state_signed_with_another_key_is_rejected():
    _assert_rejected(jwt.encode(_claims(), "x" * 48, algorithm=JWT_ALGORITHM))


def test_OA2_06_a_correctly_signed_token_with_another_purpose_is_rejected():
    _assert_rejected(jwt.encode(_claims(purpose="access"), JWT_SECRET_KEY, algorithm=JWT_ALGORITHM))


@pytest.mark.parametrize("body", [{"code": "c", "redirect_uri": "myapp://cb"},
                                  {"code": "c", "redirect_uri": "myapp://cb", "state": ""}])
def test_OA2_07_exchange_without_a_state_is_refused(client, body):
    assert client.post("/api/v1/auth/oauth/google/exchange", json=body).status_code == 422


def test_OA2_08_the_same_subject_id_on_two_providers_gives_two_accounts(client, monkeypatch):
    fake_provider(monkeypatch, {"sub": "42", "id": 42, "name": "Same Id"})
    google = exchange(client, start(client, "google")["state"], "google").json()
    github = exchange(client, start(client, "github")["state"], "github").json()
    assert google["is_new_user"] and github["is_new_user"]
    assert google["user_id"] != github["user_id"]


def test_OA2_09_an_oauth_login_never_takes_over_a_password_account(client, alice, monkeypatch):
    fake_provider(monkeypatch, {"id": 7, "login": alice.username, "name": None})
    out = exchange(client, start(client, "github")["state"], "github").json()
    assert out["is_new_user"] and out["user_id"] != alice.id
    login = client.post("/api/v1/auth/login", json={"username": alice.username, "password": "secret123"})
    assert login.status_code == 200


def test_OA2_10_reused_state_is_rejected_on_exchange(client, monkeypatch):
    fake_provider(monkeypatch, {"sub": "g-replay-1", "name": "Replay Guard"})
    st = start(client, "google")["state"]
    first = exchange(client, st, "google")
    assert first.status_code == 200
    reused = exchange(client, st, "google")
    assert reused.status_code == 400
    assert "already been used" in reused.json()["detail"].lower()

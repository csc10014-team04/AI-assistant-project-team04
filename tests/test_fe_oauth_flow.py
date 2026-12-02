"""OF-01..OF-06: the app side of Google / GitHub sign-in (P2-8): loopback redirect, state check, backend exchange."""
import sys
import threading
import urllib.error
import urllib.request
from urllib.parse import urlencode

import pytest

from conftest import DEPLOY_DIR, FE_DIR
from routers import oauth

sys.path.insert(0, str(FE_DIR))
import oauth_flow  # noqa: E402


def visit(url: str) -> int:
    """what the browser does after consent (ignoring any system proxy: the target is this machine)."""
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(url, timeout=5) as res:
            return res.status
    except urllib.error.HTTPError as err:
        return err.code


class Waiter:
    def __init__(self):
        self.done, self.results = threading.Event(), []

    def __call__(self, result):
        self.results.append(result)
        self.done.set()


@pytest.fixture()
def listening():
    receiver, waiter = oauth_flow.LoopbackReceiver(port=0), Waiter()
    receiver.wait("good-state", waiter, timeout=10)
    yield receiver, waiter
    receiver.cancel()


def test_OF01_redirect_with_our_state_delivers_the_code(listening):
    receiver, waiter = listening
    assert receiver.redirect_uri.startswith("http://127.0.0.1:") and receiver.redirect_uri.endswith("/oauth/callback")
    assert visit(f"{receiver.redirect_uri}?{urlencode({'code': 'abc', 'state': 'good-state'})}") == 200
    assert waiter.done.wait(5) and waiter.results == [oauth_flow.CallbackResult(code="abc")]


def test_OF02_foreign_state_and_other_paths_are_ignored(listening):
    receiver, waiter = listening
    assert visit(f"{receiver.redirect_uri}?code=evil&state=forged") == 400
    assert visit(f"{receiver.redirect_uri}?code=evil") == 400
    assert visit(receiver.redirect_uri.replace("/oauth/callback", "/favicon.ico")) == 404
    assert not waiter.results
    visit(f"{receiver.redirect_uri}?code=real&state=good-state")
    assert waiter.done.wait(5) and waiter.results[0].code == "real"


def test_OF03_refused_consent_is_reported(listening):
    receiver, waiter = listening
    visit(f"{receiver.redirect_uri}?error=access_denied&state=good-state")
    assert waiter.done.wait(5) and waiter.results == [oauth_flow.CallbackResult(error="access_denied")]


def test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port():
    receiver, waiter = oauth_flow.LoopbackReceiver(port=0), Waiter()
    receiver.wait("s", waiter, timeout=0.3)
    assert waiter.done.wait(5) and waiter.results[0].error == "sign-in timed out"

    receiver, waiter = oauth_flow.LoopbackReceiver(port=0), Waiter()
    port = int(receiver.redirect_uri.split(":")[2].split("/")[0])
    receiver.wait("s", waiter)
    with pytest.raises(OSError):
        oauth_flow.LoopbackReceiver(port=port)  # nobody else may listen for the code
    receiver.cancel()
    oauth_flow.LoopbackReceiver(port=port).cancel()
    assert not waiter.results


def test_OF05_full_round_trip_with_the_backend(client, monkeypatch, listening):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "id")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "secret")
    seen = {}

    def profile(provider, code, redirect_uri):
        seen.update(code=code, redirect_uri=redirect_uri)
        return "subject-1", "Student"

    monkeypatch.setattr(oauth, "fetch_profile", profile)
    receiver, waiter = oauth_flow.LoopbackReceiver(port=0), Waiter()
    started = client.get("/api/v1/auth/oauth/google/start", params={"redirect_uri": receiver.redirect_uri}).json()
    receiver.wait(started["state"], waiter, timeout=10)
    visit(f"{receiver.redirect_uri}?{urlencode({'code': 'one-time', 'state': started['state']})}")
    assert waiter.done.wait(5)
    res = client.post("/api/v1/auth/oauth/google/exchange", json={
        "code": waiter.results[0].code, "redirect_uri": receiver.redirect_uri, "state": started["state"]})
    assert res.status_code == 200 and res.json()["access_token"]
    assert seen == {"code": "one-time", "redirect_uri": receiver.redirect_uri}


def test_OF06_buttons_use_the_real_flow_and_docker_passes_the_credentials():
    screen = (FE_DIR / "auth_screen.py").read_text(encoding="utf-8")
    assert "simulate_oauth_login" not in screen
    assert screen.count('start_oauth_login("google")') == screen.count('start_oauth_login("github")') == 2
    compose = (DEPLOY_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    for name in ("GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "GITHUB_CLIENT_ID", "GITHUB_CLIENT_SECRET"):
        assert f"{name}: ${{{name}:-}}" in compose
    assert f":{oauth_flow.DEFAULT_PORT}{oauth_flow.CALLBACK_PATH}" in (DEPLOY_DIR / ".env.example").read_text(encoding="utf-8")

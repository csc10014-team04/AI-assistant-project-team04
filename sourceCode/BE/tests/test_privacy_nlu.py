# owner: Database & AI (unit tests for P1-2 privacy helpers and P1-7 NLU; no mysql required)
import json
from datetime import datetime

import httpx
import pytest

from database import VN_TZ
from services import nlu
from services.privacy import is_private_endpoint, sanitize_prompt
from services.temporal import resolve_date_hint

NOW = datetime(2026, 10, 19, 9, 0, tzinfo=VN_TZ)


def _client(handler) -> httpx.Client:
    return httpx.Client(transport=httpx.MockTransport(handler))


def _llm_reply(obj_or_text) -> httpx.Response:
    content = obj_or_text if isinstance(obj_or_text, str) else json.dumps(obj_or_text)
    return httpx.Response(200, json={"choices": [{"message": {"content": content}}]})


def test_sanitize_normalizes_unicode_control_chars_and_whitespace():
    out = sanitize_prompt("kh\u00f4i   l\u00e0m  b\u00e0i\x00\x07  ho\u0301a   t\u1ed1t")
    assert out == "khôi làm bài hóa tốt"
    assert "\x00" not in out and "\x07" not in out and "  " not in out


def test_sanitize_truncates():
    assert len(sanitize_prompt("a" * 5000)) == 500


@pytest.mark.parametrize("url,ok", [
    ("http://127.0.0.1:8000/v1", True), ("http://llama_engine:8000/v1", True),
    ("http://192.168.100.112:8000", True), ("https://api.openai.com/v1", False),
    ("http://8.8.8.8/x", False),
])
def test_private_endpoint(url, ok):
    assert is_private_endpoint(url) is ok


def test_rules_extract_duration_and_avoid_evening():
    r = nlu.rule_based_understand("Xếp cho mình 3 tiếng làm đồ án CTDL tuần này, không làm buổi tối nhé")
    assert r.intent == "schedule_task" and r.duration_minutes == 180
    assert r.avoid_time_of_day == "evening" and r.preferred_time_of_day is None
    assert r.date_hint == "tuần này" and "đồ án" in r.title


def test_rules_decimal_and_minutes():
    assert nlu.extract_duration_minutes("1,5 tiếng") == 90
    assert nlu.extract_duration_minutes("45 phút") == 45
    assert nlu.extract_duration_minutes("100 giờ") is None


def test_llm_happy_path_and_duration_guard():
    # model hallucinates 60 min; literal text says 2 hours -> text wins
    reply = {"intent": "schedule_task", "title": "học bài", "duration_minutes": 60}
    r = nlu.understand_prompt("xếp 2 tiếng học bài", NOW, client=_client(lambda req: _llm_reply(reply)))
    assert r.source == "llm" and not r.fallback_mode and r.duration_minutes == 120


def test_llm_invented_duration_dropped():
    reply = {"intent": "schedule_task", "title": "gym", "duration_minutes": 90}
    r = nlu.understand_prompt("xếp lịch đi gym", NOW, client=_client(lambda req: _llm_reply(reply)))
    assert r.duration_minutes is None


def test_malformed_json_retries_then_falls_back():
    calls = []
    def handler(req):
        calls.append(1)
        return _llm_reply("not json at all")
    r = nlu.understand_prompt("xếp 2 tiếng học bài", NOW, client=_client(handler))
    assert len(calls) == 2 and r.fallback_mode and r.source == "rules" and r.duration_minutes == 120


def test_retry_recovers_on_second_attempt():
    replies = iter(["oops", json.dumps({"intent": "schedule_task", "title": "x", "duration_minutes": 30})])
    r = nlu.understand_prompt("30 phút đọc sách", NOW, client=_client(lambda req: _llm_reply(next(replies))))
    assert r.source == "llm" and r.duration_minutes == 30


def test_timeout_and_crash_fall_back():
    def timeout(req): raise httpx.ReadTimeout("slow")
    def refused(req): raise httpx.ConnectError("down")
    assert nlu.understand_prompt("xếp 2 tiếng học", NOW, client=_client(timeout)).fallback_mode
    assert nlu.understand_prompt("xếp 2 tiếng học", NOW, client=_client(refused)).fallback_mode


def test_5xx_falls_back():
    r = nlu.understand_prompt("xếp 2 tiếng học", NOW, client=_client(lambda req: httpx.Response(503)))
    assert r.fallback_mode and r.duration_minutes == 120


def test_naive_now_rejected():
    with pytest.raises(ValueError):
        nlu.understand_prompt("x", datetime(2026, 1, 1))


def test_private_endpoint_allowlist(monkeypatch):
    assert not is_private_endpoint("http://26.211.52.63:8000/v1")
    monkeypatch.setenv("LLM_ALLOWED_HOSTS", "26.211.52.63")
    assert is_private_endpoint("http://26.211.52.63:8000/v1")
    assert not is_private_endpoint("http://8.8.8.8:8000/v1")


def test_rules_explicit_duration_without_xep():
    r = nlu.rule_based_understand("học bài 2h từ 7h đến 11h")
    assert r.intent == "schedule_task" and r.duration_minutes == 120

    bare = nlu.rule_based_understand("7h - 11h")
    assert bare.intent == "unknown"


def test_healthy_llm_unknown_never_triggers_busy_fallback():
    unknown_client = _client(lambda req: _llm_reply({"intent": "unknown"}))

    for bare in ("2 tiếng", "5 tiếng", "khoảng 2 tiếng", "2 tiếng rưỡi"):
        r = nlu.understand_prompt(bare, NOW, client=unknown_client)
        assert not r.fallback_mode and r.source == "llm"
        assert r.needs_clarification and r.duration_minutes is not None and r.title is None

    for chitchat in ("đợi 2 tiếng rồi", "đổi ý rồi", "hủy kèo đi chơi", "có gì đâu", "lịch sự quá"):
        r = nlu.understand_prompt(chitchat, NOW, client=unknown_client)
        assert not r.fallback_mode and r.source == "llm" and r.intent == "unknown"


def test_half_hour_ruoi_duration_and_title():
    r = nlu.rule_based_understand("2 tiếng rưỡi")
    assert r.duration_minutes == 150 and r.title is None


def test_clock_range_vs_duration_range_disambiguation():
    clock_prompt = "Tôi muốn xếp lịch cho thứ 2 tuần sau, học môn mạng máy tính, từ 5 giờ đến 6 giờ"
    r_clock = nlu.rule_based_understand(clock_prompt)
    assert r_clock.intent == "schedule_task"
    assert r_clock.duration_minutes == 60
    assert nlu.parse_clock_window(clock_prompt) == (17 * 60, 18 * 60)

    r_morning = nlu.rule_based_understand("xếp lịch buổi sáng từ 5 giờ đến 6 giờ")
    assert r_morning.duration_minutes == 60
    assert nlu.parse_clock_window("xếp lịch buổi sáng từ 5 giờ đến 6 giờ") == (5 * 60, 6 * 60)

    for dur_prompt in (
        "Tôi muốn xếp lịch học mạng máy tính khoảng 5 đến 6 giờ",
        "xếp lịch học 5 đến 6 tiếng",
    ):
        r_dur = nlu.rule_based_understand(dur_prompt)
        assert r_dur.intent == "schedule_task"
        assert r_dur.duration_minutes == 360
        assert nlu.parse_clock_window(dur_prompt) is None


def test_long_prompt_header_auth_and_oauth_email_masking(monkeypatch):
    from routers.oauth import fetch_profile
    from services.llm_config import build_llm_headers

    # S19: optional LLM_API_KEY produces Authorization Bearer header
    monkeypatch.setenv("LLM_API_KEY", "unit-test-vllm-secret")
    assert build_llm_headers() == {"Authorization": "Bearer unit-test-vllm-secret"}

    # F13: NLU preserves prompts up to 1500 chars without truncating tail at 500 chars
    seen_prompt = ""

    def capture_handler(req: httpx.Request) -> httpx.Response:
        nonlocal seen_prompt
        body = json.loads(req.content)
        seen_prompt = body["messages"][-1]["content"]
        assert req.headers.get("authorization") == "Bearer unit-test-vllm-secret"
        return _llm_reply({"intent": "schedule_task", "title": "ôn thi", "duration_minutes": 120})

    long_prompt = "Xếp lịch " + ("ghi chú môn học rất quan trọng " * 25) + " ôn thi 2 tiếng ngày mai"
    assert len(long_prompt) > 700
    r = nlu.understand_prompt(long_prompt, NOW, client=_client(capture_handler))
    assert r.source == "llm" and "ôn thi 2 tiếng ngày mai" in seen_prompt

    # S25: OAuth fallback display_name must never expose full email address
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "cid")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "csec")

    class _MockOAuthClient:
        def __init__(self, *a, **kw):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def post(self, *a, **kw):
            return httpx.Response(200, json={"access_token": "tok"}, request=httpx.Request("POST", "https://oauth"))

        def get(self, *a, **kw):
            return httpx.Response(
                200,
                json={"sub": "g-123", "email": "student.private@hcmus.edu.vn"},
                request=httpx.Request("GET", "https://userinfo"),
            )

    monkeypatch.setattr("routers.oauth.httpx.Client", _MockOAuthClient)
    sub, name = fetch_profile("google", "code123", "http://localhost/cb")
    assert sub == "g-123" and name == "student.private" and "@" not in name


def test_finalize_literal_text_guards_prevent_hallucinations():
    # 1. Accent-folded word-boundary check keeps unaccented date_hint and rejects substring ('mai' in 'email')
    rules_no_date = nlu.NluResult(intent="schedule_task", title="hoc toan", duration_minutes=120, source="rules")
    llm_accented_date = nlu.NluResult(
        intent="schedule_task", title="học toán", duration_minutes=120, date_hint="thứ sáu", source="llm"
    )
    res_kept = nlu._finalize(llm_accented_date, rules_no_date, "xep hoc toan 2 tieng thu sau", NOW, False)
    assert res_kept.date_hint == "thứ sáu"

    r_sub = nlu.understand_prompt(
        "gui email cho giang vien 1 tieng",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "gửi email cho giảng viên",
            "duration_minutes": 60,
            "date_hint": "mai",
        })),
    )
    assert r_sub.date_hint is None and r_sub.date_assumed is True

    # 2. English time-of-day words ('morning') must be stripped from date_hint
    r_tod = nlu.understand_prompt(
        "study math 2 hours tomorrow morning",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "study math",
            "duration_minutes": 120,
            "date_hint": "morning",
        })),
    )
    assert r_tod.date_hint is None or r_tod.date_hint.lower() != "morning"

    # 3. Deadline hallucination guard: single date without deadline cue cannot duplicate into deadline_hint
    rules_fri = nlu.NluResult(
        intent="schedule_task", title="học toán", duration_minutes=120, date_hint="thứ sáu", source="rules"
    )
    llm_dup_dl = nlu.NluResult(
        intent="schedule_task",
        title="học toán",
        duration_minutes=120,
        date_hint="thứ sáu",
        deadline_hint="thứ sáu",
        source="llm",
    )
    res_no_dl = nlu._finalize(llm_dup_dl, rules_fri, "xếp học toán 2 tiếng thứ sáu", NOW, False)
    assert res_no_dl.deadline_hint is None and res_no_dl.deadline is None

    r_real_dl = nlu.understand_prompt(
        "hạn nộp bài tập thứ sáu, xếp 2 tiếng tuần này",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "làm bài tập",
            "duration_minutes": 120,
            "date_hint": "tuần này",
            "deadline_hint": "thứ sáu",
        })),
    )
    assert r_real_dl.date_hint == "tuần này" and r_real_dl.deadline_hint == "thứ sáu"

    # 4. preferred_time_of_day / avoid_time_of_day & priority guards strip unstated values
    r_hallucinated_attrs = nlu.understand_prompt(
        "học toán 2 tiếng ngày mai",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "học toán",
            "duration_minutes": 120,
            "priority": 1,
            "preferred_time_of_day": "morning",
            "avoid_time_of_day": "evening",
            "date_hint": "ngày mai",
        })),
    )
    assert r_hallucinated_attrs.priority is None
    assert r_hallucinated_attrs.preferred_time_of_day is None
    assert r_hallucinated_attrs.avoid_time_of_day is None

    # Positive time-of-day without negation must not become avoid_time_of_day
    r_no_neg = nlu.understand_prompt(
        "học toán 2 tiếng buổi tối ngày mai",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "học toán",
            "duration_minutes": 120,
            "avoid_time_of_day": "evening",
            "date_hint": "ngày mai",
        })),
    )
    assert r_no_neg.avoid_time_of_day is None
    assert r_no_neg.preferred_time_of_day == "evening"

    # Explicit priority cue ('gấp') and 12h meridiem ('3pm') are preserved
    r_valid_cues = nlu.understand_prompt(
        "học toán gấp 2 tiếng lúc 3pm ngày mai",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "học toán",
            "duration_minutes": 120,
            "priority": 1,
            "preferred_time_of_day": "afternoon",
            "date_hint": "ngày mai",
        })),
    )
    assert r_valid_cues.priority == 1 and r_valid_cues.preferred_time_of_day == "afternoon"

    # 5. Title grounding guard drops invented title ('học bài') when user omitted activity
    r_bad_title = nlu.understand_prompt(
        "xếp lịch 2 tiếng ngày mai",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "học bài",
            "duration_minutes": 120,
            "date_hint": "ngày mai",
        })),
    )
    assert r_bad_title.title is None and r_bad_title.needs_clarification is True

    # Accented LLM title derived from unaccented user prompt stays grounded
    r_good_title = nlu.understand_prompt(
        "hoc toan 2 tieng ngay mai",
        NOW,
        client=_client(lambda _: _llm_reply({
            "intent": "schedule_task",
            "title": "học toán",
            "duration_minutes": 120,
            "date_hint": "ngày mai",
        })),
    )
    assert r_good_title.title == "học toán"


def test_rule_based_common_activity_verbs_and_guards():
    for prompt in ("go to the gym", "watch a movie", "đi tập gym", "ôn bài giải tích"):
        r = nlu.rule_based_understand(prompt)
        assert r.intent == "schedule_task", prompt
        assert r.title is not None and r.duration_minutes is None

    for chitchat in ("hello", "thanks!", "what is my schedule?", "on the 2nd of Jan pls"):
        r = nlu.rule_based_understand(chitchat)
        assert r.intent in {"unknown", "query_schedule"}, (chitchat, r.intent)


def test_english_ordinal_of_month_and_typo_parsing():
    ref = datetime(2026, 12, 9, 10, 0, tzinfo=VN_TZ)
    for prompt, expected_day in (("3rd of Jan", 3), ("2nd of Jan", 2), ("uhm sorry, 2rd of Jan", 2)):
        r = nlu.rule_based_understand(prompt)
        assert r.date_hint is not None and "jan" in r.date_hint.lower(), prompt
        resolved = resolve_date_hint(r.date_hint, ref)
        assert resolved.start is not None
        assert (resolved.start.month, resolved.start.day) == (1, expected_day), (prompt, resolved)


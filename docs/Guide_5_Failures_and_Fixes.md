# Guide 5: Failures We Already Hit, and the Rule That Prevents Each One

Every row below happened on this project. Find your symptom in the first column, then read the real cause and apply the fix. Rules in the last column are meant to stay in force so the failure does not come back.
Sibling guides: `Guide_1_Connect_to_AI.md`, `Guide_2_Connect_to_Database.md`, `Guide_3_Connect_FE_to_BE.md`, `Guide_4_Smoke_Test.md`.

Quick triage order when "nothing works": (1) can the PC reach the host (`Test-NetConnection <HOST_IP> -Port 8080`)? (2) is it the **real** backend and not the probe (`/docs` opens)? (3) does a wrong-password login return 401 (database)? (4) does the smoke test show `source: llm` (AI)? Stop at the first "no".

---

## 1. Frontend and connection

| # | Symptom | Real cause | Fix | Rule that prevents it |
|---|---|---|---|---|
| 1 | Chat shows "Mã lỗi: 422" on every message | The chat sent the text to the timetable-import endpoint `/api/v1/ingestion/parse-preview`, which expects file/CSV data | Chat calls `api.understand(prompt, ...)` -> `POST /api/v1/assistant/understand` | Chat text never goes to `/ingestion/*` |
| 2 | "Không thể kết nối tới Server (http://127.0.0.1:8080)" | The app's default address is the local PC; no backend runs there | `$env:ASSISTANT_API_URL = "http://<HOST_IP>:8080"` in the same window that starts the app | Every member sets the variable; nobody hard-codes the IP in source |
| 3 | App works on the host but not on a member's PC | Member used the default `127.0.0.1` | Same as #2 | Same as #2 |
| 4 | `Could not connect` from a member PC to the host | VPN down, host firewall, or uvicorn bound only to `127.0.0.1` | `Test-NetConnection <HOST_IP> -Port 8080`; allow TCP 8080; start with `--host 0.0.0.0` | Run the reachability check before launching the app |
| 5 | Port 8080 answers but `/api/v1/...` returns 404 | The Docker **probe** container `backend` holds port 8080 (it only has `/health`, `/db_test`, `/ai_test`) | `docker compose stop backend`, confirm nothing listens on 8080, then start uvicorn | Exactly one real backend on 8080; the probe stays stopped |
| 6 | App reads the wrong fields (`None`/missing) after a good request | The response is `{ "nlu": {...}, "proposal": ..., "message": ... }`; fields were read from the top level | Read `result["nlu"]` and `result["proposal"]` | Documented response shape in Guide 3, section 4 |
| 7 | Picker confirm fails, or a 17-hour event is created | The picker used `/ingestion/commit` (a timetable-import body) and sent the whole free gap | Use `POST /api/v1/proposals/manual` with the real `duration_minutes`; the server places the task at the start of the gap | Manual pick never uses `/ingestion/commit` |
| 8 | Orange "Trợ lý AI đang bận" although the model is up | The heading was hard-coded in the picker | Heading shows only when `nlu.fallback_mode` is true | Show the AI-busy text only for a real fallback |
| 9 | Search returns nothing or 422 | Wrong parameter names (`start`/`end`) and an unencoded query | Use `start_from` / `end_until` and URL-encode `q` | Parameter names come from `/docs` |
| 10 | Accept returns 409 | The time was taken since the proposal (e.g. a class imported meanwhile), or Accept was pressed twice | Offer Reschedule; show `detail` from the server | The server re-checks conflicts at Accept; the app shows the server message |
| 11 | Everything returns 401 after a day | Token expired (default 24 h) | Log in again | Handle 401 by returning to the login screen |

## 2. Database

| # | Symptom | Real cause | Fix | Rule that prevents it |
|---|---|---|---|---|
| 12 | `ConnectionRefusedError ... localhost:3307` in backend or tests | MySQL is not running on **that** PC (only the host runs the container) | Start `docker compose up -d db` on the host; on other PCs run the repo-root tests, which use SQLite | Only the host has MySQL; members never need it |
| 13 | `curl http://127.0.0.1:8080/db_test` "Could not connect" | The probe container is stopped (correct) or the command ran on another PC | Use the real-backend checks: wrong-password login must give 401 | Database health = the 401 login test, not `/db_test` |
| 14 | `/health` is OK but login returns 500 | `/health` does not touch the database; MySQL is unreachable | Fix MySQL (Guide 2, sections 2-4) | Never treat `/health` as proof of the database |
| 15 | Tables missing | `init.sql` did not run because the data volume was not empty | `docker compose down -v` then `up -d db` (this deletes all data) | `init.sql` runs only on an empty volume; schema files are locked contracts |
| 16 | "Access denied for user" | `.env` passwords differ from those MySQL was first created with | Use the original passwords or reset the volume | Do not edit DB passwords in `.env` after first start without resetting |
| 17 | Tests fail with 11 errors on `localhost` while other tests pass | Tests under `sourceCode/BE/tests` need real MySQL | Run `python -m pytest tests` from the **repo root** (SQLite, no MySQL) | Root tests are the default check; backend-folder tests need the host's MySQL |

## 3. AI

| # | Symptom | Real cause | Fix | Rule that prevents it |
|---|---|---|---|---|
| 18 | `source: rules`, `fallback_mode: True` | The AI call failed; the cause is in `fallback_reason` | Use the table in Guide 1, section 4 | Always read `fallback_reason` first, not the log file |
| 19 | `fallback_reason` starts with `TIMEOUT` | Cold or busy model slower than the 3-second limit | Warm the model with one request; `$env:LLM_TIMEOUT_SECONDS = "10"` | Send one warm-up request before demos |
| 20 | `INFRA_CRASH: ConnectError` | Nothing listens at `VLLM_ENDPOINT` (engine stopped, wrong port, firewall) | Start `llama_engine`; check `/v1/models`; fix URL | Verify `/v1/models` before blaming the backend |
| 21 | "refusing to send schedule data to non-private endpoint" | Privacy guard does not trust a VPN address like `26.x.x.x` | `$env:LLM_ALLOWED_HOSTS = "<that IP>"` before uvicorn | Keep the allow-list explicit; never disable the guard |
| 22 | `HTTPStatusError ... 404` from the model | `LLM_MODEL` differs from the id in `/v1/models` | Copy the id exactly | Model id verified with `/v1/models` |
| 23 | `HTTPStatusError ... 503` | vLLM still loading | Wait for "Application startup complete" in `docker logs local_llama_inference` | Check the container log before testing |
| 24 | `SCHEMA_VALIDATION` / `JSON_PARSE` | Model returned invalid JSON twice | Report the raw output; add a few-shot example | The server validates strictly and falls back; it never trusts raw model text |
| 25 | `ai_errors.jsonl` shows only old lines dated 2026-11-05 with reasons `slow` / `down` | You opened the log on a different PC, and those lines are fakes written by the test suite | Read the log on the PC that runs uvicorn, or use `fallback_reason` from the API | The log is per-machine and git-ignored; the API response is the shared source of truth |
| 26 | Log lines for another feature (graduation-credits question, "vllm offline") on a teammate's PC | That is the other PC's own earlier failure, not yours | Ignore; check your own host | Always read the log on the machine whose request you are debugging |
| 27 | `Could not connect` to `127.0.0.1:8000` | `llama_engine` runs only on the host | Run the check on the host | Members never need to reach port 8000 |
| 28 | No proposal and message "Không tìm thấy khung giờ trống..." | The AI worked; the date window has no free time (e.g. "this week" late on a Sunday) | Ask for another date | Not an error; read `message` |
| 29 | A scheduling sentence returns a question ("bạn muốn dành bao lâu") | No duration in the text; the server asks instead of guessing | Answer with a duration | By design (no invented values) |

## 4. Encoding, Python and tests

| # | Symptom | Real cause | Fix | Rule that prevents it |
|---|---|---|---|---|
| 30 | Vietnamese shows as `Äi`, `Cáº§n bao nhiÃªu` | The terminal decodes UTF-8 as Windows-1252; the data is correct | `[Console]::OutputEncoding = [Text.Encoding]::UTF8`; read files with `-Encoding utf8` | Send request bodies as UTF-8 bytes (see Guide 4) |
| 31 | `ModuleNotFoundError: No module named 'parser'` | `parser` is a standard-library module removed in Python 3.10; the test script imported it by that bare name | Import `services.parser` (fixed in the test); use Python 3.12, not 3.14 | Create the venv with `py -3.12 -m venv .venv` |
| 32 | `ModuleNotFoundError: No module named 'fastapi'` on Python 3.12 | A fresh interpreter has no packages | `pip install -r requirements.txt` inside the venv | Always work inside the activated `.venv` |
| 33 | A previously "expected failure" test now fails with `XPASS(strict)` | The missing feature was implemented | Remove the `xfail` marker so it is a normal test | Strict `xfail` is a signal, not noise |
| 34 | A test that depends on today's date fails on some days | "This week" has no free time left late on a Sunday | Assert on behaviour, not on the presence of a free slot | Tests must not depend on the day of the week |

## 5. Rules to remember (the short list)

1. One real backend, port 8080, on the host; the Docker probe is stopped.
2. Members set `ASSISTANT_API_URL`; nobody hard-codes an IP.
3. Chat uses `/assistant/understand`; manual pick uses `/proposals/manual`; imports use `/ingestion/*`.
4. `/health` proves the process only; the 401 login proves the database; `source: llm` proves the AI.
5. Read `fallback_reason` before touching anything in the AI setup.
6. Logs are per-machine: debug on the PC that runs uvicorn.
7. Python 3.12 in a venv; install `requirements.txt`; run repo-root tests with `python -m pytest tests`.
8. Terminal garbage in Vietnamese is display encoding, not data.

## 6. When you ask for help, paste

- the step or number from this guide you reached;
- the exact message from the app or terminal (screenshot is fine);
- the output of `Test-NetConnection <HOST_IP> -Port 8080`;
- `fallback_reason` and `source` if the AI was involved;
- which PC you ran it on (host or member).

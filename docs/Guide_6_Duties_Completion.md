# Guide 6: Duties Completion (what was added, how it was split, how to use and test it)

Companion to Guides 1-5. This one explains the work done against `docs/duties.pdf`: the chunks it was cut into, the new features, how to run and verify each one, and what is still open.
Branch: `feat/duties-completion`. State at the end: **178 automated tests, 0 failures, 0 expected failures** (`python -m pytest tests` from the repo root, SQLite, no MySQL needed).

---

## 1. Decomposition rules used

The work was cut into small chunks so each can be understood, tested, reviewed and reverted alone.

| # | Rule | Why |
|---|---|---|
| 1 | One duty (or one defect) per chunk | a reviewer can judge it against one sentence of `duties.pdf` |
| 2 | One concern per chunk, a few hundred lines at most, new logic in new files where possible | small diffs, few merge conflicts |
| 3 | Chunks touch **disjoint files**; the only shared lines are the router registration in `main.py` and `api_client.py` additions | two people (or sessions) could build them in parallel |
| 4 | Every chunk ships its own tests and the whole suite is green before the next chunk starts | no chunk hides a failure behind a later one |
| 5 | One commit per chunk, named `type(scope): what (duty)` | `git revert <commit>` removes exactly one feature |
| 6 | Locked contracts (`models.py`, `database.py`, `schema.sql`) are never edited; no schema change was needed | team rule in `AGENTS.md` |
| 7 | AI/LLM output never writes to `events`; only proposals do | `AGENTS.md` section 4 |
| 8 | Anything that cannot be verified here (real phone, live model) is labelled as such instead of claimed | honesty about coverage |

## 2. The chunks

| Chunk | Duty | What changed | New / main files | Tests |
|---|---|---|---|---|
| C1 | P2-3 | vague date words ("sớm", "dạo này", "sắp tới"...) now trigger a clarifying question; fixes DEFECT-02 | `services/nlu.py` (date regex) | AI-10, AI-21 |
| C2 | P1-4 | file upload to `/ingestion/parse-preview` no longer crashes (`filename` was read before assignment); fixes DEFECT-01 | `routers/ingestion.py` | BE-28 |
| C3 | P2-4 | recursive task splitting: a task longer than the user's max block, or with no single gap long enough, is cut into pieces stored in `extra_slots_json` | `services/proposals.py` | SC-01..05 |
| C4 | P2-5, P2-4 | task priority (user / AI-inferred / default), priority queue, batch scheduling that serves urgent tasks first and **drops the lowest** when time runs out | `routers/tasks.py`, `services/proposals.py` | SC-06..10 |
| C5 | P2-8 | Google and GitHub OAuth2 authorization-code sign-in | `routers/oauth.py` | OA-01..09 |
| C6 | P1-9 | strict client AI timeout, then straight to the manual picker with offline-parsed title and duration | `FE/fallback.py`, `FE/api_client.py`, `FE/chat_screen.py` | FB-01..06 |
| C7 | P2-9 | local reminder scheduler: arm alarms from `fire_at`, cancel on change, report scheduled/delivered | `FE/notifier.py` | NT-01..08 |
| C8 | P1-4 | confirmed timetable rows are indexed into the user's private RAG index | `services/rag.py`, `routers/ingestion.py` | RG-01..05 |
| C9 | defects | no hard-coded IP in the probe frontend (DEFECT-03); `/health/db`; `buildozer.spec` (Android); address saved on the device | `main.py`, `FE/buildozer.spec`, `FE/api_client.py` | FE-07, FE-13, FE-14, DB-21 |

Conflict check: before the final push `origin/main` was merged into the branch; there were no conflicts. PR 3 (`feature/nlu-deadline-and-redirect`) had been resolved and merged earlier.

---

## 3. How to use each feature

### 3.1 Vague dates (C1)
Send `xếp 2 tiếng học bài sớm` to `POST /api/v1/assistant/understand`. The reply has `nlu.needs_clarification = true` and `clarification_question = "Bạn muốn xếp vào ngày nào? ..."`; no proposal is created until the user gives a date. Phrases covered: sớm, lúc nào đó, sắp tới, dạo này, khi nào rảnh, một lúc nào, vài hôm nữa, soon, sometime, whenever. To add one, append it to `_DATE_HINT_RE` in `nlu.py` (and to `_VAGUE` in `temporal.py`).

### 3.2 Task splitting (C3)
Automatic. The user's `max_block_minutes` (default 180) is the longest block they accept. A 4-hour task becomes 180 + 60. If the calendar is fragmented, the task is cut across the free gaps (smallest piece 30 minutes, at most 6 pieces, never a tiny leftover sliver). The proposal returns the first block in `start_time` / `end_time` and the rest in `extra_slots`; Accept creates one event and one reminder per block.

### 3.3 Priorities and the queue (C4)
```powershell
# create tasks (priority: 1 = highest ... 3 = lowest; omit to let the server infer it from words like "gấp", "thi")
Invoke-RestMethod -Method Post "$base/api/v1/tasks" -Headers $h -ContentType "application/json" -Body '{"title":"nộp bài gấp","duration_minutes":120}'
Invoke-RestMethod "$base/api/v1/tasks" -Headers $h                       # listed in queue order
# allocate time to every pending task, most important first
Invoke-RestMethod -Method Post "$base/api/v1/tasks/schedule" -Headers $h -ContentType "application/json" -Body '{}'
```
The answer has `proposals` (priority order, promised blocks never overlap each other) and `unscheduled` (tasks that no longer fit, each with a reason). Accept each proposal with `/api/v1/proposals/{id}/confirm`. `PATCH /api/v1/tasks/{id}` changes a priority (source becomes USER); `DELETE` is a soft delete. Starting a new schedule round abandons older pending proposals.
Limit: already **confirmed** events are never displaced by a more urgent task; "demotion" here means the low-priority task is dropped from the new round and reported.

### 3.3b Reschedule and manual flows still work
They are unchanged (Guide 3); the splitting and queue reuse the same proposal and confirm code.

### 3.4 Google / GitHub sign-in (C5)
Server setup (once, by the host):
1. Google: Google Cloud Console -> APIs & Services -> Credentials -> OAuth client ID (type: Web or Android). GitHub: Settings -> Developer settings -> OAuth Apps -> New.
2. Register your redirect URI (for the app, a custom scheme such as `universityassistant://oauth` or the provider's allowed loopback address).
3. Start uvicorn with the credentials in the environment (never commit them):
```powershell
$env:GOOGLE_CLIENT_ID="..."; $env:GOOGLE_CLIENT_SECRET="..."
$env:GITHUB_CLIENT_ID="..."; $env:GITHUB_CLIENT_SECRET="..."
```
Without them the endpoints answer **503 "not configured"**; the password login is unaffected.

Flow:
1. `GET /api/v1/auth/oauth/google/start?redirect_uri=<uri>` -> `{authorize_url, state}`. Open `authorize_url` in the browser. `state` is signed and expires in 10 minutes.
2. After consent the provider sends the user back to `redirect_uri` with `?code=...&state=...`.
3. `POST /api/v1/auth/oauth/google/exchange` with `{code, redirect_uri, state}` -> `{access_token, user_id, display_name, is_new_user}`. A first login creates the user (no password), the identity and the default preferences, exactly like registration.
FE helpers: `api.oauth_start(...)` and `api.oauth_exchange(...)`. The login-screen buttons and the deep-link handler that catches `code` are **not built** (Kivy cannot be tested here).
The provider's own access token is used once and never stored or returned.

### 3.5 AI timeout fallback (C6)
`ASSISTANT_AI_TIMEOUT` (seconds, default 5) is the strict client limit for the chat request. The server already falls back after ~3 s, so this is the safety net for a hung connection. On timeout the chat opens the manual picker with the title and duration parsed offline (`fallback.parse_request`) and a week of free gaps. A refused connection still shows the "cannot connect to <address>" message, not the picker.

### 3.6 Local reminders (C7)
After Accept or a manual pick, the response's `reminders[].fire_at` are armed by `reminder_scheduler` in `chat_screen.py`; it calls `POST /reminders/{event_id}/scheduled` when armed and `.../delivered` when shown (the audit trail from duty P2-13). Call `reminder_scheduler.cancel(event_id)` when an event is rescheduled or deleted. Alarms live as long as the app process. For alarms that survive a closed app use `notifier.android_alarm(...)` (AlarmManager); it needs a real device build and was **not run on a device**. Install `plyer` on the phone for the notification itself.

### 3.7 Timetable in the AI's memory (C8)
On `POST /ingestion/commit` the confirmed rows are written to the user's encrypted index as lines such as `CSC10014 Computational Thinking (CLASS): Thứ 2 07:30-09:30, phòng B11.02, từ 2026-09-07 đến 2026-12-01`. Each batch is its own source; a replacing import drops older timetable sources. The NLU then retrieves the two most similar lines as context. Indexing errors never fail the import.

### 3.8 Housekeeping (C9)
- `GET /health/db` returns 200 only when MySQL answers `SELECT 1`, else 503. Use it instead of `/health` to prove the database link.
- `FE/buildozer.spec` builds the Android package: `cd sourceCode/FE; buildozer android debug` (Linux/WSL; first build downloads the SDK). Permissions declared: INTERNET, POST_NOTIFICATIONS, SCHEDULE_EXACT_ALARM, WAKE_LOCK, RECEIVE_BOOT_COMPLETED.
- Phones have no environment variables: call `api.set_base_url("http://<HOST_IP>:8080")` once (settings screen or first-run prompt); it is saved in `auth_session.json`. Order of precedence: `ASSISTANT_API_URL` > saved address > `127.0.0.1:8080`.
- The Docker probe frontend reads `BACKEND_URL` (default `http://backend:8080`).

---

## 4. How to verify everything

```powershell
python -m pytest tests -q                       # expect: 178 passed
python -m pytest tests -q -k "SC or OA or RG or FB or NT"   # only the new suites
```
Live checks on the host (need Docker, Llama, MySQL): follow Guide 4 (smoke test), then:
- Guide 4 section 3 with `xếp 2 tiếng học bài sớm` -> a question, no proposal;
- create three tasks with different priorities and call `/tasks/schedule`; read `proposals` and `unscheduled`;
- `curl http://<HOST_IP>:8080/health/db` -> `{"status":"ok","database":"ok"}`.

## 5. Duty status after this work

| Duty | Status |
|---|---|
| P1-1 calendar UI | Kivy screens exist (teammates); Android packaging defined (`buildozer.spec`), **not built or run on a phone** |
| P1-2 privacy | auth-only API, PII redaction, private-endpoint guard, encrypted RAG index. **Open:** MySQL data at rest and the token file on the phone are not encrypted |
| P1-3 login | done |
| P1-4 RAG of structured timetable | done (this work); PDFs/images need Tesseract installed |
| P1-5 availability engine | done (sort-and-sweep, tested under 200 ms; no interval tree needed) |
| P1-6 zero overlap | done and re-checked at Accept |
| P1-7 NLU | done; live accuracy unmeasured |
| P1-8 chat buttons | done |
| P1-9 fallback < 1 s | done: server fallback + client timeout + offline picker. The 1 s figure is not stopwatch-measured |
| P2-1 98 % JSON | tool exists (`tools/eval_nlu.py`); **needs a run on the live model** |
| P2-2 PDF/image RAG | done; untested on real scans |
| P2-3 vague dates | done (this work) |
| P2-4 splitting / demotion | splitting and dropping done; displacing confirmed events is not (it would need a schema column, and `models.py` is locked) |
| P2-5 priority | done |
| P2-6 input normalisation | done |
| P2-7 abandonment | done |
| P2-8 OAuth | server done and tested with a fake provider; **needs real client IDs, and the app's buttons and deep link are not built** |
| P2-9 notifications | scheduler done; `AlarmManager` path is untested on a device |
| P2-10 FIFO queue < 4 s | queue done; **no load test on the GPU** |
| P2-11 telemetry | sampler and table done; no dashboard |
| P2-12 error taxonomy | done |
| P2-13 audit trail | done (server) and now fed by the phone scheduler |

## 6. Still open (honest list)
1. Measure on the host: JSON adherence >= 98 %, latency < 4 s, 200 ms engine on real data, fallback < 1 s.
2. Encrypt the MySQL volume and the phone's `auth_session.json`.
3. Real OAuth credentials plus login-screen buttons and the redirect handler in the app.
4. Run the Android build and test the reminder alarm on a device.
5. Telemetry dashboard (P2-11).
6. Optional: let a more urgent task displace a confirmed lower-priority AI task (needs team agreement on a schema change).
7. The two Word guides (`Database_and_AI_Host_Code_Guide.docx`, `Tester_Code_Guide.docx`) predate this work; rebuild them to document the new files.

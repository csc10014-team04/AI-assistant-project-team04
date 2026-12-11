# Guide 3: Connecting the Frontend (Kivy app) to the Backend

Who reads this: Frontend developers and testers; the host who runs the backend.
Sibling guides: `Guide_1_Connect_to_AI.md`, `Guide_2_Connect_to_Database.md`.
PowerShell on Windows, repo root unless stated. `<HOST_IP>` = the PC that runs the real backend (today `26.211.52.63` on the VPN or `192.168.100.112` on the LAN; pick one).

---

## 1. The picture

```
 Member PC                          HOST PC (one person)
 Kivy app ──HTTP :8080──►  Backend (uvicorn, sourceCode/BE) ──► MySQL (Guide 2) and Llama (Guide 1)
 api_client.py
```
Golden rules:
1. Exactly **one real backend on port 8080**, on the host. Everyone else points the app at it.
2. Members need only Python and the FE requirements: no Docker, MySQL or Llama.
3. The Docker container named `backend` is only a **probe** (`/health`, `/db_test`, `/ai_test`). It must be **stopped** while the real backend runs, because both want port 8080.

## 2. Host: start the real backend

Prerequisites: MySQL is up (Guide 2); the AI is up (Guide 1) or you accept manual-picker mode.

First time only:
```powershell
cd sourceCode\BE
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Every time:
```powershell
cd sourceCode\Database\assistant_deploy
docker compose stop backend                    # free port 8080
Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue    # must print nothing

cd ..\..\BE
.\.venv\Scripts\Activate.ps1
$env:LLM_ALLOWED_HOSTS   = "<HOST_IP>"
$env:LLM_TIMEOUT_SECONDS = "10"                # optional, see Guide 1
$env:JWT_SECRET_KEY      = "<long random string>"
python -m uvicorn main:app --host 0.0.0.0 --port 8080
```
`--host 0.0.0.0` lets other PCs connect (the default `127.0.0.1` accepts only the host). Leave this window open: it prints errors such as `ReadTimeout`. Open the Windows firewall for **TCP 8080** on the VPN/LAN profile.

Verify (host, then from a member PC):
```powershell
curl.exe -s http://<HOST_IP>:8080/health         # {"status":"ok"}
curl.exe -s http://<HOST_IP>:8080/docs            # Swagger page listing every endpoint
curl.exe -s -o NUL -w "%{http_code}`n" -X POST http://<HOST_IP>:8080/api/v1/auth/login -H "Content-Type: application/json" -d "{\"username\":\"nobody\",\"password\":\"x\"}"     # 401
```

## 3. Member PC: point the app at the host

First time only:
```powershell
cd sourceCode\FE
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Check the route before launching:
```powershell
Test-NetConnection <HOST_IP> -Port 8080          # TcpTestSucceeded must be True
curl.exe -s http://<HOST_IP>:8080/health
```
If this fails, fix the network first (VPN connected? host firewall? backend running with `--host 0.0.0.0`?). The app cannot work until it passes.

Launch:
```powershell
$env:ASSISTANT_API_URL = "http://<HOST_IP>:8080"
python main.py
```
`api_client.py` reads `ASSISTANT_API_URL`; if unset it uses `http://127.0.0.1:8080`, which works only on the host itself. Set it in the **same window** that starts the app. Do not hard-code the IP in source (test FE-06 tracks this).

## 4. Endpoints the app uses

| Purpose | Method + path | Body / notes |
|---|---|---|
| Register | `POST /api/v1/auth/register` | `username, password, display_name, email` |
| Login | `POST /api/v1/auth/login` | `username, password` -> `access_token`, `user_id` |
| Chat | `POST /api/v1/assistant/understand` | `{"prompt": "...", "reschedule_proposal_id": null}` |
| Accept | `POST /api/v1/proposals/{id}/confirm` | no body; 409 on conflict |
| Reject | `POST /api/v1/proposals/{id}/reject` | no body |
| Manual pick | `POST /api/v1/proposals/manual` | `{title, duration_minutes, slot_start, slot_end}` |
| Free slots | `POST /api/v1/search/free-slots` | `{window_start, window_end, duration_minutes, respect_preferences}` |
| Search events | `GET /api/v1/search/events?q=..&start_from=..&end_until=..` | |
| Timetable import | `/api/v1/ingestion/*` | NOT for chat messages |

Everything except register/login needs `Authorization: Bearer <token>`; `api_client.py` adds it after login. Tokens last 24 h by default, then the server answers 401 and the user logs in again.

`understand` returns:
```json
{ "nlu": {"intent": "...", "title": "...", "duration_minutes": 120, "window_start": "...", "needs_clarification": false,
          "clarification_question": null, "fallback_mode": false, "fallback_reason": null, "source": "llm"},
  "proposal": {"id": 7, "task_title": "...", "start_time": "2026-11-09T19:00:00+07:00", "end_time": "...", "rationale": "...", "status": "PROPOSED"},
  "message": "...", "abandoned_proposals": 0 }
```

## 5. Rules for FE code (`api_client.py`, `chat_screen.py`)

1. **Chat = `api.understand(...)`.** Never send chat text to `/ingestion/*` (that caused the repeated HTTP 422).
2. Read `result["nlu"]` and `result["proposal"]`, not top-level fields.
3. Handler order: proposal present -> card; `needs_clarification` -> show the question; `fallback_mode` + `schedule_task` -> manual picker; else show `message`.
4. Accept -> `api.confirm_proposal(id)`; Reject -> `api.reject_proposal(id)`; Reschedule -> send the next message with `reschedule_proposal_id = card.proposal["id"]`.
5. Manual picker confirm -> `api.create_manual_event(title, duration, slot_start, slot_end)`. The picker lists whole free gaps; the server places the task at the start of the gap using the task's real duration, so send the real `duration_minutes`. Do not use `/ingestion/commit` for this.
6. Send ISO 8601 times. Without an offset the server assumes +07:00.
7. Query parameter names for search are `start_from` / `end_until`; URL-encode the query text.
8. On errors show `result["detail"]` (e.g. "time slot conflicts with: Toán"). 401 means log in again; 409 on Accept means the time was taken meanwhile, so offer Reschedule.
9. `on_error` (no connection) should name `api.base_url` so the user sees which address failed.

## 6. First run for a tester
1. Start the app, **register** an account, log in.
2. Assistant tab: `xếp 2 tiếng làm đồ án ngày mai` -> a card with a time appears.
3. **Accept** -> the event appears in the Calendar tab (and in `events`, see Guide 2 section 5).
4. Send the sentence again, press **Reschedule**, type `dời sang buổi tối` -> a new card in the evening; the old card is closed.
5. Stop the AI (`docker compose stop llama_engine` on the host) and repeat step 2 -> the manual picker opens with free gaps; pick one, confirm -> an event of the task's length is created.

No-app smoke test (any PC): see Guide 1, section 5.

## 7. Connection failures we already hit

| Symptom | Real cause | Prevention |
|---|---|---|
| Chat shows "Mã lỗi: 422" repeatedly | chat posted to `/ingestion/parse-preview` | rule 1 |
| "Không thể kết nối tới Server (http://127.0.0.1:8080)" | default address; no backend on that PC | set `ASSISTANT_API_URL` (section 3) |
| Port 8080 answers but `/api/v1/...` is 404 | the Docker probe `backend` holds 8080 | `docker compose stop backend`, then start uvicorn |
| `Could not connect` to the host from a member | VPN down, firewall, or uvicorn bound to 127.0.0.1 | `Test-NetConnection`, firewall rule, `--host 0.0.0.0` |
| Login 500 | MySQL unreachable (see Guide 2) | `/health` does not test the database; use the 401 login test |
| App works on the host but not for members | members used `127.0.0.1` | `ASSISTANT_API_URL` per member |
| Orange "AI busy" although the model is up | hard-coded heading (fixed) | see Guide 1 |
| Picker confirm failed / 17-hour event | picker used `/ingestion/commit` with the whole gap | `/proposals/manual` |
| Vietnamese garbled in terminal | console encoding | UTF-8 console / `-Encoding utf8` |

## 8. Environment variables for this guide

| Variable | Where | Default | Purpose |
|---|---|---|---|
| `ASSISTANT_API_URL` | member PC (FE) | `http://127.0.0.1:8080` | backend address |
| `JWT_SECRET_KEY` | host (BE) | dev key | sign login tokens; change for demos |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | host (BE) | `1440` | token lifetime |
| `CORS_ORIGINS` | host (BE) | empty | only for a browser front-end; the Kivy app needs none |
| `LLM_ALLOWED_HOSTS`, `LLM_TIMEOUT_SECONDS`, `VLLM_ENDPOINT` | host (BE) | see Guide 1 | AI connection |
| `DATABASE_URL` | host (BE) | built from `DB_*` | database (see Guide 2) |

## 9. Checklist

Host
- [ ] MySQL and (optionally) Llama are up
- [ ] `docker compose stop backend`; nothing listens on 8080
- [ ] uvicorn running on `0.0.0.0:8080` from `sourceCode\BE`; firewall allows 8080
- [ ] wrong-password login returns 401

Member
- [ ] `Test-NetConnection <HOST_IP> -Port 8080` is True
- [ ] `$env:ASSISTANT_API_URL` set in the window that runs `python main.py`
- [ ] registered, logged in, first chat message returns a card

When asking for help, paste: the exact message in the app or terminal, the output of `Test-NetConnection`, and `fallback_reason` if the AI was involved.

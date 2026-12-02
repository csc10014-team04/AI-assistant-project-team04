# FE: the app (Kivy + KivyMD)

A phone-shaped Kivy app (360 x 640 window on a PC, Android through buildozer) that talks to the backend over HTTP.
It has four parts: **login**, **calendar** (month and week views), **search**, and **AI chat** (with Accept / Reject /
Reschedule cards and a manual time picker).

## Run

```powershell
# from the repository root, with Python 3.12 or 3.13
py -3.12 -m venv .venv ; .\.venv\Scripts\Activate.ps1
pip install -r requirements-endUser.txt
$env:ASSISTANT_API_URL = "http://<HOST_IP>:8080"      # where the backend runs; default is http://127.0.0.1:8080
python sourceCode/FE/main.py
```
First check the route: `curl http://<HOST_IP>:8080/health`. Register an account on the first screen, then log in.
If the app says it cannot connect, the address is wrong or the backend is not running (see the root README, section 7).

## Files

| File | Purpose |
|---|---|
| `main.py`, `screen_manager.py` | start the app, switch between login / calendar / search / chat |
| `auth_screen.py` | register and log in (`/api/v1/auth/register`, `/login`), Google / GitHub buttons |
| `oauth_flow.py` | receives the OAuth redirect on `http://127.0.0.1:8765/oauth/callback` and checks its `state` |
| `calendar_screen.py` | month and week calendar; draws the events of `event_store.store` |
| `search_screen.py` | search tab: server search (`/search/events`) and academic Q&A; filters `event_store.store` locally when logged out or offline |
| `chat_screen.py` | AI chat: sends the sentence to `/assistant/understand`, shows proposal cards (Accept / Reject / Reschedule) or the manual picker |
| `api_client.py` | the only place that talks HTTP (`UrlRequest`); keeps the login token; **all endpoint paths and bodies live here** |
| `event_store.py` | where the screens get their events: from the backend when logged in, from `mock_data.py` demo events when not |
| `fallback.py` | strict AI timeout (`ASSISTANT_AI_TIMEOUT`, default 9 s) and an offline parser so the manual picker can open when the AI is too slow |
| `notifier.py` | local reminders: arms an alarm from each reminder's `fire_at`, shows a notification, reports `scheduled` / `delivered` to the server |
| `alarm_queue.py` | the alarm queue shared with `service/main.py` (Android), so a reminder is shown once and reported as delivered |
| `secure_store.py` | encrypts the saved tokens and chat history with a random key kept in the app directory |
| `mock_data.py` | demo events shown only when nobody is logged in |
| `buildozer.spec` | Android build settings (permissions: internet, notifications, exact alarms) |
| `../../requirements-endUser.txt` | Python packages (Kivy 2.3.1, KivyMD 2.0.0, plyer ...) |
| `assets/` | images |

## How the data flows

1. **Login** -> `api_client` stores the token in `auth_session.json`; every later call sends `Authorization: Bearer <token>`.
2. **Calendar / search** -> when a screen opens, `event_store.refresh(api)` asks `GET /api/v1/search/events` for the events from a month back to about five months ahead. Logged out: demo events. Pending suggestions (`GET /api/v1/proposals`) are drawn see-through with a `?`; tapping one opens the chat.
3. **Chat** -> `POST /api/v1/assistant/understand`. The answer has `nlu`, an optional `proposal`, and a `message`:
   - `proposal` present -> a card with **Accept** (`/proposals/{id}/confirm`), **Reject** (`/reject`) and **Reschedule** (the next sentence is sent with `reschedule_proposal_id`);
   - `nlu.fallback_mode` (AI down) or a request timeout -> the **manual picker** with free gaps from `/search/free-slots`, saved through `/proposals/manual`;
   - a clarification question -> shown as a chat message.
4. **After Accept / manual pick** -> `notifier` arms the reminders returned by the server and the calendar refreshes.

## Timetable import
- The student portal table "registered courses" can be uploaded as a screenshot or pasted as text.
- A course without a published schedule (e.g. military training) appears as a yellow card: **Edit** it and enter the
  weekdays (`MON`, `MON,WED` or `MON-SAT`), times and dates, or **Skip** it. One edit takes one time range per day.
- The registration screen and the side menu choose the study program (CLC / Regular).

## Sign-in, storage and diagnostics
- A saved session is resumed at start; if the server rejects it the login form is shown again.
- Tokens (`auth_session.json`) and chat history (`chat_history_db.json`) are encrypted with the key in `.device_key`.
  History from older versions is converted on first start. This does not use Android Keystore: whoever can read the
  whole app directory can still decrypt it.
- HTTP diagnostics are off. Set `FE_DEBUG_HTTP=1` to log failed requests; secrets and chat text are replaced by `***`.

## Settings
| Setting | Where | Meaning |
|---|---|---|
| `ASSISTANT_API_URL` | environment variable (desktop) | backend address |
| saved base URL | `api.set_base_url("http://...")`, kept in `auth_session.json` | for phones, which have no environment variables |
| `ASSISTANT_AI_TIMEOUT` | environment variable | seconds to wait for the AI before the manual picker opens (default 9) |

Order of precedence for the address: environment variable, then the saved address, then `http://127.0.0.1:8080`.

## Google / GitHub sign-in
1. Create an OAuth client in each console and register the redirect URI **`http://127.0.0.1:8765/oauth/callback`**:
   - Google Cloud Console -> APIs & Services -> Credentials -> OAuth client ID, type **Web application**;
   - GitHub -> Settings -> Developer settings -> OAuth Apps (this is the "Authorization callback URL").
2. Put `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GITHUB_CLIENT_ID`, `GITHUB_CLIENT_SECRET` in the backend's
   `assistant_deploy/.env` and restart the backend. The app never holds the client secrets.
3. Tap the button: the system browser opens, and after consent the browser returns to the app on the same device.
   `OAUTH_REDIRECT_PORT` changes the port (register the matching URI).

## Tests
Kivy cannot run in the automatic tests, so the logic was moved into plain-Python modules that **are** tested:
`event_store.py`, `fallback.py`, `notifier.py` (see `tests/test_fe_*.py` and `tests/test_frontend.py` in the repository root).
The screens themselves must be tried by hand.

## Known limits
- The Android build (`buildozer android debug`) and the reminders were **not run on a real phone**. With the app closed, reminders rely on the foreground service `service/main.py`, which checks the queue every 10 s; AlarmManager / WorkManager are not used, and nothing restarts the service after a reboot.
- Reminders the service shows are reported to the server the next time the app syncs after login.
- Google / GitHub sign-in: needs real client ids on the backend (see below); tested with a fake provider only, and **not tried on a phone**.
- The calendar loads one month back to five months ahead. The backend returns at most 200 events per request, so a fuller range is split into smaller requests.

## Troubleshooting
| Symptom | Fix |
|---|---|
| "Không thể kết nối tới Server (...)" | check `ASSISTANT_API_URL`, the VPN, and that the backend runs on `0.0.0.0:8080` |
| Calendar shows events you did not create | you are logged out: those are the demo events from `mock_data.py` |
| The chat shows "Mã lỗi: 422" | a request body does not match the backend; compare with `/docs` on the backend |
| Orange "AI busy" picker | the AI failed; the terminal prints `[AI FALLBACK] <reason>` |

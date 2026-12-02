# University Life Assistant

**An AI scheduling assistant for HCMUS students.** Give it a messy timetable (PDF, photo, CSV, markdown, pasted text) and
plain-language requests such as *"xếp cho mình 3 tiếng làm đồ án CTDL tuần này, không làm buổi tối nhé"*, and it builds a
conflict-free calendar. The student confirms every change.

Group 04 · CSC10014 Computational Thinking · Team: Ngô Vũ Khôi Nguyên, Huỳnh Nhật Duy, Nguyễn Tường Lâm,
Đinh Quang Thịnh, Trương Anh Khôi.

| App identity         | Value                                                                                  |
| -------------------- | -------------------------------------------------------------------------------------- |
| **App name**         | **University Life Assistant** (use it in the Google and GitHub OAuth consoles too)     |
| Android package      | `org.team04.universityassistant`                                                       |
| Version              | `1.0.0` ([buildozer.spec](sourceCode/FE/buildozer.spec))                               |
| OAuth redirect URI   | `http://127.0.0.1:8765/oauth/callback`                                                 |

**Where do I start?**

| I want to…                                          | Go to                                                                                     |
| ---------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| just use the app                                     | [Quick start: use the app](#2-quick-start-use-the-app)                                     |
| run the whole system (database + AI + backend + app) | [Quick start: full stack](#3-quick-start-run-the-full-stack)                               |
| understand the design                                | [How it works](#4-how-it-works) and [docs/architecture.md](docs/architecture.md)            |
| change the code                                      | [Repository map](#8-repository-map), [Testing](#9-testing), [Contributing](#11-contributing) |

---

## 1. The problem

First- and second-year students juggle academic data scattered over several HCMUS platforms (Portal for schedules, Moodle for
assignments, …) on top of a hectic timetable. This project puts it into one system driven by natural language.

|                   |                                                                                                                                                                                                                                              |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Users**   | HCMUS students                                                                                                                                                                                                                               |
| **Inputs**  | Timetable files (PDF, image/OCR, markdown, raw text) · natural-language requests · priority (user-set or AI-inferred) · in-chat Accept / Reject / Reschedule · username + password or Google/GitHub OAuth                                |
| **Outputs** | Calendar with busy blocks and suggested free slots · conversational answers with the scheduling rationale · local notifications before flagged events · IT logs (latency, VRAM/RAM, queue depth, AI error taxonomy, reminder audit trail) |

### Success criteria

| Area            | Target                                                                                                                                                         |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Correctness     | 100 % of suggested slots have **zero overlap** with fixed (hard) events and match the requested duration exactly                                         |
| AI reliability  | ≥ 98 % of model replies match the JSON schema; **zero temporal hallucinations** (every date comes from the database or the clock, never from the model) |
| Performance     | Free-slot search over one semester ≤ 200 ms · end-to-end AI request ≤ 4 s on the host machine                                                               |
| Fault tolerance | Any AI timeout or failure opens a manual slot picker within 1 s; the app never crashes                                                                         |
| Privacy         | Personal schedule data never goes to public APIs; authenticated endpoints only; data isolated per user                                                         |

### Edge cases handled

No free block long enough (split the task or demote lower priorities) · vague dates ("sớm", "tuần sau") · requests that collide
with a fixed class · abandoning a suggestion by starting a new request · non-diacritic Vietnamese, teencode, profanity, emoji
and special characters.

---

## 2. Quick start: use the app

For students who only want the app. You need a backend someone else already hosts; you install **no** database or AI.

1. Install **Python 3.12 or 3.13** (Windows; Kivy 2.3.1 has prebuilt wheels only up to 3.13).
2. Install the UI packages:

   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements-endUser.txt
   ```
3. Point the app at the host and start it:

   ```powershell
   $env:ASSISTANT_API_URL = "http://<HOST_IP>:8080"   # default: http://127.0.0.1:8080
   python sourceCode/FE/main.py
   ```
4. On the first screen register an account (choose your [study program](#study-programs)) and log in, or use
   **Google Account** / **GitHub Account** if the host has [enabled them](#37-optional-google--github-sign-in). The app
   resumes your session the next time it starts.
5. Import your timetable (a file, a screenshot of the portal's registered courses, or pasted text), check the preview,
   then ask the assistant in chat. A course without a published schedule can be filled in by hand or skipped.

If the app cannot connect, check `http://<HOST_IP>:8080/health` in a browser. More detail: [sourceCode/FE/README.md](sourceCode/FE/README.md).

---

## 3. Quick start: run the full stack

For the host and for developers who run database, AI model, backend and UI themselves.

### 3.1 What you need

| Component                                 | Requirement                                                                                         |
| ----------------------------------------- | --------------------------------------------------------------------------------------------------- |
| GPU (AI host only)                        | NVIDIA, ≥ 12 GB VRAM for the 4-bit 8B model (reference host: RTX 4090 24 GB, i9-14900K, 64 GB RAM) |
| Disk                                      | ~20 GB free (Docker images + model weights)                                                         |
| Docker Desktop                            | with NVIDIA GPU support (WSL2 on Windows): runs MySQL and vLLM                                      |
| Python                                    | **3.12 or 3.13**                                                                              |
| Tesseract OCR + Vietnamese data (`vie`) | *optional*: reading photos/scans of timetables                                                    |
| Hugging Face token                        | access to the gated Llama 3.1 model (`HF_TOKEN`)                                                  |

Developers who only touch backend or frontend code **do not need a GPU**: point them at the shared host, or run the backend
without the AI (it answers in fallback mode).

### 3.2 Configure secrets

```powershell
git clone https://github.com/csc10014-team04/AI-assistant-project-team04.git
cd AI-assistant-project-team04/sourceCode/Database/assistant_deploy
Copy-Item .env.example .env
```

Edit `.env` (never commit it):

```env
DB_ROOT_PASSWORD=choose_a_strong_root_password
DB_USER=schedule_admin
DB_PASSWORD=choose_a_strong_app_password
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxx
JWT_SECRET_KEY=a_random_value_of_at_least_32_characters
DATA_ENCRYPTION_KEY=another_random_value_of_at_least_32_characters
```

The docker `backend` service runs with `APP_ENV=production` and **refuses to start** without both secrets. Generate each one with
`python -c "import secrets; print(secrets.token_urlsafe(48))"` (see [section 5](#5-configuration-reference)).

For local development, `docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d` switches the backend to
`APP_ENV=development`, which accepts weak secrets. Both may be left empty there: the backend then uses its built-in
development keys and logs a warning. Those keys are public, so never use this mode for a server other people can reach.

### 3.3 Start MySQL and the AI engine

```powershell
docker compose up -d db llama_engine    # the first start downloads the model (several minutes)
docker compose ps
docker compose logs -f llama_engine     # wait for "Application startup complete"
```

| Service        | Container                 | Host port      | Notes                                                                     |
| -------------- | ------------------------- | -------------- | ------------------------------------------------------------------------- |
| MySQL 8.0      | `schedule_db`           | **3307** | schema `university_assistant`, created from `init.sql` on first start; this computer only |
| vLLM           | `local_llama_inference` | **8000** | OpenAI-compatible API, context limited to 2048 tokens; this computer only |
| Backend        | `schedule_backend`      | 8080           | the FastAPI backend from `sourceCode/BE` (needs the two secrets above)    |
| Probe frontend | `schedule_frontend`     | 80             | Kivy status page; this computer only                                      |

> `init.sql` runs only on the **first** start of an empty volume. An existing database is
> [brought up to date when the backend starts](#upgrading-an-existing-database). After changing the DB credentials run
> `docker compose down -v` (this **deletes all data**) and start again.

### 3.4 Run the backend (FastAPI)

**In Docker** (from `assistant_deploy`; add `--no-deps` on a machine without a GPU to skip the model):

```powershell
docker compose up -d --build backend
```

On first start the container loads the academic knowledge base from `database/UniInfo` (mounted read-only). Retrieval
indexes and logs are kept in the `backend_rag` and `backend_logs` volumes.

**Or from source** (stop the container first with `docker compose stop backend` to free port 8080), from the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-fullStack.txt          # full-stack set: backend + UI + tests + crawler
cd sourceCode/BE
uvicorn main:app --host 0.0.0.0 --port 8080
```

MySQL (3307) and the model (8000) listen **on the host computer only**. A machine that serves them to others must set
`DB_BIND=0.0.0.0` / `LLM_BIND=0.0.0.0` in `assistant_deploy/.env`, recreate those containers
(`docker compose up -d db llama_engine`) and limit the ports with its firewall. The API on 8080 is reachable from the
network, so that phones can connect.

The backend finds the database from `assistant_deploy/.env` (host `localhost`, port `3307`). To use a shared host instead,
create `sourceCode/BE/.env` or set the variables:

```env
DATABASE_URL=mysql+pymysql://schedule_admin:<password>@192.168.100.112:3307/university_assistant?charset=utf8mb4
VLLM_ENDPOINT=http://192.168.100.112:8000/v1/chat/completions
```

Open `http://localhost:8080/docs` for the interactive API documentation.

### 3.5 Run the app

```powershell
$env:ASSISTANT_API_URL = "http://localhost:8080"
python sourceCode/FE/main.py
```

### 3.6 Optional: OCR for photographed timetables

Install Tesseract with Vietnamese data and put `tesseract` on `PATH` (Windows: UB-Mannheim installer, tick *Vietnamese*).
Without it, text-layer PDFs and text/CSV/markdown files still work; images are rejected with a clear message.

### 3.7 Optional: Google / GitHub sign-in

Both providers use the app name **University Life Assistant** and the redirect URI
**`http://127.0.0.1:8765/oauth/callback`** (exactly: `127.0.0.1`, not `localhost`, no trailing slash).

1. **Google** ([console.cloud.google.com](https://console.cloud.google.com)): create a project, configure the consent
   screen (app name, support email, audience *External*), add every tester under *Test users*, then create an OAuth
   client of type **Web application** with the redirect URI above.
2. **GitHub** ([github.com/settings/developers](https://github.com/settings/developers)): *OAuth Apps* -> *New OAuth App*;
   *Application name* as above, the repository address as *Homepage URL*, the redirect URI as *Authorization callback URL*.
3. Add the credentials to `assistant_deploy/.env` (never commit or share them):

   ```env
   GOOGLE_CLIENT_ID=
   GOOGLE_CLIENT_SECRET=
   GITHUB_CLIENT_ID=
   GITHUB_CLIENT_SECRET=
   ```
4. Restart the backend (`docker compose up -d --build --no-deps backend`, or restart `uvicorn`). This address must now
   return an `authorize_url` instead of "not configured":
   `http://localhost:8080/api/v1/auth/oauth/google/start?redirect_uri=http://127.0.0.1:8765/oauth/callback`

An OAuth sign-in creates its own account; it is not merged with a username/password account. Not yet tried on Android
or against the real providers.

### 3.8 Verify

```powershell
curl.exe http://localhost:8080/health      # {"status":"ok"}
curl.exe http://localhost:8080/health/db   # {"status":"ok","database":"ok"}
curl.exe http://localhost:8000/v1/models   # lists the Llama model (AI host only)
python -m pytest tests -q                  # system tests, no Docker needed
```

### Which requirements file?

| File                                                    | For                         | Contains                                                                                                                           |
| ------------------------------------------------------- | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| [requirements-endUser.txt](requirements-endUser.txt)     | people who only use the app | Kivy / KivyMD UI and its HTTP client                                                                                               |
| [requirements-fullStack.txt](requirements-fullStack.txt) | host and developers         | everything above plus FastAPI, SQLAlchemy, PyMySQL, auth, PDF/OCR, pytest, KB crawler (vLLM is installed separately or via Docker) |

---

## 4. How it works

```
 Desktop / Android app (FE)     Backend (FastAPI, sourceCode/BE)                      Host machine (Docker)
┌────────────────┐  HTTP/    ┌──────────────────────────────────────────┐        ┌──────────────────────┐
│ calendar       │  JSON+JWT │ auth ─ ingestion ─ assistant ─ reminders │  SQL   │ MySQL 8.0  (:3307)   │
│ chat + buttons │──────────▶│  │        │          │            │      │───────▶│ utf8mb4, UTC times   │
│ manual picker  │           │  │   parser/OCR   normalizer      audit   │        └──────────────────────┘
│ local alarms   │◀──────────│  │   validator    temporal                │  HTTP  ┌──────────────────────┐
└────────────────┘           │  │   (hard-conflict) NLU ─ FIFO queue ────│───────▶│ vLLM (:8000)         │
                             │  └─ RAG index (encrypted, per user)       │        │ Llama-3.1-8B AWQ-INT4│
                             └──────────────────────────────────────────┘        └──────────────────────┘
```

Key rules, enforced in code (see [AGENTS.md](AGENTS.md)):

1. **The AI never writes to the calendar.** It only creates a `Proposal` (`PROPOSED`). The student confirms, rejects or asks to reschedule; only `CONFIRMED` creates events.
2. **A deterministic engine, not the LLM, finds free time.** The LLM only extracts intent, duration, title and the user's own date words.
3. **Every record belongs to one user.** Every query filters by `owner_id`; calendar rows are soft-deleted.
4. **Times are stored in UTC** and returned as ISO-8601 `+07:00`, on a 15-minute grid.
5. **If the AI fails** (timeout, crash, bad JSON, unclear intent) the API still answers `200` with `fallback_mode = true`, so the app opens the manual picker instead of an error.

### Feature status

| Duty        | Feature                                                                                        | State                                                                                                                          |
| ----------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| P1-1        | Calendar UI (Kivy; Android build file)                                                         | 🟡 month/week calendar shows real events and pending suggested slots; APK built by GitHub Actions |
| P1-2        | Privacy isolation (auth-only API, PII redaction, private-host-only LLM calls, encrypted index) | ✅ tokens and chat history on the phone and retrieval indexes are encrypted; MySQL data at rest is not, and the API is plain HTTP |
| P1-3        | Username/password auth, bcrypt, JWT                                                            | ✅ logout and password change stay in force after a restart; the app resumes a saved session |
| P1-4        | Timetable ingestion: preview, error isolation, conflict cards, safe re-import, search index    | ✅                                                                                                                             |
| P1-5        | Availability engine ≤ 200 ms                                                                  | ✅ sort-and-sweep, tested                                                                                                      |
| P1-6        | Zero-overlap validator                                                                         | ✅ re-checked at Accept; calendar writes run one at a time per user                                                           |
| P1-7        | Natural-language understanding                                                                 | ✅ the student's indexed timetable is added to the prompt; accuracy on the live model not yet measured |
| P1-8 / P1-9 | Chat buttons · manual fallback                                                                | ✅ server and app code                                                                                                         |
| extra       | Study program at registration (CLC / regular); portal registered-courses table read from a screenshot or pasted text; courses without a schedule filled in by hand | 🟡 regular-program rules and calendar are placeholders |
| P2-1…3, 6  | Few-shot JSON pipeline, PDF/image RAG, date ambiguity, input normalizer                        | ✅                                                                                                                             |
| P2-4        | Task splitting across free gaps; low-priority tasks reported as dropped                        | ✅ an urgent task cannot displace a confirmed event                                                                            |
| P2-5        | Priority queue (`/api/v1/tasks`, `/tasks/schedule`)                                        | ✅                                                                                                                             |
| P2-7        | Abandon pending proposals on a new request                                                     | ✅                                                                                                                             |
| P2-8        | Google / GitHub OAuth                                                                          | 🟡 server and app buttons done, tested with a fake provider; needs real client ids                                             |
| P2-9        | Local notifications                                                                            | 🟡 in-app timer plus a foreground service (not AlarmManager / WorkManager); not tried on a device |
| P2-10…13   | FIFO inference queue, telemetry, AI error log, reminder audit                                  | ✅ telemetry on by default in docker; no GPU load test, no dashboard |
| extra       | University knowledge base (`kb_*` schema, extractor, loader)                                 | 🟡 lecturers, departments, programmes, publications loaded from FIT / Math (docker loads them on first start); courses and Chemistry empty |

### Study programs

| Program | Semesters a year | Courses per semester |
|---|---|---|
| CLC (high quality) | 3 | at least 6 |
| Regular | 2 | 4 |

The student picks one on the registration screen (Google / GitHub accounts start as CLC) and can change it in the side
menu. A timetable preview that does not fit shows a **warning**; saving is never blocked. The regular rules are
placeholders until a regular-program timetable is available.

---

## 5. Configuration reference

| Variable                                                             | Default                                                                   | Purpose                                                                   |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`  | `schedule_admin`, –, `localhost`, `3307`, `university_assistant` | database connection (or give `DATABASE_URL` directly)                   |
| `VLLM_ENDPOINT`                                                    | `http://127.0.0.1:8000/v1/chat/completions`                             | AI engine; **must be a private address** or the call is refused     |
| `LLM_ALLOWED_HOSTS`                                                | empty                                                                     | extra allowed AI hosts/CIDRs (e.g. a VPN range)                           |
| `LLM_TIMEOUT_SECONDS`                                              | `3.0`                                                                   | model timeout before falling back (1 s queue wait + 3 s = 4 s worst case) |
| `APP_ENV`                                                          | empty (development); `production` in docker                             | `production` refuses to start with missing or default secrets           |
| `JWT_SECRET_KEY`                                                   | dev key                                                                   | token signing, ≥ 32 characters; **required outside development**       |
| `ACCESS_TOKEN_EXPIRE_MINUTES`, `REFRESH_TOKEN_EXPIRE_MINUTES`    | `30`, `10080`                                                         | lifetime of access and refresh tokens                                     |
| `DATA_ENCRYPTION_KEY`                                              | dev key                                                                   | encrypts each user's RAG index on disk; changing it makes old indexes unreadable |
| `GOOGLE_CLIENT_ID` / `_SECRET`, `GITHUB_CLIENT_ID` / `_SECRET` | empty                                                                     | Google / GitHub sign-in ([3.7](#37-optional-google--github-sign-in))      |
| `OAUTH_REDIRECT_PORT` (app)                                        | `8765`                                                                  | port of the OAuth redirect URI                                            |
| `INFERENCE_QUEUE_LOGGING`                                          | `0`; `1` in docker                                                      | `1` writes queue timings to `inference_queue_logs`                    |
| `INFERENCE_QUEUE_MAX_WAIT_SECONDS`                                 | `1.0` (0 to 30)                                                         | wait for a busy model before the manual picker opens; longer can break the 4 s target |
| `DB_BIND`, `LLM_BIND`, `FRONTEND_BIND` (docker)                    | `127.0.0.1`                                                             | which interface publishes ports 3307, 8000, 80                          |
| `FE_DEBUG_HTTP` (app)                                              | `0`                                                                     | `1` logs failed requests with secrets and chat text removed             |
| `TELEMETRY_INTERVAL_SECONDS`                                       | `0` (off); `60` in docker                                               | sample RAM/VRAM/queue depth into `telemetry_metric_logs`                |
| `CORS_ORIGINS`                                                     | empty                                                                     | comma-separated browser origins (the native app needs none)               |
| `AI_ERROR_LOG_PATH`, `REMINDER_AUDIT_LOG_PATH`, `RAG_DATA_DIR` | `sourceCode/BE/logs/…`, `data/rag`                                   | runtime files (git-ignored)                                               |
| `ASSISTANT_API_URL` (app)                                          | `http://127.0.0.1:8080`                                                 | backend address used by the app                                           |
| `ASSISTANT_AI_TIMEOUT` (app)                                       | `9`                                                                     | seconds the app waits for the AI before opening the manual picker         |

### Upgrading an existing database

Starting the new backend is enough: it creates missing tables and adds the `user_preferences.study_program` column
(`ensure_schema_compatibility` in `database.py`). Back up first if the data matters.

The same changes exist as SQL in `sourceCode/Database/assistant_deploy/migrations/` for a database user that is not
allowed to change the schema. Run each file **once**, in order; `001` reports `Duplicate column name` when the column is
already there:

```powershell
Get-Content sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql | docker exec -i schedule_db sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE"'
```

```powershell
Get-Content sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql | docker exec -i schedule_db sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE"'
```

A volume created while `init.sql` declared `pending_clarifications` twice also lacks the `kb_*` tables of the knowledge
base; the backend creates them when it loads that data.

### Security notes

- **Keys:** every server needs its own `JWT_SECRET_KEY` and `DATA_ENCRYPTION_KEY`. Session tokens committed long ago
  are still readable in the git history of this public repository; they are harmless only on servers whose keys differ.
  To close this for good the team can enable GitHub secret scanning and push protection, make the repository private,
  or rewrite history with `git filter-repo` (needs a force push, everyone clones again, copies already taken remain).
- **Data at rest:** retrieval indexes, and on the phone the tokens and chat history, are encrypted. MySQL is not:
  use disk encryption on the database host (BitLocker, LUKS).
- **Transport:** the API is plain HTTP. Put it behind an HTTPS reverse proxy before using it outside a trusted network.
- **Images:** a backend image built before `data/rag/` was added to `.dockerignore` contains the retrieval indexes of
  the machine that built it. Do not share such images.

---

## 6. Using the API

The app does all of this for you; the same flow through the API:

```bash
B=http://localhost:8080

# 1. Create an account -> returns an access token
curl -X POST $B/api/v1/auth/register -H "Content-Type: application/json" \
     -d '{"username":"alice","password":"secret123","display_name":"Alice"}'
TOKEN=<access_token from the response>

# 2. Preview a timetable (invalid rows are listed, never dropped silently)
curl -X POST $B/api/v1/ingestion/parse-preview -H "Authorization: Bearer $TOKEN" -F "file=@timetable.csv"

# 3. Check clashes with your calendar, then save
curl -X POST $B/api/v1/ingestion/check-conflicts -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d @rows.json
curl -X POST $B/api/v1/ingestion/commit          -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d @commit.json

# 4. Index a PDF/photo so the assistant knows your schedule
curl -X POST $B/api/v1/assistant/index-file -H "Authorization: Bearer $TOKEN" -F "file=@schedule.pdf"

# 5. Ask in natural language
curl -X POST $B/api/v1/assistant/understand -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
     -d '{"prompt":"xếp 3 tiếng làm đồ án ngày mai, không làm buổi tối"}'
```

Timetable CSV columns: `course_code,title,weekday,start_time,end_time,room,first_date,last_date,kind`
(`kind` = `CLASS` | `EXAM` | `DEADLINE` | `EVENT`; times `HH:MM`, dates `YYYY-MM-DD`, UTF-8). The parser is lenient:
`2026/09/07` and `8:00` are accepted, an unknown or empty `kind` counts as `CLASS`, and a class without a weekday takes
it from `first_date`. When correcting a preview row, `weekday` may list several days (`MON,WED`, `MON-SAT`). A sample is in
[sourceCode/Database/user_data/samples/timetable_sample.csv](sourceCode/Database/user_data/samples/timetable_sample.csv).

| Area      | Endpoints (under `/api/v1`, JWT required except register/login)                                                                       |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Auth      | `POST /auth/register` (optional `study_program`: `CLC` or `DAI_TRA`), `/login`, `/refresh`, `/logout`, `/change-password`, `PATCH /auth/username`, `DELETE /auth/me`, `GET /auth/oauth/{google\|github}/start`, `POST /auth/oauth/{provider}/exchange` |
| Chat      | `POST /assistant/understand` (returns `nlu`, optional `proposal`), `POST /assistant/index-file`                                 |
| Proposals | `GET /proposals` (pending), `POST /proposals/{id}/confirm`, `/reject`, `POST /proposals/manual` (reschedule = `understand` with `reschedule_proposal_id`) |
| Tasks     | `POST/GET /tasks`, `PATCH/DELETE /tasks/{id}`, `POST /tasks/schedule`                                                             |
| Calendar  | `GET /search/events`, `POST /search/free-slots`, `POST /search/academic/ask`, `POST /search/academic/documents`                 |
| Import    | `POST /ingestion/parse-preview`, `/resolve-preview`, `/check-conflicts`, `/commit`                                              |
| Reminders | `PUT /reminders/{event_id}`, `POST /reminders/{event_id}/scheduled`, `/delivered`, `GET /reminders/audit`                       |
| Events    | `POST /events`, `PATCH /events/{id}` (answer carries `reminder` when the alarm changes), `DELETE /events/{id}` (`204`, reminder in `X-Reminder-*` headers) |
| Settings  | `GET` / `POST /user/preferences` (sleep, breaks, block length, `study_program`)                                                      |
| Health    | `GET /health` (process), `GET /health/db` (database)                                                                                |

The always-current list is the Swagger page at `http://<host>:8080/docs`.

---

## 7. Troubleshooting

| Symptom                                               | Fix                                                                                                                   |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `No matching distribution found for kivy_deps…`    | use Python 3.12 or 3.13 on Windows and install from `requirements-endUser.txt` / `requirements-fullStack.txt`     |
| `Communications link failure` / timeout to MySQL    | Docker not running, wrong host IP, or Windows firewall (set the network to *Private* / open 3307)                   |
| `Access denied for user`                            | `DB_USER`/`DB_PASSWORD` differ from `assistant_deploy/.env`; after changing them run `docker compose down -v` |
| `Unknown database`                                  | the schema is `university_assistant`                                                                                |
| Port 3306 in use                                      | expected; MySQL is published on **3307**                                                                        |
| `getaddrinfo failed ('db')`                         | the hostname `db` only works inside Docker; use `localhost:3307` or the host IP                                   |
| vLLM container exits                                  | `docker compose logs llama_engine`: missing/invalid `HF_TOKEN`, no GPU in Docker, or not enough VRAM              |
| Assistant always answers with `fallback_mode: true` | the AI is unreachable, or `VLLM_ENDPOINT` is not a private address (add it to `LLM_ALLOWED_HOSTS`)                |
| Image upload rejected                                 | install Tesseract + Vietnamese data, or upload a text-layer PDF / CSV                                                 |
| App says it cannot connect                            | wrong `ASSISTANT_API_URL`, or the backend is not running                                                            |
| `401 Unauthorized`                                  | missing/expired token; log in again                                                                                   |
| Backend log: `must be set to a non-default secret`  | set `JWT_SECRET_KEY` and `DATA_ENCRYPTION_KEY` (≥ 32 characters) in `assistant_deploy/.env`                       |
| `redirect_uri_mismatch` / `Access blocked`          | the registered redirect URI differs from the one in 3.7, or the Google account is not a *Test user*                  |
| `sign-in is not configured on this server`          | the OAuth variables are empty, or the backend was not restarted                                                       |
| `Unknown column 'study_program'` or a missing table | the database is older than the code: restart the rebuilt backend, or [upgrade by hand](#upgrading-an-existing-database) |
| Another machine cannot reach MySQL or the model      | ports 3307 / 8000 are local by default: set `DB_BIND` / `LLM_BIND` and recreate those containers                     |
| `HMAC key must not be empty`                         | the backend image is older than the code: rebuild it (add `--build` to your `docker compose ... up -d` command)      |
| Need to see why the app's request failed             | start the app with `FE_DEBUG_HTTP=1`; it writes `sourceCode/FE/fe_http_debug.log` without secrets or chat text       |

---

## 8. Repository map

```
AGENTS.md                      architectural contracts (read before changing code)
requirements-fullStack.txt     full-stack dependencies (host and developers)
requirements-endUser.txt       UI-only dependencies (regular users)
docs/                          duties.pdf, Problem_analysis.pdf, architecture.md, guides      -> docs/README.md
scripts/                       check_readmes.py (empty READMEs, broken links, team list)
database/UniInfo/              collected university information (pages + structured rows)   -> database/README.md
sourceCode/                                                                                  -> sourceCode/README.md
  BE/                          FastAPI backend: routers/, services/, models.py, database.py, tests/, tools/
  FE/                          the Kivy app (login, calendar, search, AI chat)                -> sourceCode/FE/README.md
  Database/                    assistant_deploy/ (docker-compose.yml, docker-compose.dev.yml, init.sql, migrations/),
                               user_data/, knowledgebase/
  AI-host/                     notes on the AI/server layer (NLU, RAG, queue, telemetry)
tests/                         system test suite (BE + DB + AI + FE + knowledge base)        -> tests/README.md
```

Locked shared files: `models.py`, `database.py` and `init.sql` change only through an agreed migration. The knowledge-base
tables live in `sourceCode/Database/knowledgebase/search_engine_schema.sql`.

---

## 9. Testing

```powershell
python -m pytest tests -rx                    # system suite: in-memory SQLite, simulated AI, no Docker (2 to 20 min seen)
python -m pytest sourceCode/BE/tests          # module tests: Docker MySQL if reachable, else SQLite (REQUIRE_MYSQL=1 forbids the fallback)
python scripts/check_readmes.py               # empty READMEs, broken links, current team list
python sourceCode/BE/tools/eval_nlu.py        # JSON adherence against the live model (target ≥ 98 %)
```

Run the two suites separately (each has its own `conftest.py`). Last full run (2026-12-02, Windows): `tests/` 987 passed,
25 skipped; `sourceCode/BE/tests` 127 passed on SQLite.

> **Data safety:** the module tests use the MySQL on port 3307 when it is running (each test is rolled back); set
> `TEST_DATABASE_URL=mysql+pymysql://x:x@127.0.0.1:1/x` to force SQLite. For the system suite `TEST_DATABASE_URL`
> **drops and recreates tables**: point it only at a scratch schema.

GitHub Actions only builds the Android APK; no workflow runs the tests yet, so run them before merging.

[tests/README.md](tests/README.md) lists every test and what is not covered. Kivy screens cannot run in automatic tests; try them by hand.

---

## 10. Further reading

[docs/architecture.md](docs/architecture.md) · [docs/UI_design_and_BE_integration.md](docs/UI_design_and_BE_integration.md) ·
[docs/README.md](docs/README.md) (guides 1-6: AI, database, FE↔BE, smoke test, failures, duties) ·
[sourceCode/BE/README.md](sourceCode/BE/README.md) · [sourceCode/Database/README.md](sourceCode/Database/README.md)

---

## 11. Contributing

Follow [AGENTS.md](AGENTS.md): timezone-aware datetimes only, import enums/models from `models.py`, filter every query by
`owner_id` and `deleted_at`, never let the LLM write to `events`, and keep the `# [pic: …]` ownership comments. Run the test
suites before opening a pull request, and never commit `.env` files. Changes made with an AI assistant also follow the
guardrails in section 10 of [AGENTS.md](AGENTS.md) (schema compatibility, active UI classes, security defaults, staging
files by explicit path).

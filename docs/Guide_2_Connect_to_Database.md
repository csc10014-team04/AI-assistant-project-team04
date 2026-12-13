# Guide 2: Connecting to the Database (MySQL)

Who reads this: Database host (runs MySQL), Backend (connects to it), tester (inspects data).
Sibling guides: `Guide_1_Connect_to_AI.md`, `Guide_3_Connect_FE_to_BE.md`.
PowerShell on Windows, repo root unless stated.

---

## 1. How the database is connected

```
 Backend (uvicorn, host)  ──SQL :3307──►  MySQL 8 (Docker container "schedule_db" -> internal port 3306)
```
- Only the **backend** talks to MySQL. The app (FE) never does.
- MySQL runs in Docker on the **host PC** only. Other PCs have no database; their tests use an in-memory SQLite by default.
- All timestamps are stored in **UTC**; the API returns **+07:00**. Tables with soft delete (`courses`, `events`, `tasks`) have `deleted_at`; `proposals` are never deleted.

## 2. Start MySQL (host)

First time only: create the secrets file.
```powershell
cd sourceCode\Database\assistant_deploy
Copy-Item .env.example .env
notepad .env        # set DB_ROOT_PASSWORD, DB_USER, DB_PASSWORD (HF_TOKEN is for the AI, see Guide 1)
```
Start it:
```powershell
docker compose up -d db
docker compose ps       # schedule_db must be running
```
The first start runs `init.sql` and creates all tables. **`init.sql` runs only when the data volume is empty.** To rebuild from scratch (this DELETES all data):
```powershell
docker compose down -v
docker compose up -d db
```
Editing `init.sql` changes nothing in an existing volume. `models.py`, `database.py` and `schema.sql` are locked team contracts; schema changes need the team's agreement.

## 3. How the backend finds the database (`sourceCode/BE/database.py`)

It builds the connection URL in this order:
1. Environment variable `DATABASE_URL` (the `mysql+aiomysql://` driver name is rewritten to `mysql+pymysql://`; `charset=utf8mb4` is added).
2. `sourceCode/BE/.env`, then `sourceCode/Database/assistant_deploy/.env`.
3. Defaults: `DB_USER=schedule_admin`, `DB_PASSWORD=password`, `DB_HOST=localhost`, `DB_PORT=3307`, `DB_NAME=university_assistant`.

Normal case: backend on the host, `assistant_deploy/.env` filled in. Nothing else to set.

Backend on a different PC than MySQL:
```powershell
$env:DATABASE_URL = "mysql+pymysql://<DB_USER>:<DB_PASSWORD>@<HOST_IP>:3307/university_assistant"
```
and open port 3307 on the host firewall for the VPN/LAN profile only. MySQL has no extra protection beyond the password, so never expose 3307 publicly. Never commit passwords; `.env` is git-ignored.

## 4. Verify the connection (host)

```powershell
Test-NetConnection 127.0.0.1 -Port 3307            # TcpTestSucceeded : True
cd sourceCode\BE
python -c "from sqlalchemy import text; from database import engine; print(engine.connect().execute(text('SELECT VERSION()')).scalar())"
```
Expected: `8.0.x`.

List the tables:
```powershell
docker exec -it schedule_db mysql -u<DB_USER> -p university_assistant -e "SHOW TABLES;"
```
Expected: `users, auth_identities, user_preferences, courses, tasks, proposals, events, reminders, ai_error_logs, ...`.

Verify through the running backend (this is the test that matters): a wrong-password login must return **401**, not 500.
```powershell
curl.exe -s -o NUL -w "%{http_code}`n" -X POST http://<HOST_IP>:8080/api/v1/auth/login -H "Content-Type: application/json" -d "{\"username\":\"nobody\",\"password\":\"x\"}"
```
`/health` does **not** touch the database, so a green `/health` proves nothing about MySQL.

Backend test suite (needs MySQL): `cd sourceCode\BE; python -m pytest tests`. The system tests in the repo root (`python -m pytest tests`) use SQLite and need no MySQL. To run them against MySQL on purpose, point `TEST_DATABASE_URL` at a **scratch** schema only: tables are dropped and recreated per test.

## 5. Inspect data (read only)

```powershell
docker exec -it schedule_db mysql -u<DB_USER> -p university_assistant -e "SELECT id,username FROM auth_identities; SELECT id,status,start_time FROM proposals ORDER BY id DESC LIMIT 5; SELECT id,kind,source,title,start_time FROM events ORDER BY id DESC LIMIT 5;"
```
Useful checks after a chat test:
- a new proposal row with `status = PROPOSED` (the AI wrote nothing to `events`);
- after Accept: one `events` row with `kind = TASK`, `source = AI_CREATED`, plus one `reminders` row;
- after a manual pick: `source = MANUAL`;
- AI failures: rows in `ai_error_logs` (`error_type` TIMEOUT / INFRA_CRASH / SCHEMA_VALIDATION / SEMANTIC_FAILURE).

## 6. Rules for code that touches the database
- Always import models and helpers from `models` / `database`; never redefine them.
- Every query on `courses`, `events`, `tasks`, `proposals`, `reminders` filters `owner_id` (anti-IDOR); use `active_events_stmt`, `active_courses_stmt`, `active_tasks_stmt` for soft-deleted tables.
- Convert datetimes with `to_db_utc(dt)` before saving and `from_db_to_vn(dt)` before returning. Naive datetimes raise `ValueError`.
- Times sit on a 15-minute grid (`round_up_to_15m`).

## 7. Database failures we already hit

| Symptom | Real cause | Prevention |
|---|---|---|
| `ConnectionRefusedError ... localhost:3307` (tests or backend) | MySQL container not running on THAT PC | start `db` on the host; other PCs have no MySQL |
| `curl 127.0.0.1:8080/db_test` "Could not connect" | the Docker probe backend is stopped or on another PC | use the real checks in section 4 |
| `/health` OK but login returns 500 | `/health` does not test the database | use the 401 login test |
| Tables missing | `init.sql` did not run (volume not empty) | `docker compose down -v`, then `up -d db` (deletes data) |
| Access denied | `.env` passwords differ from the ones MySQL was first created with | the DB keeps the first passwords; reset the volume or use the original ones |
| Vietnamese shows as `Ã...` in a terminal | console encoding, not data (database is utf8mb4) | use `-Encoding utf8` / a UTF-8 console |

## 8. Checklist
- [ ] `docker compose ps` shows `schedule_db` running
- [ ] `Test-NetConnection 127.0.0.1 -Port 3307` is True
- [ ] `SELECT VERSION()` prints 8.0.x
- [ ] `SHOW TABLES` lists the tables
- [ ] login with a wrong password gives 401 through the backend

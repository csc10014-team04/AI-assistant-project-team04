# Guide 1: Connecting FE and BE to the AI (Llama / vLLM)

Who reads this: AI host (starts the model), Backend (calls the model), Frontend (reacts when the model is slow or down).
Sibling guides: `Guide_2_Connect_to_Database.md`, `Guide_3_Connect_FE_to_BE.md`.
All commands are PowerShell on Windows, from the repo root unless stated. `<HOST_IP>` = the PC that runs Docker and the backend (today `26.211.52.63` on the VPN or `192.168.100.112` on the LAN; pick one).

---

## 1. How the AI is connected

```
 Kivy app (FE)  ──HTTP :8080──►  Backend (uvicorn)  ──HTTP :8000──►  vLLM + Llama 3.1 8B (Docker "llama_engine", GPU)
```

- The **frontend never talks to the AI**. It only calls the backend: `POST /api/v1/assistant/understand`. The backend talks to the model.
- If the model fails, the backend still answers HTTP 200 with `nlu.fallback_mode = true` and a `nlu.fallback_reason`; the app then opens the manual slot picker. A failing model must never produce an HTTP 500.
- The AI never writes to the calendar. It only leads to a `PROPOSED` proposal that the user accepts.
- Only the **host PC** needs Docker and the GPU. Members need nothing for the AI.

---

## 2. Host: start the model

```powershell
cd sourceCode\Database\assistant_deploy
Copy-Item .env.example .env          # first time only; set HF_TOKEN (HuggingFace token that accepted the Llama licence)
docker compose up -d llama_engine
docker logs -f local_llama_inference # wait for "Application startup complete" (first run downloads the model: minutes)
```
Verify it answers:
```powershell
curl.exe -s -m 20 http://127.0.0.1:8000/v1/models
```
The JSON must contain `hugging-quants/Meta-Llama-3.1-8B-Instruct-AWQ-INT4`. If not, the container is still loading or crashed (`docker logs local_llama_inference`).

**Warm the model.** The first request after start can exceed the 3-second limit and fall back. Send one request yourself (section 5) before a demo.

---

## 3. Backend: how it finds and calls the model (`sourceCode/BE/services/nlu.py`)

| Setting | Default | Meaning |
|---|---|---|
| `VLLM_ENDPOINT` | auto-probe `127.0.0.1:8000`, then `:11434`, else `:8000` | Full URL ending in `/v1/chat/completions` |
| `LLM_MODEL` | `hugging-quants/Meta-Llama-3.1-8B-Instruct-AWQ-INT4` | Must equal the id from `/v1/models`, otherwise vLLM answers 404 |
| `LLM_TIMEOUT_SECONDS` | `3.0` | After this the backend returns the rule-based answer |
| `LLM_ALLOWED_HOSTS` | empty | Privacy guard. Loopback, LAN, Docker names and Tailscale are allowed automatically; a VPN address like `26.x.x.x` must be listed here |

Case A, normal: backend and Llama on the same host. Nothing to set.

Case B, backend on a different PC than Llama:
```powershell
$env:VLLM_ENDPOINT     = "http://<HOST_IP>:8000/v1/chat/completions"
$env:LLM_ALLOWED_HOSTS = "<HOST_IP>"
```
Also open port 8000 on the host firewall for the VPN/LAN profile.

Case C, slow or cold model (recommended for demos):
```powershell
$env:LLM_TIMEOUT_SECONDS = "10"
```
Set variables in the **same PowerShell window** that starts uvicorn; they do not carry to other windows. Then start the backend as in Guide 3 (section 3).

---

## 4. Test the AI path without the app (host, in `sourceCode\BE`)

```powershell
$env:LLM_ALLOWED_HOSTS = "127.0.0.1"
python -c "
from datetime import datetime
from database import VN_TZ
import services.nlu as n
print('endpoint:', n.VLLM_ENDPOINT, '| timeout:', n.LLM_TIMEOUT_SECONDS)
r = n.understand_prompt('di livestream 3 tieng vao toi mai', datetime.now(VN_TZ))
print('source:', r.source, '| fallback:', r.fallback_mode, '|', r.fallback_reason)
"
```
- Good: `source: llm | fallback: False | None`.
- Bad: `source: rules | fallback: True | <CATEGORY>: <reason>`. Use the table below.

| `fallback_reason` starts with | Meaning | Fix |
|---|---|---|
| `TIMEOUT` | Llama slower than `LLM_TIMEOUT_SECONDS` | warm the model; set the timeout to 10 |
| `INFRA_CRASH: ConnectError` | nothing listens at `VLLM_ENDPOINT` | start `llama_engine`; fix URL/port; firewall |
| `INFRA_CRASH: ValueError ... non-private endpoint` | privacy guard blocks the address | set `LLM_ALLOWED_HOSTS` |
| `INFRA_CRASH: HTTPStatusError ... 404` | wrong `LLM_MODEL` | copy the id from `/v1/models` |
| `INFRA_CRASH: HTTPStatusError ... 503` | vLLM still loading | wait for "startup complete" |
| `SCHEMA_VALIDATION` / `JSON_PARSE` | invalid JSON twice | report the raw output; adjust prompt/examples |
| `SEMANTIC_FAILURE` | model said `unknown` for a sentence the rules understood | add a few-shot example |

Failures are also appended to `sourceCode\BE\logs\ai_errors.jsonl` **on the PC that runs uvicorn** (not on yours; the file is git-ignored). Read with `Get-Content <path> -Tail 3 -Encoding utf8`. Without `-Encoding utf8`, Vietnamese looks garbled; the file is fine. Lines dated before today with `"slow"`/`"down"` reasons are test fakes, not real failures.

---

## 5. End-to-end AI check through the API (any PC)

```powershell
$base = "http://<HOST_IP>:8080"
try { Invoke-RestMethod -Method Post "$base/api/v1/auth/register" -ContentType "application/json" -Body '{"username":"smoke01","password":"Test12345","display_name":"Smoke","email":"smoke01@example.com"}' | Out-Null } catch {}
$tok = (Invoke-RestMethod -Method Post "$base/api/v1/auth/login" -ContentType "application/json" -Body '{"username":"smoke01","password":"Test12345"}').access_token
$body = [Text.Encoding]::UTF8.GetBytes('{"prompt":"xếp 2 tiếng làm đồ án ngày mai"}')
$r = Invoke-RestMethod -Method Post "$base/api/v1/assistant/understand" -Headers @{Authorization="Bearer $tok"} -ContentType "application/json; charset=utf-8" -Body $body
$r.nlu | Format-List intent, duration_minutes, source, fallback_mode, fallback_reason
```
Garbled text like `Äi livestream` is PowerShell display only (UTF-8 read as Windows-1252).

---

## 6. Frontend rules for AI results

1. The chat calls `api.understand(prompt, ...)`. Read `result["nlu"]`, not top-level fields.
2. Decision order:
   1. `result["proposal"]` present -> show the Accept / Reject / Reschedule card.
   2. `nlu.needs_clarification` -> show `nlu.clarification_question` as a chat message.
   3. `nlu.fallback_mode` and `nlu.intent == "schedule_task"` -> open the manual picker (the "AI busy" heading belongs here only).
   4. otherwise show `message`.
3. Print `nlu.fallback_reason` to the terminal while developing (`[AI FALLBACK] ...`).
4. No proposal and `message` = "Không tìm thấy khung giờ trống..." means the AI worked but the window has no free time (e.g. "this week" late on a Sunday). It is not an AI failure.
5. A schedule sentence with no duration returns a question ("how long?") by design.

---

## 7. AI failures we already hit

| Symptom | Real cause | Prevention |
|---|---|---|
| Orange "Trợ lý AI đang bận" although the model is up | heading was hard-coded in the picker | heading depends on `fallback_mode` |
| `source: rules, fallback: True` | timeout, blocked host, wrong model name, or engine down | read `fallback_reason` (table in section 4) |
| `ai_errors.jsonl` shows only 2026-11-05 test lines | opened the log on a different PC | read it on the uvicorn PC, or use `fallback_reason` from the API |
| `Could not connect` to `127.0.0.1:8000` | `llama_engine` not running on that PC (only the host runs it) | run the check on the host |
| "refusing to send schedule data to non-private endpoint" | privacy guard vs VPN address | `LLM_ALLOWED_HOSTS` |

## 8. Checklist

- [ ] `docker compose up -d llama_engine` and "startup complete" in its log
- [ ] `/v1/models` returns the Llama id
- [ ] section 4 prints `source: llm`
- [ ] backend started from the same window as the env vars
- [ ] section 5 returns `fallback_mode: False`

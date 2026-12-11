# Guide 4: Smoke Test (no app needed)

A copy-paste PowerShell test that proves **Backend + Database + AI** work together, from **any PC** that can reach the host. Run it after every restart and before every demo.
Sibling guides: `Guide_1_Connect_to_AI.md`, `Guide_2_Connect_to_Database.md`, `Guide_3_Connect_FE_to_BE.md`, `Guide_5_Failures_and_Fixes.md`.

What it covers: register -> log in -> send a sentence -> receive a proposal -> accept it -> reschedule -> reject -> manual pick. It creates a test account `smoke01` and a few test events; delete them afterwards if you care (section 7).

Before you start:
- the host runs MySQL, Llama (optional) and the real backend on `0.0.0.0:8080` (Guide 3, section 2);
- `Test-NetConnection <HOST_IP> -Port 8080` is True from the PC you test on.

`<HOST_IP>` = the host (today `26.211.52.63` on the VPN or `192.168.100.112` on the LAN).

---

## 1. Set up the session

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8      # so Vietnamese prints correctly
$base = "http://<HOST_IP>:8080"
function Post($path, $obj, $h = @{}) {
    $bytes = [Text.Encoding]::UTF8.GetBytes(($obj | ConvertTo-Json -Depth 5))
    Invoke-RestMethod -Method Post "$base$path" -Headers $h -ContentType "application/json; charset=utf-8" -Body $bytes
}
```
Step 0, reachability:
```powershell
Invoke-RestMethod "$base/health"        # status : ok
```
If this fails, stop: it is a network or backend-start problem (Guide 3, sections 2 and 3).

## 2. Register and log in

```powershell
try { Post "/api/v1/auth/register" @{username="smoke01"; password="Test12345"; display_name="Smoke"; email="smoke01@example.com"} | Out-Null; "registered" } catch { "already registered (fine)" }
$login = Post "/api/v1/auth/login" @{username="smoke01"; password="Test12345"}
$h = @{Authorization = "Bearer $($login.access_token)"}
$login.user_id
```
Expect a user id. Also prove the database is really connected: a wrong password must be **401**, never 500.
```powershell
try { Post "/api/v1/auth/login" @{username="smoke01"; password="wrong"} } catch { $_.Exception.Response.StatusCode.value__ }    # 401
```

## 3. Send a sentence to the AI

```powershell
$r = Post "/api/v1/assistant/understand" @{prompt="xếp 2 tiếng làm đồ án ngày mai"} $h
$r.nlu | Format-List intent, title, duration_minutes, window_start, source, fallback_mode, fallback_reason, needs_clarification
$r.proposal | Format-List id, task_title, start_time, end_time, status, rationale
$r.message
```
Read the result:

| You see | Meaning | Next |
|---|---|---|
| `source: llm`, `fallback_mode: False`, proposal `status: PROPOSED` | **everything works** | go on to section 4 |
| `source: rules`, `fallback_mode: True`, `proposal` empty | the AI path failed; the app would open the manual picker | read `fallback_reason` and use the table in Guide 1, section 4; you can still do section 8 |
| `fallback_mode: False` but `proposal` empty and `message` = "Không tìm thấy khung giờ trống..." | AI worked, no free time in that window | use another date, e.g. `ngày kia` |
| `needs_clarification: True` | no duration or a vague date; the server asks a question instead of guessing | answer with a complete sentence |

Check the proposal values: `duration` must be 120 minutes (`end_time - start_time`), the offset must be `+07:00`, and the minutes must be `:00`, `:15`, `:30` or `:45`.

## 4. Accept the proposal

```powershell
$c = Post "/api/v1/proposals/$($r.proposal.id)/confirm" @{} $h
$c.proposal.status                  # CONFIRMED
$c.events  | Format-Table event_id, title, start_time, end_time
$c.reminders | Format-Table event_id, offset_minutes, fire_at
```
Expect one event with the same time as the proposal and a reminder 30 minutes before. `fire_at` is the time the phone schedules its local alarm.

Accepting twice must fail (no duplicate events):
```powershell
try { Post "/api/v1/proposals/$($r.proposal.id)/confirm" @{} $h } catch { $_.Exception.Response.StatusCode.value__ }   # 409
```

## 5. Reschedule

```powershell
$r1 = Post "/api/v1/assistant/understand" @{prompt="xếp 2 tiếng học bài ngày mai"} $h
$r2 = Post "/api/v1/assistant/understand" @{prompt="dời sang buổi tối"; reschedule_proposal_id=$r1.proposal.id} $h
$r2.proposal | Format-List id, parent_id, start_time, status
```
Expect `parent_id` equal to `$r1.proposal.id`, a different start time (evening, 18:00 or later), and `$r2.abandoned_proposals` = 0. The old proposal is now `RESCHEDULED`.
This step needs the AI (`source: llm`); with the AI down the reschedule is not understood.

## 6. Reject

```powershell
$rej = Post "/api/v1/proposals/$($r2.proposal.id)/reject" @{} $h
$rej.status                         # REJECTED
```
Nothing is written to the calendar for a rejected proposal.

## 7. Verify in the database (host) and clean up

```powershell
docker exec -it schedule_db mysql -u<DB_USER> -p university_assistant -e "SELECT id,status,parent_id,start_time FROM proposals ORDER BY id DESC LIMIT 5; SELECT id,kind,source,title,start_time FROM events ORDER BY id DESC LIMIT 3;"
```
Expect: the accepted event with `kind=TASK`, `source=AI_CREATED`; proposals with statuses CONFIRMED, RESCHEDULED, REJECTED (times are in UTC here, 7 hours behind the API).
Cleanup (optional, host): soft-delete is the project rule, so just leave the smoke account, or reset a dev database with `docker compose down -v` (deletes ALL data).

## 8. Manual picker (works even with the AI down)

```powershell
$from = (Get-Date).AddDays(2).Date.AddHours(9)                       # 09:00 local, 2 days ahead
$body = @{title="đi livestream"; duration_minutes=180; slot_start=$from.ToString("yyyy-MM-ddTHH:mm:00+07:00"); slot_end=$from.AddHours(14).ToString("yyyy-MM-ddTHH:mm:00+07:00")}
$m = Post "/api/v1/proposals/manual" $body $h
$m.events | Format-Table title, start_time, end_time
```
Expect ONE event of exactly 3 hours starting at 09:00 (not 14 hours). Two negative checks:
```powershell
# a gap shorter than the task -> 422
$short = $body.Clone(); $short.slot_end = $from.AddHours(1).ToString("yyyy-MM-ddTHH:mm:00+07:00")
try { Post "/api/v1/proposals/manual" $short $h } catch { $_.Exception.Response.StatusCode.value__ }
# the same time again overlaps the first -> 409
try { Post "/api/v1/proposals/manual" $body $h } catch { $_.Exception.Response.StatusCode.value__ }
```

## 9. Free slots (what the picker shows)

```powershell
$tomorrow = (Get-Date).AddDays(1).Date
$f = Post "/api/v1/search/free-slots" @{window_start=$tomorrow.ToString("yyyy-MM-ddT00:00:00"); window_end=$tomorrow.ToString("yyyy-MM-ddT23:59:00"); duration_minutes=60} $h
$f.total; $f.available_slots | Format-Table start_time, end_time, duration_minutes
```
Expect gaps between your events, inside the sleep window set in `user_preferences` (default shows roughly 06:30 to 23:30).

---

## 10. Pass / fail summary

| Step | Pass | If it fails |
|---|---|---|
| 1 `/health` | `ok` | Guide 3 sections 2-3 |
| 2 login | user id; wrong password gives 401 | 500 = MySQL (Guide 2); connection error = network |
| 3 understand | `source: llm` and a proposal | `fallback_reason` (Guide 1) |
| 4 confirm | event + reminder; second confirm 409 | 409 on the first = the time clashes with an existing event; send another date |
| 5 reschedule | child proposal in the evening | needs the AI |
| 6 reject | `REJECTED` | - |
| 7 database | rows match | Guide 2 |
| 8 manual | 3-hour event; 422 and 409 negatives | check times include `+07:00` |
| 9 free slots | gaps listed | window must be later than now |

Paste this result block into the team chat when reporting: the step number, the exact error text, and `fallback_reason` if present. The common failures and fixes are in `Guide_5_Failures_and_Fixes.md`.

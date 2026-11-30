"""
FILE: service/main.py
Background Android Service — fires reminder notifications even when the main app is closed.

Architecture:
  - Main app writes pending alarms to `alarm_queue.json` in app's private files dir.
  - This service runs in a loop every CHECK_INTERVAL seconds, reads the queue,
    and fires Android system notifications for any alarm whose fire_at_epoch has passed.
  - p4a registers this as a foreground service (see buildozer.spec) so Android 8+
    does not kill it during battery optimization.

Queue file format (alarm_queue.json):
  [
    {
      "event_id": 42,
      "fire_at_epoch": 1234567890.0,   # Unix timestamp (seconds, float)
      "title": "Giải tích 2",
      "message": "Giải tích 2 - upcoming event reminder"
    },
    ...
  ]
"""

import os
import json
import time
import threading
from datetime import datetime, timezone, timedelta

VN_TZ = timezone(timedelta(hours=7))
CHECK_INTERVAL = 10          # giây giữa 2 lần đọc queue
CHANNEL_ID = "university_assistant_reminders"


# ---------------------------------------------------------------------------
# Shared helper: tìm đường dẫn queue file dùng được trong cả app lẫn service
# ---------------------------------------------------------------------------

def _get_queue_path() -> str:
    try:
        from jnius import autoclass  # type: ignore
        # Thử lấy context từ service trước, rồi mới từ activity
        try:
            PythonService = autoclass("org.kivy.android.PythonService")
            ctx = PythonService.mService
        except Exception:
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            ctx = PythonActivity.mActivity
        if ctx is not None:
            return os.path.join(ctx.getFilesDir().getAbsolutePath(), "alarm_queue.json")
    except Exception:
        pass
    # Fallback: dùng thư mục hiện tại của p4a (thường là /data/.../files/app)
    return os.path.join(os.path.dirname(os.getcwd()), "alarm_queue.json")


def _load_queue() -> list[dict]:
    path = _get_queue_path()
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
        return []


def _save_queue(alarms: list[dict]) -> None:
    path = _get_queue_path()
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(alarms, f)
    except Exception as exc:
        print(f"[SERVICE] _save_queue failed: {exc}")


# ---------------------------------------------------------------------------
# Gửi system notification qua Android NotificationManager
# ---------------------------------------------------------------------------

def _send_notification(title: str, message: str, notif_id: int) -> None:
    try:
        from jnius import autoclass  # type: ignore

        PythonService = autoclass("org.kivy.android.PythonService")
        service_ctx = PythonService.mService
        if service_ctx is None:
            print("[SERVICE] PythonService.mService is None — cannot send notification")
            return

        Context = autoclass("android.content.Context")
        NotificationManager = autoclass("android.app.NotificationManager")
        NotificationChannel = autoclass("android.app.NotificationChannel")
        NotificationBuilder = autoclass("android.app.Notification$Builder")
        Intent = autoclass("android.content.Intent")
        PendingIntent = autoclass("android.app.PendingIntent")

        nm = service_ctx.getSystemService(Context.NOTIFICATION_SERVICE)

        # Tạo channel (idempotent)
        channel = NotificationChannel(
            CHANNEL_ID,
            "Event Reminders",
            NotificationManager.IMPORTANCE_HIGH,
        )
        channel.enableLights(True)
        channel.enableVibration(True)
        nm.createNotificationChannel(channel)

        # Build notification
        builder = NotificationBuilder(service_ctx, CHANNEL_ID)
        builder.setSmallIcon(service_ctx.getApplicationInfo().icon)
        builder.setContentTitle(str(title))
        builder.setContentText(str(message))
        builder.setAutoCancel(True)

        # PendingIntent mở lại app khi bấm vào notification
        pkg = service_ctx.getPackageName()
        launch_intent = service_ctx.getPackageManager().getLaunchIntentForPackage(pkg)
        if launch_intent is not None:
            launch_intent.addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP)
            pi = PendingIntent.getActivity(
                service_ctx,
                notif_id,
                launch_intent,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE,
            )
            builder.setContentIntent(pi)

        nm.notify(notif_id, builder.build())
        print(f"[SERVICE] Notification sent — id={notif_id} title={title!r}")
    except Exception as exc:
        print(f"[SERVICE] _send_notification failed: {exc}")


# ---------------------------------------------------------------------------
# Fire một alarm cụ thể và xóa khỏi queue
# ---------------------------------------------------------------------------

def _fire_alarm(alarm: dict) -> None:
    event_id = alarm.get("event_id", 0)
    title = alarm.get("title", "Event Reminder")
    message = alarm.get("message", "Upcoming event")
    notif_id = int(event_id) & 0x7FFF  # giữ trong phạm vi int Android

    _send_notification(title, message, notif_id)

    # Xóa alarm đã fire khỏi queue
    queue = _load_queue()
    queue = [a for a in queue if a.get("event_id") != event_id]
    _save_queue(queue)


# ---------------------------------------------------------------------------
# Main loop của service
# ---------------------------------------------------------------------------

def _run_loop() -> None:
    print("[SERVICE] University Life Assistant reminder service started")
    # Cho app thời gian khởi động trước khi bắt đầu poll
    time.sleep(3)

    while True:
        try:
            now_epoch = datetime.now(VN_TZ).timestamp()
            queue = _load_queue()
            for alarm in list(queue):
                fire_at = alarm.get("fire_at_epoch")
                if isinstance(fire_at, (int, float)) and fire_at <= now_epoch:
                    # Fire trong thread riêng để không block loop
                    threading.Thread(
                        target=_fire_alarm, args=(alarm,), daemon=True
                    ).start()
        except Exception as exc:
            print(f"[SERVICE] Loop error: {exc}")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    _run_loop()

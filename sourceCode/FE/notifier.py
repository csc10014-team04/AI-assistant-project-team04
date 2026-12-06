"""
FILE: notifier.py (duty P2-9: local notifications before flagged events)

The server never pushes notifications. After Accept / manual pick it returns, for each event, a reminder with
`fire_at` (ISO 8601, +07:00). This module turns those into local alarms on the phone and reports back:
  1. schedule(): arm a timer for fire_at and POST /reminders/{event_id}/scheduled   (audit trail P2-13)
  2. when the timer fires: show a notification and POST /reminders/{event_id}/delivered
  3. cancel(): called when an event is rescheduled or deleted, so the old alarm never fires.

Pure Python with injected dependencies (reporter, notify function, timer factory, clock), so it is unit-tested
without a phone. On a real phone the default notify function uses `plyer` when present. A timer only lives as long
as the app process; for alarms that must survive the app being killed use Android's AlarmManager
(`android_alarm()` below, requires pyjnius inside a python-for-android build and was NOT run on a device here).
"""
import os
import json
from datetime import datetime, timedelta, timezone

import alarm_queue

try:
    from kivy.uix.modalview import ModalView
    from kivy.metrics import dp
    from kivymd.uix.boxlayout import MDBoxLayout
    from kivymd.uix.label import MDLabel
    from kivymd.uix.button import MDButton, MDButtonText
    from kivy.clock import Clock
    _KIVY_AVAILABLE = True
except ImportError:
    _KIVY_AVAILABLE = False
    ModalView = object  # type: ignore[misc, assignment]
    dp = lambda value: value  # type: ignore[misc, assignment]  # noqa: E731
    MDBoxLayout = MDLabel = MDButton = MDButtonText = Clock = None  # type: ignore[assignment]

VN_TZ = timezone(timedelta(hours=7))
LATE_GRACE = timedelta(minutes=5)  # a reminder this much overdue is still shown (app was just opened)

# Cấu hình thời gian báo lại (Snooze interval) mặc định là 5 phút
DEFAULT_SNOOZE_MINUTES = 5
current_snooze_minutes = DEFAULT_SNOOZE_MINUTES


def get_snooze_interval() -> int:
    """Lấy số phút báo lại hiện tại (mặc định 5 phút hoặc cấu hình từ Sidebar)."""
    return current_snooze_minutes


def set_snooze_interval(minutes: int) -> None:
    """Cập nhật số phút báo lại từ Sidebar (chỉ nhận số nguyên dương >= 1)."""
    global current_snooze_minutes
    current_snooze_minutes = max(1, int(minutes))


class DeviceNotificationModal(ModalView):
    """
    Thông báo từ hệ thống của thiết bị hiện ra khi thời gian của sự kiện quan trọng đến.
    Nội dung: "({Địa điểm}) - {tên sự kiện}: Lúc {Start_time}"
    Hai nút:
      - "Xác nhận": ngừng thông báo, đã nhận được thông báo.
      - "Báo lại": báo lại sau số phút cấu hình (mặc định 5 phút).
    Tự động: Nếu không bấm trong vòng 1 phút (60s), mặc định kích hoạt nút "Báo lại".
    """
    def __init__(self, event_id, title, room="", start_time_str="", offset_minutes=30, on_confirm=None, on_snooze=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.88, None)
        self.height = dp(240)
        self.auto_dismiss = False

        self.event_id = event_id
        self.title = title
        self.room = room
        self.start_time_str = start_time_str
        self.offset_minutes = offset_minutes
        self.on_confirm = on_confirm
        self.on_snooze = on_snooze

        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(18),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)]
        )

        # Tiêu đề thông báo
        layout.add_widget(MDLabel(
            text="EVENT REMINDER",
            bold=True,
            font_style="Title",
            role="medium",
            theme_text_color="Primary",
            halign="center",
            adaptive_height=True
        ))

        # Định dạng nội dung hiển thị: nếu có giờ cụ thể thì hiện giờ, ngược lại hiển thị số phút báo trước
        room_clean = str(room).strip() if (room and str(room).strip() and str(room).lower() not in ("none", "null")) else ""
        if start_time_str and str(start_time_str).strip():
            if room_clean:
                msg_text = f"({room_clean}) - {title}: {start_time_str}"
            else:
                msg_text = f"{title}: {start_time_str}"
        else:
            mins = offset_minutes if offset_minutes is not None else 30
            if room_clean:
                msg_text = f"({room_clean}) - {title} starts in {mins} mins"
            else:
                msg_text = f"{title} starts in {mins} mins"

        self.lbl_msg = MDLabel(
            text=msg_text,
            font_style="Body",
            role="large",
            bold=True,
            theme_text_color="Primary",
            halign="center",
            adaptive_height=True
        )
        layout.add_widget(self.lbl_msg)

        # Nhãn đếm ngược tự động báo lại sau 60 giây
        self.remaining_seconds = 60
        self.lbl_timer = MDLabel(
            text=f"Auto-snooze in: {self.remaining_seconds}s",
            font_style="Label",
            role="small",
            theme_text_color="Hint",
            halign="center",
            adaptive_height=True
        )
        layout.add_widget(self.lbl_timer)

        # 2 nút hệ thống: Xác nhận và Báo lại
        btn_box = MDBoxLayout(orientation='horizontal', spacing=dp(10), size_hint_y=None, height=dp(42))
        btn_confirm = MDButton(
            MDButtonText(text="Confirm", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            size_hint_x=0.5,
            on_release=self.confirm_action
        )
        btn_snooze = MDButton(
            MDButtonText(text="Snooze"),
            style="outlined",
            size_hint_x=0.5,
            on_release=self.snooze_action
        )
        btn_box.add_widget(btn_confirm)
        btn_box.add_widget(btn_snooze)
        layout.add_widget(btn_box)

        self.add_widget(layout)

        # Bộ đếm 1 giây cập nhật nhãn đếm ngược; nếu quá 60s tự động bấm Báo lại
        self._countdown_event = Clock.schedule_interval(self._tick, 1.0)

    def _tick(self, dt):
        self.remaining_seconds -= 1
        if self.remaining_seconds <= 0:
            if self._countdown_event:
                self._countdown_event.cancel()
                self._countdown_event = None
            self.snooze_action(None)
        else:
            self.lbl_timer.text = f"Auto-snooze in: {self.remaining_seconds}s"

    def confirm_action(self, instance=None):
        if self._countdown_event:
            self._countdown_event.cancel()
            self._countdown_event = None
        self.dismiss()
        if self.on_confirm:
            self.on_confirm(self.event_id)

    def snooze_action(self, instance=None):
        if self._countdown_event:
            self._countdown_event.cancel()
            self._countdown_event = None
        self.dismiss()
        if self.on_snooze:
            self.on_snooze(self.event_id, self.title, self.room, self.start_time_str)


def _default_timer(delay_seconds, callback):
    try:
        from kivy.clock import Clock  # inside the app: run on the UI thread

        return Clock.schedule_once(lambda dt: callback(), delay_seconds)
    except Exception:
        import threading

        t = threading.Timer(delay_seconds, callback)
        t.daemon = True
        t.start()
        return t


def format_notification_message(
    title: str,
    room: str = "",
    start_time_str: str = "",
    offset_minutes: int | None = 30,
) -> str:
    """
    Tạo nội dung thông báo đầy đủ nhiều dòng (hiển thị trực tiếp trên thanh thông báo
    Android kể cả khi app đang đóng/chạy ngầm, không cần bấm vào app mới xem được).
    """
    mins = offset_minutes if offset_minutes is not None else 30
    parts = [f"Starts in {mins} mins" if mins > 0 else "Starting now!"]
    if start_time_str and str(start_time_str).strip():
        parts.append(f"Time: {str(start_time_str).strip()}")
    if room and str(room).strip() and str(room).strip().lower() not in ("none", "null"):
        parts.append(f"Location: {str(room).strip()}")
    return "\n".join(parts)


def _android_notify(title: str, message: str, event_id: int | None = None) -> bool:
    """
    Gửi system notification qua Android NotificationManager + NotificationChannel (API 26+).
    Dùng jnius trực tiếp + BigTextStyle để hiển thị đầy đủ nhiều dòng ngay trên khay thông báo
    và màn hình khóa (kể cả khi app chạy ngầm).
    Trả về True nếu thành công.
    """
    try:
        from jnius import autoclass  # type: ignore

        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        activity = PythonActivity.mActivity
        if activity is None:
            return False

        Context = autoclass("android.content.Context")
        Notification = autoclass("android.app.Notification")
        NotificationManager = autoclass("android.app.NotificationManager")
        NotificationChannel = autoclass("android.app.NotificationChannel")
        NotificationBuilder = autoclass("android.app.Notification$Builder")
        BigTextStyle = autoclass("android.app.Notification$BigTextStyle")

        CHANNEL_ID = "university_assistant_reminders"
        CHANNEL_NAME = "Event Reminders"

        nm = activity.getSystemService(Context.NOTIFICATION_SERVICE)

        # Tạo notification channel (bắt buộc từ API 26+, idempotent nếu đã tồn tại)
        channel = NotificationChannel(
            CHANNEL_ID,
            CHANNEL_NAME,
            NotificationManager.IMPORTANCE_HIGH,
        )
        channel.enableLights(True)
        channel.enableVibration(True)
        channel.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC)
        nm.createNotificationChannel(channel)

        full_msg = str(message)
        summary_msg = full_msg.replace("\n", " • ")

        # Build notification kèm BigTextStyle để không bị cắt mất nội dung chi tiết
        builder = NotificationBuilder(activity, CHANNEL_ID)
        builder.setSmallIcon(activity.getApplicationInfo().icon)
        builder.setContentTitle(str(title))
        builder.setContentText(summary_msg)
        builder.setStyle(BigTextStyle().setBigContentTitle(str(title)).bigText(full_msg))
        builder.setVisibility(Notification.VISIBILITY_PUBLIC)
        builder.setAutoCancel(True)

        notif_id = alarm_queue.notification_id_for(event_id)

        # Tạo PendingIntent mở lại app khi bấm vào notification
        Intent = autoclass("android.content.Intent")
        PendingIntent = autoclass("android.app.PendingIntent")
        launch_intent = activity.getPackageManager().getLaunchIntentForPackage(
            activity.getPackageName()
        )
        if launch_intent is not None:
            launch_intent.addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP)
            pi = PendingIntent.getActivity(
                activity,
                notif_id,
                launch_intent,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE,
            )
            builder.setContentIntent(pi)

        nm.notify(notif_id, builder.build())
        return True
    except Exception as exc:
        print(f"[REMINDER] _android_notify failed: {exc}")
        return False


def _default_notify(title: str, message: str, event_id: int | None = None) -> None:
    """
    Gửi system notification: thử Android native trước, fallback sang plyer, cuối cùng print.
    """
    from kivy.utils import platform
    if platform == "android":
        if _android_notify(title, message, event_id=event_id):
            return
    # Fallback: plyer (desktop hoặc khi jnius không có)
    try:
        from plyer import notification
        notification.notify(title=title, message=message, app_name="University Life Assistant", timeout=10)
    except Exception:
        print(f"[REMINDER] {title}: {message}")  # desktop / no plyer: show in terminal


class ReminderScheduler:
    def __init__(self, reporter=None, notify=_default_notify, timer=_default_timer, now=None):
        """reporter needs report_reminder_scheduled(event_id) and report_reminder_delivered(event_id)."""
        self.reporter = reporter
        self.notify = notify
        self.timer = timer
        self.now = now or (lambda: datetime.now(VN_TZ))
        self._armed: dict[int, object] = {}
        self._fire_epochs: dict[int, float] = {}
        self._delivered_reported: set[int] = set()

    def schedule(
        self,
        event_id: int,
        fire_at: str,
        title: str,
        room: str = "",
        start_time_str: str = "",
        offset_minutes: int = 30,
        report_scheduled: bool = True,
    ) -> bool:
        """arm an alarm; replaces an older alarm of the same event. False when it is too late to matter."""
        self.cancel(event_id)
        self._delivered_reported.discard(event_id)
        when = datetime.fromisoformat(fire_at)
        if when.tzinfo is None:
            when = when.replace(tzinfo=VN_TZ)
        delay = (when - self.now()).total_seconds()
        if delay < -LATE_GRACE.total_seconds():
            return False  # long gone; do not wake the user for the past
        self._fire_epochs[event_id] = when.timestamp()
        self._armed[event_id] = self.timer(max(delay, 0), lambda: self._fire(event_id, title, room, start_time_str, offset_minutes))
        # Trên Android: đăng ký thêm báo thức native qua AlarmManager để vẫn nhắc đầy đủ khi app bị đóng
        if delay > 0:
            android_alarm(
                event_id,
                int(when.timestamp() * 1000),
                title,
                room=room,
                start_time_str=start_time_str,
                offset_minutes=offset_minutes,
            )
        if report_scheduled and self.reporter and self._is_valid_event_id(event_id):
            try:
                self.reporter.report_reminder_scheduled(int(event_id))
            except Exception:
                pass
        return True

    @staticmethod
    def _is_valid_event_id(event_id) -> bool:
        try:
            return not isinstance(event_id, bool) and int(event_id) > 0
        except (TypeError, ValueError):
            return False

    def schedule_snooze(self, event_id: int, title: str, room: str = "", start_time_str: str = "", snooze_minutes: int | None = None) -> None:
        """Lên lịch báo lại sau số phút cấu hình."""
        mins = snooze_minutes if snooze_minutes is not None else get_snooze_interval()
        delay_seconds = mins * 60
        self.cancel(event_id)
        self._delivered_reported.discard(event_id)
        self._fire_epochs[event_id] = int((self.now().timestamp() + delay_seconds) * 1000) / 1000.0
        self._armed[event_id] = self.timer(delay_seconds, lambda: self._fire(event_id, title, room, start_time_str, offset_minutes=mins))
        # Trên Android: đăng ký thêm báo thức snooze với AlarmManager
        fire_epoch_ms = int((self.now().timestamp() + delay_seconds) * 1000)
        android_alarm(
            event_id,
            fire_epoch_ms,
            title,
            room=room,
            start_time_str=start_time_str,
            offset_minutes=mins,
        )

    @staticmethod
    def _format_start_time(raw_start: str | None) -> str:
        if not raw_start:
            return ""
        try:
            dt = datetime.fromisoformat(str(raw_start).replace("Z", "+00:00"))
            if dt.tzinfo is not None:
                dt = dt.astimezone(VN_TZ)
            return dt.strftime("%H:%M (%d/%m)")
        except Exception:
            return ""

    def schedule_from_confirm(self, response: dict) -> int:
        """feed the body of POST /proposals/{id}/confirm or /proposals/manual; returns how many alarms were armed."""
        events_by_id = {e["event_id"]: e for e in response.get("events", []) if "event_id" in e}
        armed = 0
        for r in response.get("reminders", []):
            ev = events_by_id.get(r["event_id"], {})
            armed += self.schedule(
                r["event_id"],
                r["fire_at"],
                ev.get("title", "Event"),
                room=ev.get("room") or "",
                start_time_str=self._format_start_time(ev.get("start_time")),
                offset_minutes=r.get("offset_minutes", 30),
            )
        return armed

    def cancel(self, event_id: int) -> bool:
        handle = self._armed.pop(event_id, None)
        # Hủy báo thức native trên Android (nếu có) song song với timer trong app
        android_cancelled = cancel_android_alarm(event_id)
        if handle is None:
            return android_cancelled
        if hasattr(handle, "cancel"):
            handle.cancel()
        return True

    def cancel_all(self) -> int:
        """cancel every armed alarm (used on logout or full refresh)."""
        count = 0
        for eid in list(self._armed):
            if self.cancel(eid):
                count += 1
        self._delivered_reported.clear()
        return count

    def sync_from_backend(self, api_client, store_events: list[dict] | None = None) -> None:
        """fetch upcoming reminders from backend and arm local timers without redundant audit writes."""
        if not api_client or not getattr(api_client, "access_token", None):
            return
        events_snapshot = list(store_events) if store_events is not None else None
        already_shown = set(self.report_service_deliveries())

        def _on_ok(req, res):
            rows = res if isinstance(res, list) else []
            ev_list = events_snapshot
            if ev_list is None:
                try:
                    from event_store import store as _store
                    ev_list = list(_store.events)
                except Exception:
                    ev_list = []
            ev_map = {e.get("id"): e for e in ev_list if isinstance(e, dict) and e.get("id") is not None}
            self.cancel_all()
            for r in rows:
                if not isinstance(r, dict) or r.get("delivered_at") is not None:
                    continue
                eid = r.get("event_id")
                fire_at = r.get("fire_at")
                if eid is None or not fire_at:
                    continue
                if any(eid == shown_id and abs(datetime.fromisoformat(fire_at).timestamp() - shown) < 1
                       for shown_id, shown in already_shown):
                    continue
                ev = ev_map.get(eid, {})
                self.schedule(
                    eid,
                    fire_at,
                    ev.get("title") or "Event",
                    room=ev.get("room") or "",
                    start_time_str=self._format_start_time(ev.get("start_time")),
                    offset_minutes=r.get("offset_minutes", 30),
                    report_scheduled=(r.get("scheduled_on_device_at") is None),
                )

        try:
            api_client.get_reminders(on_success=_on_ok)
        except Exception:
            pass

    def pending(self) -> list[int]:
        return sorted(self._armed)

    def _fire(self, event_id: int, title: str, room: str, start_time_str: str, offset_minutes: int) -> None:
        self._armed.pop(event_id, None)
        notif_title = f"Upcoming: {title}"
        msg_text = format_notification_message(
            title=title,
            room=room,
            start_time_str=start_time_str,
            offset_minutes=offset_minutes,
        )

        shown_by_service = self._take_over_from_service(event_id)
        # Báo thông báo hệ thống với đầy đủ thông tin (tiêu đề, giờ, phòng, thời gian còn lại)
        if not shown_by_service:
            if self.notify is _default_notify:
                _default_notify(notif_title, msg_text, event_id=event_id)
            else:
                self.notify(notif_title, msg_text)

        # Báo cáo việc đã chuyển giao thông báo tới người dùng (delivery audit)
        # (an alarm the service showed is reported with its real time by report_service_deliveries)
        if not shown_by_service and self.reporter and event_id not in self._delivered_reported and self._is_valid_event_id(event_id):
            self._delivered_reported.add(event_id)
            try:
                self.reporter.report_reminder_delivered(int(event_id))
            except Exception:
                pass

        # Mở popup thông báo trực quan trên giao diện ứng dụng (với 2 nút Xác nhận và Báo lại)
        if _KIVY_AVAILABLE and Clock is not None:
            try:
                from kivymd.app import MDApp
                if MDApp.get_running_app() is not None:
                    Clock.schedule_once(lambda dt: DeviceNotificationModal(
                        event_id=event_id,
                        title=title,
                        room=room,
                        start_time_str=start_time_str,
                        offset_minutes=offset_minutes,
                        on_confirm=self._on_confirmed,
                        on_snooze=self._on_snoozed,
                    ).open(), 0)
            except Exception:
                pass

    def _take_over_from_service(self, event_id: int) -> bool:
        """
        the app is firing: take the alarm off the service's queue so it is not shown twice.
        True when the service has already shown it.
        """
        queue = _device_queue()
        fire_epoch = self._fire_epochs.get(event_id)
        if queue is None or fire_epoch is None:
            return False
        try:
            alarm_queue.remove(queue, event_id)
            return alarm_queue.was_delivered(queue, event_id, fire_epoch)
        except Exception as exc:
            print(f"[REMINDER] cannot read the alarm queue: {exc}")
            return False

    def report_service_deliveries(self) -> list[tuple[int, float]]:
        """
        tell the backend about reminders the background service showed while the app was closed. A record is kept
        until the server answers. Returns the (event_id, fire_at_epoch) pairs found.
        """
        queue = _device_queue()
        if queue is None or self.reporter is None:
            return []
        found = []
        for item in alarm_queue.delivered(queue):
            event_id, fire_epoch = item.get("event_id"), item.get("fire_at_epoch")
            if not self._is_valid_event_id(event_id) or fire_epoch is None:
                continue
            found.append((event_id, float(fire_epoch)))
            shown_at = datetime.fromtimestamp(float(item.get("delivered_epoch", fire_epoch)), VN_TZ).isoformat()
            try:
                self.reporter.report_reminder_delivered(
                    int(event_id), at=shown_at,
                    on_done=lambda e=event_id, f=float(fire_epoch): alarm_queue.forget_delivered(queue, e, f),
                )
            except Exception as exc:
                print(f"[REMINDER] cannot report a delivered reminder: {exc}")
        return found

    def apply_cancellations(self, response: dict | None) -> int:
        """cancel the alarms named by a server response (e.g. a timetable re-import); returns how many."""
        changes = (response or {}).get("cancelled_reminders") or []
        for change in changes:
            self.cancel(change["event_id"])
        return len(changes)

    def _on_confirmed(self, event_id: int) -> None:
        """Người dùng bấm Xác nhận: báo về BE là đã delivered."""
        if self.reporter and event_id not in self._delivered_reported and self._is_valid_event_id(event_id):
            self._delivered_reported.add(event_id)
            try:
                self.reporter.report_reminder_delivered(int(event_id))
            except Exception:
                pass

    def _on_snoozed(self, event_id: int, title: str, room: str, start_time_str: str) -> None:
        """Người dùng bấm Báo lại (hoặc hết 1 phút tự động): lên lịch báo lại."""
        self.schedule_snooze(event_id, title, room, start_time_str)


# Khởi tạo scheduler dùng chung
reminder_scheduler = ReminderScheduler()

# Tự động liên kết APIClient làm reporter nếu có sẵn
try:
    from api_client import api
    reminder_scheduler.reporter = api
except Exception:
    pass


def request_android_notification_permission() -> bool:
    """
    Chỉ chạy trên Android 13+ (API 33+): xin quyền POST_NOTIFICATIONS lúc runtime.
    Nếu đã granted thì không hỏi lại. Trả về False nếu chạy trên PC.
    """
    try:
        from android.permissions import Permission, request_permissions, check_permission  # type: ignore

        perm = Permission.POST_NOTIFICATIONS
        # Chỉ hỏi nếu chưa được cấp
        if not check_permission(perm):
            request_permissions([perm])
        return True
    except Exception:
        return False


def _get_alarm_queue_path() -> str:
    """
    Trả về đường dẫn tới alarm_queue.json dùng chung giữa main app và background service.
    Dùng jnius để lấy getFilesDir() chính xác, fallback về parent của cwd (p4a convention).
    """
    try:
        from jnius import autoclass  # type: ignore
        try:
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            ctx = PythonActivity.mActivity
        except Exception:
            ctx = None
        if ctx is None:
            try:
                PythonService = autoclass("org.kivy.android.PythonService")
                ctx = PythonService.mService
            except Exception:
                ctx = None
        if ctx is not None:
            return os.path.join(ctx.getFilesDir().getAbsolutePath(), "alarm_queue.json")
    except Exception:
        pass
    return os.path.join(os.path.dirname(os.getcwd()), "alarm_queue.json")


def _device_queue() -> str | None:
    """path of the queue shared with the reminder service; None when not running on Android."""
    try:
        from kivy.utils import platform  # type: ignore
        if platform != "android":
            return None
    except Exception:
        return None
    return _get_alarm_queue_path()


def _build_service_pending_intent(activity, event_id: int):
    from jnius import autoclass  # type: ignore

    Intent = autoclass("android.content.Intent")
    PendingIntent = autoclass("android.app.PendingIntent")
    service_cls = autoclass("org.team04.universityassistant.ServiceNotification_service")
    intent = Intent(activity, service_cls)
    req_code = alarm_queue.notification_id_for(event_id)
    flags = PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE
    try:
        BuildVersion = autoclass("android.os.Build$VERSION")
        if BuildVersion.SDK_INT >= 26:
            return PendingIntent.getForegroundService(activity, req_code, intent, flags)
    except Exception:
        pass
    return PendingIntent.getService(activity, req_code, intent, flags)


def _schedule_android_alarm_manager(event_id: int, fire_epoch_ms: int) -> None:
    """Arm Android AlarmManager (RTC_WAKEUP) to wake the reminder service even in Doze mode."""
    try:
        from jnius import autoclass  # type: ignore

        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        activity = PythonActivity.mActivity
        if activity is None:
            return
        Context = autoclass("android.content.Context")
        AlarmManager = autoclass("android.app.AlarmManager")
        BuildVersion = autoclass("android.os.Build$VERSION")
        am = activity.getSystemService(Context.ALARM_SERVICE)
        pi = _build_service_pending_intent(activity, event_id)
        can_exact = True
        if BuildVersion.SDK_INT >= 31:
            try:
                can_exact = bool(am.canScheduleExactAlarms())
            except Exception:
                can_exact = False
        if can_exact:
            am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, int(fire_epoch_ms), pi)
        else:
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, int(fire_epoch_ms), pi)
    except Exception as exc:
        print(f"[REMINDER] AlarmManager schedule failed: {exc}")


def _cancel_android_alarm_manager(event_id: int) -> None:
    try:
        from jnius import autoclass  # type: ignore

        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        activity = PythonActivity.mActivity
        if activity is None:
            return
        Context = autoclass("android.content.Context")
        am = activity.getSystemService(Context.ALARM_SERVICE)
        pi = _build_service_pending_intent(activity, event_id)
        am.cancel(pi)
    except Exception as exc:
        print(f"[REMINDER] AlarmManager cancel failed: {exc}")


def android_alarm(
    event_id: int,
    fire_epoch_ms: int,
    title: str,
    room: str = "",
    start_time_str: str = "",
    offset_minutes: int = 30,
) -> bool:
    """
    Android only: ghi alarm kèm đầy đủ thông tin chi tiết vào alarm_queue.json,
    đặt AlarmManager RTC_WAKEUP và khởi động service để notification hiển thị đầy đủ
    kể cả khi app bị đóng/chạy ngầm. Trả về False khi chạy trên PC.
    """
    try:
        queue = _device_queue()
        if queue is None:
            return False

        full_msg = format_notification_message(
            title=title,
            room=room,
            start_time_str=start_time_str,
            offset_minutes=offset_minutes,
        )

        # 1. Ghi alarm vào queue (thay entry cũ của cùng event_id nếu có)
        alarm_queue.put(queue, {
            "event_id": event_id,
            "fire_at_epoch": fire_epoch_ms / 1000.0,
            "title": f"Upcoming: {title}",
            "message": full_msg,
            "room": str(room or ""),
            "start_time_str": str(start_time_str or ""),
            "offset_minutes": int(offset_minutes if offset_minutes is not None else 30),
        })

        # 2. Đặt AlarmManager RTC_WAKEUP để đánh thức service khi máy ở chế độ Doze
        _schedule_android_alarm_manager(event_id, fire_epoch_ms)

        # 3. Khởi động background service (nếu chưa chạy, p4a sẽ start mới; nếu đang chạy thì no-op)
        try:
            from android import AndroidService  # type: ignore
            svc = AndroidService("University Life Assistant", "Reminder service active")
            svc.start("")
        except Exception as exc:
            print(f"[REMINDER] AndroidService start failed: {exc}")

        return True
    except Exception as exc:
        print(f"[REMINDER] android_alarm failed: {exc}")
        return False


def cancel_android_alarm(event_id: int) -> bool:
    """
    Hủy alarm: xóa khỏi alarm_queue.json và hủy AlarmManager PendingIntent.
    Trả về False khi chạy trên PC hoặc khi event_id không có trong queue.
    """
    try:
        queue = _device_queue()
        if queue is None:
            return False
        _cancel_android_alarm_manager(event_id)
        return alarm_queue.remove(queue, event_id)
    except Exception as exc:
        print(f"[REMINDER] cancel_android_alarm failed: {exc}")
        return False

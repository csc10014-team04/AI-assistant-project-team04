import os
import re
import threading
from datetime import datetime, date, time, timedelta
from kivy.uix.modalview import ModalView
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.metrics import dp
from kivy.utils import platform
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.uix.scrollview import ScrollView
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText, MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.filemanager import MDFileManager
from kivymd.uix.progressindicator import MDCircularProgressIndicator
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.app import MDApp

from api_client import api, format_api_error
from event_store import store
from notifier import reminder_scheduler, VN_TZ

PRIORITY_LABELS = {
    1: "High",
    2: "Medium",
    3: "Low",
}

PRIORITY_SHORT_LABELS = {
    1: "High",
    2: "Medium",
    3: "Low",
}

# ==============================================================================
# HÀM VÀ WIDGET TIỆN ÍCH DÙNG CHUNG
# ==============================================================================
def check_event_conflict(new_start_dt, new_end_dt, exclude_event_id=None, exclude_event=None, is_deadline=False):
    """
    Kiểm tra trùng lịch với các sự kiện hiện có trong store.events:
    - Bỏ qua chính sự kiện đang sửa (exclude_event_id hoặc exclude_event).
    - DEADLINE có thời lượng 0 nên không xung đột chiếm dụng thời gian (blocks_availability = False).
    - Hai khoảng [S1, E1] và [S2, E2] trùng nhau khi: S1 < E2 và E1 > S2.
    Trả về: Danh sách các sự kiện bị trùng, rỗng nếu không trùng.
    """
    if is_deadline:
        return []

    overlaps = []
    for ev in store.events:
        if exclude_event and ev is exclude_event:
            continue
        if exclude_event_id and ev.get("id") == exclude_event_id:
            continue
        if ev.get("kind") == "DEADLINE":
            continue
        try:
            ev_start = datetime.fromisoformat(ev["start_time"])
            ev_end = datetime.fromisoformat(ev["end_time"])

            s_dt = new_start_dt
            e_dt = new_end_dt
            if ev_start.tzinfo is not None and s_dt.tzinfo is None:
                s_dt = s_dt.replace(tzinfo=ev_start.tzinfo)
                e_dt = e_dt.replace(tzinfo=ev_end.tzinfo)
            elif ev_start.tzinfo is None and s_dt.tzinfo is not None:
                s_dt = s_dt.replace(tzinfo=None)
                e_dt = e_dt.replace(tzinfo=None)

            if s_dt < ev_end and e_dt > ev_start:
                overlaps.append(ev)
        except Exception:
            continue
    return overlaps


class ClickableTextField(MDTextField):
    """
    Ô hiển thị dạng outlined nhưng nhận diện chính xác mọi cú click/touch:
    - Tự động gọi callback on_click để mở popup tương ứng (chọn giờ, chọn loại sự kiện).
    - Ngăn chặn việc bàn phím ảo nhảy lên và không bị lỗi kẹt focus.
    """
    def __init__(self, *args, on_click=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.readonly = True
        self.on_click = on_click
        self._touch_down_pos = None
        self._touch_down_uid = None

    def on_touch_down(self, touch):
        if self.disabled or getattr(touch, "is_mouse_scrolling", False):
            return False
        if self.collide_point(*touch.pos):
            self._touch_down_pos = tuple(touch.pos)
            self._touch_down_uid = touch.uid
            return True
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        if self._touch_down_uid is not None and touch.uid == self._touch_down_uid:
            down_pos = self._touch_down_pos
            self._touch_down_pos = None
            self._touch_down_uid = None
            if (
                not self.disabled
                and down_pos is not None
                and not getattr(touch, "is_mouse_scrolling", False)
                and self.collide_point(*touch.pos)
                and max(abs(touch.x - down_pos[0]), abs(touch.y - down_pos[1])) < dp(32)
            ):
                if self.on_click:
                    Clock.schedule_once(lambda _dt: self.on_click(), 0)
            return True
        return super().on_touch_up(touch)


class KindPickerModal(ModalView):
    """
    Popup chọn 1 trong 5 loại sự kiện theo quy chuẩn:
    1. Nhiệm vụ (TASK)
    2. Lớp học (CLASS)
    3. Bài thi (EXAM)
    4. Sự kiện (EVENT)
    5. Hạn chót (DEADLINE)
    """
    def __init__(self, current_kind="TASK", on_select=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.85, None)
        self.height = dp(330)
        self.auto_dismiss = True
        self.on_select = on_select

        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(15),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)]
        )

        layout.add_widget(MDLabel(
            text="Select Event Type",
            font_style="Title",
            role="medium",
            bold=True,
            adaptive_height=True,
            halign="center"
        ))

        options = [
            ("Task", "TASK"),
            ("Class", "CLASS"),
            ("Exam", "EXAM"),
            ("Event", "EVENT"),
            ("Deadline", "DEADLINE"),
        ]

        scroll = ScrollView(size_hint=(1, 1))
        box = MDBoxLayout(orientation='vertical', spacing=dp(6), adaptive_height=True)

        for display_name, kind_code in options:
            is_selected = (kind_code == current_kind)
            btn = Button(
                text=f"{display_name} ({kind_code})",
                font_size=dp(13),
                bold=is_selected,
                background_normal='',
                background_color=[0, 51/255, 204/255, 1] if is_selected else [0.93, 0.94, 0.97, 1],
                color=[1, 1, 1, 1] if is_selected else [0.1, 0.1, 0.1, 1],
                size_hint_y=None,
                height=dp(38),
                on_release=lambda _, dn=display_name, kc=kind_code: self._choose(dn, kc)
            )
            box.add_widget(btn)

        scroll.add_widget(box)
        layout.add_widget(scroll)

        btn_cancel = Button(
            text="CANCEL",
            font_size=dp(13),
            background_normal='',
            background_color=[0.9, 0.9, 0.9, 1],
            color=[0.3, 0.3, 0.3, 1],
            size_hint_y=None,
            height=dp(36),
            on_release=self.dismiss
        )
        layout.add_widget(btn_cancel)
        self.add_widget(layout)

    def _choose(self, display_name, kind_code):
        if self.on_select:
            self.on_select(display_name, kind_code)
        self.dismiss()


# ==============================================================================
# 0. BỘ CHỌN GIỜ 15 PHÚT SIÊU NHẸ (00:00 - 23:45 - GRID 4 CỘT)
# ==============================================================================
class _WheelColumn(ScrollView):
    """Reusable single-column wheel selector with center-band snapping and tap-to-select."""

    ROW_H = dp(40)
    VISIBLE_ROWS = 5  # 2 padding rows above + 1 center selected row + 2 below

    def __init__(self, items, initial_index=0, on_index_change=None, is_disabled_fn=None, **kwargs):
        super().__init__(
            do_scroll_x=False,
            do_scroll_y=True,
            bar_width=0,
            scroll_type=["bars", "content"],
            size_hint=(1, None),
            height=self.ROW_H * self.VISIBLE_ROWS,
            **kwargs,
        )
        self._items = list(items)
        self._on_index_change = on_index_change
        self._is_disabled_fn = is_disabled_fn
        self._selected_idx = max(0, min(initial_index, max(0, len(self._items) - 1)))
        self._snap_ev = None
        self._programmatic = False

        self._box = MDBoxLayout(orientation="vertical", size_hint_y=None)
        self._box.bind(minimum_height=self._box.setter("height"))
        self.add_widget(self._box)
        self._buttons = []
        self._rebuild_rows()
        self.bind(on_scroll_stop=self._schedule_snap)
        Clock.schedule_once(lambda *_: self.scroll_to_index(self._selected_idx, animate=False), 0)

    def set_items(self, items, selected_index=0):
        self._items = list(items)
        self._selected_idx = max(0, min(selected_index, max(0, len(self._items) - 1)))
        self._rebuild_rows()
        Clock.schedule_once(lambda *_: self.scroll_to_index(self._selected_idx, animate=False), 0)

    def refresh_styles(self):
        for idx, btn in enumerate(self._buttons):
            disabled = bool(self._is_disabled_fn and self._is_disabled_fn(idx, self._items[idx]))
            is_curr = idx == self._selected_idx
            btn.bold = is_curr
            btn.font_size = dp(17) if is_curr else dp(14)
            if disabled:
                btn.color = [0.75, 0.75, 0.75, 1]
            elif is_curr:
                btn.color = [0.06, 0.08, 0.14, 1]
            else:
                btn.color = [0.42, 0.45, 0.52, 1]

    def _rebuild_rows(self):
        self._box.clear_widgets()
        self._buttons = []
        pad_count = self.VISIBLE_ROWS // 2
        for _ in range(pad_count):
            self._box.add_widget(Widget(size_hint_y=None, height=self.ROW_H))
        for idx, (_, label) in enumerate(self._items):
            btn = Button(
                text=str(label),
                background_normal="",
                background_down="",
                background_color=[0, 0, 0, 0],
                size_hint_y=None,
                height=self.ROW_H,
                on_release=lambda _, i=idx: self._on_tap_row(i),
            )
            self._buttons.append(btn)
            self._box.add_widget(btn)
        for _ in range(pad_count):
            self._box.add_widget(Widget(size_hint_y=None, height=self.ROW_H))
        self.refresh_styles()

    def _on_tap_row(self, idx):
        if self._is_disabled_fn and self._is_disabled_fn(idx, self._items[idx]):
            return
        self.scroll_to_index(idx, animate=True, notify=True)

    def scroll_to_index(self, idx, animate=True, notify=False):
        if not self._items:
            return
        idx = max(0, min(idx, len(self._items) - 1))
        self._selected_idx = idx
        self.refresh_styles()
        max_scroll = max(1.0, (len(self._items) - 1) * self.ROW_H)
        target_y = max(0.0, min(1.0, 1.0 - (idx * self.ROW_H) / max_scroll)) if len(self._items) > 1 else 1.0
        self._programmatic = True
        self.scroll_y = target_y
        Clock.schedule_once(lambda *_: setattr(self, "_programmatic", False), 0.05)
        if notify and self._on_index_change:
            self._on_index_change(idx, self._items[idx])

    def _schedule_snap(self, *args):
        if self._programmatic or not self._items:
            return
        if self._snap_ev is not None:
            self._snap_ev.cancel()
        self._snap_ev = Clock.schedule_once(self._snap_to_nearest, 0.08)

    def _snap_to_nearest(self, *args):
        if not self._items:
            return
        max_scroll = max(1.0, (len(self._items) - 1) * self.ROW_H)
        raw_idx = round((1.0 - self.scroll_y) * max_scroll / self.ROW_H) if len(self._items) > 1 else 0
        idx = max(0, min(int(raw_idx), len(self._items) - 1))
        if self._is_disabled_fn and self._is_disabled_fn(idx, self._items[idx]):
            # find nearest enabled index (preferring forward for lower-bound constraints)
            valid = [i for i, it in enumerate(self._items) if not self._is_disabled_fn(i, it)]
            if valid:
                idx = min(valid, key=lambda i: (abs(i - idx), 0 if i >= idx else 1))
        self.scroll_to_index(idx, animate=False, notify=True)


def _attach_wheel_highlight(container):
    """Draw a subtle rounded grey highlight pill across the center row of a wheel container."""
    with container.canvas.before:
        Color(0.92, 0.93, 0.96, 1)
        pill = RoundedRectangle(radius=[dp(10)])

    def _sync(*_):
        pill.pos = (container.x, container.center_y - _WheelColumn.ROW_H / 2)
        pill.size = (container.width, _WheelColumn.ROW_H)

    container.bind(pos=_sync, size=_sync)
    return pill


class Time30mPickerModal(ModalView):
    """Wheel time picker (24h Hour x 15-minute increments: 00, 15, 30, 45) with min_time dimming."""

    def __init__(self, title="Select Time", current_time="08:00", on_select=None, min_time=None, min_exclusive=True, **kwargs):
        super().__init__(**kwargs)
        is_mobile = (platform in ["android", "ios"]) or (Window.width < dp(600))
        if is_mobile:
            self.size_hint = (0.90, None)
        else:
            self.size_hint = (None, None)
            self.width = min(dp(420), Window.width * 0.85)
        self.height = dp(350)
        self.auto_dismiss = True
        self.on_select = on_select
        self.min_time = min_time
        self.min_exclusive = min_exclusive

        try:
            init_h, init_m = map(int, (current_time or "08:00").split(":"))
        except Exception:
            init_h, init_m = 8, 0
        init_m = min((0, 15, 30, 45), key=lambda m: abs(m - init_m))
        self.sel_h, self.sel_m = init_h, init_m
        self._clamp_to_valid()

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(MDLabel(text=title, font_style="Label", role="large", theme_text_color="Secondary", adaptive_height=True))
        self.lbl_summary = MDLabel(
            text=f"{self.sel_h:02d}:{self.sel_m:02d}",
            bold=True,
            font_style="Headline",
            role="small",
            adaptive_height=True,
        )
        layout.add_widget(self.lbl_summary)

        wheel_box = MDBoxLayout(orientation="horizontal", spacing=dp(6), size_hint_y=None, height=_WheelColumn.ROW_H * _WheelColumn.VISIBLE_ROWS)
        _attach_wheel_highlight(wheel_box)

        hours = [(h, f"{h:02d}") for h in range(24)]
        mins = [(m, f"{m:02d}") for m in (0, 15, 30, 45)]

        self.col_h = _WheelColumn(
            hours,
            initial_index=self.sel_h,
            is_disabled_fn=lambda _, item: not self._hour_has_valid_minute(item[0]),
            on_index_change=self._on_hour_change,
        )
        self.col_m = _WheelColumn(
            mins,
            initial_index=[0, 15, 30, 45].index(self.sel_m),
            is_disabled_fn=lambda _, item: self._is_slot_disabled(self.sel_h, item[0]),
            on_index_change=self._on_min_change,
        )
        wheel_box.add_widget(self.col_h)
        wheel_box.add_widget(self.col_m)
        layout.add_widget(wheel_box)

        btn_row = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(42))
        btn_ok = MDButton(
            MDButtonText(
                text="Confirm",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            theme_width="Custom",
            size_hint_x=1,
            on_release=lambda *_: self._choose(),
        )
        btn_cancel = MDButton(
            MDButtonText(
                text="Cancel",
                theme_text_color="Custom",
                text_color=[0, 51/255, 204/255, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
            on_release=self.dismiss,
        )
        btn_row.add_widget(btn_ok)
        btn_row.add_widget(btn_cancel)
        layout.add_widget(btn_row)
        self.add_widget(layout)

    def _is_slot_disabled(self, h, m):
        if not self.min_time:
            return False
        t_str = f"{h:02d}:{m:02d}"
        return t_str <= self.min_time if self.min_exclusive else t_str < self.min_time

    def _hour_has_valid_minute(self, h):
        return any(not self._is_slot_disabled(h, m) for m in (0, 15, 30, 45))

    def _clamp_to_valid(self):
        if not self._is_slot_disabled(self.sel_h, self.sel_m):
            return
        for h in range(self.sel_h, 24):
            for m in (0, 15, 30, 45):
                if not self._is_slot_disabled(h, m):
                    self.sel_h, self.sel_m = h, m
                    return

    def _on_hour_change(self, _, item):
        self.sel_h = item[0]
        self._clamp_to_valid()
        self.col_m.scroll_to_index([0, 15, 30, 45].index(self.sel_m), animate=False)
        self.col_m.refresh_styles()
        self.lbl_summary.text = f"{self.sel_h:02d}:{self.sel_m:02d}"

    def _on_min_change(self, _, item):
        self.sel_m = item[0]
        self._clamp_to_valid()
        self.lbl_summary.text = f"{self.sel_h:02d}:{self.sel_m:02d}"

    def _choose(self):
        if self.on_select:
            self.on_select(f"{self.sel_h:02d}:{self.sel_m:02d}")
        self.dismiss()


# Alias để gọi tên phù hợp với bước nhảy 15 phút
TimePickerModal = Time30mPickerModal


class DatePickerModal(ModalView):
    """3-column wheel date picker (Day | Month | Year) constrained to >= min_date (today VN_TZ)."""

    _MONTHS = (
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    )

    def __init__(self, title="Select Date", current_date=None, min_date=None, days_ahead=365, on_select=None, on_clear=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.90, None)
        self.height = dp(350)
        self.auto_dismiss = True
        self.on_select = on_select
        self.on_clear = on_clear

        today = datetime.now(VN_TZ).date()
        self.min_date = min_date or today

        try:
            init_d = date.fromisoformat(str(current_date).strip()) if current_date else self.min_date
        except ValueError:
            init_d = self.min_date
        if init_d < self.min_date:
            init_d = self.min_date
        max_year = max(
            (today + timedelta(days=max(1, days_ahead))).year,
            (self.min_date + timedelta(days=max(1, days_ahead))).year,
            init_d.year,
        )
        self.sel_y, self.sel_m, self.sel_day = init_d.year, init_d.month, init_d.day

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(MDLabel(text=title, font_style="Label", role="large", theme_text_color="Secondary", adaptive_height=True))
        self.lbl_summary = MDLabel(
            text=f"{self.sel_day:02d} {self._MONTHS[self.sel_m - 1]} {self.sel_y}",
            bold=True,
            font_style="Headline",
            role="small",
            adaptive_height=True,
        )
        layout.add_widget(self.lbl_summary)

        wheel_box = MDBoxLayout(orientation="horizontal", spacing=dp(4), size_hint_y=None, height=_WheelColumn.ROW_H * _WheelColumn.VISIBLE_ROWS)
        _attach_wheel_highlight(wheel_box)

        years = [(y, str(y)) for y in range(self.min_date.year, max_year + 1)]
        months = [(m, self._MONTHS[m - 1]) for m in range(1, 13)]
        days = [(d, f"{d:02d}") for d in range(1, self._days_in_month(self.sel_y, self.sel_m) + 1)]

        self.col_day = _WheelColumn(
            days,
            initial_index=self.sel_day - 1,
            is_disabled_fn=lambda _, item: self._is_day_disabled(self.sel_y, self.sel_m, item[0]),
            on_index_change=self._on_day_change,
        )
        self.col_month = _WheelColumn(
            months,
            initial_index=self.sel_m - 1,
            is_disabled_fn=lambda _, item: self._is_month_disabled(self.sel_y, item[0]),
            on_index_change=self._on_month_change,
        )
        self.col_year = _WheelColumn(
            years,
            initial_index=self.sel_y - self.min_date.year,
            on_index_change=self._on_year_change,
        )
        self.col_day.size_hint_x = 0.26
        self.col_month.size_hint_x = 0.46
        self.col_year.size_hint_x = 0.28
        wheel_box.add_widget(self.col_day)
        wheel_box.add_widget(self.col_month)
        wheel_box.add_widget(self.col_year)
        layout.add_widget(wheel_box)

        btn_row = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(42))
        btn_ok = MDButton(
            MDButtonText(
                text="Confirm",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            theme_width="Custom",
            size_hint_x=1,
            on_release=lambda *_: self._choose(),
        )
        btn_cancel = MDButton(
            MDButtonText(
                text="Cancel",
                theme_text_color="Custom",
                text_color=[0, 51/255, 204/255, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
            on_release=self.dismiss,
        )
        btn_row.add_widget(btn_ok)
        if self.on_clear is not None:
            btn_clear = MDButton(
                MDButtonText(
                    text="Clear",
                    theme_text_color="Custom",
                    text_color=[0.78, 0.08, 0.08, 1],
                    pos_hint={"center_x": 0.5, "center_y": 0.5},
                ),
                style="text",
                theme_width="Custom",
                size_hint_x=0.7,
                on_release=lambda *_: (self.on_clear(), self.dismiss()),
            )
            btn_row.add_widget(btn_clear)
        btn_row.add_widget(btn_cancel)
        layout.add_widget(btn_row)
        self.add_widget(layout)

    @staticmethod
    def _days_in_month(y, m):
        if m == 12:
            return 31
        return (date(y, m + 1, 1) - timedelta(days=1)).day

    def _is_month_disabled(self, y, m):
        return y == self.min_date.year and m < self.min_date.month

    def _is_day_disabled(self, y, m, d):
        return y == self.min_date.year and m == self.min_date.month and d < self.min_date.day

    def _clamp_date(self):
        if self._is_month_disabled(self.sel_y, self.sel_m):
            self.sel_m = self.min_date.month
        max_d = self._days_in_month(self.sel_y, self.sel_m)
        if self.sel_day > max_d:
            self.sel_day = max_d
        if self._is_day_disabled(self.sel_y, self.sel_m, self.sel_day):
            self.sel_day = self.min_date.day

    def _sync_after_ym(self):
        self._clamp_date()
        max_d = self._days_in_month(self.sel_y, self.sel_m)
        days = [(d, f"{d:02d}") for d in range(1, max_d + 1)]
        self.col_day.set_items(days, selected_index=self.sel_day - 1)
        self.col_month.scroll_to_index(self.sel_m - 1, animate=False)
        self.col_month.refresh_styles()
        self.lbl_summary.text = f"{self.sel_day:02d} {self._MONTHS[self.sel_m - 1]} {self.sel_y}"

    def _on_year_change(self, _, item):
        self.sel_y = item[0]
        self._sync_after_ym()

    def _on_month_change(self, _, item):
        self.sel_m = item[0]
        self._sync_after_ym()

    def _on_day_change(self, _, item):
        self.sel_day = item[0]
        self._clamp_date()
        self.lbl_summary.text = f"{self.sel_day:02d} {self._MONTHS[self.sel_m - 1]} {self.sel_y}"

    def _choose(self):
        if self.on_select:
            self.on_select(date(self.sel_y, self.sel_m, self.sel_day).isoformat())
        self.dismiss()


class PriorityPickerModal(ModalView):
    """Chọn mức độ ưu tiên: 1 (cao nhất), 2 (trung bình), 3 (thấp), hoặc Tự động khi tạo Task."""

    def __init__(self, current_priority=3, allow_auto=False, on_select=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.85, None)
        self.auto_dismiss = True
        self.on_select = on_select

        choices = []
        if allow_auto:
            choices.append(("Auto (AI infer from title)", None))
        for p in (1, 2, 3):
            choices.append((PRIORITY_LABELS[p], p))

        self.height = dp(115 + len(choices) * 50)
        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(
            MDLabel(
                text="Select Priority",
                bold=True,
                font_style="Title",
                role="medium",
                adaptive_height=True,
                halign="center",
            )
        )
        for label, val in choices:
            is_curr = val == current_priority
            btn = MDButton(
                MDButtonText(
                    text=label,
                    text_color=[1, 1, 1, 1] if is_curr else [0.1, 0.1, 0.1, 1],
                ),
                style="filled" if is_curr else "outlined",
                theme_bg_color="Custom",
                md_bg_color=[0, 51 / 255, 204 / 255, 1] if is_curr else [0.96, 0.96, 0.98, 1],
                size_hint_x=1,
                size_hint_y=None,
                height=dp(42),
                on_release=lambda _x, v=val: self._pick(v),
            )
            layout.add_widget(btn)

        layout.add_widget(
            MDButton(
                MDButtonText(text="CANCEL"),
                style="text",
                size_hint_x=1,
                size_hint_y=None,
                height=dp(36),
                on_release=self.dismiss,
            )
        )
        self.add_widget(layout)

    def _pick(self, val):
        if self.on_select:
            self.on_select(val)
        self.dismiss()


RECURRENCE_OPTIONS = (
    (None, "Does not repeat"),
    ("daily", "Daily"),
    ("weekdays", "Weekdays (Mon-Fri)"),
    ("weekends", "Weekends (Sat-Sun)"),
    ("weekly", "Weekly"),
    ("monthly", "Monthly"),
    ("yearly", "Yearly"),
)


class RecurrencePickerModal(ModalView):
    """Picker modal for recurring manual event rules (daily, weekdays, weekends, weekly, monthly, yearly)."""

    def __init__(self, current_rule=None, on_select=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.85, None)
        self.auto_dismiss = True
        self.on_select = on_select
        self.height = dp(115 + len(RECURRENCE_OPTIONS) * 46)

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(14),
            spacing=dp(6),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(
            MDLabel(
                text="Repeat Event",
                bold=True,
                font_style="Title",
                role="medium",
                adaptive_height=True,
                halign="center",
            )
        )
        for val, label in RECURRENCE_OPTIONS:
            is_curr = val == current_rule
            btn = MDButton(
                MDButtonText(
                    text=label,
                    text_color=[1, 1, 1, 1] if is_curr else [0.1, 0.1, 0.1, 1],
                ),
                style="filled" if is_curr else "outlined",
                theme_bg_color="Custom",
                md_bg_color=[0, 51 / 255, 204 / 255, 1] if is_curr else [0.96, 0.96, 0.98, 1],
                size_hint_x=1,
                size_hint_y=None,
                height=dp(40),
                on_release=lambda _x, v=val, lbl=label: self._pick(v, lbl),
            )
            layout.add_widget(btn)

        layout.add_widget(
            MDButton(
                MDButtonText(text="CANCEL"),
                style="text",
                size_hint_x=1,
                size_hint_y=None,
                height=dp(36),
                on_release=self.dismiss,
            )
        )
        self.add_widget(layout)

    def _pick(self, val, label):
        if self.on_select:
            self.on_select(val, label)
        self.dismiss()


class RecurrenceConflictModal(ModalView):
    """Per-date resolution dialog shown on 409 RECURRENCE_CONFLICTS with safe Skip default and hard-event lock."""

    _WD = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

    def __init__(self, conflicts, on_confirm=None, **kwargs):
        super().__init__(**kwargs)
        self.conflicts = conflicts or []
        self.on_confirm = on_confirm
        self.resolutions = {item["date"]: "skip" for item in self.conflicts}
        self._row_buttons = {}

        is_mobile = (platform in ["android", "ios"]) or (Window.width < dp(600))
        self.size_hint = (0.94, None) if is_mobile else (None, None)
        if not is_mobile:
            self.width = min(dp(500), Window.width * 0.9)
        self.height = min(dp(560), Window.height * 0.85)
        self.auto_dismiss = False

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(
            MDLabel(
                text=f"Found {len(self.conflicts)} conflicting date(s) in this series",
                bold=True,
                font_style="Title",
                role="medium",
                adaptive_height=True,
            )
        )

        quick_row = MDBoxLayout(orientation="horizontal", spacing=dp(6), size_hint_y=None, height=dp(34))
        quick_row.add_widget(
            MDLabel(
                text="Apply to all:",
                font_style="Label",
                role="medium",
                theme_text_color="Secondary",
                size_hint_x=0.4,
            )
        )
        quick_row.add_widget(
            MDButton(
                MDButtonText(text="Skip all", font_style="Label", role="small"),
                style="outlined",
                size_hint_x=0.3,
                height=dp(32),
                on_release=lambda *_: self._apply_all("skip"),
            )
        )
        quick_row.add_widget(
            MDButton(
                MDButtonText(text="Override editable", font_style="Label", role="small"),
                style="outlined",
                size_hint_x=0.3,
                height=dp(32),
                on_release=lambda *_: self._apply_all("override"),
            )
        )
        layout.add_widget(quick_row)

        scroll = ScrollView(size_hint=(1, 1))
        rows_box = MDBoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
        rows_box.bind(minimum_height=rows_box.setter("height"))

        for item in self.conflicts:
            d_iso = item["date"]
            try:
                d_obj = date.fromisoformat(d_iso)
                date_label = f"{self._WD[d_obj.weekday()]}, {d_obj:%d/%m/%Y}"
            except ValueError:
                date_label = d_iso
            titles = ", ".join(item.get("conflicting_titles") or ["Existing event"])
            can_override = bool(item.get("can_override", True))

            row = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(48))
            lbl = MDLabel(
                text=f"{date_label} (Conflict: {titles})",
                font_style="Body",
                role="small",
                size_hint_x=0.58,
            )
            lbl.bind(width=lambda w, v: setattr(w, "text_size", (v, None)))
            row.add_widget(lbl)

            if can_override:
                btn_lbl = MDButtonText(text="Skip this date", font_style="Label", role="small")
                btn_act = MDButton(
                    btn_lbl,
                    style="outlined",
                    theme_bg_color="Custom",
                    md_bg_color=[0.96, 0.96, 0.98, 1],
                    size_hint_x=0.42,
                    height=dp(38),
                )
                btn_act.bind(on_release=lambda *_a, k=d_iso: self._toggle_day(k))
                self._row_buttons[d_iso] = (btn_act, btn_lbl)
                row.add_widget(btn_act)
            else:
                row.add_widget(
                    MDButton(
                        MDButtonText(
                            text="Locked (Hard event)",
                            font_style="Label",
                            role="small",
                            theme_text_color="Custom",
                            text_color=[0.45, 0.45, 0.48, 1],
                        ),
                        style="outlined",
                        disabled=True,
                        size_hint_x=0.42,
                        height=dp(38),
                    )
                )
            rows_box.add_widget(row)

        scroll.add_widget(rows_box)
        layout.add_widget(scroll)

        footer = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(44))
        footer.add_widget(
            MDButton(
                MDButtonText(text="Back to Edit Time"),
                style="outlined",
                size_hint_x=0.45,
                on_release=lambda *_: self.dismiss(),
            )
        )
        footer.add_widget(
            MDButton(
                MDButtonText(text="Confirm & Create", theme_text_color="Custom", text_color=[1, 1, 1, 1]),
                style="filled",
                theme_bg_color="Custom",
                md_bg_color=[0, 51 / 255, 204 / 255, 1],
                size_hint_x=0.55,
                on_release=self._submit,
            )
        )
        layout.add_widget(footer)
        self.add_widget(layout)

    def _sync_button_style(self, d_iso):
        pair = self._row_buttons.get(d_iso)
        if not pair:
            return
        btn, lbl = pair
        is_override = self.resolutions.get(d_iso) == "override"
        lbl.text = "Override existing" if is_override else "Skip this date"
        btn.style = "filled" if is_override else "outlined"
        btn.md_bg_color = [0.85, 0.35, 0.05, 1] if is_override else [0.96, 0.96, 0.98, 1]
        lbl.text_color = [1, 1, 1, 1] if is_override else [0.1, 0.1, 0.1, 1]

    def _toggle_day(self, d_iso):
        cur = self.resolutions.get(d_iso, "skip")
        self.resolutions[d_iso] = "override" if cur == "skip" else "skip"
        self._sync_button_style(d_iso)

    def _apply_all(self, mode):
        for item in self.conflicts:
            d_iso = item["date"]
            if item.get("can_override", True) or mode == "skip":
                self.resolutions[d_iso] = mode
                self._sync_button_style(d_iso)

    def _submit(self, *_args):
        cb = self.on_confirm
        chosen = dict(self.resolutions)
        self.dismiss()
        if cb:
            cb(chosen)


# ==============================================================================
# 0b. BỘ CHỌN THỜI GIAN BÁO TRƯỚC (0m, 15m..24h, và mốc nhiều ngày tới 7d)
# ==============================================================================
class OffsetPickerModal(ModalView):
    """
    Popup chọn thời gian báo trước sự kiện (Reminder Offset):
    - Đồng bộ giao diện Wheel Picker (_WheelColumn + _attach_wheel_highlight) giống bộ chọn
      Break / Max Continuous Session trong SideBarMenu.
    - Giữ nguyên dải giá trị 0..10080 phút (00:00..23:45 bước 15m + 24h, 48h, 72h, 168h).
    """

    def __init__(self, current_offset="00:30", on_select=None, **kwargs):
        super().__init__(**kwargs)
        is_mobile = (platform in ["android", "ios"]) or (Window.width < dp(600))
        if is_mobile:
            self.size_hint = (0.90, None)
        else:
            self.size_hint = (None, None)
            self.width = min(dp(420), Window.width * 0.85)
        self.height = dp(350)
        self.auto_dismiss = True
        self.on_select = on_select

        # Danh sách các mốc khớp backend (0..10080 phút)
        slots = [("00:00 (0m)", 0), ("00:15", 15), ("00:30", 30), ("00:45", 45)]
        for h in range(1, 24):
            for m in (0, 15, 30, 45):
                slots.append((f"{h:02d}:{m:02d}", h * 60 + m))
        slots.extend([
            ("24:00 (1d)", 24 * 60),
            ("48:00 (2d)", 48 * 60),
            ("72:00 (3d)", 72 * 60),
            ("168:00 (7d)", 7 * 24 * 60),
        ])

        wheel_items = [((ts.split(" ")[0], mins), ts) for ts, mins in slots]
        cur_clean = str(current_offset or "00:30").split(" ")[0]
        init_idx = next((i for i, (val, _lbl) in enumerate(wheel_items) if val[0] == cur_clean), 2)
        self.sel_time_str, self.sel_minutes = wheel_items[init_idx][0]
        self.sel_label = wheel_items[init_idx][1]

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(MDLabel(
            text="Select Reminder Offset",
            font_style="Label",
            role="large",
            theme_text_color="Secondary",
            adaptive_height=True,
        ))
        self.lbl_summary = MDLabel(
            text=self.sel_label,
            bold=True,
            font_style="Headline",
            role="small",
            adaptive_height=True,
        )
        layout.add_widget(self.lbl_summary)

        wheel_box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(6),
            size_hint_y=None,
            height=_WheelColumn.ROW_H * _WheelColumn.VISIBLE_ROWS,
        )
        _attach_wheel_highlight(wheel_box)

        self.col_offset = _WheelColumn(
            wheel_items,
            initial_index=init_idx,
            on_index_change=self._on_wheel_change,
        )
        wheel_box.add_widget(self.col_offset)
        layout.add_widget(wheel_box)

        btn_row = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(42))
        btn_ok = MDButton(
            MDButtonText(
                text="Confirm",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51 / 255, 204 / 255, 1],
            theme_width="Custom",
            size_hint_x=1,
            on_release=lambda *_: self._choose(self.sel_time_str, self.sel_minutes),
        )
        btn_cancel = MDButton(
            MDButtonText(
                text="Cancel",
                theme_text_color="Custom",
                text_color=[0, 51 / 255, 204 / 255, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
            on_release=self.dismiss,
        )
        btn_row.add_widget(btn_ok)
        btn_row.add_widget(btn_cancel)
        layout.add_widget(btn_row)
        self.add_widget(layout)

    def _on_wheel_change(self, _idx, item):
        self.sel_time_str, self.sel_minutes = item[0]
        self.sel_label = item[1]
        self.lbl_summary.text = self.sel_label

    def _choose(self, time_str, minutes):
        if self.on_select:
            self.on_select(time_str, minutes)
        self.dismiss()


class EditEventTimeModal(ModalView):
    """
    Modal chỉnh sửa sự kiện đầy đủ (tiêu đề, phòng, ngày, giờ, độ ưu tiên 1/2/3 và ràng buộc cố định is_hard).
    Hỗ trợ cập nhật từng phần cho sự kiện thường, DEADLINE, và cả CLASS/EXAM (gửi allow_hard_edit khi dời buổi học).
    """
    def __init__(self, event, on_saved=None, offset_minutes=None, **kwargs):
        super().__init__(**kwargs)
        self.event = event
        self.on_saved = on_saved
        try:
            raw_offset = offset_minutes if offset_minutes is not None else event.get("offset_minutes", 30)
            self.offset_minutes = int(raw_offset) if raw_offset is not None else 30
        except (TypeError, ValueError):
            self.offset_minutes = 30
        self.size_hint = (0.92, 0.88)
        self.auto_dismiss = False

        self.is_deadline = (event.get("kind") == "DEADLINE")
        self.selected_priority = int(event.get("priority") or 3)
        self.selected_priority = max(1, min(3, self.selected_priority))
        self.orig_is_hard = bool(
            event["is_hard"] if "is_hard" in event else (event.get("kind") in ("CLASS", "EXAM"))
        )

        try:
            st = datetime.fromisoformat(event["start_time"])
            et = datetime.fromisoformat(event["end_time"])
            self.orig_date_str = st.strftime("%Y-%m-%d")
            self.orig_start_time = st.strftime("%H:%M")
            self.orig_end_time = et.strftime("%H:%M")
        except Exception:
            self.orig_date_str = datetime.now().strftime("%Y-%m-%d")
            self.orig_start_time = "08:00"
            self.orig_end_time = "09:30"

        self.date_str = self.orig_date_str
        self.temp_start_time = self.orig_start_time
        self.temp_end_time = self.orig_end_time

        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)]
        )

        title_text = "Edit Deadline" if self.is_deadline else "Edit Event"
        layout.add_widget(MDLabel(
            text=title_text,
            font_style="Title",
            role="medium",
            bold=True,
            adaptive_height=True,
            halign="center"
        ))

        scroll = ScrollView(size_hint=(1, 1))
        form = MDBoxLayout(orientation='vertical', spacing=dp(10), adaptive_height=True, padding=[0, dp(2)])

        self.tf_title = MDTextField(
            MDTextFieldHintText(text="Title"),
            text=str(event.get("title") or ""),
            mode="outlined",
        )
        form.add_widget(self.tf_title)

        room_raw = event.get("room")
        room_init = str(room_raw).strip() if (room_raw and str(room_raw).strip() and str(room_raw).lower() not in ("none", "null")) else ""
        self.tf_room = MDTextField(
            MDTextFieldHintText(text="Room / Location (optional)"),
            text=room_init,
            mode="outlined",
        )
        form.add_widget(self.tf_room)

        self.tf_date = ClickableTextField(
            MDTextFieldHintText(text="Date (tap to choose)"),
            text=self.date_str,
            mode="outlined",
            on_click=self.open_date_picker,
        )
        form.add_widget(self.tf_date)

        if self.is_deadline:
            self.tf_deadline = ClickableTextField(
                MDTextFieldHintText(text="New deadline (tap to change)"),
                text=self.temp_start_time,
                mode="outlined",
                on_click=self.open_deadline_picker
            )
            form.add_widget(self.tf_deadline)
        else:
            time_row = MDBoxLayout(orientation='horizontal', spacing=dp(8), size_hint_y=None, height=dp(56))
            self.tf_start = ClickableTextField(
                MDTextFieldHintText(text="Start time (tap to change)"),
                text=self.temp_start_time,
                mode="outlined",
                size_hint_x=0.5,
                on_click=self.open_start_picker
            )
            self.tf_end = ClickableTextField(
                MDTextFieldHintText(text="End time (tap to change)"),
                text=self.temp_end_time,
                mode="outlined",
                size_hint_x=0.5,
                on_click=self.open_end_picker
            )
            time_row.add_widget(self.tf_start)
            time_row.add_widget(self.tf_end)
            form.add_widget(time_row)

        self.tf_priority = ClickableTextField(
            MDTextFieldHintText(text="Priority (tap to change)"),
            text=PRIORITY_LABELS.get(self.selected_priority, "Low"),
            mode="outlined",
            on_click=self.open_priority_picker,
        )
        form.add_widget(self.tf_priority)

        hard_row = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(38), spacing=dp(8))
        self.chk_hard = MDCheckbox(
            active=self.orig_is_hard,
            size_hint=(None, None),
            size=(dp(34), dp(34)),
            pos_hint={'center_y': 0.5},
            color_active=[0, 51/255, 204/255, 1],
        )
        lbl_hard = MDLabel(
            text="Fixed schedule block (is_hard)",
            font_style="Body",
            role="medium",
            bold=True,
            pos_hint={'center_y': 0.5},
        )
        hard_row.add_widget(self.chk_hard)
        hard_row.add_widget(lbl_hard)
        form.add_widget(hard_row)

        if self.orig_is_hard and not self.is_deadline:
            form.add_widget(MDLabel(
                text="Fixed CLASS/EXAM: changing date or time updates this session only.",
                theme_text_color="Hint",
                font_style="Label",
                role="medium",
                adaptive_height=True,
            ))

        scroll.add_widget(form)
        layout.add_widget(scroll)

        self.conflict_box = MDBoxLayout(
            orientation="horizontal",
            padding=[dp(10), dp(6)],
            md_bg_color=[1.0, 0.92, 0.92, 1],
            radius=[dp(8)],
            adaptive_height=True,
            opacity=0,
        )
        self.lbl_conflict = MDLabel(
            text="",
            theme_text_color="Custom",
            text_color=(0.78, 0.08, 0.08, 1),
            bold=True,
            font_style="Body",
            role="medium",
            adaptive_height=True,
        )
        self.conflict_box.add_widget(self.lbl_conflict)
        layout.add_widget(self.conflict_box)

        # Hai nút riêng biệt: LƯU và HỦY BỎ
        btn_box = MDBoxLayout(orientation='horizontal', spacing=dp(10), size_hint_y=None, height=dp(44))
        btn_save = MDButton(
            MDButtonText(text="SAVE", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            size_hint_x=1,
            on_release=self.confirm_save
        )
        btn_cancel = MDButton(
            MDButtonText(text="CANCEL"),
            style="outlined",
            size_hint_x=1,
            on_release=self.dismiss
        )
        btn_box.add_widget(btn_save)
        btn_box.add_widget(btn_cancel)
        layout.add_widget(btn_box)

        self.add_widget(layout)

    def open_date_picker(self):
        self._set_conflict_text("")
        DatePickerModal(
            title="Select Event Date",
            current_date=self.date_str,
            min_date=date(2020, 1, 1),
            days_ahead=730,
            on_select=lambda d: (setattr(self, "date_str", d), setattr(self.tf_date, "text", d)),
        ).open()

    def open_priority_picker(self):
        self._set_conflict_text("")
        PriorityPickerModal(
            current_priority=self.selected_priority,
            allow_auto=False,
            on_select=self._on_priority_selected,
        ).open()

    def _on_priority_selected(self, val):
        self.selected_priority = int(val)
        self.tf_priority.text = PRIORITY_LABELS.get(self.selected_priority, "Low")

    def open_deadline_picker(self):
        Time30mPickerModal(
            title="Select New Deadline",
            current_time=self.temp_start_time,
            on_select=self._on_deadline_selected
        ).open()

    def _on_deadline_selected(self, t):
        self.temp_start_time = t
        self.temp_end_time = t
        self.tf_deadline.text = t

    def _set_conflict_text(self, msg, is_error=True):
        self.lbl_conflict.text = msg
        if is_error:
            self.conflict_box.md_bg_color = [1.0, 0.92, 0.92, 1]
            self.lbl_conflict.text_color = (0.78, 0.08, 0.08, 1)
        else:
            self.conflict_box.md_bg_color = [0.92, 0.94, 0.98, 1]
            self.lbl_conflict.text_color = (0.25, 0.30, 0.40, 1)
        self.conflict_box.opacity = 1 if msg else 0

    def open_start_picker(self):
        self._set_conflict_text("")
        Time30mPickerModal(
            title="Select Start Time",
            current_time=self.temp_start_time,
            on_select=lambda t: (setattr(self, 'temp_start_time', t), setattr(self.tf_start, 'text', t))
        ).open()

    def open_end_picker(self):
        self._set_conflict_text("")
        Time30mPickerModal(
            title="Select End Time",
            current_time=self.temp_end_time,
            min_time=self.temp_start_time,
            min_exclusive=True,
            on_select=lambda t: (setattr(self, 'temp_end_time', t), setattr(self.tf_end, 'text', t))
        ).open()

    def confirm_save(self, instance):
        self._set_conflict_text("")
        clean_title = self.tf_title.text.strip()
        if not clean_title:
            self._set_conflict_text("Error: Title cannot be empty!")
            return
        clean_room = self.tf_room.text.strip()
        new_priority = self.selected_priority
        new_is_hard = bool(self.chk_hard.active)

        time_changed = (
            self.date_str != self.orig_date_str
            or self.temp_start_time != self.orig_start_time
            or (not self.is_deadline and self.temp_end_time != self.orig_end_time)
        )

        if self.is_deadline:
            self.temp_end_time = self.temp_start_time
            new_start_iso = f"{self.date_str}T{self.temp_start_time}:00+07:00"
            new_end_iso = new_start_iso
        else:
            if self.temp_end_time <= self.temp_start_time:
                self._set_conflict_text("Error: End time must be after start time!")
                return

            new_start_iso = f"{self.date_str}T{self.temp_start_time}:00+07:00"
            new_end_iso = f"{self.date_str}T{self.temp_end_time}:00+07:00"

            if time_changed:
                new_start_dt = datetime.fromisoformat(new_start_iso)
                new_end_dt = datetime.fromisoformat(new_end_iso)

                # Kiểm tra trùng lịch (bỏ qua chính sự kiện đang sửa và các deadline)
                overlaps = check_event_conflict(
                    new_start_dt,
                    new_end_dt,
                    exclude_event_id=self.event.get("id"),
                    exclude_event=self.event
                )
                if overlaps:
                    ov = overlaps[0]
                    try:
                        ov_s = datetime.fromisoformat(ov['start_time']).strftime('%H:%M')
                        ov_e = datetime.fromisoformat(ov['end_time']).strftime('%H:%M')
                        self._set_conflict_text(f"Conflict with: '{ov.get('title')}' ({ov_s} - {ov_e})!")
                    except Exception:
                        self._set_conflict_text(f"Conflict with: '{ov.get('title')}'!")
                    return

        # Lưu snapshot cũ để rollback nếu backend từ chối
        old_title = self.event.get("title")
        old_room = self.event.get("room")
        old_start = self.event.get("start_time")
        old_end = self.event.get("end_time")
        old_priority = self.event.get("priority", 3)
        old_is_hard = self.event.get("is_hard", False)
        event_id = self.event.get("id")
        was_armed = (event_id or 0) in getattr(reminder_scheduler, "_armed", {})

        self.event["title"] = clean_title
        self.event["room"] = clean_room
        self.event["start_time"] = new_start_iso
        self.event["end_time"] = new_end_iso
        self.event["priority"] = new_priority
        self.event["is_hard"] = new_is_hard

        # Cập nhật ngay vào store.events cục bộ để cả trang Lịch và Tìm kiếm phản ánh tức thì
        matched = False
        for e in store.events:
            if (event_id and e.get("id") == event_id) or (e is self.event) or (e.get("title") == old_title and e.get("start_time") == old_start):
                e["title"] = clean_title
                e["room"] = clean_room
                e["start_time"] = new_start_iso
                e["end_time"] = new_end_iso
                e["priority"] = new_priority
                e["is_hard"] = new_is_hard
                matched = True
                break
        if matched:
            store.set_events(store.events, demo=store.is_demo)

        def _parse_vn(iso_str):
            dt = datetime.fromisoformat(str(iso_str).replace("Z", "+00:00"))
            return dt.astimezone(VN_TZ) if dt.tzinfo is not None else dt.replace(tzinfo=VN_TZ)

        def _rearm_local(start_iso_val, start_hm):
            if not self.event.get("is_important"):
                return
            try:
                fire_dt = _parse_vn(start_iso_val) - timedelta(minutes=self.offset_minutes)
                reminder_scheduler.schedule(
                    event_id or 0,
                    fire_at=fire_dt.isoformat(),
                    title=self.event.get("title", "Event"),
                    room=self.event.get("room", ""),
                    start_time_str=start_hm,
                    offset_minutes=self.offset_minutes,
                    report_scheduled=False,
                )
            except Exception:
                pass

        # Cập nhật lại lịch báo thức cục bộ nếu sự kiện này đang bật thông báo
        if self.event.get("is_important") and time_changed:
            _rearm_local(new_start_iso, self.temp_start_time)

        def _rollback_local():
            self.event["title"] = old_title
            self.event["room"] = old_room
            self.event["start_time"] = old_start
            self.event["end_time"] = old_end
            self.event["priority"] = old_priority
            self.event["is_hard"] = old_is_hard
            for e in store.events:
                if (event_id and e.get("id") == event_id) or (e is self.event):
                    e["title"] = old_title
                    e["room"] = old_room
                    e["start_time"] = old_start
                    e["end_time"] = old_end
                    e["priority"] = old_priority
                    e["is_hard"] = old_is_hard
                    break
            store.set_events(store.events, demo=store.is_demo)
            if time_changed:
                if self.event.get("is_important") and was_armed and old_start:
                    try:
                        old_hm = _parse_vn(old_start).strftime("%H:%M")
                    except Exception:
                        old_hm = self.orig_start_time
                    _rearm_local(old_start, old_hm)
                elif not was_armed:
                    reminder_scheduler.cancel(event_id or 0)

        if event_id and getattr(api, "access_token", None):
            self._set_conflict_text("Saving changes to server...", is_error=False)

            def on_patch_success(req, res):
                if isinstance(res, dict):
                    self.event["title"] = res.get("title", clean_title)
                    self.event["room"] = res.get("room") or ""
                    self.event["start_time"] = res.get("start_time", new_start_iso)
                    self.event["end_time"] = res.get("end_time", new_end_iso)
                    self.event["priority"] = res.get("priority", new_priority)
                    self.event["is_hard"] = res.get("is_hard", new_is_hard)
                store.refresh(api)
                if self.on_saved:
                    self.on_saved(self.event)
                self.dismiss()

            def on_patch_fail(req, res):
                err_msg = format_api_error(res, fallback="Server rejected event update")
                _rollback_local()
                self._set_conflict_text(f"Server save error: {err_msg}", is_error=True)

            def on_patch_err(req, err):
                _rollback_local()
                self._set_conflict_text(f"Server connection error: {err}", is_error=True)

            payload = {
                "title": clean_title,
                "room": clean_room,
                "priority": new_priority,
                "is_hard": new_is_hard,
            }
            if time_changed:
                payload["start_time"] = new_start_iso
                payload["end_time"] = new_end_iso
                if self.orig_is_hard and not self.is_deadline:
                    payload["allow_hard_edit"] = True

            api.patch_event(
                event_id,
                payload=payload,
                on_success=on_patch_success,
                on_failure=on_patch_fail,
                on_error=on_patch_err,
            )
        else:
            if self.on_saved:
                self.on_saved(self.event)
            self.dismiss()


# ==============================================================================
# 1. MODAL: THÊM SỰ KIỆN THỦ CÔNG
# ==============================================================================
class AddEventModal(ModalView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        is_mobile = (platform in ["android", "ios"]) or (Window.width < dp(600))
        if is_mobile:
            self.size_hint = (0.92, None)
        else:
            self.size_hint = (None, None)
            self.width = min(dp(460), Window.width * 0.9)
        self.height = min(dp(640), Window.height * 0.9)
        self.auto_dismiss = False

        # Container chính
        layout = MDBoxLayout(
            orientation='vertical',
            padding=[dp(15), dp(12), dp(15), dp(12)],
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)]
        )
        layout.add_widget(
            MDLabel(
                text="Add New Event",
                font_style="Title",
                role="large",
                bold=True,
                size_hint_y=None,
                height=dp(36),
            )
        )

        scroll = ScrollView(size_hint=(1, 1))
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            padding=[dp(2), dp(4), dp(2), dp(4)],
            adaptive_height=True,
        )

        self.tf_title = MDTextField(MDTextFieldHintText(text="Event title"), mode="outlined")
        self.tf_room = MDTextField(MDTextFieldHintText(text="Room / Location (optional)"), mode="outlined")
        self.tf_date = ClickableTextField(
            MDTextFieldHintText(text="Date (tap to select)"),
            text=datetime.now().strftime("%Y-%m-%d"),
            mode="outlined",
            on_click=self.open_date_picker,
        )

        self.selected_kind = "TASK"
        self.selected_priority = 3
        self.selected_recurrence = None

        # Ô chọn loại sự kiện: Sử dụng ClickableTextField để mở popup KindPickerModal tức thì
        self.tf_kind = ClickableTextField(
            MDTextFieldHintText(text="Event type (tap to select)"),
            text="Task (TASK)",
            mode="outlined",
            on_click=self.open_kind_picker,
        )

        # Bộ chọn giờ 15 phút: từ 00:00 đến 23:45
        self.tf_start = ClickableTextField(
            MDTextFieldHintText(text="Start time (tap to select)"),
            text="08:00",
            mode="outlined",
            on_click=self.open_start_picker,
        )

        self.tf_end = ClickableTextField(
            MDTextFieldHintText(text="End time (tap to select)"),
            text="09:30",
            mode="outlined",
            on_click=self.open_end_picker,
        )

        self.tf_priority = ClickableTextField(
            MDTextFieldHintText(text="Priority (tap to select)"),
            text=PRIORITY_LABELS[3],
            mode="outlined",
            on_click=self.open_priority_picker,
        )

        self.tf_recurrence = ClickableTextField(
            MDTextFieldHintText(text="Repeat (optional)"),
            text="Does not repeat",
            mode="outlined",
            on_click=self.open_recurrence_picker,
        )
        default_repeat_end = (datetime.now().date() + timedelta(days=90)).isoformat()
        self.tf_recurrence_end = ClickableTextField(
            MDTextFieldHintText(text="Repeat until (max 1 year)"),
            text=default_repeat_end,
            mode="outlined",
            on_click=self.open_recurrence_end_picker,
        )
        self.tf_recurrence_end.disabled = True
        self.tf_recurrence_end.opacity = 0.45

        # Option: Cố định thời gian (is_hard)
        hard_row = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(36),
            spacing=dp(8),
        )
        self.chk_hard = MDCheckbox(
            active=False,
            size_hint=(None, None),
            size=(dp(34), dp(34)),
            pos_hint={'center_y': 0.5},
            color_active=[0, 51/255, 204/255, 1],
        )
        lbl_hard = Label(
            text="Fixed schedule block (is_hard)",
            font_size=dp(14),
            bold=True,
            color=(0.12, 0.14, 0.18, 1),
            halign="left",
            valign="middle",
        )
        lbl_hard.bind(size=lambda w, s: setattr(w, "text_size", (s[0], None)))
        hard_row.add_widget(self.chk_hard)
        hard_row.add_widget(lbl_hard)

        # Option: Đánh dấu Quan trọng (is_important)
        imp_row = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(36),
            spacing=dp(8),
        )
        self.chk_important = MDCheckbox(
            size_hint=(None, None),
            size=(dp(34), dp(34)),
            pos_hint={'center_y': 0.5},
            color_active=[0, 51/255, 204/255, 1],
        )
        lbl_chk = Label(
            text="Mark as Important (!)",
            font_size=dp(14),
            bold=True,
            color=(0.12, 0.14, 0.18, 1),
            halign="left",
            valign="middle",
        )
        lbl_chk.bind(size=lambda w, s: setattr(w, "text_size", (s[0], None)))
        imp_row.add_widget(self.chk_important)
        imp_row.add_widget(lbl_chk)

        content.add_widget(self.tf_title)
        content.add_widget(self.tf_room)
        content.add_widget(self.tf_kind)
        content.add_widget(self.tf_date)
        content.add_widget(self.tf_start)
        content.add_widget(self.tf_end)
        content.add_widget(self.tf_priority)
        content.add_widget(self.tf_recurrence)
        content.add_widget(self.tf_recurrence_end)
        content.add_widget(hard_row)
        content.add_widget(imp_row)

        self.lbl_status = MDLabel(
            text="",
            theme_text_color="Custom",
            text_color=(0.78, 0.08, 0.08, 1),
            bold=True,
            adaptive_height=True,
            size_hint_y=None,
        )
        self.lbl_status.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        content.add_widget(self.lbl_status)

        scroll.add_widget(content)
        layout.add_widget(scroll)

        # Mở rộng scrollview vừa đúng cách 10dp theo trục Y ngay trên nút lưu
        spacer_above_btn = Widget(size_hint_y=None, height=dp(10))
        layout.add_widget(spacer_above_btn)

        btn_box = MDBoxLayout(orientation='horizontal', spacing=dp(10), size_hint_y=None, height=dp(45))
        btn_save = MDButton(
            MDButtonText(
                text="SAVE",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            theme_width="Custom",
            size_hint_x=1,
            on_release=self.save_event,
        )
        btn_cancel = MDButton(
            MDButtonText(
                text="CANCEL",
                theme_text_color="Custom",
                text_color=[0, 51/255, 204/255, 1],
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
            on_release=self.dismiss,
        )

        btn_box.add_widget(btn_save)
        btn_box.add_widget(btn_cancel)
        layout.add_widget(btn_box)
        self.add_widget(layout)

    def open_date_picker(self):
        DatePickerModal(
            title="Select Event Date",
            current_date=self.tf_date.text.strip(),
            min_date=date(2020, 1, 1),
            days_ahead=730,
            on_select=lambda d: setattr(self.tf_date, "text", d),
        ).open()

    def open_priority_picker(self):
        PriorityPickerModal(
            current_priority=self.selected_priority,
            allow_auto=False,
            on_select=self._on_priority_selected,
        ).open()

    def open_recurrence_picker(self):
        RecurrencePickerModal(
            current_rule=self.selected_recurrence,
            on_select=self._on_recurrence_selected,
        ).open()

    def _on_recurrence_selected(self, val, label):
        self.selected_recurrence = val
        self.tf_recurrence.text = label
        if val is None:
            self.tf_recurrence_end.disabled = True
            self.tf_recurrence_end.opacity = 0.45
        else:
            self.tf_recurrence_end.disabled = False
            self.tf_recurrence_end.opacity = 1.0
            try:
                base_d = date.fromisoformat(self.tf_date.text.strip())
            except ValueError:
                base_d = datetime.now().date()
            span_days = 365 if val == "yearly" else 90
            self.tf_recurrence_end.text = (base_d + timedelta(days=span_days)).isoformat()

    def open_recurrence_end_picker(self):
        if self.selected_recurrence is None:
            return
        try:
            start_d = date.fromisoformat(self.tf_date.text.strip())
        except ValueError:
            start_d = datetime.now().date()
        DatePickerModal(
            title="Repeat Until",
            current_date=self.tf_recurrence_end.text.strip(),
            min_date=start_d,
            days_ahead=365,
            on_select=lambda d: setattr(self.tf_recurrence_end, "text", d),
        ).open()

    def _on_priority_selected(self, val):
        self.selected_priority = int(val)
        self.tf_priority.text = PRIORITY_LABELS.get(self.selected_priority, PRIORITY_LABELS[3])

    def open_kind_picker(self):
        """Mở popup chọn 1 trong 5 loại sự kiện theo quy chuẩn (Nhiệm vụ, Lớp học, Bài thi, Sự kiện, Hạn chót)."""
        KindPickerModal(
            current_kind=self.selected_kind,
            on_select=self.set_kind
        ).open()

    def set_kind(self, display_name, kind_val):
        """Cập nhật loại sự kiện, độ ưu tiên mặc định và is_hard tương ứng."""
        self.selected_kind = kind_val
        self.tf_kind.text = f"{display_name} ({kind_val})"
        default_prio = 1 if kind_val in ("EXAM", "DEADLINE") else (2 if kind_val == "CLASS" else 3)
        self.selected_priority = default_prio
        self.tf_priority.text = PRIORITY_LABELS[default_prio]
        self.chk_hard.active = kind_val in ("CLASS", "EXAM")
        if kind_val == "DEADLINE":
            self.tf_end.text = self.tf_start.text
            self.tf_end.disabled = True
            self.tf_end.opacity = 0.5
        else:
            self.tf_end.disabled = False
            self.tf_end.opacity = 1.0

    def open_start_picker(self):
        """Mở popup chọn giờ bắt đầu (hoặc hạn chót nếu là DEADLINE)."""
        title = "Select Deadline" if self.selected_kind == "DEADLINE" else "Select Start Time"
        Time30mPickerModal(
            title=title,
            current_time=self.tf_start.text,
            on_select=self._on_start_selected
        ).open()

    def _on_start_selected(self, t):
        self.tf_start.text = t
        if self.selected_kind == "DEADLINE":
            self.tf_end.text = t

    def open_end_picker(self):
        """Mở popup chọn giờ kết thúc (bỏ qua nếu là DEADLINE)."""
        if self.selected_kind == "DEADLINE":
            return
        Time30mPickerModal(
            title="Select End Time",
            current_time=self.tf_end.text,
            min_time=self.tf_start.text,
            min_exclusive=True,
            on_select=lambda t: setattr(self.tf_end, 'text', t)
        ).open()

    def save_event(self, instance):
        """Kiểm tra tính hợp lệ, kiểm tra trùng lịch và lưu sự kiện vào hệ thống."""
        self.lbl_status.text = ""
        title = self.tf_title.text.strip()
        room = self.tf_room.text.strip()
        date_str = self.tf_date.text.strip()
        start_str = self.tf_start.text.strip()
        end_str = self.tf_end.text.strip()
        is_imp = bool(self.chk_important.active)
        is_hard_val = bool(self.chk_hard.active)
        prio_val = self.selected_priority

        if not title:
            self._set_error("Event title cannot be empty!")
            return

        fmt = "%H:%M"
        try:
            start_t = datetime.strptime(start_str, fmt).time()
            datetime.strptime(date_str, "%Y-%m-%d")
            if self.selected_kind == "DEADLINE":
                end_t = start_t
                end_str = start_str
            else:
                end_t = datetime.strptime(end_str, fmt).time()
        except ValueError:
            self._set_error("Invalid date (YYYY-MM-DD) or time (HH:MM) format!")
            return

        start_dt = datetime.combine(datetime.strptime(date_str, "%Y-%m-%d").date(), start_t)
        end_dt = datetime.combine(datetime.strptime(date_str, "%Y-%m-%d").date(), end_t)
        duration = int((end_dt - start_dt).total_seconds() / 60)
        if duration <= 0 and self.selected_kind != "DEADLINE":
            self._set_error("End time must be after start time!")
            return

        # Kiểm tra trùng lịch trước khi lưu (chỉ kiểm đơn ngày khi không đặt lặp)
        rec_rule = self.selected_recurrence
        rec_end = self.tf_recurrence_end.text.strip() if rec_rule else None
        if not rec_rule:
            overlaps = check_event_conflict(start_dt, end_dt, is_deadline=(self.selected_kind == "DEADLINE"))
            if overlaps:
                ov = overlaps[0]
                try:
                    ov_s = datetime.fromisoformat(ov['start_time']).strftime('%H:%M')
                    ov_e = datetime.fromisoformat(ov['end_time']).strftime('%H:%M')
                    self._set_error(f"Conflict with '{ov.get('title')}' ({ov_s} - {ov_e})!")
                except Exception:
                    self._set_error(f"Conflict with '{ov.get('title')}'!")
                return

        # Chuẩn bị timestamp định dạng ISO 8601 kèm múi giờ +07:00
        start_iso = f"{date_str}T{start_str}:00+07:00"
        end_iso = start_iso if self.selected_kind == "DEADLINE" else f"{date_str}T{end_str}:00+07:00"

        self.lbl_status.text = "Saving event to schedule..."
        self.lbl_status.theme_text_color = "Custom"
        self.lbl_status.text_color = (0.3, 0.35, 0.45, 1)

        # Nếu đã đăng nhập và kết nối máy chủ: gửi qua POST /api/v1/events kèm priority, is_hard & recurrence
        if getattr(api, "access_token", None):
            def _send_create(resolutions=None):
                def on_create_fail(req, res):
                    detail = res.get("detail") if isinstance(res, dict) else None
                    if (
                        getattr(req, "resp_status", None) == 409
                        and isinstance(detail, dict)
                        and detail.get("code") == "RECURRENCE_CONFLICTS"
                    ):
                        self.lbl_status.text = ""
                        RecurrenceConflictModal(
                            conflicts=detail.get("conflicts") or [],
                            on_confirm=lambda chosen: _send_create(chosen),
                        ).open()
                        return
                    self._set_error(format_api_error(res, fallback="Could not save event on server."))

                def on_create_err(req, err):
                    self._set_error(f"Connection error: {err}")

                api.create_event(
                    title=title,
                    start_time=start_iso,
                    end_time=end_iso,
                    kind=self.selected_kind,
                    room=room or None,
                    is_important=is_imp,
                    priority=prio_val,
                    is_hard=is_hard_val,
                    recurrence_rule=rec_rule,
                    recurrence_end_date=rec_end,
                    conflict_resolutions=resolutions,
                    on_success=lambda req, res: self._on_committed(res, title, is_imp, date_str, start_str, room=room or ""),
                    on_failure=on_create_fail,
                    on_error=on_create_err,
                )

            _send_create(None)
        else:
            if rec_rule:
                self._set_error("Recurring events require server login.")
                return
            self._save_local_event(title, room, date_str, start_str, end_str, is_imp, duration, prio_val, is_hard_val)

    def _on_committed(self, res, title, is_imp, date_str, start_str, room=""):
        # Lấy event_id từ kết quả trả về của API (hỗ trợ cả EventOut và CommitImportResponse)
        ev_id = 0
        if isinstance(res, dict):
            ev_id = res.get("id") or 0
            if not ev_id and "events" in res and isinstance(res["events"], list) and res["events"]:
                ev_id = res["events"][0].get("id") or 0

        # Nếu được đánh dấu là sự kiện quan trọng:
        if is_imp:
            try:
                start_dt = datetime.fromisoformat(f"{date_str}T{start_str}:00").replace(tzinfo=VN_TZ)
                fire_at = (start_dt - timedelta(minutes=30)).isoformat()
            except Exception:
                fire_at = f"{date_str}T{start_str}:00+07:00"
            reminder_scheduler.schedule(
                ev_id or 0,
                fire_at=fire_at,
                title=title,
                room=room,
                start_time_str=start_str,
                offset_minutes=30,
                report_scheduled=False,
            )
            if ev_id and getattr(api, "access_token", None):
                api.audit_reminder(ev_id, offset_minutes=30, scheduled_on_device_at=datetime.now(VN_TZ).isoformat())

        store.refresh(api)
        self.dismiss()

    def _save_local_event(self, title, room, date_str, start_str, end_str, is_imp, duration, priority=3, is_hard=None):
        start_iso = f"{date_str}T{start_str}:00+07:00"
        end_iso = start_iso if self.selected_kind == "DEADLINE" else f"{date_str}T{end_str}:00+07:00"
        resolved_hard = (self.selected_kind in ("CLASS", "EXAM")) if is_hard is None else bool(is_hard)
        new_ev = {
            "id": int(datetime.now().timestamp()),
            "title": title,
            "room": room or "",
            "kind": self.selected_kind,
            "source": "MANUAL",
            "start_time": start_iso,
            "end_time": end_iso,
            "is_hard": resolved_hard,
            "priority": int(priority),
            "is_important": is_imp,
        }
        store.events.append(new_ev)
        store.set_events(store.events, demo=store.is_demo)
        if is_imp:
            try:
                start_dt = datetime.fromisoformat(start_iso)
                fire_at = (start_dt - timedelta(minutes=30)).isoformat()
            except Exception:
                fire_at = start_iso
            reminder_scheduler.schedule(new_ev["id"], fire_at=fire_at, title=title, room=room or "", start_time_str=start_str, offset_minutes=30)
        self.dismiss()

    def _set_error(self, message):
        self.lbl_status.text = f"Error: {message}"
        self.lbl_status.theme_text_color = "Custom"
        self.lbl_status.text_color = (0.78, 0.08, 0.08, 1)


# ==============================================================================
# 2. MODAL: IMPORT LỊCH - BƯỚC 1 (Chọn & Tải File .csv, .txt, .png, .jpeg)
# ==============================================================================
class ImportStep1Modal(ModalView):
    """
    Hộp thoại Import Lịch (Bước 1):
    - Cho phép người dùng chọn tệp thời khóa biểu định dạng bảng (.csv, .txt, .md)
      hoặc ảnh chụp thời khóa biểu (.png, .jpg, .jpeg).
    - Được thiết kế giao diện linh hoạt (Responsive): Căn giữa gọn gàng trên Desktop/PC
      toàn màn hình, không bị tràn dãn bất hợp lý.
    - Cấu trúc 3 phần rõ ràng:
      + Phần trên: Tiêu đề và lời dẫn hướng dẫn.
      + Phần giữa: Ô khung hiển thị quy cách file hỗ trợ, trạng thái tệp và nút chọn tệp.
      + Phần dưới: Thanh điều hướng gồm nút Phân tích và Hủy.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.auto_dismiss = False

        # Thiết lập kích thước Responsive:
        # Trên PC (màn hình lớn), cố định kích thước tối đa để không bị dồn lệch xuống nửa dưới.
        # Trên thiết bị di động (Android/iOS), đặt tỷ lệ khung hình phù hợp.
        is_pc = (platform not in ['android', 'ios']) and (Window.width >= dp(700))
        if is_pc:
            self.size_hint = (None, None)
            self.width = min(dp(540), Window.width * 0.9)
            self.height = min(dp(480), Window.height * 0.85)
        else:
            self.size_hint = (0.92, None)
            self.height = dp(460)

        # Container chính của Modal
        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(20),
            spacing=dp(12),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)]
        )

        # 1. KHUNG TIÊU ĐỀ Ở TRÊN CÙNG
        header_box = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            adaptive_height=True,
            spacing=dp(4)
        )
        header_box.add_widget(
            MDLabel(
                text="Import Schedule (Step 1/3)",
                font_style="Title",
                role="large",
                bold=True,
                adaptive_height=True,
                size_hint_y=None,
            )
        )
        header_box.add_widget(
            MDLabel(
                text="Upload timetable file to automatically recognize classes and events",
                theme_text_color="Hint",
                font_style="Body",
                role="small",
                adaptive_height=True,
                size_hint_y=None,
            )
        )
        layout.add_widget(header_box)

        # 2. KHU VỰC Ở GIỮA: Ô TRỐNG HIỂN THỊ YÊU CẦU ĐỊNH DẠNG VÀ TỆP ĐÃ CHỌN
        # Sử dụng size_hint_y=1 để chiếm trọn không gian phần giữa một cách cân đối
        self.middle_card = MDBoxLayout(
            orientation='vertical',
            size_hint=(1, 1),
            padding=[dp(16), dp(16), dp(16), dp(16)],
            spacing=dp(10),
            md_bg_color=[0.96, 0.97, 0.99, 1],
            radius=[dp(10)]
        )
        with self.middle_card.canvas.before:
            Color(0.80, 0.84, 0.90, 1)
            self.middle_border = Line(rounded_rectangle=[0, 0, 100, 100, dp(10)], width=1.1)
        self.middle_card.bind(pos=self._update_middle_border, size=self._update_middle_border)

        # Icon tải lên tệp
        icon_upload = MDIconButton(
            icon="file-upload-outline",
            theme_icon_color="Custom",
            icon_color=[0, 51/255, 204/255, 1],
            pos_hint={"center_x": 0.5},
            size_hint_y=None,
            height=dp(42)
        )
        icon_upload.bind(on_release=self.open_file_manager)
        self.middle_card.add_widget(icon_upload)

        # Tiêu đề yêu cầu định dạng
        lbl_format_title = MDLabel(
            text="Supported file formats:",
            bold=True,
            halign="center",
            font_style="Body",
            role="medium",
            adaptive_height=True,
            size_hint_y=None,
        )
        lbl_format_desc = MDLabel(
            text="Supported: .csv, .txt, .md, .pdf, .png, .jpg, .jpeg, .webp, .bmp, .tif\n(Timetable screenshot, PDF, or spreadsheet table)",
            halign="center",
            theme_text_color="Hint",
            font_style="Body",
            role="small",
            adaptive_height=True,
            size_hint_y=None,
        )
        self.middle_card.add_widget(lbl_format_title)
        self.middle_card.add_widget(lbl_format_desc)

        # Nhãn hiển thị trạng thái tệp đã chọn
        self.lbl_file = MDLabel(
            text="No file selected",
            theme_text_color="Hint",
            halign="center",
            bold=True,
            font_style="Body",
            role="medium",
            adaptive_height=True,
            size_hint_y=None,
        )
        self.lbl_file.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        self.middle_card.add_widget(self.lbl_file)

        # Vòng xoay loading hiển thị khi đang tải lên và phân tích tệp
        self.loading_spinner = MDCircularProgressIndicator(
            size_hint=(None, None),
            size=(dp(36), 0),
            pos_hint={"center_x": 0.5},
            color=[0, 51/255, 204/255, 1],
            opacity=0,
            active=False,
        )
        self.middle_card.add_widget(self.loading_spinner)

        # Nút nhấn mở File Manager
        btn_select = MDButton(
            MDButtonText(text="CHOOSE FILE FROM DEVICE"),
            style="elevated",
            pos_hint={"center_x": 0.5},
            size_hint_y=None,
            height=dp(38),
            on_release=self.open_file_manager,
        )
        self.middle_card.add_widget(btn_select)
        layout.add_widget(self.middle_card)

        # 3. THANH NÚT ĐIỀU HƯỚNG DƯỚI CÙNG
        btn_box = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(10),
            size_hint_y=None,
            height=dp(48)
        )
        self.btn_analyze_text = MDButtonText(text="ANALYZE", text_color=[1, 1, 1, 1])
        self.btn_analyze = MDButton(
            self.btn_analyze_text,
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            size_hint_x=0.5,
            on_release=self.analyze_data,
            disabled=True,
        )
        btn_cancel = MDButton(
            MDButtonText(text="CANCEL"),
            style="outlined",
            size_hint_x=0.5,
            on_release=self.dismiss,
        )

        btn_box.add_widget(self.btn_analyze)
        btn_box.add_widget(btn_cancel)
        layout.add_widget(btn_box)
        self.add_widget(layout)

        # Cấu hình File Manager hỗ trợ cả CSV/TXT và ảnh PNG/JPEG/JPG
        # Tắt preview=True để tránh lỗi FitImage phóng to tràn khung trên màn hình PC toàn màn hình
        self.file_manager = MDFileManager(
            exit_manager=self.exit_manager,
            select_path=self.select_path,
            preview=False,
        )
        self.file_manager.ext = [
            ".csv", ".txt", ".md", ".pdf", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".tif",
            ".CSV", ".TXT", ".MD", ".PDF", ".PNG", ".JPG", ".JPEG", ".WEBP", ".BMP", ".TIFF", ".TIF",
        ]
        self.selected_path = None

    def _update_middle_border(self, instance, value):
        """Cập nhật tọa độ viền bo góc khi widget thay đổi vị trí hoặc kích thước"""
        if hasattr(self, 'middle_border') and hasattr(self, 'middle_card'):
            self.middle_border.rounded_rectangle = [
                self.middle_card.x, self.middle_card.y,
                self.middle_card.width, self.middle_card.height, dp(10)
            ]

    def open_file_manager(self, instance):
        """
        Mở trình chọn tệp phù hợp theo nền tảng:
        - Android: dùng Android SAF Intent trực tiếp qua jnius (tránh plyer fail silently).
        - PC (Windows/Linux/macOS): dùng MDFileManager mặc định của KivyMD.
        """
        if platform == "android":
            self._open_android_saf_picker()
            return

        start_dir = os.path.expanduser("~")
        if not os.path.exists(start_dir):
            start_dir = "."
        self.file_manager.show(start_dir)

    def _open_android_saf_picker(self):
        """
        Mở Android Storage Access Framework (SAF) file picker qua jnius.
        Kết quả trả về qua onActivityResult → _on_android_file_selected.
        """
        try:
            from jnius import autoclass  # type: ignore
            from android import activity as android_activity  # type: ignore

            Intent = autoclass("android.content.Intent")
            intent = Intent(Intent.ACTION_OPEN_DOCUMENT)
            intent.addCategory(Intent.CATEGORY_OPENABLE)
            intent.setType("*/*")
            # Cho phép nhiều MIME type
            mime_types = [
                "text/csv", "text/plain", "text/markdown",
                "application/pdf",
                "image/png", "image/jpeg", "image/webp", "image/bmp", "image/tiff",
            ]
            String = autoclass("java.lang.String")
            mime_array = mime_types
            intent.putExtra(
                Intent.EXTRA_MIME_TYPES,
                mime_array,
            )

            # Đăng ký callback onActivityResult trước khi startActivityForResult
            android_activity.bind(on_activity_result=self._on_saf_result)

            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            PythonActivity.mActivity.startActivityForResult(intent, 9001)
        except Exception as exc:
            # Fallback sang plyer nếu jnius không khả dụng
            self.lbl_file.text = f"[fallback] {exc}"
            try:
                from plyer import filechooser  # type: ignore
                filechooser.open_file(
                    on_selection=self._on_plyer_file_selected,
                    filters=["*.csv", "*.txt", "*.md", "*.pdf",
                             "*.png", "*.jpg", "*.jpeg", "*.webp", "*.bmp", "*.tif", "*.tiff"],
                )
            except Exception as exc2:
                self.lbl_file.text = f"Cannot open file picker: {exc2}"
                self.lbl_file.theme_text_color = "Error"

    def _on_saf_result(self, requestCode, resultCode, data):
        """Callback từ Android onActivityResult khi SAF picker trả về."""
        from android import activity as android_activity  # type: ignore
        android_activity.unbind(on_activity_result=self._on_saf_result)

        RESULT_OK = -1  # Activity.RESULT_OK
        if requestCode != 9001 or resultCode != RESULT_OK or data is None:
            return

        uri = data.getData()
        if uri is None:
            return

        # Copy content URI → file tạm trên worker thread để không làm đơ UI
        self.lbl_file.text = "Loading selected file..."
        self.lbl_file.theme_text_color = "Primary"
        self.btn_analyze.disabled = True
        threading.Thread(
            target=self._copy_uri_and_select,
            args=(uri,),
            daemon=True,
        ).start()

    def _copy_uri_and_select(self, uri):
        """
        Đọc nội dung file từ content URI qua ContentResolver trên background thread,
        stream ra file tạm trong app private dir, rồi gọi select_path() trên main thread.
        """
        stream = None
        cursor = None
        try:
            from jnius import autoclass  # type: ignore
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            activity = PythonActivity.mActivity
            if activity is None:
                raise RuntimeError("Android activity unavailable")
            cr = activity.getContentResolver()

            # Lấy tên file gốc từ metadata
            OpenableColumns = autoclass("android.provider.OpenableColumns")

            original_name = "imported_schedule"
            try:
                cursor = cr.query(uri, None, None, None, None)
                if cursor is not None and cursor.moveToFirst():
                    idx = cursor.getColumnIndex(OpenableColumns.DISPLAY_NAME)
                    if idx >= 0:
                        candidate = cursor.getString(idx)
                        if candidate:
                            original_name = os.path.basename(str(candidate)) or original_name
            except Exception:
                pass
            finally:
                if cursor is not None:
                    try:
                        cursor.close()
                    except Exception:
                        pass

            # Stream bytes theo từng chunk ra file tạm (chuyển signed Java byte -> 0..255)
            stream = cr.openInputStream(uri)
            if stream is None:
                raise RuntimeError("Cannot open selected file stream")

            tmp_dir = activity.getFilesDir().getAbsolutePath()
            tmp_path = os.path.join(tmp_dir, original_name)
            byte_arr = [0] * 8192
            with open(tmp_path, "wb") as f:
                while True:
                    n = stream.read(byte_arr)
                    if n < 0:
                        break
                    if n > 0:
                        f.write(bytes(b & 0xFF for b in byte_arr[:n]))

            Clock.schedule_once(lambda dt, p=tmp_path: self.select_path(p), 0)
        except Exception as exc:
            err_msg = str(exc)

            def _show_err(_dt, msg=err_msg):
                self.lbl_file.text = f"Error reading file: {msg}"
                self.lbl_file.theme_text_color = "Error"

            Clock.schedule_once(_show_err, 0)
        finally:
            if stream is not None:
                try:
                    stream.close()
                except Exception:
                    pass
            try:
                import jnius
                jnius.detach()
            except Exception:
                pass

    def _on_plyer_file_selected(self, selection):
        """Fallback callback từ plyer.filechooser."""
        if selection:
            Clock.schedule_once(lambda dt: self.select_path(selection[0]), 0)

    def _on_android_file_selected(self, selection):
        """
        Callback nhận danh sách đường dẫn từ plyer.filechooser trên Android.
        Đẩy việc cập nhật giao diện về luồng chính bằng Clock.schedule_once.
        """
        if selection and len(selection) > 0:
            selected_file = selection[0]
            Clock.schedule_once(lambda dt: self.select_path(selected_file), 0)

    def select_path(self, path: str):
        if not path:
            return
        # Content URI từ SAF (đã được copy sang tmp bởi _copy_uri_and_select)
        # Chỉ kiểm tra isdir; không gọi isfile vì file tạm đã tồn tại
        if os.path.isdir(path):
            return
        self.selected_path = path
        filename = os.path.basename(path)
        self.lbl_file.text = f"Selected: {filename}"
        self.lbl_file.theme_text_color = "Primary"
        self.btn_analyze.disabled = False
        self.btn_analyze_text.text = "ANALYZE"
        self.exit_manager()

    def exit_manager(self, *args):
        self.file_manager.close()

    def _set_loading(self, is_loading):
        """Bật/tắt vòng xoay loading khi tải và phân tích file."""
        if hasattr(self, "loading_spinner"):
            self.loading_spinner.active = is_loading
            self.loading_spinner.opacity = 1 if is_loading else 0
            self.loading_spinner.height = dp(36) if is_loading else 0

    def analyze_data(self, instance):
        if not self.selected_path or not os.path.isfile(self.selected_path):
            self.lbl_file.text = "Error: File does not exist or none selected!"
            self.lbl_file.theme_text_color = "Error"
            return
            
        self.lbl_file.text = "Uploading and analyzing file..."
        self.lbl_file.theme_text_color = "Hint"
        self.btn_analyze.disabled = True
        self.btn_analyze_text.text = "ANALYZING..."
        self._set_loading(True)

        api.upload_timetable_file(
            file_path=self.selected_path,
            on_success=self.on_parse_success,
            on_failure=self.on_parse_failure,
            on_error=self.on_parse_error,
        )
        
    def on_parse_success(self, req, result):
        self._set_loading(False)
        self.btn_analyze.disabled = False
        self.btn_analyze_text.text = "ANALYZE"
        try:
            self.dismiss()
            ImportStep2Modal(preview_data=result).open()
        except Exception as e:
            self.lbl_file.text = f"Error displaying data: {e}"
            self.lbl_file.theme_text_color = "Error"

    def on_parse_failure(self, req, res):
        self._set_loading(False)
        self.btn_analyze.disabled = False
        self.btn_analyze_text.text = "ANALYZE"
        error_msg = "Cannot parse file"
        if isinstance(res, dict):
            detail = res.get("detail", error_msg)
            if isinstance(detail, dict):
                error_msg = detail.get("message", str(detail))
            elif isinstance(detail, str):
                error_msg = detail
        elif isinstance(res, str):
            error_msg = res

        # Chỉ hiển thị thông báo OCR chưa khả dụng khi thiếu Tesseract/Pillow trên server
        if (
            "Tesseract OCR engine is not installed" in error_msg
            or "Pillow and pytesseract are not installed" in error_msg
            or "Pillow and pytesseract are required" in error_msg
        ):
            error_msg = "Image import is currently unavailable. Please upload a .csv or .txt file instead."

        self.lbl_file.text = f"Error: {error_msg}"
        self.lbl_file.theme_text_color = "Error"

    def on_parse_error(self, req, err):
        self._set_loading(False)
        self.btn_analyze.disabled = False
        self.btn_analyze_text.text = "ANALYZE"
        self.lbl_file.text = f"Error: {err}"
        self.lbl_file.theme_text_color = "Error"


def _normalize_input_date(raw_text):
    """accept YYYY-MM-DD, DD/MM/YYYY, or DD-MM-YYYY and return ISO YYYY-MM-DD."""
    cleaned = (raw_text or "").strip()
    if not cleaned:
        return ""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", cleaned):
        y, m, d = map(int, cleaned.split("-"))
        return date(y, m, d).isoformat()
    match = re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", cleaned)
    if match:
        d, m, y = map(int, match.groups())
        return date(y, m, d).isoformat()
    raise ValueError(f"Invalid date '{cleaned}'. Use YYYY-MM-DD or DD/MM/YYYY.")


_REQUIRED_IMPORT_FIELDS = (
    ("title", "title"), ("weekday", "weekday"), ("start_time", "start time"), ("end_time", "end time"),
    ("first_date", "first date"), ("last_date", "last date"),
)


def missing_import_fields(row):
    """names of the required fields a row still lacks; the weekday is only required for classes."""
    is_class = str(row.get("kind") or "CLASS").upper() == "CLASS"
    return [label for key, label in _REQUIRED_IMPORT_FIELDS
            if (key != "weekday" or is_class) and not str(row.get(key) or "").strip()]


def _default_row_fields(invalid_row):
    """build editable 9-column dict from server prefill with safe defaults."""
    pre = invalid_row.get("prefill") or {}
    return {
        "line_number": int(invalid_row.get("line_number") or 1),
        "course_code": str(pre.get("course_code") or ""),
        "title": str(pre.get("title") or ""),
        "kind": str(pre.get("kind") or "CLASS").upper(),
        "weekday": str(pre.get("weekday") or ""),
        "start_time": str(pre.get("start_time") or ""),
        "end_time": str(pre.get("end_time") or ""),
        "room": str(pre.get("room") or ""),
        "first_date": str(pre.get("first_date") or ""),
        "last_date": str(pre.get("last_date") or ""),
    }


class EditImportRowModal(ModalView):
    """modal allowing manual correction of a single invalid import row."""

    def __init__(self, initial_data, on_save=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.92, 0.88)
        self.auto_dismiss = False
        self.initial_data = dict(initial_data or {})
        self.on_save = on_save

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)],
        )
        line_no = self.initial_data.get("line_number", 1)
        layout.add_widget(
            MDLabel(
                text=f"Edit Import Row (Line {line_no})",
                font_style="Title",
                role="medium",
                bold=True,
                size_hint_y=None,
                height=dp(32),
            )
        )

        missing = missing_import_fields(self.initial_data)
        if missing:
            lbl_missing = MDLabel(
                text=f"Missing: {', '.join(missing)}. Dates may be pre-filled with the whole semester; "
                     "change them if this course runs on other dates.",
                theme_text_color="Custom",
                text_color=[0.8, 0.45, 0, 1],
                adaptive_height=True,
                size_hint_y=None,
            )
            lbl_missing.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
            layout.add_widget(lbl_missing)

        scroll = ScrollView()
        form = MDBoxLayout(orientation="vertical", spacing=dp(8), adaptive_height=True, padding=[0, dp(4), 0, dp(4)])
        self.fields = {}
        specs = [
            ("course_code", "Course Code (optional)", self.initial_data.get("course_code", "")),
            ("title", "Course / Event Title *", self.initial_data.get("title", "")),
            ("kind", "Kind (CLASS / EXAM / DEADLINE / EVENT) *", self.initial_data.get("kind", "CLASS")),
            ("weekday", "Weekday(s): MON,WED or MON-SAT", self.initial_data.get("weekday", "")),
            ("start_time", "Start Time (HH:MM) *", self.initial_data.get("start_time", "")),
            ("end_time", "End Time (HH:MM) *", self.initial_data.get("end_time", "")),
            ("room", "Room (optional)", self.initial_data.get("room", "")),
            ("first_date", "First Date (YYYY-MM-DD or DD/MM/YYYY) *", self.initial_data.get("first_date", "")),
            ("last_date", "Last Date (YYYY-MM-DD or DD/MM/YYYY) *", self.initial_data.get("last_date", "")),
        ]
        for key, hint, val in specs:
            tf = MDTextField(
                MDTextFieldHintText(text=hint),
                text=str(val or ""),
                mode="outlined",
            )
            self.fields[key] = tf
            form.add_widget(tf)

        scroll.add_widget(form)
        layout.add_widget(scroll)

        self.lbl_err = MDLabel(
            text="",
            theme_text_color="Error",
            adaptive_height=True,
            size_hint_y=None,
        )
        self.lbl_err.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
        layout.add_widget(self.lbl_err)

        actions = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(46))
        actions.add_widget(
            MDButton(
                MDButtonText(text="SAVE ROW", text_color=[1, 1, 1, 1]),
                style="filled",
                theme_bg_color="Custom",
                md_bg_color=[0, 51 / 255, 204 / 255, 1],
                size_hint_x=0.65,
                on_release=self._save,
            )
        )
        actions.add_widget(
            MDButton(
                MDButtonText(text="CANCEL"),
                style="outlined",
                size_hint_x=0.35,
                on_release=self.dismiss,
            )
        )
        layout.add_widget(actions)
        self.add_widget(layout)

    def _save(self, *args):
        raw_first = self.fields["first_date"].text.strip()
        raw_last = self.fields["last_date"].text.strip()
        try:
            norm_first = _normalize_input_date(raw_first)
            norm_last = _normalize_input_date(raw_last)
        except ValueError as exc:
            self.lbl_err.text = str(exc)
            return

        payload = {
            "line_number": int(self.initial_data.get("line_number") or 1),
            "course_code": self.fields["course_code"].text.strip(),
            "title": self.fields["title"].text.strip(),
            "kind": (self.fields["kind"].text.strip() or "CLASS").upper(),
            "weekday": self.fields["weekday"].text.strip().upper() or None,
            "start_time": self.fields["start_time"].text.strip(),
            "end_time": self.fields["end_time"].text.strip(),
            "room": self.fields["room"].text.strip() or None,
            "first_date": norm_first,
            "last_date": norm_last,
        }
        if payload["kind"] == "DEADLINE":
            if payload["start_time"] and not payload["end_time"]:
                payload["end_time"] = payload["start_time"]
            elif payload["end_time"] and not payload["start_time"]:
                payload["start_time"] = payload["end_time"]
            if norm_first and not norm_last:
                norm_last = norm_first
                payload["last_date"] = norm_last
        missing = missing_import_fields(payload)
        if missing:
            self.lbl_err.text = f"Please fill: {', '.join(missing)}."
            return
        if self.on_save:
            self.on_save(payload)
        self.dismiss()


# ==============================================================================
# 3. MODAL: IMPORT LỊCH - BƯỚC 2 (Review & Fix Lỗi)
# Dùng MDBoxLayout thay cho MDCard để tránh lỗi FBO crash trên GPU OpenGL
# ==============================================================================
class ImportStep2Modal(ModalView):
    def __init__(self, preview_data, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.95, 0.92)
        self.auto_dismiss = False
        self.preview_data = preview_data or {}

        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(12),
            spacing=dp(6),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)]
        )
        layout.add_widget(
            MDLabel(
                text="Preview & Review (Step 2/3)",
                font_style="Title",
                bold=True,
                size_hint_y=None,
                height=dp(28),
            )
        )

        self.valid_rows = list(self.preview_data.get("valid_rows", []))
        raw_invalid_rows = self.preview_data.get("invalid_rows", [])
        # Không hiển thị cảnh báo độ tự tin OCR kỹ thuật lên giao diện người dùng
        self.invalid_rows = [
            row
            for row in raw_invalid_rows
            if row.get("error_code") != "OCR_LOW_CONFIDENCE"
            and "ocr confidence" not in str(row.get("error_message", "")).lower()
        ]
        self.corrected_rows = {}
        self.skipped_lines = set()
        self._invalid_card_refs = {}

        self.lbl_summary = MDLabel(
            text="",
            theme_text_color="Hint",
            size_hint_y=None,
            adaptive_height=True,
        )
        self.lbl_summary.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
        layout.add_widget(self.lbl_summary)

        # quick batch-date bar when any row is missing first_date or last_date
        needs_dates = any(
            row.get("error_code") in ("EMPTY_FIRST_DATE", "EMPTY_LAST_DATE")
            for row in self.invalid_rows
        )
        if needs_dates:
            # Sắp xếp 2 ô ngày thành 1 hàng (50% - 50%) và nút APPLY ALL ở dưới để tiêu đề không bị tràn khung
            batch_box = MDBoxLayout(
                orientation='vertical',
                spacing=dp(4),
                size_hint_y=None,
                adaptive_height=True,
                padding=[dp(8), dp(6), dp(8), dp(6)],
                md_bg_color=[0.94, 0.96, 1.0, 1.0],
                radius=[dp(8)],
            )
            dates_row = MDBoxLayout(
                orientation='horizontal',
                spacing=dp(8),
                size_hint_y=None,
                height=dp(44),
            )
            self.tf_batch_first = MDTextField(
                MDTextFieldHintText(text="First (DD/MM/YYYY)"),
                mode="outlined",
                size_hint_x=0.5,
            )
            self.tf_batch_last = MDTextField(
                MDTextFieldHintText(text="Last (DD/MM/YYYY)"),
                mode="outlined",
                size_hint_x=0.5,
            )
            dates_row.add_widget(self.tf_batch_first)
            dates_row.add_widget(self.tf_batch_last)

            btn_apply_dates = Button(
                text="APPLY ALL",
                font_size=dp(12),
                bold=True,
                background_normal='',
                background_color=[0, 51 / 255, 204 / 255, 1],
                color=[1, 1, 1, 1],
                size_hint=(1, None),
                height=dp(32),
                on_release=self._apply_batch_dates,
            )
            batch_box.add_widget(dates_row)
            batch_box.add_widget(btn_apply_dates)
            layout.add_widget(batch_box)

        # Để size_hint=(1, 1) không ép min_y để ScrollView tự mở rộng xuống dưới lấp đầy khoảng trống còn lại
        scroll = ScrollView(size_hint=(1, 1))
        self.list_layout = MDBoxLayout(orientation='vertical', spacing=dp(10), adaptive_height=True)

        # Render Thẻ Xanh (Hợp lệ) bằng MDBoxLayout (tránh FBO ripple crash)
        for row in self.valid_rows:
            card = MDBoxLayout(
                orientation='vertical',
                md_bg_color=[0.9, 1.0, 0.9, 1.0],
                size_hint_y=None,
                adaptive_height=True,
                padding=dp(10),
                spacing=dp(4),
                radius=[dp(8)],
            )
            title_text = f"[{row.get('kind', 'CLASS')}] {row.get('course_code', '')} {row.get('title', '')}".strip()
            time_text = f"{row.get('weekday') or ''} {row.get('start_time')} - {row.get('end_time')} | Room: {row.get('room') or 'Unknown'}"
            date_text = f"From {row.get('first_date')} to {row.get('last_date')}"

            for lbl_kwargs in (
                {"text": title_text, "bold": True},
                {"text": time_text, "theme_text_color": "Secondary"},
                {"text": date_text, "theme_text_color": "Hint"},
            ):
                lbl = MDLabel(size_hint_y=None, adaptive_height=True, **lbl_kwargs)
                lbl.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
                card.add_widget(lbl)
            self.list_layout.add_widget(card)

        # Render Thẻ Vàng (Lỗi) với nút Edit và Skip cho từng dòng
        for row in self.invalid_rows:
            line_no = int(row.get("line_number") or 0)
            card = MDBoxLayout(
                orientation='vertical',
                md_bg_color=[1.0, 0.95, 0.85, 1.0],
                size_hint_y=None,
                adaptive_height=True,
                padding=dp(10),
                spacing=dp(6),
                radius=[dp(8)],
            )
            lbl_err = MDLabel(
                text=f"[Error] Line {line_no}: {row.get('error_message')}",
                bold=True,
                theme_text_color="Custom",
                text_color=[0.8, 0.45, 0, 1],
                size_hint_y=None,
                adaptive_height=True,
            )
            lbl_err.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
            lbl_raw = MDLabel(
                text=f"Raw: {row.get('raw_text')}",
                theme_text_color="Hint",
                size_hint_y=None,
                adaptive_height=True,
            )
            lbl_raw.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))

            action_row = MDBoxLayout(orientation='horizontal', spacing=dp(8), size_hint_y=None, height=dp(32))
            btn_edit = Button(
                text="EDIT",
                font_size=dp(12),
                bold=True,
                background_normal='',
                background_color=[0, 51 / 255, 204 / 255, 1],
                color=[1, 1, 1, 1],
                size_hint_x=0.5,
                on_release=lambda _, r=row: self._open_edit_modal(r),
            )
            btn_skip = Button(
                text="SKIP",
                font_size=dp(12),
                bold=True,
                background_normal='',
                background_color=[0.75, 0.75, 0.78, 1],
                color=[0.15, 0.15, 0.15, 1],
                size_hint_x=0.5,
                on_release=lambda _, ln=line_no: self._toggle_skip_line(ln),
            )
            action_row.add_widget(btn_edit)
            action_row.add_widget(btn_skip)

            card.add_widget(lbl_err)
            card.add_widget(lbl_raw)
            card.add_widget(action_row)
            self.list_layout.add_widget(card)
            self._invalid_card_refs[line_no] = {
                "row": row,
                "card": card,
                "lbl_err": lbl_err,
                "lbl_raw": lbl_raw,
                "btn_skip": btn_skip,
            }

        if not self.valid_rows and not self.invalid_rows:
            empty_card = MDBoxLayout(
                orientation='vertical',
                md_bg_color=[1.0, 0.95, 0.95, 1.0],
                size_hint_y=None,
                adaptive_height=True,
                padding=dp(12),
                radius=[dp(8)],
            )
            lbl_empty = MDLabel(
                text="No events detected in file.\nPlease verify file format or image clarity.",
                theme_text_color="Error",
                halign="center",
                size_hint_y=None,
                adaptive_height=True,
            )
            lbl_empty.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
            empty_card.add_widget(lbl_empty)
            self.list_layout.add_widget(empty_card)

        scroll.add_widget(self.list_layout)
        layout.add_widget(scroll)

        # Tùy chọn thay thế toàn bộ lịch đã import trước đó (replace_previous_imports)
        replace_box = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            adaptive_height=True,
            spacing=dp(6),
            padding=[dp(6), dp(4), dp(6), dp(4)],
            md_bg_color=[0.95, 0.95, 0.98, 1],
            radius=[dp(8)],
        )
        self.chk_replace = MDCheckbox(
            active=False,
            size_hint=(None, None),
            size=(dp(32), dp(32)),
            pos_hint={'center_y': 0.5},
            color_active=[0, 51/255, 204/255, 1],
        )
        self.chk_replace.bind(active=lambda *_: self._refresh_summary_and_button())
        desc_box = MDBoxLayout(orientation='vertical', size_hint_x=1, adaptive_height=True, spacing=dp(1))
        lbl_replace_title = MDLabel(
            text="Replace all previously imported schedules",
            bold=True,
            font_style="Body",
            role="small",
            theme_text_color="Primary",
            size_hint_y=None,
            adaptive_height=True,
        )
        lbl_replace_title.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
        lbl_replace_desc = MDLabel(
            text="Clears old imported schedules only (Manual & AI events untouched).",
            font_style="Label",
            role="small",
            theme_text_color="Hint",
            size_hint_y=None,
            adaptive_height=True,
        )
        lbl_replace_desc.bind(width=lambda inst, val: setattr(inst, "text_size", (val, None)))
        desc_box.add_widget(lbl_replace_title)
        desc_box.add_widget(lbl_replace_desc)

        replace_box.add_widget(self.chk_replace)
        replace_box.add_widget(desc_box)
        layout.add_widget(replace_box)

        self.lbl_status = MDLabel(
            text="",
            theme_text_color="Error",
            size_hint_y=None,
            height=0,
            opacity=0,
        )
        self.lbl_status.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        self.lbl_status.bind(text=self._sync_status_height)
        layout.add_widget(self.lbl_status)

        btn_box = MDBoxLayout(orientation='horizontal', spacing=dp(10), size_hint_y=None, height=dp(44))
        self.btn_next = MDButton(
            MDButtonText(text="CHECK CONFLICTS", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            size_hint_x=0.65,
            on_release=self.check_conflicts,
        )
        btn_cancel = MDButton(
            MDButtonText(text="CANCEL"),
            style="outlined",
            size_hint_x=0.35,
            on_release=self.dismiss,
        )

        # Tự động chuyển bố cục nút sang dọc khi cửa sổ hẹp để nút CANCEL không bị tràn mép phải
        def _sync_btn_box_layout(inst, width):
            if width < dp(340):
                inst.orientation = 'vertical'
                inst.height = dp(96)
                self.btn_next.size_hint_x = 1
                btn_cancel.size_hint_x = 1
            else:
                inst.orientation = 'horizontal'
                inst.height = dp(44)
                self.btn_next.size_hint_x = 0.65
                btn_cancel.size_hint_x = 0.35

        btn_box.bind(width=_sync_btn_box_layout)
        btn_box.add_widget(self.btn_next)
        btn_box.add_widget(btn_cancel)
        layout.add_widget(btn_box)
        self.add_widget(layout)
        self._refresh_summary_and_button()

    def _sync_status_height(self, instance, value):
        """Thu gọn chiều cao lbl_status về 0 khi không có thông báo để nhường không gian cho ScrollView."""
        if not value:
            instance.height = 0
            instance.opacity = 0
        else:
            instance.texture_update()
            instance.height = max(dp(20), instance.texture_size[1])
            instance.opacity = 1

    def _unresolved_count(self):
        return sum(
            1
            for row in self.invalid_rows
            if int(row.get("line_number") or 0) not in self.corrected_rows
            and int(row.get("line_number") or 0) not in self.skipped_lines
        )

    def _refresh_summary_and_button(self):
        unresolved = self._unresolved_count()
        self.lbl_summary.text = (
            f"Valid: {len(self.valid_rows)} | Edited: {len(self.corrected_rows)} | "
            f"Skipped: {len(self.skipped_lines)} | Remaining Errors: {unresolved}"
        )
        for warning in self.preview_data.get("warnings") or []:  # study program checks; saving stays possible
            self.lbl_summary.text += f"\nWarning: {warning}"
        replace_active = bool(getattr(getattr(self, "chk_replace", None), "active", False))
        self.btn_next.disabled = (unresolved > 0) or (len(self.valid_rows) + len(self.corrected_rows) == 0 and not replace_active)

    def _update_invalid_card_visual(self, line_no):
        ref = self._invalid_card_refs.get(line_no)
        if not ref:
            return
        row = ref["row"]
        if line_no in self.skipped_lines:
            ref["card"].md_bg_color = [0.92, 0.92, 0.94, 1.0]
            ref["lbl_err"].text = f"[Skipped] Line {line_no}"
            ref["lbl_err"].text_color = [0.45, 0.45, 0.48, 1]
            ref["lbl_raw"].text = f"Skipped: {row.get('raw_text')}"
            ref["btn_skip"].text = "UNDO SKIP"
        elif line_no in self.corrected_rows:
            edited = self.corrected_rows[line_no]
            ref["card"].md_bg_color = [0.89, 0.96, 1.0, 1.0]
            ref["lbl_err"].text = f"[Edited] Line {line_no}: {edited.get('title')}"
            ref["lbl_err"].text_color = [0, 51 / 255, 204 / 255, 1]
            ref["lbl_raw"].text = (
                f"{edited.get('weekday') or ''} {edited.get('start_time')}-{edited.get('end_time')} | "
                f"From {edited.get('first_date')} to {edited.get('last_date')} | Room: {edited.get('room') or 'Unknown'}"
            )
            ref["btn_skip"].text = "SKIP"
        else:
            ref["card"].md_bg_color = [1.0, 0.95, 0.85, 1.0]
            ref["lbl_err"].text = f"[Error] Line {line_no}: {row.get('error_message')}"
            ref["lbl_err"].text_color = [0.8, 0.45, 0, 1]
            ref["lbl_raw"].text = f"Raw: {row.get('raw_text')}"
            ref["btn_skip"].text = "SKIP"

    def _open_edit_modal(self, invalid_row):
        line_no = int(invalid_row.get("line_number") or 0)
        initial = self.corrected_rows.get(line_no) or _default_row_fields(invalid_row)
        EditImportRowModal(initial_data=initial, on_save=self._on_row_edited).open()

    def _on_row_edited(self, payload):
        line_no = int(payload["line_number"])
        self.skipped_lines.discard(line_no)
        self.corrected_rows[line_no] = payload
        self.lbl_status.text = ""
        self._update_invalid_card_visual(line_no)
        self._refresh_summary_and_button()

    def _toggle_skip_line(self, line_no):
        if line_no in self.skipped_lines:
            self.skipped_lines.remove(line_no)
        else:
            self.skipped_lines.add(line_no)
            self.corrected_rows.pop(line_no, None)  # skipped rows must not be submitted as corrected
        self.lbl_status.text = ""
        self._update_invalid_card_visual(line_no)
        self._refresh_summary_and_button()

    def _apply_batch_dates(self, *args):
        if not hasattr(self, "tf_batch_first") or not hasattr(self, "tf_batch_last"):
            return
        try:
            first_iso = _normalize_input_date(self.tf_batch_first.text)
            last_iso = _normalize_input_date(self.tf_batch_last.text)
        except ValueError as exc:
            self.lbl_status.text = str(exc)
            self.lbl_status.theme_text_color = "Error"
            return
        if not first_iso or not last_iso:
            self.lbl_status.text = "Enter both Term First and Term Last dates before applying."
            self.lbl_status.theme_text_color = "Error"
            return

        applied = 0
        skipped_non_class = 0
        for row in self.invalid_rows:
            line_no = int(row.get("line_number") or 0)
            if line_no in self.skipped_lines:
                continue
            if row.get("error_code") in ("EMPTY_FIRST_DATE", "EMPTY_LAST_DATE"):
                base = dict(self.corrected_rows.get(line_no) or _default_row_fields(row))
                row_kind = (base.get("kind") or "CLASS").upper()
                if first_iso != last_iso and row_kind != "CLASS":
                    skipped_non_class += 1
                    continue
                base["first_date"] = first_iso
                base["last_date"] = last_iso
                if not base.get("weekday"):
                    base["weekday"] = None
                if not base.get("room"):
                    base["room"] = None
                self.corrected_rows[line_no] = base
                self._update_invalid_card_visual(line_no)
                applied += 1

        if applied:
            msg = f"Applied {first_iso} .. {last_iso} to {applied} row(s)."
            if skipped_non_class:
                msg += f" Skipped {skipped_non_class} non-CLASS row(s) with multi-day range."
            self.lbl_status.text = msg
        elif skipped_non_class:
            self.lbl_status.text = "Multi-day range only applies to CLASS rows; edit non-CLASS rows individually."
        else:
            self.lbl_status.text = "No date-missing rows to update."
        self.lbl_status.theme_text_color = "Hint"
        self._refresh_summary_and_button()

    def check_conflicts(self, instance):
        unresolved = self._unresolved_count()
        if unresolved > 0:
            self.lbl_status.text = f"Edit or skip all remaining invalid rows ({unresolved}) before continuing."
            self.lbl_status.theme_text_color = "Error"
            self._refresh_summary_and_button()
            return

        replace_flag = bool(self.chk_replace.active)
        if not self.valid_rows and not self.corrected_rows and not replace_flag:
            self.lbl_status.text = "Edit at least one valid row or cancel import."
            self.lbl_status.theme_text_color = "Error"
            return

        self._replace_previous_imports = replace_flag
        self.btn_next.disabled = True

        if self.corrected_rows or self.skipped_lines:
            self.lbl_status.text = "Validating edited/skipped rows..."
            self.lbl_status.theme_text_color = "Hint"
            batch_id = self.preview_data.get("import_batch_id", "")
            api.resolve_preview(
                import_batch_id=batch_id,
                valid_rows=self.valid_rows,
                corrected_rows=list(self.corrected_rows.values()),
                skipped_line_numbers=sorted(self.skipped_lines),
                on_success=self.on_resolve_success,
                on_failure=self.on_resolve_failure,
                on_error=self.on_check_error,
            )
            return

        self._run_conflict_check(self.valid_rows)

    def on_resolve_success(self, req, result):
        all_valid_rows = result.get("all_valid_rows", []) if isinstance(result, dict) else []
        if not all_valid_rows and not getattr(self, "_replace_previous_imports", False):
            self.lbl_status.text = "No valid rows remain after resolving preview."
            self.lbl_status.theme_text_color = "Error"
            self._refresh_summary_and_button()
            return
        self._resolved_valid_rows = all_valid_rows
        self._run_conflict_check(all_valid_rows)

    def on_resolve_failure(self, req, res):
        self._refresh_summary_and_button()
        err = "Invalid edited rows"
        if isinstance(res, dict):
            detail = res.get("detail")
            if isinstance(detail, dict):
                still = detail.get("still_invalid_rows") or []
                err = "; ".join(still[:3]) if still else detail.get("message", err)
            elif isinstance(detail, str):
                err = detail
        self.lbl_status.text = f"Error: {err}"
        self.lbl_status.theme_text_color = "Error"

    def _run_conflict_check(self, rows_to_check):
        self.lbl_status.text = "Checking for schedule conflicts..."
        self.lbl_status.theme_text_color = "Hint"
        api.check_conflicts(
            incoming_rows=rows_to_check,
            replace_previous_imports=getattr(self, "_replace_previous_imports", False),
            on_success=self.on_check_success,
            on_failure=self.on_check_failure,
            on_error=self.on_check_error,
        )

    def on_check_success(self, req, result):
        batch_id = self.preview_data.get("import_batch_id") or "manual_batch"
        conflict_cards = result.get("conflict_cards", [])
        replace_flag = getattr(self, "_replace_previous_imports", False)

        if not conflict_cards:
            self.lbl_status.text = "Saving imported schedule..."
            self.lbl_status.theme_text_color = "Hint"
            api.commit_import(
                import_batch_id=batch_id,
                resolved_rows=result.get("non_conflicting_rows", []),
                replace_previous_imports=replace_flag,
                on_success=self.on_commit_success,
                on_failure=self.on_check_failure,
                on_error=self.on_check_error,
            )
        else:
            # Có xung đột -> chuyển sang Bước 3, truyền tiếp replace_previous_imports
            self.dismiss()
            ImportStep3Modal(
                conflict_data=result,
                import_batch_id=batch_id,
                replace_previous_imports=replace_flag
            ).open()

    def on_commit_success(self, req, res):
        reminder_scheduler.apply_cancellations(res)
        store.refresh(api)
        self.dismiss()

    def on_check_failure(self, req, res):
        self._refresh_summary_and_button()
        err = format_api_error(res, fallback="Error checking conflicts")
        self.lbl_status.text = f"Error: {err}"
        self.lbl_status.theme_text_color = "Custom"
        self.lbl_status.text_color = (0.78, 0.08, 0.08, 1)

    def on_check_error(self, req, err):
        self._refresh_summary_and_button()
        self.lbl_status.text = f"Network error: {err}"
        self.lbl_status.theme_text_color = "Error"


# ==============================================================================
# 4. MODAL: IMPORT LỊCH - BƯỚC 3 (Giải quyết xung đột)
# Dùng MDBoxLayout thay cho MDCard để tránh lỗi FBO crash trên GPU OpenGL
# ==============================================================================
class ImportStep3Modal(ModalView):
    def __init__(self, conflict_data, import_batch_id=None, replace_previous_imports=False, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.95, 0.9)
        self.auto_dismiss = False
        self.conflict_data = conflict_data or {}
        self.import_batch_id = import_batch_id or self.conflict_data.get("import_batch_id", "")
        self.replace_previous_imports = bool(replace_previous_imports)
        
        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(15),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)]
        )
        layout.add_widget(
            MDLabel(
                text="Resolve Schedule Conflicts (Step 3/3)",
                font_style="Title",
                bold=True,
                size_hint_y=None,
                height=dp(35),
            )
        )

        conflict_cards = self.conflict_data.get("conflict_cards", [])
        non_conflicting = self.conflict_data.get("non_conflicting_rows", [])
        layout.add_widget(
            MDLabel(
                text=f"Detected {len(conflict_cards)} conflicting | {len(non_conflicting)} safe events",
                theme_text_color="Hint",
                size_hint_y=None,
                height=dp(25),
            )
        )
        
        scroll = ScrollView()
        self.list_layout = MDBoxLayout(orientation='vertical', spacing=dp(10), adaptive_height=True)
        
        for conf in conflict_cards:
            card = MDBoxLayout(
                orientation='vertical',
                md_bg_color=[1.0, 0.92, 0.92, 1.0],
                size_hint_y=None,
                adaptive_height=True,
                padding=dp(10),
                spacing=dp(4),
                radius=[dp(8)],
            )
            card.add_widget(
                MDLabel(
                    text=f"[Conflict] {conf.get('overlap_description')}",
                    bold=True,
                    theme_text_color="Custom",
                    text_color=[0.9, 0.1, 0.1, 1],
                    adaptive_height=True,
                    size_hint_y=None,
                )
            )
            opt_a = conf.get('option_a', {})
            opt_b = conf.get('option_b', {})
            role_b = "New" if opt_b.get("option_type") == "incoming_row" else "Existing"
            card.add_widget(
                MDLabel(
                    text=f"A (New): {opt_a.get('title')} ({opt_a.get('start_time')} - {opt_a.get('end_time')})",
                    theme_text_color="Custom",
                    text_color=[0.1, 0.1, 0.1, 1],
                    adaptive_height=True,
                    size_hint_y=None,
                )
            )
            card.add_widget(
                MDLabel(
                    text=f"B ({role_b}): {opt_b.get('title')} ({opt_b.get('start_time')} - {opt_b.get('end_time')})",
                    theme_text_color="Secondary",
                    adaptive_height=True,
                    size_hint_y=None,
                )
            )
            self.list_layout.add_widget(card)
            
        scroll.add_widget(self.list_layout)
        layout.add_widget(scroll)

        self.lbl_status = MDLabel(
            text="",
            theme_text_color="Error",
            adaptive_height=True,
            size_hint_y=None,
        )
        self.lbl_status.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        layout.add_widget(self.lbl_status)
        
        btn_box = MDBoxLayout(orientation='horizontal', spacing=dp(8), size_hint_y=None, height=dp(50))
        btn_safe = MDButton(
            MDButtonText(text="SAVE NON-CONFLICTING", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 153/255, 76/255, 1],
            size_hint_x=0.45,
            on_release=self.commit_safe,
        )
        btn_all = MDButton(
            MDButtonText(text="SAVE ALL", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            size_hint_x=0.35,
            on_release=self.commit_all,
        )
        btn_cancel = MDButton(
            MDButtonText(text="CANCEL"),
            style="outlined",
            size_hint_x=0.2,
            on_release=self.dismiss,
        )
        
        btn_box.add_widget(btn_safe)
        btn_box.add_widget(btn_all)
        btn_box.add_widget(btn_cancel)
        layout.add_widget(btn_box)
        self.add_widget(layout)

    def commit_safe(self, instance):
        rows = self.conflict_data.get("non_conflicting_rows", [])
        self._do_commit(rows, allow_conflicts=False)

    def commit_all(self, instance):
        rows = list(self.conflict_data.get("non_conflicting_rows", []))
        seen_lines = {r.get("line_number") for r in rows if r.get("line_number") is not None}
        for card in self.conflict_data.get("conflict_cards", []):
            for opt_key in ("option_a", "option_b"):
                opt = card.get(opt_key, {})
                if opt.get("option_type") == "incoming_row":
                    line_no = opt.get("line_number")
                    if line_no is not None and line_no in seen_lines:
                        continue
                    row_copy = dict(opt)
                    row_copy.pop("option_type", None)
                    rows.append(row_copy)
                    if line_no is not None:
                        seen_lines.add(line_no)
        self._do_commit(rows, allow_conflicts=True)

    def _do_commit(self, rows, allow_conflicts=False):
        if not rows and not self.replace_previous_imports:
            self.lbl_status.text = "No events to save!"
            return

        self.lbl_status.text = "Saving schedule to system..."
        self.lbl_status.theme_text_color = "Hint"

        api.commit_import(
            import_batch_id=self.import_batch_id,
            resolved_rows=rows,
            replace_previous_imports=self.replace_previous_imports,
            allow_conflicts=allow_conflicts,
            on_success=self.on_commit_success,
            on_failure=self.on_commit_failure,
            on_error=self.on_commit_error,
        )

    def on_commit_success(self, req, res):
        reminder_scheduler.apply_cancellations(res)
        store.refresh(api)
        self.dismiss()

    def on_commit_failure(self, req, res):
        err = format_api_error(res, fallback="Error saving schedule")
        self.lbl_status.text = f"Error: {err}"
        self.lbl_status.theme_text_color = "Custom"
        self.lbl_status.text_color = (0.78, 0.08, 0.08, 1)

    def on_commit_error(self, req, err):
        self.lbl_status.text = f"Network error: {err}"
        self.lbl_status.theme_text_color = "Error"


# ==============================================================================
# 5. MODAL: CHI TIẾT SỰ KIỆN & MENU CHỨC NĂNG (EventDetailModal)
# ==============================================================================
class EventDetailModal(ModalView):
    """
    Modal chi tiết sự kiện khi bấm vào EventBlock (tuần), DeadlineBanner, hoặc EventCard (tìm kiếm).
    Hiển thị tên, phòng, giờ bắt đầu - kết thúc, loại sự kiện.
    List 3 nút chức năng:
      1. Nút [Sửa giờ] (chỉ bật khi is_hard == False) -> Mở bộ chọn giờ 30 phút, gọi PATCH /api/v1/events/{id}
      2. Nút [Xóa sự kiện] -> Gọi DELETE /api/v1/events/{id}
      3. Nút bật/tắt [Đánh dấu Quan trọng] -> App đặt lịch hẹn báo thức cục bộ và gọi API lưu vết Audit
    """
    def __init__(self, event, on_event_updated=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.92, 0.78)
        self.auto_dismiss = True
        self.raw_event_ref = event
        self.event = dict(event or {})
        self.event_id = self.event.get("id")
        self.is_hard = bool(
            self.event["is_hard"]
            if "is_hard" in self.event
            else (self.event.get("kind") in ("CLASS", "EXAM"))
        )
        self.priority = int(self.event.get("priority") or 3)
        self.priority = max(1, min(3, self.priority))
        self.is_important = bool(self.event.get("is_important", False))
        self.on_event_updated = on_event_updated
        self.offset_minutes = 30  # Mặc định kích hoạt trước 30 phút
        self.offset_str = "00:30"

        # Tải mốc thời gian báo trước từ server nếu có kết nối
        if self.event_id and getattr(api, "access_token", None):
            def on_reminders_loaded(req, res):
                if isinstance(res, list):
                    for r in res:
                        if r.get("event_id") == self.event_id:
                            mins = r.get("offset_minutes", 30)
                            self.offset_minutes = mins
                            h = mins // 60
                            m = mins % 60
                            self.offset_str = f"{h:02d}:{m:02d}"
                            if hasattr(self, "btn_offset_text"):
                                self.btn_offset_text.text = self.offset_str
                            break
            api.get_reminders(on_success=on_reminders_loaded)

        layout = MDBoxLayout(
            orientation='vertical',
            padding=[dp(16), dp(16), dp(16), dp(16)],
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)]
        )

        # Header: Tên sự kiện
        header_box = MDBoxLayout(orientation='vertical', size_hint_y=None, adaptive_height=True, spacing=dp(4))
        self.lbl_title = MDLabel(
            text=f"{self.event.get('title', 'Event')}",
            bold=True,
            font_style="Title",
            role="medium",
            adaptive_height=True,
        )
        kind_map = {
            "CLASS": "Class (CLASS)",
            "EXAM": "Exam (EXAM)",
            "EVENT": "Event (EVENT)",
            "TASK": "Task (TASK)",
            "DEADLINE": "Deadline (DEADLINE)"
        }
        kind_name = kind_map.get(self.event.get("kind"), self.event.get("kind", "TASK"))
        self.lbl_kind = MDLabel(
            text=f"Type: {kind_name}",
            theme_text_color="Hint",
            font_style="Label",
            role="large",
            adaptive_height=True,
        )
        header_box.add_widget(self.lbl_title)
        header_box.add_widget(self.lbl_kind)
        layout.add_widget(header_box)

        # Thông tin phòng và thời gian
        info_scroll = ScrollView(size_hint=(1, 1))
        info_content = MDBoxLayout(orientation='vertical', spacing=dp(8), adaptive_height=True)

        room = self.event.get("room")
        room_display = room.strip() if (room and str(room).strip() and str(room).lower() not in ("none", "null")) else "None"
        self.lbl_room = MDLabel(
            text=f"Location / Room: {room_display}",
            font_style="Body",
            role="medium",
            adaptive_height=True,
        )
        info_content.add_widget(self.lbl_room)

        # Format thời gian
        self.lbl_time = MDLabel(
            text=self._format_time_str(),
            font_style="Body",
            role="medium",
            adaptive_height=True,
        )
        info_content.add_widget(self.lbl_time)

        # Trạng thái quan trọng, ưu tiên (1/2/3), và ràng buộc cố định (is_hard)
        self.lbl_priority = MDLabel(
            text=f"Priority: {PRIORITY_LABELS.get(self.priority, 'Low')}",
            font_style="Body",
            role="medium",
            adaptive_height=True,
        )
        info_content.add_widget(self.lbl_priority)

        self.lbl_hard_status = MDLabel(
            text="Schedule Lock (is_hard): " + ("Fixed (Hard)" if self.is_hard else "Flexible (Soft)"),
            font_style="Body",
            role="medium",
            adaptive_height=True,
        )
        info_content.add_widget(self.lbl_hard_status)

        self.lbl_imp_status = MDLabel(
            text="Important Event: " + ("ON (!)" if self.is_important else "OFF"),
            theme_text_color="Custom",
            text_color=[0.9, 0.4, 0, 1] if self.is_important else [0.5, 0.5, 0.5, 1],
            bold=True,
            font_style="Label",
            role="large",
            adaptive_height=True,
        )
        info_content.add_widget(self.lbl_imp_status)

        self.lbl_status = MDLabel(
            text="",
            theme_text_color="Hint",
            font_style="Label",
            role="medium",
            adaptive_height=True,
        )
        info_content.add_widget(self.lbl_status)

        info_scroll.add_widget(info_content)
        layout.add_widget(info_scroll)

        # LIST 3 NÚT CHỨC NĂNG
        btn_box = MDBoxLayout(orientation='vertical', spacing=dp(8), size_hint_y=None, adaptive_height=True)

        # 1. Nút Chỉnh sửa (mở rộng: sửa tên, phòng, ngày, giờ, ưu tiên, is_hard cho mọi loại sự kiện)
        is_deadline = (self.event.get("kind") == "DEADLINE")
        edit_text = "EDIT DEADLINE" if is_deadline else "EDIT EVENT"

        self.btn_edit_time_text = MDButtonText(
            text=edit_text,
            text_color=[1, 1, 1, 1],
            font_style="Label", role="small"
        )
        self.btn_edit_time = MDButton(
            self.btn_edit_time_text,
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51/255, 204/255, 1],
            size_hint_x=1,
            size_hint_y=None,
            height=dp(38),
            on_release=self.open_edit_time_picker,
        )
        btn_box.add_widget(self.btn_edit_time)

        # 2. Hàng QUAN TRỌNG & Ô chọn "Báo trước:" khi đến end_time
        imp_row = MDBoxLayout(orientation='horizontal', spacing=dp(8), size_hint_y=None, height=dp(38))
        self.btn_toggle_important_text = MDButtonText(
            text="IMPORTANT (!)" if self.is_important else "IMPORTANT",
            text_color=[1, 1, 1, 1],
            font_style="Label",
            role="small"
        )
        self.btn_toggle_important = MDButton(
            self.btn_toggle_important_text,
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0.9, 0.45, 0, 1] if self.is_important else [0.65, 0.65, 0.65, 1],
            size_hint_x=0.48,
            on_release=self.toggle_important,
        )
        imp_row.add_widget(self.btn_toggle_important)

        offset_box = MDBoxLayout(orientation='horizontal', spacing=dp(4), size_hint_x=0.52)
        lbl_offset = MDLabel(
            text="Remind:",
            font_style="Label",
            role="medium",
            bold=True,
            adaptive_width=True,
            pos_hint={"center_y": 0.5}
        )
        offset_box.add_widget(lbl_offset)

        self.btn_offset_text = MDButtonText(text=self.offset_str, font_style="Label", role="small")
        self.btn_offset = MDButton(
            self.btn_offset_text,
            style="outlined",
            size_hint_x=1,
            pos_hint={"center_y": 0.5},
            on_release=self.open_offset_picker
        )
        offset_box.add_widget(self.btn_offset)
        imp_row.add_widget(offset_box)
        btn_box.add_widget(imp_row)

        # 3. Nút Xóa sự kiện
        self.btn_delete = MDButton(
            MDButtonText(text="DELETE EVENT", text_color=[1, 0, 0, 1], font_style="Label", role="small"),
            style="outlined",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(38),
            on_release=self.delete_event,
        )
        btn_box.add_widget(self.btn_delete)

        # Nút Đóng
        btn_close = MDButton(
            MDButtonText(text="CLOSE"),
            style="text",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(32),
            on_release=self.dismiss,
        )
        btn_box.add_widget(btn_close)

        layout.add_widget(btn_box)
        self.add_widget(layout)

    def _format_time_str(self):
        try:
            st = datetime.fromisoformat(self.event["start_time"])
            if self.event.get("kind") == "DEADLINE":
                # Thời gian hiển thị trong modal_view của DEADLINE chỉ có 1 thời điểm
                return f"Deadline: {st.strftime('%H:%M')}  ({st.strftime('%d/%m/%Y')})"
            et = datetime.fromisoformat(self.event["end_time"])
            return f"{st.strftime('%H:%M')} - {et.strftime('%H:%M')}  ({st.strftime('%d/%m/%Y')})"
        except Exception:
            if self.event.get("kind") == "DEADLINE":
                return f"Deadline: {self.event.get('start_time')}"
            return f"{self.event.get('start_time')} - {self.event.get('end_time')}"

    def open_edit_time_picker(self, instance):
        """Mở modal chỉnh sửa đầy đủ tên, phòng, ngày, giờ, độ ưu tiên và is_hard."""
        EditEventTimeModal(
            event=self.event,
            on_saved=self._on_time_saved,
            offset_minutes=self.offset_minutes,
        ).open()

    def _on_time_saved(self, updated_event):
        """Đồng bộ lại tiêu đề, phòng, giờ, độ ưu tiên và is_hard sau khi EditEventTimeModal lưu thành công."""
        self.event = updated_event
        self.is_hard = bool(updated_event.get("is_hard", self.is_hard))
        self.priority = int(updated_event.get("priority", self.priority) or 3)
        if isinstance(self.raw_event_ref, dict):
            for k in ("title", "room", "start_time", "end_time", "priority", "is_hard"):
                if k in updated_event:
                    self.raw_event_ref[k] = updated_event.get(k)
        self.lbl_title.text = str(updated_event.get("title") or "Event")
        room = updated_event.get("room")
        room_display = room.strip() if (room and str(room).strip() and str(room).lower() not in ("none", "null")) else "None"
        self.lbl_room.text = f"Location / Room: {room_display}"
        self.lbl_time.text = self._format_time_str()
        self.lbl_priority.text = f"Priority: {PRIORITY_LABELS.get(self.priority, 'Low')}"
        self.lbl_hard_status.text = "Schedule Lock (is_hard): " + ("Fixed (Hard)" if self.is_hard else "Flexible (Soft)")
        self.lbl_status.text = "Event changes saved to schedule!"
        self.lbl_status.theme_text_color = "Hint"
        if self.on_event_updated:
            self.on_event_updated(updated_event)

    def open_offset_picker(self, instance):
        """Mở popup chọn thời gian báo trước (scale 15m từ 1h đến 24h)."""
        OffsetPickerModal(
            current_offset=self.offset_str,
            on_select=self._on_offset_chosen
        ).open()

    def _on_offset_chosen(self, time_str, minutes):
        """Cập nhật mốc thời gian báo trước; chỉ gọi server nếu đang bật IMPORTANT."""
        self.offset_str = time_str
        self.offset_minutes = minutes
        if hasattr(self, "btn_offset_text"):
            self.btn_offset_text.text = time_str

        if self.is_important:
            self._arm_alarm()
        else:
            self.lbl_status.text = f"Reminder offset set to {time_str}. Enable IMPORTANT to arm."

    def _arm_alarm(self):
        """calculate fire_at = start_time - offset_minutes and persist in a single reminder audit call."""
        try:
            start_dt = datetime.fromisoformat(str(self.event["start_time"]).replace("Z", "+00:00"))
            start_dt = start_dt.astimezone(VN_TZ) if start_dt.tzinfo is not None else start_dt.replace(tzinfo=VN_TZ)
        except Exception:
            start_dt = datetime.now(VN_TZ)
        fire_dt = start_dt - timedelta(minutes=self.offset_minutes)
        fire_at_iso = fire_dt.isoformat()

        title = self.event.get("title", "Event")
        room = self.event.get("room", "")
        try:
            start_str = start_dt.strftime("%H:%M")
        except Exception:
            start_str = self.event.get("start_time", "")

        reminder_scheduler.schedule(
            self.event_id or 0,
            fire_at=fire_at_iso,
            title=title,
            room=room,
            start_time_str=start_str,
            offset_minutes=self.offset_minutes,
            report_scheduled=False,
        )

        if self.event_id and getattr(api, "access_token", None):
            def on_audit_ok(req, res):
                store.refresh(api)
                self.lbl_status.text = f"Alarm set for {self.offset_str} before!"

            def on_audit_fail_or_err(req, res_or_err):
                self.lbl_status.text = f"Local alarm armed ({self.offset_str})."

            api.audit_reminder(
                self.event_id,
                offset_minutes=self.offset_minutes,
                scheduled_on_device_at=datetime.now(VN_TZ).isoformat(),
                on_success=on_audit_ok,
                on_failure=on_audit_fail_or_err,
                on_error=on_audit_fail_or_err,
            )
        else:
            self.lbl_status.text = f"Local alarm armed ({self.offset_str})."

    def toggle_important(self, instance):
        """Bật / tắt đánh dấu sự kiện quan trọng và đồng bộ trạng thái xuống Database Server."""
        self.is_important = not self.is_important
        self.event["is_important"] = self.is_important
        if isinstance(self.raw_event_ref, dict):
            self.raw_event_ref["is_important"] = self.is_important

        # Cập nhật ngay trong danh sách store cục bộ
        if self.event_id:
            for e in store.events:
                if e.get("id") == self.event_id:
                    e["is_important"] = self.is_important
                    break
        store.set_events(store.events, demo=store.is_demo)
        if self.on_event_updated:
            self.on_event_updated(self.event)

        if self.is_important:
            self.lbl_imp_status.text = "Important Event: ON (!)"
            self.lbl_imp_status.text_color = [0.9, 0.4, 0, 1]
            if hasattr(self, "btn_toggle_important_text"):
                self.btn_toggle_important_text.text = "IMPORTANT (!)"
            self.btn_toggle_important.md_bg_color = [0.9, 0.45, 0, 1]
            self._arm_alarm()
        else:
            self.lbl_imp_status.text = "Important Event: OFF"
            self.lbl_imp_status.text_color = [0.5, 0.5, 0.5, 1]
            if hasattr(self, "btn_toggle_important_text"):
                self.btn_toggle_important_text.text = "IMPORTANT"
            self.btn_toggle_important.md_bg_color = [0.65, 0.65, 0.65, 1]

            # Hủy báo thức cục bộ
            reminder_scheduler.cancel(self.event_id or 0)

            # Gửi API cập nhật tắt quan trọng trên máy chủ (PATCH /api/v1/events/{id} -> is_important: False)
            if self.event_id and getattr(api, "access_token", None):
                self.lbl_status.text = "Saving changes to server..."

                def _revert_important(err_text):
                    self.is_important = True
                    self.event["is_important"] = True
                    if isinstance(self.raw_event_ref, dict):
                        self.raw_event_ref["is_important"] = True
                    for e in store.events:
                        if e.get("id") == self.event_id:
                            e["is_important"] = True
                            break
                    store.set_events(store.events, demo=store.is_demo)
                    if self.on_event_updated:
                        self.on_event_updated(self.event)
                    self.lbl_imp_status.text = "Important Event: ON (!)"
                    self.lbl_imp_status.text_color = [0.9, 0.4, 0, 1]
                    if hasattr(self, "btn_toggle_important_text"):
                        self.btn_toggle_important_text.text = "IMPORTANT (!)"
                    self.btn_toggle_important.md_bg_color = [0.9, 0.45, 0, 1]
                    self._arm_alarm()
                    self.lbl_status.text = err_text

                api.patch_event(
                    self.event_id,
                    payload={"is_important": False},
                    on_success=lambda req, res: (store.refresh(api), setattr(self.lbl_status, "text", "Important reminder turned off on server.")),
                    on_failure=lambda req, res: _revert_important(f"Error: {format_api_error(res, fallback='Could not update server')}"),
                    on_error=lambda req, err: _revert_important(f"Connection error: {err}"),
                )
            else:
                self.lbl_status.text = "Disabled locally."

    def delete_event(self, instance):
        """Xóa sự kiện: gọi API DELETE /api/v1/events/{id} xuống Server và cập nhật local store."""
        if self.event_id and getattr(api, "access_token", None):
            self.btn_delete.disabled = True
            self.lbl_status.text = "Deleting event from server..."
            self.lbl_status.theme_text_color = "Hint"

            # Hủy báo thức cục bộ nếu có
            reminder_scheduler.cancel(self.event_id)

            def on_del_ok(req, res):
                self._remove_from_local_store()
                store.refresh(api)
                self.dismiss()

            def on_del_fail(req, res):
                err_msg = res.get("detail", "Server refused event deletion") if isinstance(res, dict) else str(res)
                # Nếu máy chủ trả về 404 (do chưa nạp router /api/v1/events hoặc id mock) -> vẫn xóa trên local store cho người dùng
                if (req and getattr(req, "resp_status", None) == 404) or "Not Found" in str(err_msg):
                    self._remove_from_local_store()
                    self.dismiss()
                    return
                self.btn_delete.disabled = False
                self.lbl_status.text = f"Server deletion error: {err_msg}"
                self.lbl_status.theme_text_color = "Error"

            def on_del_err(req, err):
                self.btn_delete.disabled = False
                self.lbl_status.text = f"Connection error while deleting: {err}"
                self.lbl_status.theme_text_color = "Error"

            api.delete_event(
                self.event_id,
                on_success=on_del_ok,
                on_failure=on_del_fail,
                on_error=on_del_err,
            )
        else:
            if self.event_id:
                reminder_scheduler.cancel(self.event_id)
            self._remove_from_local_store()
            self.dismiss()

    def _remove_from_local_store(self):
        """Xóa sự kiện ra khỏi store.events cục bộ của giao diện."""
        if self.event_id:
            remaining = [e for e in store.events if e.get("id") != self.event_id]
            store.set_events(remaining, demo=store.is_demo)
        else:
            remaining = [
                e for e in store.events
                if not (e.get("title") == self.event.get("title") and e.get("start_time") == self.event.get("start_time"))
            ]
            store.set_events(remaining, demo=store.is_demo)


# ==============================================================================
# 6. MODAL: HÀNG ĐỢI TÁC VỤ & XẾP LỊCH THEO ĐỘ ƯU TIÊN (/api/v1/tasks)
# ==============================================================================
class _TaskQueueRow(RecycleDataViewBehavior, BoxLayout):
    """
    Widget hàng tác vụ siêu nhẹ cho RecycleView (100% Kivy thuần, không dùng MDButton/MDIconButton
    để tránh tạo FBO/Ripple shader và binding theme trên từng dòng khi cuộn).
    """

    _PRIO_BG_COLORS = {
        1: (0.8, 0.15, 0.15, 1),
        2: (0.9, 0.55, 0, 1),
        3: (0.35, 0.45, 0.65, 1),
    }

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.spacing = dp(6)
        self.padding = [dp(8), dp(6)]
        self.size_hint_y = None
        self.height = dp(48)

        self._task_id = None
        self._cur_prio = 3
        self._cur_deadline = None
        self._on_pick_prio = None
        self._on_pick_deadline = None
        self._on_delete = None

        with self.canvas.before:
            Color(0.95, 0.96, 0.98, 1)
            self._bg_rect = RoundedRectangle(radius=[dp(8)])
        self.bind(pos=self._sync_bg, size=self._sync_bg)

        # Nút Priority nhẹ dùng Button thuần + canvas bo góc
        self.btn_prio = Button(
            text="Low",
            font_size=dp(12),
            bold=True,
            color=(1, 1, 1, 1),
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            size_hint=(None, None),
            size=(dp(72), dp(34)),
            pos_hint={"center_y": 0.5},
            on_release=self._handle_pick_prio,
        )
        with self.btn_prio.canvas.before:
            self._prio_color_instr = Color(*self._PRIO_BG_COLORS[3])
            self._prio_rect = RoundedRectangle(radius=[dp(17)])
        self.btn_prio.bind(pos=self._sync_prio_bg, size=self._sync_prio_bg)

        self.lbl_title = Label(
            text="",
            font_size=dp(13),
            color=(0.12, 0.14, 0.18, 1),
            halign="left",
            valign="middle",
            shorten=True,
            shorten_from="right",
        )
        self.lbl_title.bind(size=lambda w, s: setattr(w, "text_size", (s[0], None)))

        # Nút chọn/sửa Deadline gọn nhẹ dùng Button thuần + canvas bo góc
        self.btn_deadline = Button(
            text="+ Due",
            font_size=dp(11),
            color=(0.20, 0.28, 0.48, 1),
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            size_hint=(None, None),
            size=(dp(76), dp(30)),
            pos_hint={"center_y": 0.5},
            on_release=self._handle_pick_deadline,
        )
        with self.btn_deadline.canvas.before:
            self._dl_color_instr = Color(0.88, 0.91, 0.98, 1)
            self._dl_rect = RoundedRectangle(radius=[dp(15)])
        self.btn_deadline.bind(pos=self._sync_dl_bg, size=self._sync_dl_bg)

        # Nút xóa nhẹ dùng Button thuần thay cho MDIconButton
        self.btn_del = Button(
            text="X",
            font_size=dp(13),
            bold=True,
            color=(0.78, 0.08, 0.08, 1),
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            size_hint=(None, None),
            size=(dp(34), dp(34)),
            pos_hint={"center_y": 0.5},
            on_release=self._handle_delete,
        )

        self.add_widget(self.btn_prio)
        self.add_widget(self.lbl_title)
        self.add_widget(self.btn_deadline)
        self.add_widget(self.btn_del)

    def _sync_bg(self, *_args):
        self._bg_rect.pos = self.pos
        self._bg_rect.size = self.size

    def _sync_prio_bg(self, inst, *_args):
        self._prio_rect.pos = inst.pos
        self._prio_rect.size = inst.size

    def _sync_dl_bg(self, inst, *_args):
        self._dl_rect.pos = inst.pos
        self._dl_rect.size = inst.size

    def _handle_pick_prio(self, *_args):
        if self._on_pick_prio and self._task_id is not None:
            self._on_pick_prio(self._task_id, self._cur_prio)

    def _handle_pick_deadline(self, *_args):
        if self._on_pick_deadline and self._task_id is not None:
            self._on_pick_deadline(self._task_id, self._cur_deadline)

    def _handle_delete(self, *_args):
        if self._on_delete and self._task_id is not None:
            self._on_delete(self._task_id)

    def refresh_view_attrs(self, rv, index, data):
        """Tái sử dụng widget khi RecycleView cuộn và cập nhật dữ liệu dòng."""
        self._task_id = data.get("task_id")
        self._cur_prio = int(data.get("prio") or 3)
        self._cur_deadline = data.get("deadline")
        self._on_pick_prio = data.get("on_pick_prio")
        self._on_pick_deadline = data.get("on_pick_deadline")
        self._on_delete = data.get("on_delete")

        self.btn_prio.text = PRIORITY_SHORT_LABELS.get(self._cur_prio, "Low")
        self._prio_color_instr.rgba = self._PRIO_BG_COLORS.get(self._cur_prio, self._PRIO_BG_COLORS[3])
        if self._cur_deadline:
            try:
                dl_d = date.fromisoformat(str(self._cur_deadline)[:10])
                self.btn_deadline.text = f"Due {dl_d:%d/%m}"
                self._dl_color_instr.rgba = (0.99, 0.90, 0.90, 1)
                self.btn_deadline.color = (0.72, 0.12, 0.12, 1)
            except ValueError:
                self.btn_deadline.text = f"Due {str(self._cur_deadline)[:10]}"
        else:
            self.btn_deadline.text = "+ Due"
            self._dl_color_instr.rgba = (0.88, 0.91, 0.98, 1)
            self.btn_deadline.color = (0.20, 0.28, 0.48, 1)
        self.lbl_title.text = data.get("display_text", "Task")
        return super().refresh_view_attrs(rv, index, data)


class TasksQueueModal(ModalView):
    """
    Quản lý tác vụ linh hoạt (priority 1/2/3) và gọi xếp lịch tự động theo thứ tự ưu tiên.
    Tối ưu hiệu năng cao bằng:
    - RecycleView + widget dòng thuần Kivy (_TaskQueueRow): chỉ giữ ~10 widget sống trên màn hình,
      loại bỏ hoàn toàn lag/giật khi mở hoặc cuộn hàng trăm task.
    - Progressive data feeding: nạp dữ liệu theo từng mẻ nhỏ qua Clock để giữ FPS mượt.
    - Biểu tượng loading (MDCircularProgressIndicator) hiển thị suốt quá trình tải / Auto-Schedule
      cho đến khi nạp xong hoàn toàn mới tắt.
    """

    def __init__(self, on_scheduled=None, **kwargs):
        super().__init__(**kwargs)
        self.on_scheduled = on_scheduled
        self.size_hint = (0.94, 0.88)
        self.auto_dismiss = True
        self.selected_priority = 3  # default Low (no AI inference)

        # Biến trạng thái phục vụ nạp dữ liệu từng phần vào RecycleView
        self._all_tasks = []
        self._rendered_count = 0
        self._batch_size = 15
        self._render_clock_event = None
        self._load_seq = 0
        self._is_scheduling = False

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(
            MDLabel(
                text="Priority Tasks Queue",
                font_style="Title",
                role="medium",
                bold=True,
                halign="center",
                adaptive_height=True,
            )
        )
        layout.add_widget(
            MDLabel(
                text="Unscheduled backlog (High -> Low). Add flexible tasks and auto-schedule them into free slots.",
                font_style="Body",
                role="small",
                theme_text_color="Secondary",
                halign="center",
                adaptive_height=True,
            )
        )

        # Quick add task row
        self.tf_title = MDTextField(MDTextFieldHintText(text="Task title"), mode="outlined")
        layout.add_widget(self.tf_title)

        add_opts = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(54))
        self.tf_duration = MDTextField(
            MDTextFieldHintText(text="Minutes (15..720)"),
            text="60",
            mode="outlined",
            size_hint_x=0.32,
        )
        self.tf_priority = ClickableTextField(
            MDTextFieldHintText(text="Priority"),
            text="Low",
            mode="outlined",
            size_hint_x=0.30,
            on_click=self.open_add_priority_picker,
        )
        self.tf_deadline = ClickableTextField(
            MDTextFieldHintText(text="Deadline"),
            text="",
            mode="outlined",
            size_hint_x=0.38,
            on_click=self.open_add_deadline_picker,
        )
        add_opts.add_widget(self.tf_duration)
        add_opts.add_widget(self.tf_priority)
        add_opts.add_widget(self.tf_deadline)
        layout.add_widget(add_opts)

        btn_add = MDButton(
            MDButtonText(text="ADD TO QUEUE", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51 / 255, 204 / 255, 1],
            size_hint_x=1,
            size_hint_y=None,
            height=dp(38),
            on_release=self.add_task,
        )
        layout.add_widget(btn_add)

        # Khung chứa RecycleView + nhãn rỗng + vòng xoay loading nổi ở giữa
        list_container = FloatLayout(size_hint=(1, 1))
        self.rv = RecycleView(size_hint=(1, 1), pos_hint={"x": 0, "y": 0})
        rv_layout = RecycleBoxLayout(
            default_size=(None, dp(48)),
            default_size_hint=(1, None),
            size_hint_y=None,
            orientation="vertical",
            spacing=dp(6),
            padding=[0, dp(4)],
        )
        rv_layout.bind(minimum_height=rv_layout.setter("height"))
        # Phải add_widget(rv_layout) TRƯỚC khi gán viewclass để RecycleDataAdapter nhận đúng _TaskQueueRow
        self.rv.add_widget(rv_layout)
        self.rv.viewclass = _TaskQueueRow
        self.rv.bind(scroll_y=self._on_scroll)
        list_container.add_widget(self.rv)

        self.lbl_empty = MDLabel(
            text="",
            theme_text_color="Hint",
            halign="center",
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            adaptive_height=True,
        )
        list_container.add_widget(self.lbl_empty)

        self.loading_spinner = MDCircularProgressIndicator(
            size_hint=(None, None),
            size=(dp(40), dp(40)),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            opacity=0,
            active=False,
        )
        list_container.add_widget(self.loading_spinner)
        layout.add_widget(list_container)

        self.lbl_status = MDLabel(
            text="",
            font_style="Label",
            role="medium",
            theme_text_color="Custom",
            text_color=(0.25, 0.30, 0.40, 1),
            adaptive_height=True,
        )
        layout.add_widget(self.lbl_status)

        actions = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(42))
        self.btn_sched = MDButton(
            MDButtonText(text="AUTO-SCHEDULE ALL", text_color=[1, 1, 1, 1]),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 153 / 255, 76 / 255, 1],
            size_hint_x=0.68,
            on_release=self.schedule_all,
        )
        btn_close = MDButton(
            MDButtonText(text="CLOSE"),
            style="outlined",
            size_hint_x=0.32,
            on_release=self.dismiss,
        )
        actions.add_widget(self.btn_sched)
        actions.add_widget(btn_close)
        layout.add_widget(actions)
        self.add_widget(layout)

        # Trì hoãn 150ms để animation mở modal hoàn tất trước khi tải danh sách
        Clock.schedule_once(lambda _dt: self.load_tasks(), 0.15)

    def on_dismiss(self, *args):
        """Hủy tiến trình nạp dữ liệu dở dang nếu người dùng đóng modal."""
        self._cancel_progressive_rendering()
        return super().on_dismiss(*args)

    def show_loading(self):
        """Hiển thị biểu tượng loading ở giữa danh sách."""
        if hasattr(self, "loading_spinner"):
            self.loading_spinner.opacity = 1
            self.loading_spinner.active = True

    def hide_loading(self):
        """Ẩn biểu tượng loading sau khi tải và vẽ xong."""
        if hasattr(self, "loading_spinner"):
            self.loading_spinner.opacity = 0
            self.loading_spinner.active = False

    def _cancel_progressive_rendering(self):
        """Hủy bỏ hẹn giờ nạp dữ liệu đang chạy dở."""
        if self._render_clock_event is not None:
            self._render_clock_event.cancel()
            self._render_clock_event = None

    def _on_scroll(self, _instance, scroll_y):
        """Lazy-load mẻ tiếp theo (15 task) khi người dùng cuộn gần tới đáy."""
        if scroll_y <= 0.15 and self._rendered_count < len(self._all_tasks):
            self._schedule_next_batch()

    def _set_status(self, msg, is_error=False):
        self.lbl_status.text = msg
        self.lbl_status.text_color = (0.78, 0.08, 0.08, 1) if is_error else (0.1, 0.45, 0.2, 1)

    def open_add_priority_picker(self):
        PriorityPickerModal(
            current_priority=self.selected_priority,
            allow_auto=False,
            on_select=self._on_add_priority_chosen,
        ).open()

    def _on_add_priority_chosen(self, val):
        self.selected_priority = val if val is not None else 3
        self.tf_priority.text = PRIORITY_LABELS.get(self.selected_priority, "Low")

    def open_add_deadline_picker(self):
        if self.tf_deadline.text.strip():
            self.tf_deadline.text = ""
            return
        DatePickerModal(
            title="Task Deadline (tap field again to clear)",
            current_date=self.tf_deadline.text.strip(),
            on_select=lambda d: setattr(self.tf_deadline, "text", d),
        ).open()

    def load_tasks(self, preserve_status=False):
        if not getattr(api, "access_token", None):
            self.hide_loading()
            self._set_status("Please log in to manage server task queue.", is_error=True)
            return
        self._load_seq += 1
        seq = self._load_seq
        self.show_loading()
        if not preserve_status:
            self._set_status("Loading tasks...", is_error=False)

        def _on_ok(_req, res):
            if seq != self._load_seq:
                return
            self._render_tasks(res if isinstance(res, list) else [], preserve_status=preserve_status)

        def _on_fail(_req, res):
            if seq != self._load_seq:
                return
            self.hide_loading()
            self._set_status(format_api_error(res, "Failed to load tasks."), is_error=True)

        def _on_err(_req, err):
            if seq != self._load_seq:
                return
            self.hide_loading()
            self._set_status(f"Connection error: {err}", is_error=True)

        api.list_tasks(on_success=_on_ok, on_failure=_on_fail, on_error=_on_err)

    def _task_to_rv_item(self, t):
        """Chuyển dict task từ API sang dict dữ liệu gọn cho _TaskQueueRow."""
        dur = t.get("duration_minutes", 60)
        return {
            "task_id": t.get("id"),
            "prio": int(t.get("priority") or 3),
            "deadline": t.get("deadline"),
            "display_text": f"{t.get('title', 'Task')} ({dur}m)",
            "on_pick_prio": self._pick_row_priority,
            "on_pick_deadline": self._pick_row_deadline,
            "on_delete": self._delete_task,
        }

    def _render_tasks(self, tasks, preserve_status=False):
        """Khởi tạo danh sách task và nạp từ từ vào RecycleView theo từng nhịp Clock."""
        self._cancel_progressive_rendering()
        self._all_tasks = tasks or []
        self._rendered_count = 0
        self.rv.data = []

        if not self._all_tasks:
            self.lbl_empty.text = "No active tasks in queue."
            if not preserve_status:
                self.lbl_status.text = ""
            self.hide_loading()
            return

        self.lbl_empty.text = ""
        if not preserve_status:
            self._set_status(f"{len(self._all_tasks)} task(s) sorted by priority (High -> Low).", is_error=False)
        self.rv.scroll_y = 1.0
        self._schedule_next_batch()

    def _schedule_next_batch(self):
        """Lên lịch nạp mẻ tiếp theo (tối đa 15 task) vào RecycleView."""
        if self._render_clock_event is not None or self._rendered_count >= len(self._all_tasks):
            if self._rendered_count >= len(self._all_tasks):
                self.hide_loading()
            return
        self.show_loading()
        self._render_clock_event = Clock.schedule_once(self._append_batch_step, 0)

    def _append_batch_step(self, _dt):
        """Nạp 1 mẻ (tối đa 15 item) vào rv.data và tắt loading khi xong."""
        self._render_clock_event = None
        next_end = min(self._rendered_count + self._batch_size, len(self._all_tasks))
        if next_end > self._rendered_count:
            new_items = [self._task_to_rv_item(t) for t in self._all_tasks[self._rendered_count:next_end]]
            self.rv.data = self.rv.data + new_items
            self._rendered_count = next_end
        self.hide_loading()

    def _pick_row_priority(self, task_id, cur_p):
        def _update(new_p):
            api.update_task_priority(
                task_id,
                new_p,
                on_success=lambda *_: self.load_tasks(),
                on_failure=lambda _r, res: self._set_status(format_api_error(res), is_error=True),
                on_error=lambda _r, err: self._set_status(f"Error: {err}", is_error=True),
            )

        PriorityPickerModal(current_priority=cur_p, allow_auto=False, on_select=_update).open()

    def _pick_row_deadline(self, task_id, cur_deadline):
        def _save_dl(new_d):
            api.update_task_deadline(
                task_id,
                new_d,
                on_success=lambda *_: self.load_tasks(),
                on_failure=lambda _r, res: self._set_status(format_api_error(res), is_error=True),
                on_error=lambda _r, err: self._set_status(f"Error: {err}", is_error=True),
            )

        DatePickerModal(
            title="Edit Task Deadline",
            current_date=cur_deadline or "",
            on_select=_save_dl,
            on_clear=lambda: _save_dl(None),
        ).open()

    def _delete_task(self, task_id):
        api.delete_task(
            task_id,
            on_success=lambda *_: self.load_tasks(),
            on_failure=lambda _r, res: self._set_status(format_api_error(res), is_error=True),
            on_error=lambda _r, err: self._set_status(f"Error: {err}", is_error=True),
        )

    def add_task(self, *_args):
        title = self.tf_title.text.strip()
        if not title:
            self._set_status("Task title cannot be empty.", is_error=True)
            return
        try:
            dur = int(self.tf_duration.text.strip() or "60")
        except ValueError:
            self._set_status("Duration must be an integer (15..720).", is_error=True)
            return
        if not (15 <= dur <= 720):
            self._set_status("Duration must be between 15 and 720 minutes.", is_error=True)
            return
        deadline_val = self.tf_deadline.text.strip() or None
        api.create_task(
            title=title,
            duration_minutes=dur,
            priority=self.selected_priority,
            deadline=deadline_val,
            on_success=lambda *_: (
                setattr(self.tf_title, "text", ""),
                setattr(self.tf_deadline, "text", ""),
                self.load_tasks(),
            ),
            on_failure=lambda _r, res: self._set_status(format_api_error(res), is_error=True),
            on_error=lambda _r, err: self._set_status(f"Error: {err}", is_error=True),
        )

    def schedule_all(self, *_args):
        if self._is_scheduling:
            return
        if not getattr(api, "access_token", None):
            self._set_status("Please log in first.", is_error=True)
            return
        self._is_scheduling = True
        self.btn_sched.disabled = True
        self.show_loading()
        self._set_status("Scheduling pending tasks by priority...", is_error=False)
        api.schedule_tasks(
            on_success=self._on_schedule_ok,
            on_failure=self._on_schedule_fail,
            on_error=self._on_schedule_err,
        )

    def _on_schedule_fail(self, _req, res):
        self._is_scheduling = False
        self.btn_sched.disabled = False
        self.hide_loading()
        self._set_status(format_api_error(res), is_error=True)

    def _on_schedule_err(self, _req, err):
        self._is_scheduling = False
        self.btn_sched.disabled = False
        self.hide_loading()
        self._set_status(f"Connection error: {err}", is_error=True)

    def _on_schedule_ok(self, _req, res):
        self._is_scheduling = False
        self.btn_sched.disabled = False
        proposals = res.get("proposals", []) if isinstance(res, dict) else []
        unsched = res.get("unscheduled", []) if isinstance(res, dict) else []
        msg = f"Generated {len(proposals)} proposal(s)."
        if unsched:
            msg += f" {len(unsched)} could not fit."
        self._set_status(msg, is_error=False)

        # Đồng bộ lại SUGGESTED blocks trên lịch tuần/tháng rồi chuyển thẳng sang Preview trên Lịch tuần
        store.refresh_suggestions(api)
        if proposals and self.on_scheduled:
            self.on_scheduled(proposals)

        app = MDApp.get_running_app()
        root = getattr(app, "root", None)
        if proposals and root is not None and root.has_screen("calendar_home"):
            self.dismiss()
            root.current = "calendar_home"
            cal_screen = root.get_screen("calendar_home")
            if hasattr(cal_screen, "enter_batch_preview"):
                cal_screen.enter_batch_preview(proposals, unscheduled=unsched)
            return

        if proposals or unsched:
            BatchSchedulePreviewModal(
                proposals=proposals,
                unscheduled=unsched,
                on_confirmed_all=lambda: self.load_tasks(preserve_status=False),
            ).open()

        # Tải lại và vẽ từ từ danh sách mới; biểu tượng loading chỉ tắt khi vẽ xong
        self.load_tasks(preserve_status=True)


class SuggestedProposalActionModal(ModalView):
    """Modal tác vụ nhanh khi chạm vào khối nháp SUGGESTED trên Lịch Tuần (đổi giờ, xác nhận hoặc gỡ bỏ)."""

    def __init__(self, event_data, on_changed=None, **kwargs):
        super().__init__(**kwargs)
        self.event_data = event_data or {}
        self.proposal_id = self.event_data.get("proposal_id")
        self.on_changed = on_changed

        is_mobile = (platform in ["android", "ios"]) or (Window.width < dp(600))
        self.size_hint = (0.92, None) if is_mobile else (None, None)
        if not is_mobile:
            self.width = min(dp(460), Window.width * 0.90)
        self.height = dp(425)
        self.auto_dismiss = True

        self._task_deadline = self.event_data.get("task_deadline")
        raw_prio = self.event_data.get("task_priority")
        prio_text = PRIORITY_SHORT_LABELS.get(int(raw_prio), "Low") if raw_prio is not None else "Default"
        dl_text = str(self._task_deadline)[:10] if self._task_deadline else "None"

        try:
            st = datetime.fromisoformat(str(self.event_data.get("start_time", "")).replace("Z", "+00:00"))
            st = st.astimezone(VN_TZ) if st.tzinfo else st.replace(tzinfo=VN_TZ)
            et = datetime.fromisoformat(str(self.event_data.get("end_time", "")).replace("Z", "+00:00"))
            et = et.astimezone(VN_TZ) if et.tzinfo else et.replace(tzinfo=VN_TZ)
        except Exception:
            st = datetime.now(VN_TZ).replace(minute=0, second=0, microsecond=0)
            et = st + timedelta(hours=1)

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(
            MDLabel(
                text="Suggested Slot Draft",
                bold=True,
                font_style="Title",
                role="medium",
                adaptive_height=True,
            )
        )
        layout.add_widget(
            MDLabel(
                text=f"Priority: {prio_text}   |   Deadline: {dl_text}",
                font_style="Label",
                role="medium",
                theme_text_color="Secondary",
                adaptive_height=True,
            )
        )

        self.tf_title = MDTextField(
            MDTextFieldHintText(text="Task title"),
            text=str(self.event_data.get("title") or "Task"),
            mode="outlined",
        )
        layout.add_widget(self.tf_title)

        self.tf_date = ClickableTextField(
            MDTextFieldHintText(text="Date (YYYY-MM-DD)"),
            text=st.date().isoformat(),
            mode="outlined",
            on_click=self._pick_date,
        )
        layout.add_widget(self.tf_date)

        time_row = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(54))
        self.tf_start = ClickableTextField(
            MDTextFieldHintText(text="Start (HH:MM)"),
            text=st.strftime("%H:%M"),
            mode="outlined",
            size_hint_x=0.5,
            on_click=self._pick_start,
        )
        self.tf_end = ClickableTextField(
            MDTextFieldHintText(text="End (HH:MM)"),
            text=et.strftime("%H:%M"),
            mode="outlined",
            size_hint_x=0.5,
            on_click=self._pick_end,
        )
        time_row.add_widget(self.tf_start)
        time_row.add_widget(self.tf_end)
        layout.add_widget(time_row)

        self.lbl_status = MDLabel(
            text="",
            font_style="Label",
            role="medium",
            theme_text_color="Custom",
            text_color=(0.78, 0.08, 0.08, 1),
            adaptive_height=True,
        )
        layout.add_widget(self.lbl_status)

        action_row = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(42))
        self.btn_save = MDButton(
            MDButtonText(
                text="Move Draft",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                font_style="Label",
                role="small",
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 51 / 255, 204 / 255, 1],
            theme_width="Custom",
            size_hint_x=0.33,
            on_release=self._save_time,
        )
        self.btn_confirm = MDButton(
            MDButtonText(
                text="Add to Calendar",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                font_style="Label",
                role="small",
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 153 / 255, 76 / 255, 1],
            theme_width="Custom",
            size_hint_x=0.41,
            on_release=self._confirm,
        )
        self.btn_remove = MDButton(
            MDButtonText(
                text="Remove",
                theme_text_color="Custom",
                text_color=[0.78, 0.08, 0.08, 1],
                font_style="Label",
                role="small",
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=0.26,
            on_release=self._remove,
        )
        action_row.add_widget(self.btn_save)
        action_row.add_widget(self.btn_confirm)
        action_row.add_widget(self.btn_remove)
        layout.add_widget(action_row)

        btn_close = MDButton(
            MDButtonText(text="Close", font_style="Label", role="small"),
            style="text",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(34),
            on_release=lambda *_: self.dismiss(),
        )
        layout.add_widget(btn_close)
        self.add_widget(layout)

    def _pick_date(self):
        DatePickerModal(
            title="Select Draft Date",
            current_date=self.tf_date.text.strip(),
            on_select=lambda d: setattr(self.tf_date, "text", d),
        ).open()

    def _pick_start(self):
        Time30mPickerModal(
            title="Start Time",
            current_time=self.tf_start.text.strip() or "08:00",
            on_select=lambda t: setattr(self.tf_start, "text", t),
        ).open()

    def _pick_end(self):
        Time30mPickerModal(
            title="End Time",
            current_time=self.tf_end.text.strip() or "09:00",
            min_time=self.tf_start.text.strip() or None,
            min_exclusive=True,
            on_select=lambda t: setattr(self.tf_end, "text", t),
        ).open()

    def _set_busy(self, busy: bool):
        for btn in (self.btn_save, self.btn_confirm, self.btn_remove):
            btn.disabled = busy

    def _save_time(self, *_args):
        if self.proposal_id is None:
            return
        try:
            d = date.fromisoformat(self.tf_date.text.strip())
            sh, sm = map(int, self.tf_start.text.strip().split(":"))
            eh, em = map(int, self.tf_end.text.strip().split(":"))
            start_dt = datetime.combine(d, time(sh, sm), tzinfo=VN_TZ)
            end_dt = datetime.combine(d, time(eh, em), tzinfo=VN_TZ)
        except Exception:
            self.lbl_status.text = "Invalid date or time format."
            return
        if end_dt <= start_dt:
            self.lbl_status.text = "End time must be after start time."
            return
        if self._task_deadline:
            try:
                dl_d = date.fromisoformat(str(self._task_deadline)[:10])
                if end_dt.date() > dl_d:
                    self.lbl_status.text = f"End time cannot be after deadline ({dl_d.isoformat()})."
                    return
            except ValueError:
                pass
        title = self.tf_title.text.strip() or "Task"
        self._set_busy(True)
        self.lbl_status.text = ""

        def _ok(_r, _res):
            store.refresh_suggestions(api)
            if self.on_changed:
                self.on_changed()
            self.dismiss()

        def _fail(_r, res):
            self._set_busy(False)
            self.lbl_status.text = format_api_error(res, "Failed to update slot.")

        def _err(_r, err):
            self._set_busy(False)
            self.lbl_status.text = f"Connection error: {err}"

        api.update_proposal(
            self.proposal_id,
            {"title": title, "start_time": start_dt.isoformat(), "end_time": end_dt.isoformat()},
            on_success=_ok,
            on_failure=_fail,
            on_error=_err,
        )

    def _confirm(self, *_args):
        if self.proposal_id is None:
            return
        self._set_busy(True)
        self.lbl_status.text = ""

        def _ok(_r, res):
            reminder_scheduler.schedule_from_confirm(res)
            store.refresh(api)
            store.refresh_suggestions(api)
            if self.on_changed:
                self.on_changed()
            self.dismiss()

        def _fail(_r, res):
            self._set_busy(False)
            self.lbl_status.text = format_api_error(res, "Failed to confirm proposal.")

        def _err(_r, err):
            self._set_busy(False)
            self.lbl_status.text = f"Connection error: {err}"

        api.confirm_proposal(self.proposal_id, on_success=_ok, on_failure=_fail, on_error=_err)

    def _remove(self, *_args):
        if self.proposal_id is None:
            return
        self._set_busy(True)
        self.lbl_status.text = ""

        def _ok(_r, _res):
            store.refresh_suggestions(api)
            if self.on_changed:
                self.on_changed()
            self.dismiss()

        def _fail(_r, res):
            self._set_busy(False)
            self.lbl_status.text = format_api_error(res, "Failed to remove proposal.")

        def _err(_r, err):
            self._set_busy(False)
            self.lbl_status.text = f"Connection error: {err}"

        api.reject_proposal(self.proposal_id, on_success=_ok, on_failure=_fail, on_error=_err)


class BatchSchedulePreviewModal(ModalView):
    """Preview results from AUTO-SCHEDULE ALL and allow confirming all or a selected subset to Calendar."""

    def __init__(self, proposals, unscheduled=None, on_confirmed_all=None, **kwargs):
        super().__init__(**kwargs)
        self.proposals = proposals or []
        self.unscheduled = unscheduled or []
        self.on_confirmed_all = on_confirmed_all
        self._prop_checks = []

        is_mobile = (platform in ["android", "ios"]) or (Window.width < dp(600))
        self.size_hint = (0.92, None) if is_mobile else (None, None)
        if not is_mobile:
            self.width = min(dp(490), Window.width * 0.9)
        self.height = min(dp(540), Window.height * 0.85)
        self.auto_dismiss = True

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(14)],
        )
        layout.add_widget(
            MDLabel(
                text=f"Scheduled Preview ({len(self.proposals)} proposal(s))",
                bold=True,
                font_style="Title",
                role="medium",
                adaptive_height=True,
            )
        )
        layout.add_widget(
            MDLabel(
                text="Select which proposals to confirm now. Unchecked items stay as suggestions.",
                font_style="Body",
                role="small",
                theme_text_color="Secondary",
                adaptive_height=True,
            )
        )

        self._sync_guard = {"busy": False}
        self.cb_select_all = None
        if self.proposals:
            all_row = MDBoxLayout(orientation="horizontal", spacing=dp(6), size_hint_y=None, height=dp(32))
            self.cb_select_all = MDCheckbox(
                active=True,
                size_hint=(None, None),
                size=(dp(32), dp(32)),
                color_active=[0, 51 / 255, 204 / 255, 1],
            )
            all_row.add_widget(self.cb_select_all)
            all_row.add_widget(MDLabel(text="Select all proposals", font_style="Label", role="medium", bold=True, valign="center"))
            layout.add_widget(all_row)

        scroll = ScrollView(size_hint=(1, 1))
        rows = MDBoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
        rows.bind(minimum_height=rows.setter("height"))

        def _sync_count():
            selected_cnt = sum(1 for _p, cb in self._prop_checks if cb.active)
            if hasattr(self, "btn_confirm_txt"):
                self.btn_confirm_txt.text = f"CONFIRM SELECTED ({selected_cnt})"
            if hasattr(self, "btn_confirm_selected"):
                self.btn_confirm_selected.disabled = (selected_cnt == 0)

        def _on_all_toggle(_inst, val):
            if self._sync_guard["busy"]:
                return
            self._sync_guard["busy"] = True
            for _p, cb in self._prop_checks:
                cb.active = val
            self._sync_guard["busy"] = False
            _sync_count()

        def _on_item_toggle(_inst, _val):
            if self._sync_guard["busy"]:
                return
            self._sync_guard["busy"] = True
            if self.cb_select_all is not None:
                self.cb_select_all.active = all(cb.active for _p, cb in self._prop_checks)
            self._sync_guard["busy"] = False
            _sync_count()

        if self.cb_select_all is not None:
            self.cb_select_all.bind(active=_on_all_toggle)

        for p in self.proposals:
            try:
                st = datetime.fromisoformat(p["start_time"])
                et = datetime.fromisoformat(p["end_time"])
                when = f"{st:%d/%m %H:%M}-{et:%H:%M}"
            except Exception:
                when = "Suggested slot"
            extra_cnt = len(p.get("extra_slots") or [])
            extra_suffix = f" (+{extra_cnt} block{'s' if extra_cnt > 1 else ''})" if extra_cnt else ""
            cb = MDCheckbox(
                active=True,
                size_hint=(None, None),
                size=(dp(32), dp(32)),
                pos_hint={"center_y": 0.5},
                color_active=[0, 153 / 255, 76 / 255, 1],
            )
            cb.bind(active=_on_item_toggle)
            self._prop_checks.append((p, cb))

            prow = MDBoxLayout(orientation="horizontal", spacing=dp(6), size_hint_y=None, height=dp(36))
            prow.add_widget(cb)
            lbl = MDLabel(
                text=f"{p.get('task_title', 'Task')}: {when}{extra_suffix}",
                font_style="Body",
                role="small",
                valign="center",
            )
            lbl.bind(width=lambda w, v: setattr(w, "text_size", (v, None)))
            prow.add_widget(lbl)
            rows.add_widget(prow)

        for u_item in self.unscheduled:
            t_info = u_item.get("task") or {}
            rows.add_widget(
                MDLabel(
                    text=f"[Skipped] {t_info.get('title', 'Task')}: {u_item.get('reason', 'No free slot')}",
                    font_style="Body",
                    role="small",
                    theme_text_color="Custom",
                    text_color=(0.78, 0.08, 0.08, 1),
                    adaptive_height=True,
                )
            )
        scroll.add_widget(rows)
        layout.add_widget(scroll)

        self.lbl_status = MDLabel(text="", font_style="Body", role="small", adaptive_height=True)
        layout.add_widget(self.lbl_status)

        actions = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(44))
        self.btn_confirm_txt = MDButtonText(
            text=f"CONFIRM SELECTED ({len(self.proposals)})",
            text_color=[1, 1, 1, 1],
            font_style="Label",
            role="small",
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        self.btn_confirm_selected = MDButton(
            self.btn_confirm_txt,
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 153 / 255, 76 / 255, 1],
            theme_width="Custom",
            size_hint_x=0.62,
            disabled=(len(self.proposals) == 0),
            on_release=self._confirm_selected,
        )
        actions.add_widget(self.btn_confirm_selected)
        actions.add_widget(
            MDButton(
                MDButtonText(
                    text="KEEP SUGGESTIONS",
                    font_style="Label",
                    role="small",
                    pos_hint={"center_x": 0.5, "center_y": 0.5},
                ),
                style="outlined",
                theme_width="Custom",
                size_hint_x=0.38,
                on_release=lambda *_: self.dismiss(),
            )
        )
        layout.add_widget(actions)
        self.add_widget(layout)

    def _confirm_selected(self, *_args):
        remaining = [p for p, cb in self._prop_checks if cb.active]
        if not remaining:
            return
        self.btn_confirm_selected.disabled = True
        errors = []

        def _next():
            if not remaining:
                store.refresh(api)
                store.refresh_suggestions(api)
                if self.on_confirmed_all:
                    self.on_confirmed_all()
                if errors:
                    self.btn_confirm_selected.disabled = False
                    self.lbl_status.text = f"Confirmed with {len(errors)} error(s): {errors[0]}"
                else:
                    self.dismiss()
                return
            prop = remaining.pop(0)
            pid = prop.get("id")
            api.confirm_proposal(
                pid,
                on_success=lambda _r, res: (reminder_scheduler.schedule_from_confirm(res), _next()),
                on_failure=lambda _r, res: (errors.append(format_api_error(res)), _next()),
                on_error=lambda _r, err: (errors.append(str(err)), _next()),
            )

        _next()

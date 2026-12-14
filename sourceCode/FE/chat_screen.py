import json
import uuid
import os
from datetime import date, datetime, timedelta

from kivy.core.window import Window
from kivy.core.clipboard import Clipboard
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.utils import escape_markup, platform
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.uix.modalview import ModalView
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.behaviors import ButtonBehavior, FocusBehavior
from kivy.uix.screenmanager import Screen
from kivy.uix.widget import Widget
from kivy.uix.screenmanager import SlideTransition

from kivy.storage.jsonstore import JsonStore
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDIconButton, MDButton, MDButtonText
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText

# Import module API Client kết nối với máy chủ
from api_client import api, format_api_error
from fallback import (
    clip_slot_to_window,
    compute_offline_free_slots,
    is_timeout,
    parse_request,
    slice_slots_to_duration,
)
from notifier import VN_TZ, reminder_scheduler
from event_store import store
import app_paths
import secure_store
from event_modals import ClickableTextField, DatePickerModal, Time30mPickerModal

# Import SideBarMenu để tích hợp tính năng menu trượt từ cạnh trái
from side_bar_menu import SideBarMenu
from chat_history_sidebar import ChatHistorySideBar

FE_DIR = app_paths.get_resource_dir()

# ==============================================================================
# HẰNG SỐ MÀU SẮC
# ==============================================================================
WHITE_COLOR = [1, 1, 1, 1]
BLACK_COLOR = [0, 0, 0, 1]
GRAY_BG     = [0.95, 0.95, 0.95, 1]
GRAY_TEXT   = [0.5, 0.5, 0.5, 1]
BLUE_COLOR  = [0, 51/255, 204/255, 1]
BLUE_LIGHT  = [230/255, 240/255, 255/255, 1]

WEEKDAYS_EN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# ==============================================================================
# WIDGET DÙNG CHUNG
# ==============================================================================
class SlotSelectionItem(MDBoxLayout):
    """one free slot row selectable with checkbox and optional ranking badges"""
    def __init__(self, slot_data, group_name, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        tags = slot_data.get("reason_tags") or []
        self.size_hint_y = None
        self.height = dp(58) if tags else dp(45)
        self.spacing = dp(10)
        self.slot_data = slot_data
        
        self.checkbox = MDCheckbox(
            group=group_name,
            size_hint=(None, None), size=(dp(40), dp(40)),
            pos_hint={'center_y': .5},
            color_active=BLUE_COLOR, color_inactive=GRAY_TEXT
        )
        self.add_widget(self.checkbox)
        
        try:
            st = datetime.fromisoformat(slot_data["start_time"])
            et = datetime.fromisoformat(slot_data["end_time"])
            wd = WEEKDAYS_EN[st.weekday()]
            time_str = f"{wd} ({st.day}/{st.month}): {st.strftime('%H:%M')} - {et.strftime('%H:%M')}"
        except Exception:
            time_str = str(slot_data)
        
        if tags:
            text_box = MDBoxLayout(orientation='vertical', size_hint_y=None, height=dp(44), pos_hint={'center_y': .5}, spacing=dp(1))
            self.lbl = MDLabel(
                text=time_str,
                font_style="Body", role="medium",
                size_hint_y=None, height=dp(24),
            )
            badge_lbl = MDLabel(
                text=" | ".join(tags[:3]),
                font_style="Label", role="small",
                theme_text_color="Custom",
                text_color=BLUE_COLOR if "Best fit" in tags else GRAY_TEXT,
                halign="left",
                shorten=True,
                shorten_from="right",
                size_hint_y=None, height=dp(18),
            )
            text_box.add_widget(self.lbl)
            text_box.add_widget(badge_lbl)
            self.add_widget(text_box)
        else:
            self.lbl = MDLabel(
                text=time_str, pos_hint={'center_y': .5},
                font_style="Body", role="medium"
            )
            self.add_widget(self.lbl)


class NavTab(ButtonBehavior, MDBoxLayout):
    def __init__(self, text, target_screen, is_active=False, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.height = dp(40)
        self.padding = dp(2)
        self.target_screen = target_screen

        bg_color = WHITE_COLOR if is_active else BLUE_COLOR
        txt_color = BLUE_COLOR if is_active else WHITE_COLOR
        # Nếu active: viền xanh dương, nếu chưa active: viền đen
        border_color = BLUE_COLOR if is_active else BLACK_COLOR

        with self.canvas.before:
            Color(*bg_color)
            self.bg_rect = RoundedRectangle(radius=[dp(4)])
            Color(*border_color)
            # Độ dày viền luôn là 1dp cho cả nút active và chưa active
            self.line = Line(rounded_rectangle=[0, 0, 0, 0, dp(4)], width=1.15)

        self.bind(pos=self.update_canvas, size=self.update_canvas)

        self.add_widget(MDLabel(
            text=text, halign="center", valign="center",
            theme_text_color="Custom", text_color=txt_color,
            font_style="Label", role="large", bold=True
        ))

    def update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.line.rounded_rectangle = [self.x, self.y, self.width, self.height, dp(4)]

    def on_release(self):
        app = MDApp.get_running_app()
        if not app or not app.root: return
        sm = app.root
        
        if sm.current != self.target_screen:
            tab_indices = {"calendar_home": 0, "search_home": 1, "chat_home": 2}
            current_idx = tab_indices.get(sm.current, 0)
            target_idx = tab_indices.get(self.target_screen, 0)
            
            sm.transition = SlideTransition(direction='left' if target_idx > current_idx else 'right')
            sm.current = self.target_screen


class SelectableChatLabel(TextInput):
    """
    Widget hiển thị nội dung tin nhắn dạng văn bản cho phép người dùng:
    - Bôi đen, chọn vùng văn bản (select text region).
    - Trên PC: click giữ chuột trái và kéo để bôi đen NGAY LẬP TỨC (0ms), tắt bubble Copy của Kivy,
      chỉ copy bằng Ctrl+C (hoặc cơ chế copy hệ thống trên Android).
    - Khi bôi đen sang khung chat khác thì tự động hủy bôi đen ở khung hiện tại.
    - readonly=True: Ngăn chặn sửa đổi nội dung và không bật bàn phím ảo.
    - cursor_color=[0,0,0,0]: Ẩn con trỏ nhấp nháy, giữ giao diện sạch đẹp như nhãn văn bản thuần.
    """
    _active_selected_ref = None

    def __init__(self, text="", text_color=BLACK_COLOR, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.readonly = True
        self.multiline = True
        self.background_color = [0, 0, 0, 0]
        self.background_normal = ""
        self.background_active = ""
        self.foreground_color = text_color
        self.cursor_color = [0, 0, 0, 0]
        # Màu đánh dấu khi bôi đen vùng văn bản
        self.selection_color = [0.2, 0.5, 0.9, 0.4] if text_color == BLACK_COLOR else [1, 1, 1, 0.4]
        self.allow_copy = True
        # Trên PC tắt bubble (dùng Ctrl+C); trên Android/mobile bật bubble Copy và handles của Kivy
        is_desktop = platform in ("win", "linux", "macosx")
        self.use_bubble = not is_desktop
        self.use_handles = not is_desktop
        self.padding = [0, 0, 0, 0]
        self.font_size = dp(14)
        self.size_hint_y = None
        self.size_hint_x = 1
        self.do_scroll_y = False
        self.do_scroll_x = False
        self._pc_selecting = False
        self._pc_anchor_idx = 0
        self._pc_hovering = False
        self.bind(minimum_height=self._on_min_height)
        self.bind(width=self._on_width_change)
        self.bind(focus=self._on_pc_focus)
        self.height = max(dp(20), self.minimum_height)
        if platform in ("win", "linux", "macosx"):
            Window.bind(mouse_pos=self._on_mouse_pos)

    def _on_min_height(self, instance, val):
        self.height = max(dp(20), val)

    def _on_width_change(self, instance, val):
        Clock.schedule_once(lambda dt: setattr(self, 'height', max(dp(20), self.minimum_height)), 0)

    def _on_mouse_pos(self, _window, pos):
        """Đổi con trỏ chuột sang dạng chữ I (ibeam) khi di chuyển vào vùng văn bản chat trên PC."""
        if not self.get_root_window():
            if self._pc_hovering:
                self._pc_hovering = False
                Window.set_system_cursor("arrow")
            return
        local_pos = self.to_widget(*pos)
        inside = self.collide_point(*local_pos)
        if inside and not self._pc_hovering:
            self._pc_hovering = True
            Window.set_system_cursor("ibeam")
        elif not inside and self._pc_hovering:
            self._pc_hovering = False
            Window.set_system_cursor("arrow")

    @classmethod
    def _clear_previous_selection(cls, current):
        """Hủy bôi đen ở bong bóng chat trước đó khi người dùng chuyển sang bôi đen bong bóng khác."""
        prev = cls._active_selected_ref
        if prev is not None and prev is not current:
            try:
                prev.cancel_selection()
                prev.focus = False
            except Exception:
                pass
        cls._active_selected_ref = current

    def on_touch_down(self, touch):
        # Khi chạm vào khung này, xóa bôi đen ở khung khác (nếu có)
        if self.collide_point(*touch.pos):
            self._clear_previous_selection(self)
        # Trên PC (chuột trái): bắt đầu chọn vùng văn bản ngay lập tức, không đợi 1s long_touch
        if platform in ("win", "linux", "macosx") and getattr(touch, "button", "left") == "left":
            if self.collide_point(*touch.pos):
                self.focus = True
                # Báo cho FocusBehavior biết touch này thuộc về widget focus để không bị unfocus ngay sau đó
                if touch not in FocusBehavior.ignored_touch:
                    FocusBehavior.ignored_touch.append(touch)
                self.cancel_long_touch_event()
                self.cursor = self.get_cursor_from_xy(touch.x, touch.y)
                idx = self.cursor_index()
                self._pc_anchor_idx = idx
                self._pc_selecting = True
                self.select_text(idx, idx)
                touch.grab(self)
                return True
        return super().on_touch_down(touch)

    def keyboard_on_key_down(self, window, keycode, text, modifiers):
        """Hỗ trợ Ctrl+C / Cmd+C (sao chép) và Ctrl+A (chọn tất cả) trên Desktop."""
        _key, key_str = keycode
        mods = set(modifiers) if modifiers else set()
        if ("ctrl" in mods or "meta" in mods) and key_str == "c":
            if self.selection_text:
                Clipboard.copy(self.selection_text)
                return True
        if ("ctrl" in mods or "meta" in mods) and key_str == "a":
            self.select_all()
            return True
        return super().keyboard_on_key_down(window, keycode, text, modifiers)

    def _on_pc_focus(self, _instance, value):
        # Bỏ bôi đen ở bong bóng cũ khi người dùng chuyển sang bong bóng khác
        if not value and not self._pc_selecting:
            self.cancel_selection()

    def on_touch_move(self, touch):
        if self._pc_selecting and touch.grab_current is self:
            self.cursor = self.get_cursor_from_xy(touch.x, touch.y)
            cur_idx = self.cursor_index()
            a, b = self._pc_anchor_idx, cur_idx
            self.select_text(min(a, b), max(a, b))
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if self._pc_selecting and touch.grab_current is self:
            touch.ungrab(self)
            self._pc_selecting = False
            self.cursor = self.get_cursor_from_xy(touch.x, touch.y)
            cur_idx = self.cursor_index()
            a, b = self._pc_anchor_idx, cur_idx
            if a != b:
                self.select_text(min(a, b), max(a, b))
            else:
                self.cancel_selection()
            return True
        return super().on_touch_up(touch)


class _ChatScrollView(ScrollView):
    """
    ScrollView cho khung chat: trên PC, khi click chuột trái trực tiếp lên vùng chữ
    SelectableChatLabel thì truyền thẳng sự kiện xuống để bôi đen tức thì (0ms),
    không bị ScrollView giữ lại chờ scroll_timeout (250ms).
    """

    def _hits_selectable_label(self, widget, win_pos):
        if isinstance(widget, SelectableChatLabel):
            local_pos = widget.to_widget(*win_pos)
            return widget.collide_point(*local_pos)
        for child in getattr(widget, "children", ()):
            if self._hits_selectable_label(child, win_pos):
                return True
        return False

    def on_touch_down(self, touch):
        if (
            platform in ("win", "linux", "macosx")
            and getattr(touch, "button", "left") == "left"
            and self.collide_point(*touch.pos)
        ):
            win_pos = self.to_window(*touch.pos)
            for child in self.children:
                if self._hits_selectable_label(child, win_pos):
                    # Biến đổi toạ độ touch qua self.to_local để khớp vị trí cuộn hiện tại của ScrollView
                    touch.push()
                    touch.apply_transform_2d(self.to_local)
                    ret = super(ScrollView, self).on_touch_down(touch)
                    touch.pop()
                    return ret
        return super().on_touch_down(touch)


class ChatBubble(MDBoxLayout):
    """Bong bóng chat hiển thị tin nhắn (có viền đen 1.15px, hỗ trợ chọn vùng văn bản & copy)"""
    def __init__(self, text, is_user=False, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.size_hint_x = 0.8
        self.padding = dp(10)
        
        if is_user:
            self.pos_hint = {"right": 1}
            bg_color = BLUE_COLOR
            txt_color = WHITE_COLOR
            self.radius = [dp(12), dp(12), 0, dp(12)]
        else:
            self.pos_hint = {"x": 0}
            bg_color = GRAY_BG
            txt_color = BLACK_COLOR
            self.radius = [dp(12), dp(12), dp(12), 0]

        with self.canvas.before:
            Color(*bg_color)
            self.bg_rect = RoundedRectangle(radius=self.radius)
            Color(*BLACK_COLOR)
            self.border_line = Line(width=1.15)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

        self.lbl = SelectableChatLabel(text=text, text_color=txt_color)
        self.lbl.bind(height=self.update_height)
        self.add_widget(self.lbl)
        self.height = self.lbl.height + dp(20)

    def update_height(self, instance, height_val):
        self.height = height_val + dp(20)

    def update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border_line.rounded_rectangle = [self.x, self.y, self.width, self.height, *self.radius]


class ChatInputField(TextInput):
    """
    Ô nhập liệu tin nhắn chat:
    - Bấm Enter: Kích hoạt nút gửi (thực hiện gửi tin nhắn).
    - Bấm Shift + Enter hoặc bật CapsLock (hỗ trợ cho Android): Xuống hàng.
    - Hỗ trợ phím di chuyển con trỏ trái/phải từ bàn phím Android (bao gồm thao tác giữ Spacebar kéo con trỏ
      nếu bàn phím gửi sự kiện DPAD_LEFT/DPAD_RIGHT) và bật tay cầm kéo con trỏ (use_handles=True) trên Android.
    """
    def __init__(self, on_send_callback=None, **kwargs):
        if platform == "android":
            kwargs.setdefault("use_handles", True)
        kwargs.setdefault("use_bubble", False)
        super().__init__(**kwargs)
        self.on_send_callback = on_send_callback

    def on_touch_down(self, touch):
        # Khi chạm vào ô nhập chat, bỏ bôi đen ở bong bóng chat (hoặc khung khác) đang chọn
        if self.collide_point(*touch.pos):
            SelectableChatLabel._clear_previous_selection(self)
        return super().on_touch_down(touch)

    def keyboard_on_key_down(self, window, keycode, text, modifiers):
        key, key_str = keycode
        mods = set(modifiers) if modifiers else set()
        if ("ctrl" in mods or "meta" in mods) and key_str == "c":
            if self.selection_text:
                Clipboard.copy(self.selection_text)
                return True
        if ("ctrl" in mods or "meta" in mods) and key_str == "a":
            self.select_all()
            return True

        is_enter = (key in (13, 271) or key_str in ('enter', 'numpadenter'))

        if is_enter:
            # Bấm Shift + Enter hoặc khi bật CapsLock -> xuống dòng
            if 'shift' in mods or 'capslock' in mods:
                self.insert_text('\n')
                return True
            else:
                # Enter đơn lẻ -> gửi tin nhắn
                if self.on_send_callback:
                    self.on_send_callback()
                return True

        # Hỗ trợ phím điều hướng trái/phải từ IME Android (khi giữ Spacebar kéo con trỏ phát DPAD_LEFT=21 / DPAD_RIGHT=22)
        if key_str == 'left' or key in (276, 21):
            self.do_cursor_movement('cursor_left')
            return True
        if key_str == 'right' or key in (275, 22):
            self.do_cursor_movement('cursor_right')
            return True

        return super().keyboard_on_key_down(window, keycode, text, modifiers)

# ==============================================================================
# MODAL DỰ PHÒNG & THẺ ĐỀ XUẤT (PROPOSAL CARD)
# ==============================================================================
class ManualFallbackModal(ModalView):
    """Bảng chọn giờ Thủ công khi AI Lỗi hoặc không khớp tự động được (4 trạng thái: loading, slots, empty, error)"""
    def __init__(
        self,
        task_title,
        duration,
        available_slots,
        ai_busy=False,
        requested_window=None,
        retry_window=None,
        initial_state="slots",
        on_retry_fetch=None,
        on_scheduled=None,
        on_canceled=None,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.requested_window = requested_window  # ("11:00", "17:00") when the user named a clock range
        self.retry_window = retry_window
        self.on_retry_fetch = on_retry_fetch
        self.task_title = task_title
        self.duration = duration
        self.on_scheduled = on_scheduled
        self.on_canceled = on_canceled
        self._offline_mode = False
        self.size_hint = (0.9, 0.76)
        self.auto_dismiss = False
        self.background_color = [0, 0, 0, 0.6]
        
        self.main_layout = MDBoxLayout(
            orientation='vertical', padding=dp(15), spacing=dp(10), 
            md_bg_color=WHITE_COLOR, radius=[dp(12)]
        )
        
        self.title_label = MDLabel(
            text=("(!) AI Assistant is busy. Please select a time slot below:" if ai_busy
                  else "Please select a suitable time slot below:"),
            theme_text_color="Custom", text_color=[0.9, 0.4, 0, 1],
            bold=True, size_hint_y=None, height=dp(40)
        )
        self.main_layout.add_widget(self.title_label)
        
        info_box = MDBoxLayout(orientation='vertical', size_hint_y=None, height=dp(76), spacing=dp(4))
        self.tf_task_title = MDTextField(
            MDTextFieldHintText(text="Task name"),
            text=str(task_title),
            mode="outlined",
        )
        info_box.add_widget(self.tf_task_title)
        info_box.add_widget(MDLabel(text=f"Duration: {duration} mins", size_hint_y=None, height=dp(22)))
        self.main_layout.add_widget(info_box)
        
        self.lbl_slots_header = MDLabel(
            text="AVAILABLE TIME SLOTS THIS WEEK:",
            theme_text_color="Custom", text_color=GRAY_TEXT,
            bold=True, size_hint_y=None, height=dp(30)
        )
        self.main_layout.add_widget(self.lbl_slots_header)
        
        self.scroll = ScrollView(size_hint=(1, 1))
        self.slots_box = MDBoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(6))
        self.slots_box.bind(minimum_height=self.slots_box.setter('height'))
        self.scroll.add_widget(self.slots_box)
        self.main_layout.add_widget(self.scroll)
        
        btn_box = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(45), spacing=dp(10))
        self.btn_confirm = MDButton(
            MDButtonText(
                text="CONFIRM",
                theme_text_color="Custom", text_color=WHITE_COLOR,
                font_style="Label", role="small",
            ),
            style="filled",
            theme_bg_color="Custom", md_bg_color=BLUE_COLOR,
            size_hint_x=0.6,
            disabled=True,
            on_release=self.on_confirm
        )
        btn_cancel = MDButton(
            MDButtonText(text="CLOSE", text_color=BLUE_COLOR, font_style="Label", role="small"),
            style="outlined", md_bg_color=WHITE_COLOR, size_hint_x=0.4,
            on_release=self.on_cancel_clicked
        )
        btn_box.add_widget(self.btn_confirm)
        btn_box.add_widget(btn_cancel)
        self.main_layout.add_widget(btn_box)
        
        self.slot_items = []
        self.set_state(initial_state, available_slots)
        self.add_widget(self.main_layout)

    def set_state(self, state, slots=None, error_message=None, offline_cached=False):
        self.slots_box.clear_widgets()
        self.slot_items = []
        self._offline_mode = bool(offline_cached)

        if state == "loading":
            self.lbl_slots_header.text = "LOADING AVAILABLE TIME SLOTS..."
            self.slots_box.add_widget(MDLabel(
                text="Checking free slots on server...",
                theme_text_color="Hint",
                halign="center",
                adaptive_height=True,
                size_hint_y=None,
            ))
        elif state == "error":
            self.lbl_slots_header.text = "SERVER CONNECTION ISSUE:"
            self.slots_box.add_widget(MDLabel(
                text=error_message or "Could not reach server to load free slots.",
                theme_text_color="Custom",
                text_color=(0.78, 0.08, 0.08, 1),
                halign="center",
                adaptive_height=True,
                size_hint_y=None,
            ))
            if self.on_retry_fetch:
                btn_retry = MDButton(
                    MDButtonText(text="Retry Server", theme_text_color="Custom", text_color=WHITE_COLOR),
                    style="filled",
                    theme_bg_color="Custom",
                    md_bg_color=BLUE_COLOR,
                    size_hint_x=1,
                )
                btn_retry.bind(on_release=lambda *_: self._handle_retry_fetch())
                self.slots_box.add_widget(btn_retry)

            btn_offline = MDButton(
                MDButtonText(text="Use Cached Offline Slots", theme_text_color="Custom", text_color=BLUE_COLOR),
                style="outlined",
                size_hint_x=1,
            )
            btn_offline.bind(on_release=lambda *_: self._use_offline_cached_slots())
            self.slots_box.add_widget(btn_offline)

            btn_manual = MDButton(
                MDButtonText(text="Pick Time Manually", theme_text_color="Custom", text_color=BLUE_COLOR),
                style="outlined",
                size_hint_x=1,
            )
            btn_manual.bind(on_release=lambda *_: self._open_custom_slot_picker())
            self.slots_box.add_widget(btn_manual)
        elif slots:
            self.lbl_slots_header.text = (
                "CACHED OFFLINE SLOTS (may be outdated):" if offline_cached
                else "RECOMMENDED TIME SLOTS (RANKED):"
            )
            grouped = []
            day_map = {}
            for slot in slots:
                try:
                    dt = datetime.fromisoformat(slot["start_time"])
                    dt = dt.replace(tzinfo=VN_TZ) if dt.tzinfo is None else dt.astimezone(VN_TZ)
                    day_key = dt.strftime("%Y-%m-%d")
                    day_label = f"{WEEKDAYS_EN[dt.weekday()]} {dt.day}/{dt.month}"
                except Exception:
                    day_key = "other"
                    day_label = "Other"
                if day_key not in day_map:
                    day_map[day_key] = (day_key, day_label, [])
                    grouped.append(day_map[day_key])
                day_map[day_key][2].append(slot)

            day_scroll = ScrollView(
                size_hint=(1, None),
                height=dp(44),
                do_scroll_x=True,
                do_scroll_y=False,
            )
            day_chips_row = MDBoxLayout(
                orientation="horizontal",
                spacing=dp(6),
                size_hint=(None, None),
                height=dp(40),
                padding=[0, dp(2), 0, dp(2)],
            )
            day_chips_row.bind(minimum_width=day_chips_row.setter("width"))
            day_scroll.add_widget(day_chips_row)
            self.slots_box.add_widget(day_scroll)

            day_slots_box = MDBoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(6))
            day_slots_box.bind(minimum_height=day_slots_box.setter("height"))
            self.slots_box.add_widget(day_slots_box)

            def _select_day(target_key):
                day_chips_row.clear_widgets()
                day_slots_box.clear_widgets()
                self.slot_items = []
                active_slots = []
                for dk, dl, dslots in grouped:
                    is_active = (dk == target_key)
                    if is_active:
                        active_slots = dslots[:5]
                    chip = MDButton(
                        MDButtonText(
                            text=f"{dl} ({len(dslots)})",
                            theme_text_color="Custom",
                            text_color=WHITE_COLOR if is_active else BLUE_COLOR,
                            font_style="Label",
                            role="small",
                            pos_hint={"center_x": 0.5, "center_y": 0.5},
                        ),
                        style="filled" if is_active else "outlined",
                        theme_bg_color="Custom",
                        md_bg_color=BLUE_COLOR if is_active else WHITE_COLOR,
                        theme_width="Custom",
                        size_hint=(None, None),
                        width=dp(98),
                        height=dp(36),
                        on_release=lambda _inst, k=dk: _select_day(k),
                    )
                    day_chips_row.add_widget(chip)

                for i, sdata in enumerate(active_slots):
                    item = SlotSelectionItem(slot_data=sdata, group_name="fallback_slots")
                    if i == 0:
                        item.checkbox.active = True
                    day_slots_box.add_widget(item)
                    self.slot_items.append(item)

                if hasattr(self, "btn_confirm"):
                    self.btn_confirm.disabled = (len(self.slot_items) == 0)

            _select_day(grouped[0][0])

            btn_manual = MDButton(
                MDButtonText(text="Pick Time Manually", theme_text_color="Custom", text_color=BLUE_COLOR),
                style="outlined",
                size_hint_x=1,
            )
            btn_manual.bind(on_release=lambda *_: self._open_custom_slot_picker())
            self.slots_box.add_widget(btn_manual)
        else:
            self.lbl_slots_header.text = "AVAILABLE TIME SLOTS THIS WEEK:"
            self.slots_box.add_widget(MDLabel(
                text="No matching free slots found in this date range.\nTry another date or adjust your preferences.",
                theme_text_color="Hint",
                halign="center",
                adaptive_height=True,
                size_hint_y=None,
            ))
            if self.retry_window:
                btn_retry = MDButton(
                    MDButtonText(text="Show slots ignoring sleep/break limits", theme_text_color="Custom", text_color=BLUE_COLOR),
                    style="outlined",
                    size_hint_x=1,
                )
                btn_retry.bind(on_release=lambda *_: self._retry_ignoring_preferences(btn_retry))
                self.slots_box.add_widget(btn_retry)
            btn_manual = MDButton(
                MDButtonText(text="Pick Time Manually", theme_text_color="Custom", text_color=BLUE_COLOR),
                style="outlined",
                size_hint_x=1,
            )
            btn_manual.bind(on_release=lambda *_: self._open_custom_slot_picker())
            self.slots_box.add_widget(btn_manual)

        if hasattr(self, "btn_confirm"):
            self.btn_confirm.disabled = (len(self.slot_items) == 0)

    def _populate_slots(self, slots):
        self.set_state("slots" if slots else "empty", slots=slots)

    def _handle_retry_fetch(self):
        self.set_state("loading")
        if callable(self.on_retry_fetch):
            self.on_retry_fetch(self)

    def _use_offline_cached_slots(self):
        if not self.retry_window:
            self.set_state("empty", slots=[])
            return
        w_start, w_end = self.retry_window
        dur = max(15, min(int(self.duration or 60), 720))
        raw = compute_offline_free_slots(store.events, w_start, w_end, dur)
        sliced = slice_slots_to_duration(raw, int(self.duration or 60), requested_window=self.requested_window)
        self.set_state("slots" if sliced else "empty", slots=sliced, offline_cached=True)

    def _open_custom_slot_picker(self):
        now_vn = datetime.now(VN_TZ)
        today_vn = now_vn.date()
        rem = now_vn.minute % 15
        rounded = (now_vn + timedelta(minutes=(15 - rem) if rem else 0)).replace(second=0, microsecond=0)
        default_start = rounded.strftime("%H:%M") if rounded.date() == today_vn else "09:00"
        dur_mins = max(15, min(int(self.duration or 60), 720))
        end_dt = (rounded + timedelta(minutes=dur_mins))
        default_end = end_dt.strftime("%H:%M") if end_dt.date() == rounded.date() else "23:45"

        def _on_date(iso_day):
            def _on_start(st_str):
                sh, sm = map(int, st_str.split(":"))
                cand_end = datetime.combine(today_vn, datetime.min.time().replace(hour=sh, minute=sm)) + timedelta(minutes=dur_mins)
                max_end = datetime.combine(today_vn, datetime.min.time().replace(hour=23, minute=45))
                end_hint = min(cand_end, max_end).strftime("%H:%M")

                def _on_end(et_str):
                    day_d = datetime.strptime(iso_day, "%Y-%m-%d").date()
                    eh, em = map(int, et_str.split(":"))
                    s_dt = datetime.combine(day_d, datetime.min.time().replace(hour=sh, minute=sm), tzinfo=VN_TZ)
                    e_dt = datetime.combine(day_d, datetime.min.time().replace(hour=eh, minute=em), tzinfo=VN_TZ)
                    if e_dt > s_dt:
                        self.set_state("slots", slots=[{"start_time": s_dt.isoformat(), "end_time": e_dt.isoformat()}], offline_cached=True)

                Time30mPickerModal(title="Select End Time", current_time=end_hint, min_time=st_str, min_exclusive=True, on_select=_on_end).open()

            Time30mPickerModal(title="Select Start Time", current_time=default_start, on_select=_on_start).open()

        DatePickerModal(title="Select Date", current_date=today_vn.isoformat(), min_date=today_vn, on_select=_on_date).open()

    def _retry_ignoring_preferences(self, btn):
        if not self.retry_window:
            return
        btn.disabled = True
        w_start, w_end = self.retry_window
        self.retry_window = None
        dur = max(15, min(int(self.duration or 60), 720))

        def _ok(req, res):
            raw = res.get("available_slots", []) if isinstance(res, dict) else []
            sliced = slice_slots_to_duration(raw, int(self.duration or 60), requested_window=self.requested_window)
            self._populate_slots(sliced)

        def _err(req, err):
            self.set_state("error", error_message="Server unreachable while reloading slots.")

        api.get_free_slots(
            w_start,
            w_end,
            dur,
            on_success=_ok,
            on_failure=_err,
            on_error=_err,
            respect_preferences=False,
        )

    def on_confirm(self, instance):
        selected_slot = None
        for item in self.slot_items:
            if item.checkbox.active:
                selected_slot = item.slot_data
                break
                
        if selected_slot:
            final_title = (self.tf_task_title.text or "").strip() or self.task_title
            self.btn_confirm.disabled = True
            # Server places the task within the selected slot trimmed to requested_window and duration
            slot_start, slot_end = clip_slot_to_window(
                selected_slot.get("start_time"),
                selected_slot.get("end_time"),
                self.requested_window,
                int(self.duration),
            )

            def _on_success(req, res):
                reminder_scheduler.schedule_from_confirm(res)
                store.refresh(api)
                self.dismiss()
                if self.on_scheduled:
                    events = res.get("events") if isinstance(res, dict) else None
                    confirmed_slot = (
                        dict(events[0])
                        if events and isinstance(events[0], dict) and events[0].get("start_time")
                        else {"start_time": slot_start, "end_time": slot_end, "duration_minutes": int(self.duration)}
                    )
                    confirmed_slot.setdefault("title", final_title)
                    self.on_scheduled(confirmed_slot)

            api.create_manual_event(
                final_title, int(self.duration), slot_start, slot_end,
                on_success=_on_success,
                on_failure=lambda req, res: self._show_error(res),
                on_error=lambda req, err: self._show_error({"detail": "Server connection error."}),
            )

    def on_cancel_clicked(self, instance):
        self.dismiss()
        if self.on_canceled:
            self.on_canceled()

    def _show_error(self, res):
        if hasattr(self, "btn_confirm"):
            self.btn_confirm.disabled = (len(self.slot_items) == 0)
        self.title_label.text = f"(!) Unable to save: {format_api_error(res, 'unknown error')}"


class ProposalCard(MDBoxLayout):
    def __init__(self, proposal_data, chat_screen, ai_busy=False, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_x = 0.95
        self.pos_hint = {"center_x": 0.5}
        self.padding = dp(12)
        self.spacing = dp(8)
        self.adaptive_height = True
        
        self.proposal = proposal_data
        self.chat_screen = chat_screen
        self._ai_busy = bool(ai_busy)
        self.buttons = []
        self._in_flight = False
        self._permanently_disabled = False
        
        with self.canvas.before:
            Color(*WHITE_COLOR)
            self.bg_rect = RoundedRectangle(radius=[dp(8)])
            Color(*BLUE_COLOR)
            self.border = Line(rounded_rectangle=[0,0,0,0, dp(8)], width=1.2)
            
        self.bind(pos=self.update_canvas, size=self.update_canvas)
        self._build_info_ui()
        self._build_buttons_ui()

    @staticmethod
    def _format_proposal_display(proposal_data):
        try:
            st = datetime.fromisoformat(proposal_data["start_time"])
            et = datetime.fromisoformat(proposal_data["end_time"])
            wd = WEEKDAYS_EN[st.weekday()]
            base_time_str = f"{wd} ({st.day}/{st.month}), {st.strftime('%H:%M')}-{et.strftime('%H:%M')}"
        except Exception:
            base_time_str = "Unknown time"

        extra_slots = proposal_data.get("extra_slots") or []
        if extra_slots:
            slot_lines = [f"  - [b]Slot 1:[/b] {escape_markup(base_time_str)}"]
            for idx, slot in enumerate(extra_slots, start=2):
                try:
                    s_dt = datetime.fromisoformat(slot["start_time"])
                    e_dt = datetime.fromisoformat(slot["end_time"])
                    wd_i = WEEKDAYS_EN[s_dt.weekday()]
                    slot_str = f"{wd_i} ({s_dt.day}/{s_dt.month}), {s_dt.strftime('%H:%M')}-{e_dt.strftime('%H:%M')}"
                    slot_lines.append(f"  - [b]Slot {idx}:[/b] {escape_markup(slot_str)}")
                except (KeyError, ValueError):
                    continue
            dur_min = proposal_data.get("duration_minutes")
            dur_suffix = f", {dur_min}m" if dur_min else ""
            time_markup = f"[b]Time ({len(slot_lines)} blocks{dur_suffix}):[/b]\n" + "\n".join(slot_lines)
        else:
            time_markup = f"[b]Time:[/b] {escape_markup(base_time_str)}"

        task_title = proposal_data.get("task_title", proposal_data.get("title", "Event"))
        raw_rationale = (proposal_data.get("rationale") or "Proposed by AI Assistant.").strip()
        reason_label = "Why this schedule was split" if extra_slots else "Why this time was chosen"

        fmt_lines = []
        for raw_line in raw_rationale.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            body = line[2:].strip() if line.startswith("- ") else line
            if ":" in body:
                head, tail = body.split(":", 1)
                fmt_lines.append(f"  - [b]{escape_markup(head.strip())}:[/b]{escape_markup(tail)}")
            elif body.startswith("Split into "):
                paren_idx = body.find("(")
                if paren_idx > 0:
                    head, tail = body[:paren_idx].strip(), body[paren_idx:]
                    fmt_lines.append(f"  - [b]{escape_markup(head)}[/b] {escape_markup(tail)}")
                else:
                    fmt_lines.append(f"  - [b]{escape_markup(body)}[/b]")
            else:
                fmt_lines.append(f"  - {escape_markup(body)}")
        if len(fmt_lines) <= 1 and "\n" not in raw_rationale:
            rationale_markup = f"[b]{escape_markup(reason_label)}:[/b] {escape_markup(raw_rationale)}"
        else:
            rationale_markup = f"[b]{escape_markup(reason_label)}:[/b]\n" + "\n".join(fmt_lines)
        return task_title, time_markup, rationale_markup

    def _build_info_ui(self):
        task_title, time_markup, rationale_markup = self._format_proposal_display(self.proposal)

        self.title_lbl = MDLabel(text=f"Schedule proposal: {task_title}", bold=True, font_style="Title", role="medium", adaptive_height=True)
        self.time_lbl = MDLabel(text=time_markup, markup=True, font_style="Body", role="medium", adaptive_height=True)
        self.rationale_lbl = MDLabel(text=rationale_markup, markup=True, font_style="Body", role="medium", adaptive_height=True)
        self.add_widget(self.title_lbl)
        self.add_widget(self.time_lbl)
        self.add_widget(self.rationale_lbl)

        self.status_lbl = MDLabel(text="", theme_text_color="Custom", text_color=BLUE_COLOR, bold=True, adaptive_height=True, opacity=0)
        self.add_widget(self.status_lbl)

    def refresh_from_proposal(self, updated_proposal):
        self.proposal = updated_proposal
        task_title, time_markup, rationale_markup = self._format_proposal_display(updated_proposal)
        self.title_lbl.text = f"Schedule proposal: {task_title}"
        self.time_lbl.text = time_markup
        self.rationale_lbl.text = rationale_markup
        if getattr(self, "_session_msg", None) is not None:
            self._session_msg["proposal"] = updated_proposal
            self.chat_screen.save_current_session(immediate=True)

    def sync_status_from_server(self):
        """reconcile local card buttons with actual proposal status on the backend."""
        if self._permanently_disabled or not getattr(api, "access_token", None):
            return
        pid = self.proposal.get("id")
        if not pid:
            return

        def _on_ok(req, res):
            if not isinstance(res, dict) or self._permanently_disabled:
                return
            status = str(res.get("status") or "").upper()
            if status == "PROPOSED":
                self.refresh_from_proposal(res)
            elif status == "CONFIRMED":
                self.disable_card("Confirmed and added to calendar")
            elif status == "REJECTED":
                self.disable_card("Rejected")
            elif status == "RESCHEDULED":
                self.disable_card("Rescheduled")
            elif status:
                self.disable_card(f"Closed ({status})")

        def _on_fail(req, res):
            if getattr(req, "resp_status", None) == 404 and not self._permanently_disabled:
                self.disable_card("Proposal no longer exists")

        api.get_proposal(pid, on_success=_on_ok, on_failure=_on_fail)

    def _build_buttons_ui(self):
        self.btn_layout = MDBoxLayout(orientation='horizontal', spacing=dp(6), adaptive_height=True)
        
        btn_confirm = MDButton(
            MDButtonText(
                text="Confirm",
                theme_text_color="Custom", text_color=WHITE_COLOR,
                font_style="Label", role="small",
            ),
            style="filled",
            theme_bg_color="Custom", md_bg_color=BLUE_COLOR,
            on_release=self.on_confirm, size_hint_x=1,
        )
        btn_reject = MDButton(
            MDButtonText(
                text="Reject",
                theme_text_color="Custom", text_color=WHITE_COLOR,
                font_style="Label", role="small",
            ),
            style="filled",
            theme_bg_color="Custom", md_bg_color=[0.75, 0.15, 0.15, 1],
            on_release=self.on_reject, size_hint_x=1,
        )
        btn_reschedule = MDButton(
            MDButtonText(
                text="Reschedule",
                theme_text_color="Custom", text_color=WHITE_COLOR,
                font_style="Label", role="small",
            ),
            style="filled",
            theme_bg_color="Custom", md_bg_color=[0.14, 0.32, 0.58, 1],
            on_release=self.on_reschedule, size_hint_x=1,
        )
        
        self.buttons = [btn_confirm, btn_reject, btn_reschedule]
        for btn in self.buttons: self.btn_layout.add_widget(btn)
        self.add_widget(self.btn_layout)

        self.unsplit_row = None
        if self.proposal.get("extra_slots"):
            btn_unsplit = MDButton(
                MDButtonText(
                    text="Keep as 1 continuous block",
                    theme_text_color="Custom",
                    text_color=BLUE_COLOR,
                    font_style="Label",
                    role="small",
                    pos_hint={"center_x": 0.5, "center_y": 0.5},
                ),
                style="outlined",
                theme_bg_color="Custom",
                md_bg_color=WHITE_COLOR,
                theme_width="Custom",
                size_hint_x=1,
                on_release=self.on_unsplit,
            )
            self.unsplit_row = MDBoxLayout(orientation='horizontal', adaptive_height=True)
            self.unsplit_row.add_widget(btn_unsplit)
            self.buttons.append(btn_unsplit)
            self.add_widget(self.unsplit_row)

        self.reschedule_hint_lbl = MDLabel(
            text="Tip: Tap 'Reschedule' to edit title/time directly or ask AI for another slot.",
            font_style="Body",
            role="small",
            theme_text_color="Custom",
            text_color=(0.38, 0.42, 0.48, 1),
            adaptive_height=True,
        )
        self.add_widget(self.reschedule_hint_lbl)

    def update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border.rounded_rectangle = [self.x, self.y, self.width, self.height, dp(8)]

    def _set_buttons_disabled(self, disabled):
        for btn in self.buttons:
            btn.disabled = disabled

    def _clear_active_reschedule_ref(self):
        if self.chat_screen.active_reschedule_proposal is self:
            self.chat_screen._clear_reschedule_banner()

    def on_confirm(self, instance):
        if self._in_flight or self._permanently_disabled:
            return
        self._in_flight = True
        self._set_buttons_disabled(True)
        self._clear_active_reschedule_ref()
        self.show_status("Confirming...")
        # POST /proposals/{id}/confirm: server re-validates conflicts before creating events
        pid = self.proposal.get("id")
        if not getattr(self, "_confirm_idempotency_key", None):
            self._confirm_idempotency_key = f"confirm-{pid}-{uuid.uuid4().hex}"
        api.confirm_proposal(
            pid,
            on_success=lambda req, res: (
                setattr(self, "_in_flight", False),
                reminder_scheduler.schedule_from_confirm(res),
                store.refresh(api),
                self.disable_card("Confirmed and added to calendar"),
            ),
            on_failure=self._handle_action_failure,
            on_error=self._handle_action_error,
            idempotency_key=self._confirm_idempotency_key,
        )

    def on_reject(self, instance):
        if self._in_flight or self._permanently_disabled:
            return
        self._in_flight = True
        self._set_buttons_disabled(True)
        self._clear_active_reschedule_ref()
        self.show_status("Rejecting...")
        api.reject_proposal(
            self.proposal.get("id"),
            on_success=lambda req, res: (
                setattr(self, "_in_flight", False),
                self.disable_card("Rejected"),
                store.refresh_suggestions(api),
            ),
            on_failure=self._handle_action_failure,
            on_error=self._handle_action_error,
        )

    def _handle_action_error(self, req, err):
        self._in_flight = False
        self._clear_active_reschedule_ref()
        if not self._permanently_disabled:
            self._set_buttons_disabled(False)
        self.show_status("Server connection error. Please try again.")

    def _handle_action_failure(self, req, res):
        self._in_flight = False
        self._clear_active_reschedule_ref()
        code = getattr(req, "resp_status", None)
        detail = (res.get("detail") if isinstance(res, dict) else "") or ""
        if code == 404 or (code == 409 and detail.lower().startswith("proposal is already")):
            self.disable_card(self._failure_text(res))
            return
        if not self._permanently_disabled:
            self._set_buttons_disabled(False)
        if code == 401:
            self.show_status("Session expired. Please log in again, then retry.")
            return
        self.show_status(f"{self._failure_text(res)}. You can Reschedule or Reject.")

    @staticmethod
    def _failure_text(res):
        detail = res.get("detail") if isinstance(res, dict) else None
        return f"Cannot execute: {detail}" if detail else "Error processing proposal"

    def on_reschedule(self, instance):
        if self._in_flight or self._permanently_disabled:
            return
        self._open_reschedule_modal()

    def on_unsplit(self, instance):
        if self._in_flight or self._permanently_disabled:
            return
        self._in_flight = True
        self._set_buttons_disabled(True)
        self._clear_active_reschedule_ref()
        self.show_status("Finding 1 continuous block...")
        pid = self.proposal.get("id")

        def _on_ok(_req, res):
            self._in_flight = False
            self.disable_card("Merged into 1 continuous block")
            self.chat_screen.append_proposal_card(
                res,
                message="Kept as 1 continuous block per your override. Please confirm or adjust it.",
            )

        api.unsplit_proposal(
            pid,
            on_success=_on_ok,
            on_failure=self._handle_action_failure,
            on_error=self._handle_action_error,
        )

    def _open_reschedule_modal(self):
        now_vn = datetime.now(VN_TZ)
        today_vn = now_vn.date()
        # round current time up to next 15-minute slot for today's lower bound
        rem = now_vn.minute % 15
        rounded_now = (now_vn + timedelta(minutes=(15 - rem) if rem else 0)).replace(second=0, microsecond=0)
        today_min_hhmm = rounded_now.strftime("%H:%M") if rounded_now.date() == today_vn else "23:45"

        try:
            st = datetime.fromisoformat(self.proposal["start_time"])
            et = datetime.fromisoformat(self.proposal["end_time"])
            orig_date = st.strftime("%Y-%m-%d")
            orig_start = st.strftime("%H:%M")
            orig_end = et.strftime("%H:%M")
            orig_dur_mins = max(15, int((et - st).total_seconds() // 60))
        except Exception:
            orig_date = today_vn.isoformat()
            orig_start = today_min_hhmm if today_min_hhmm < "22:30" else "09:00"
            orig_end = "23:45"
            orig_dur_mins = 60
        orig_title = str(self.proposal.get("task_title", self.proposal.get("title", "")))

        all_slots = [{"start_time": self.proposal.get("start_time"), "end_time": self.proposal.get("end_time")}] + list(
            self.proposal.get("extra_slots") or []
        )
        has_extra_slots = len(all_slots) > 1
        extra_box_h = min(110, 32 * (len(all_slots) + 1)) if has_extra_slots else 0

        # Giới hạn chiều cao modal luôn nằm gọn trong màn hình (cả Android 360x640 lẫn PC), phần form dùng ScrollView
        is_mobile = Window.width < dp(600)
        modal_w_hint = 0.92 if is_mobile else None
        modal_h = min(dp(560), Window.height * 0.86)
        modal = ModalView(
            size_hint=(modal_w_hint, None),
            height=modal_h,
            auto_dismiss=False,
            background_color=[0, 0, 0, 0.55],
        )
        if not is_mobile:
            modal.width = min(dp(460), Window.width * 0.9)

        box = MDBoxLayout(
            orientation="vertical",
            padding=dp(14),
            spacing=dp(8),
            md_bg_color=[1, 1, 1, 1],
            radius=[dp(12)],
        )
        box.add_widget(MDLabel(
            text="Edit Proposal",
            bold=True,
            font_style="Title",
            role="medium",
            halign="center",
            adaptive_height=True,
        ))

        form_scroll = ScrollView(size_hint=(1, 1))
        form_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(8),
            padding=[0, dp(2), 0, dp(2)],
            adaptive_height=True,
        )
        form_scroll.add_widget(form_box)
        box.add_widget(form_scroll)

        slot_checkboxes = []
        cb_all = None
        multi_slot_hint_lbl = None
        sync_mode_fn = [None]  # populated once form fields & buttons are built

        if has_extra_slots:
            form_box.add_widget(MDLabel(
                text="Slots to reschedule (unchecked blocks stay locked):",
                font_style="Label",
                role="medium",
                bold=True,
                adaptive_height=True,
            ))
            slots_scroll = ScrollView(size_hint=(1, None), height=dp(extra_box_h))
            slots_list = MDBoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(2))
            slots_list.bind(minimum_height=slots_list.setter("height"))

            sync_guard = {"busy": False}
            cb_all = MDCheckbox(active=True, size_hint=(None, None), size=(dp(32), dp(32)))
            row_all = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(32), spacing=dp(6))
            row_all.add_widget(cb_all)
            row_all.add_widget(MDLabel(text="All slots", font_style="Body", role="medium", bold=True, valign="center"))
            slots_list.add_widget(row_all)

            def _on_all_active(_inst, val):
                if sync_guard["busy"]:
                    return
                sync_guard["busy"] = True
                for scb in slot_checkboxes:
                    scb.active = val
                sync_guard["busy"] = False
                if sync_mode_fn[0]:
                    sync_mode_fn[0]()

            def _on_slot_active(_inst, _val):
                if sync_guard["busy"]:
                    return
                sync_guard["busy"] = True
                if cb_all is not None:
                    cb_all.active = all(scb.active for scb in slot_checkboxes)
                sync_guard["busy"] = False
                if sync_mode_fn[0]:
                    sync_mode_fn[0]()

            cb_all.bind(active=_on_all_active)
            for idx, sl in enumerate(all_slots):
                try:
                    s_dt = datetime.fromisoformat(sl["start_time"])
                    e_dt = datetime.fromisoformat(sl["end_time"])
                    slot_text = f"Slot {idx + 1}: {s_dt:%d/%m %H:%M}-{e_dt:%H:%M}"
                except Exception:
                    slot_text = f"Slot {idx + 1}"
                scb = MDCheckbox(active=True, size_hint=(None, None), size=(dp(32), dp(32)))
                scb.bind(active=_on_slot_active)
                slot_checkboxes.append(scb)
                srow = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(32), spacing=dp(6))
                srow.add_widget(scb)
                srow.add_widget(MDLabel(text=slot_text, font_style="Body", role="small", valign="center"))
                slots_list.add_widget(srow)

            slots_scroll.add_widget(slots_list)
            form_box.add_widget(slots_scroll)

            multi_slot_hint_lbl = MDLabel(
                text="",
                theme_text_color="Custom",
                text_color=(0.14, 0.32, 0.58, 1),
                font_style="Body",
                role="small",
                adaptive_height=True,
                opacity=0,
            )
            form_box.add_widget(multi_slot_hint_lbl)

        form_box.add_widget(MDLabel(text="Title", font_style="Label", role="medium", bold=True, adaptive_height=True))
        tf_title = MDTextField(
            MDTextFieldHintText(text="Activity title"),
            text=orig_title,
            mode="outlined",
        )
        form_box.add_widget(tf_title)

        form_box.add_widget(MDLabel(text="Date", font_style="Label", role="medium", bold=True, adaptive_height=True))
        tf_date = ClickableTextField(
            MDTextFieldHintText(text="Tap to choose date"),
            text=orig_date if orig_date >= today_vn.isoformat() else today_vn.isoformat(),
            mode="outlined",
        )
        form_box.add_widget(tf_date)

        lbl_row = MDBoxLayout(orientation="horizontal", spacing=dp(8), adaptive_height=True)
        lbl_row.add_widget(MDLabel(text="Start Time", font_style="Label", role="medium", bold=True, adaptive_height=True))
        lbl_row.add_widget(MDLabel(text="End Time", font_style="Label", role="medium", bold=True, adaptive_height=True))
        form_box.add_widget(lbl_row)

        time_row = MDBoxLayout(orientation="horizontal", spacing=dp(8), adaptive_height=True)
        tf_start = ClickableTextField(
            MDTextFieldHintText(text="Tap to choose start"),
            text=orig_start,
            mode="outlined",
        )
        tf_end = ClickableTextField(
            MDTextFieldHintText(text="Tap to choose end"),
            text=orig_end,
            mode="outlined",
        )
        time_row.add_widget(tf_start)
        time_row.add_widget(tf_end)
        form_box.add_widget(time_row)

        err_box = MDBoxLayout(
            orientation="horizontal",
            padding=[dp(10), dp(4)],
            md_bg_color=[1.0, 0.92, 0.92, 1],
            radius=[dp(8)],
            size_hint_y=None,
            height=0,
            opacity=0,
        )
        err_lbl = MDLabel(
            text="",
            theme_text_color="Custom",
            text_color=(0.78, 0.08, 0.08, 1),
            bold=True,
            font_style="Body",
            role="small",
            adaptive_height=True,
        )
        err_box.add_widget(err_lbl)
        box.add_widget(err_box)

        def _set_error(msg):
            err_lbl.text = msg
            err_box.opacity = 1 if msg else 0
            err_box.height = dp(34) if msg else 0

        primary_txt = MDButtonText(
            text="Save Changes",
            theme_text_color="Custom",
            text_color=WHITE_COLOR,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        btn_primary = MDButton(
            primary_txt,
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            theme_width="Custom",
            size_hint_x=1,
        )
        btn_cancel = MDButton(
            MDButtonText(
                text="Cancel",
                theme_text_color="Custom",
                text_color=BLUE_COLOR,
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
        )
        btn_ask_ai = MDButton(
            MDButtonText(
                text="Describe Time in Chat (AI Unavailable)" if self._ai_busy else "Describe Time in Chat (Ask AI)",
                theme_text_color="Custom",
                text_color=(0.45, 0.48, 0.52, 1) if self._ai_busy else BLUE_COLOR,
                bold=True,
                font_style="Label",
                role="large",
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="tonal",
            theme_bg_color="Custom",
            md_bg_color=[0.93, 0.94, 0.96, 1] if self._ai_busy else [0.91, 0.94, 1.0, 1],
            theme_width="Custom",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(40),
            disabled=self._ai_busy,
        )
        if self._ai_busy:
            btn_ask_ai.opacity = 0.55

        active_baseline = {
            "date": tf_date.text.strip(),
            "start": orig_start,
            "end": orig_end,
            "dur": orig_dur_mins,
        }

        def _selected_indices():
            if not has_extra_slots:
                return None
            return [i for i, scb in enumerate(slot_checkboxes) if scb.active]

        def _time_changed():
            if has_extra_slots:
                sel = _selected_indices() or []
                if len(sel) != 1:
                    return False
            return (tf_date.text.strip(), tf_start.text.strip(), tf_end.text.strip()) != (
                active_baseline["date"],
                active_baseline["start"],
                active_baseline["end"],
            )

        def _sync_primary_btn(*_):
            primary_txt.text = "Request Proposal" if _time_changed() else "Save Changes"

        def _sync_selection_mode():
            if not has_extra_slots:
                return
            _set_error("")
            sel = _selected_indices() or []
            if len(sel) == 1:
                slot = all_slots[sel[0]]
                try:
                    s_dt = datetime.fromisoformat(slot["start_time"])
                    e_dt = datetime.fromisoformat(slot["end_time"])
                    s_date = s_dt.strftime("%Y-%m-%d")
                    if s_date < today_vn.isoformat():
                        s_date = today_vn.isoformat()
                    s_start = s_dt.strftime("%H:%M")
                    s_end = e_dt.strftime("%H:%M")
                    s_dur = max(15, int((e_dt - s_dt).total_seconds() // 60))
                except Exception:
                    s_date, s_start, s_end, s_dur = orig_date, orig_start, orig_end, orig_dur_mins
                active_baseline.update({"date": s_date, "start": s_start, "end": s_end, "dur": s_dur})
                tf_date.text, tf_start.text, tf_end.text = s_date, s_start, s_end
                for field in (tf_date, tf_start, tf_end):
                    field.disabled = False
                    field.opacity = 1.0
                if multi_slot_hint_lbl is not None:
                    multi_slot_hint_lbl.text = ""
                    multi_slot_hint_lbl.opacity = 0
                btn_ask_ai.disabled = self._ai_busy
            else:
                tf_date.text = "Pick 1 slot above to edit time" if self._ai_busy else ("Use Ask AI below (multi-slot)" if len(sel) > 1 else "--")
                tf_start.text = "--:--"
                tf_end.text = "--:--"
                for field in (tf_date, tf_start, tf_end):
                    field.disabled = True
                    field.opacity = 0.45
                if multi_slot_hint_lbl is not None:
                    if len(sel) > 1 and self._ai_busy:
                        multi_slot_hint_lbl.text = (
                            "AI is currently busy: tick 1 slot at a time to pick an exact time manually."
                        )
                    elif len(sel) > 1:
                        multi_slot_hint_lbl.text = (
                            "Multiple slots checked: tap 'Describe Time in Chat (Ask AI)' to reschedule them together, "
                            "or tick 1 slot to pick an exact time."
                        )
                    else:
                        multi_slot_hint_lbl.text = "No slot checked: you can edit the Title, or tick slot(s) to reschedule."
                    multi_slot_hint_lbl.opacity = 1
                btn_ask_ai.disabled = self._ai_busy or (len(sel) == 0)
            _sync_primary_btn()

        sync_mode_fn[0] = _sync_selection_mode
        if has_extra_slots:
            _sync_selection_mode()

        def _ensure_end_after_start(new_start_str):
            if tf_end.text.strip() <= new_start_str:
                try:
                    sh, sm = map(int, new_start_str.split(":"))
                    cand_end = datetime.combine(today_vn, datetime.min.time().replace(hour=sh, minute=sm)) + timedelta(minutes=active_baseline["dur"])
                    max_end = datetime.combine(today_vn, datetime.min.time().replace(hour=23, minute=45))
                    tf_end.text = min(cand_end, max_end).strftime("%H:%M")
                except Exception:
                    tf_end.text = "23:45"

        def _open_date_picker():
            _set_error("")
            def _picked(iso_day):
                tf_date.text = iso_day
                if iso_day == today_vn.isoformat() and tf_start.text.strip() < today_min_hhmm:
                    tf_start.text = today_min_hhmm
                    _ensure_end_after_start(tf_start.text)
                _sync_primary_btn()

            DatePickerModal(
                title="Select Date",
                current_date=tf_date.text.strip(),
                min_date=today_vn,
                on_select=_picked,
            ).open()

        def _open_start_picker():
            _set_error("")
            min_t = today_min_hhmm if tf_date.text.strip() == today_vn.isoformat() else None

            def _picked(t_str):
                tf_start.text = t_str
                _ensure_end_after_start(t_str)
                _sync_primary_btn()

            Time30mPickerModal(
                title="Select Start Time",
                current_time=tf_start.text.strip(),
                min_time=min_t,
                min_exclusive=False,
                on_select=_picked,
            ).open()

        def _open_end_picker():
            _set_error("")
            def _picked(t_str):
                tf_end.text = t_str
                _sync_primary_btn()

            Time30mPickerModal(
                title="Select End Time",
                current_time=tf_end.text.strip(),
                min_time=tf_start.text.strip(),
                min_exclusive=True,
                on_select=_picked,
            ).open()

        tf_date.on_click = _open_date_picker
        tf_start.on_click = _open_start_picker
        tf_end.on_click = _open_end_picker

        def _handle_primary(*_):
            clean_title = tf_title.text.strip()
            if not clean_title:
                _set_error("Title cannot be empty.")
                return
            btn_primary.disabled = True
            _set_error("")
            pid = self.proposal.get("id")

            def _fail(req, res):
                btn_primary.disabled = False
                code = getattr(req, "resp_status", None)
                detail = (res.get("detail") if isinstance(res, dict) else "") or ""
                if code == 404 or (code == 409 and detail.lower().startswith("proposal is already")):
                    modal.dismiss()
                    self.disable_card(self._failure_text(res))
                    return
                _set_error(format_api_error(res, "Could not update proposal."))

            def _err(req, err):
                btn_primary.disabled = False
                _set_error("Server connection error.")

            if not _time_changed():
                def _ok_title(req, res):
                    btn_primary.disabled = False
                    self.refresh_from_proposal(res)
                    store.refresh_suggestions(api)
                    self.show_status("Title updated.")
                    modal.dismiss()

                api.update_proposal(
                    pid,
                    {"title": clean_title},
                    on_success=_ok_title,
                    on_failure=_fail,
                    on_error=_err,
                )
                return

            try:
                day = datetime.strptime(tf_date.text.strip(), "%Y-%m-%d").date()
                sh, sm = map(int, tf_start.text.strip().split(":"))
                eh, em = map(int, tf_end.text.strip().split(":"))
                start_dt = datetime.combine(day, datetime.min.time().replace(hour=sh, minute=sm), tzinfo=VN_TZ)
                end_dt = datetime.combine(day, datetime.min.time().replace(hour=eh, minute=em), tzinfo=VN_TZ)
            except Exception:
                btn_primary.disabled = False
                _set_error("Please choose valid date and time slots.")
                return
            if end_dt <= start_dt:
                btn_primary.disabled = False
                _set_error("End time must be after start time.")
                return
            dur_mins = int((end_dt - start_dt).total_seconds() // 60)
            if dur_mins < 15 or dur_mins > 720:
                btn_primary.disabled = False
                _set_error("Duration must be between 15 and 720 minutes.")
                return

            selected = _selected_indices()
            if has_extra_slots and not selected:
                btn_primary.disabled = False
                _set_error("Please select at least one slot to reschedule.")
                return

            def _ok_slot(req, res):
                btn_primary.disabled = False
                self.disable_card("Rescheduled")
                self.chat_screen.append_proposal_card(
                    res,
                    message="Here is your requested time slot. Please confirm or adjust it.",
                )
                modal.dismiss()

            slot_payload = {"title": clean_title, "start_time": start_dt.isoformat(), "end_time": end_dt.isoformat()}
            if has_extra_slots and selected is not None and len(selected) < len(all_slots):
                slot_payload["target_slot_indices"] = selected
            api.request_proposal_slot(
                pid,
                slot_payload,
                on_success=_ok_slot,
                on_failure=_fail,
                on_error=_err,
            )

        def _on_ask_ai(*_):
            selected = [i for i, scb in enumerate(slot_checkboxes) if scb.active] if has_extra_slots else None
            if has_extra_slots and not selected:
                _set_error("Please select at least one slot to reschedule.")
                return
            target_indices = selected if (has_extra_slots and len(selected) < len(all_slots)) else None
            modal.dismiss()
            self.chat_screen.trigger_reschedule_mode(self, target_slot_indices=target_indices)

        _sync_primary_btn()
        btn_primary.bind(on_release=_handle_primary)
        btn_cancel.bind(on_release=lambda *_: modal.dismiss())
        btn_ask_ai.bind(on_release=_on_ask_ai)

        row_actions = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(44))
        row_actions.add_widget(btn_primary)
        row_actions.add_widget(btn_cancel)
        box.add_widget(row_actions)
        box.add_widget(btn_ask_ai)
        modal.add_widget(box)
        modal.open()

    def show_status(self, status_msg):
        """show feedback without permanently disabling proposal actions."""
        self.status_lbl.text = status_msg
        self.status_lbl.opacity = 1 if status_msg else 0
        if getattr(self, "_session_msg", None) is not None and not self._permanently_disabled:
            self._session_msg["status"] = status_msg
            self.chat_screen.save_current_session()

    def disable_card(self, status_msg, save=True):
        self._permanently_disabled = True
        self._in_flight = False
        self._clear_active_reschedule_ref()
        self.btn_layout.opacity = 0
        self.btn_layout.height = 0
        if getattr(self, "unsplit_row", None) is not None:
            self.unsplit_row.opacity = 0
            self.unsplit_row.height = 0
        if hasattr(self, "reschedule_hint_lbl"):
            self.reschedule_hint_lbl.text = ""
            self.reschedule_hint_lbl.opacity = 0
            self.reschedule_hint_lbl.height = 0
        self.status_lbl.text = status_msg
        self.status_lbl.opacity = 1
        self._set_buttons_disabled(True)
        if self in self.chat_screen.active_cards:
            self.chat_screen.active_cards.remove(self)
        if getattr(self, "_session_msg", None) is not None:
            self._session_msg["disabled"] = True
            self._session_msg["status"] = status_msg
            if save:
                self.chat_screen.save_current_session(immediate=True)

# ==============================================================================
# MÀN HÌNH CHÍNH (CHAT ASSISTANT SCREEN)
# ==============================================================================
class ChatAssistantScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.md_bg_color = WHITE_COLOR
        self.active_reschedule_proposal = None
        self.active_reschedule_slot_indices = None
        self._pending_reschedule_card = None
        self.active_cards = []
        self._reset_backend_context = False
        self._last_text = None
        
        # c. Quản lý trạng thái chat và lưu dữ liệu vào database cục bộ JsonStore
        self.chat_db = JsonStore(os.getenv("FE_CHAT_DB_FILE") or str(app_paths.data_path("chat_history_db.json")))
        try:
            secure_store.seal_plaintext_history(self.chat_db)  # history written by an older version
        except Exception as e:
            print("Failed to encrypt old chat history:", e)
        self.chat_sessions = []
        self.current_session_id = str(uuid.uuid4())
        self.current_session_title = "New conversation"
        self.current_session_messages = []
        self.is_current_session_saved = False
        self._loaded_user_key = self._db_user_key()
        self._load_chat_history_from_db()
        self._save_trigger = Clock.create_trigger(self._do_save_chat_history_to_db, 2.0)
        
        Clock.schedule_once(self.build_ui, 0)

    def _db_user_key(self):
        return f"user_{api.user_id or 'guest'}"

    def _load_chat_history_from_db(self, user_key=None):
        key = user_key or self._db_user_key()
        self._loaded_user_key = key
        try:
            self.chat_sessions = secure_store.load_sessions(self.chat_db, key)
        except Exception:
            self.chat_sessions = []

    def _save_chat_history_to_db(self, immediate=False, user_key=None):
        if immediate:
            self._do_save_chat_history_to_db(user_key=user_key)
        elif hasattr(self, '_save_trigger'):
            self._save_trigger()

    def _do_save_chat_history_to_db(self, *args, user_key=None):
        key = user_key or self._loaded_user_key or self._db_user_key()
        if not key:
            return
        try:
            secure_store.save_sessions(self.chat_db, key, self.chat_sessions)
        except Exception as e:
            print("Failed to save chat history:", e)

    def _reset_active_chat_ui(self, add_greeting=True):
        """reset visible chat thread without altering saved chat_sessions."""
        self.active_reschedule_proposal = None
        self._pending_reschedule_card = None
        self.active_cards = []
        self._last_text = None
        self.current_session_id = str(uuid.uuid4())
        self.current_session_title = "New conversation"
        self.current_session_messages = []
        self.is_current_session_saved = False
        if hasattr(self, "reschedule_banner"):
            self.reschedule_banner.height = 0
            self.reschedule_banner.opacity = 0
        if hasattr(self, "chat_history"):
            self.chat_history.clear_widgets()
            if add_greeting:
                self.append_ai_message("Hello! How can I help optimize your schedule this week?")

    def _sync_user_session_storage(self):
        """switch isolated chat history storage cleanly when the logged-in user changes."""
        target_key = self._db_user_key()
        if self._loaded_user_key == target_key:
            return
        if self._loaded_user_key:
            self.save_current_session()
            self._do_save_chat_history_to_db(user_key=self._loaded_user_key)
        self._load_chat_history_from_db(user_key=target_key)
        if self.chat_sessions and hasattr(self, "chat_history"):
            self.load_chat_session(len(self.chat_sessions) - 1)
        else:
            self._reset_active_chat_ui(add_greeting=True)
        self._reset_backend_context = False

    def reset_state(self, sync_server=False):
        """flush current user's chat history on logout without abandoning pending proposals."""
        if sync_server and getattr(api, "access_token", None):
            try:
                api.reset_assistant_context()
            except Exception:
                pass
        if hasattr(self, "_save_trigger"):
            try:
                self._save_trigger.cancel()
            except Exception:
                pass
        if self._loaded_user_key:
            self.save_current_session(immediate=True)
            self._do_save_chat_history_to_db(user_key=self._loaded_user_key)
        self._loaded_user_key = None
        self.chat_sessions = []
        self._reset_backend_context = False
        self._reset_active_chat_ui(add_greeting=True)

    def on_pre_enter(self, *args):
        self._sync_user_session_storage()

    def build_ui(self, dt):
        self.main_layout = MDBoxLayout(orientation='vertical', md_bg_color=WHITE_COLOR)
        self.add_widget(self.main_layout)
        # Khởi tạo đối tượng SideBarMenu và lưu vào thuộc tính của Screen để tái sử dụng
        self.side_menu = SideBarMenu()
        self.history_menu = ChatHistorySideBar() # Khởi tạo sidebar bên phải

        top_bar = MDBoxLayout(
            orientation='horizontal', size_hint_y=None, height=dp(56), 
            md_bg_color=BLUE_COLOR, padding=[dp(10), dp(5), dp(10), dp(5)]
        )
        
        # Nút menu chính (bên trái)
        btn_menu = MDIconButton(icon="menu", theme_icon_color="Custom", icon_color=WHITE_COLOR, pos_hint={"center_y": .5})
        btn_menu.bind(on_release=lambda x: self.side_menu.open())
        spacer = Widget()
        
        # Nút tạo chat mới
        self.btn_new_chat = MDIconButton(icon="plus-circle-outline", theme_icon_color="Custom", icon_color=WHITE_COLOR, pos_hint={"center_y": .5})
        self.btn_new_chat.bind(on_release=self.start_new_chat)
        
        # Nút lịch sử
        self.btn_history = MDIconButton(icon="history", theme_icon_color="Custom", icon_color=WHITE_COLOR, pos_hint={"center_y": .5})
        self.btn_history.bind(on_release=lambda x: self.open_history())
               
        top_bar.add_widget(btn_menu)
        top_bar.add_widget(spacer)
        top_bar.add_widget(self.btn_new_chat) # Thêm nút new_chat vào
        top_bar.add_widget(self.btn_history) # Thêm nút lịch sử vào layout
        
        self.main_layout.add_widget(top_bar)

        self.chat_scroll = _ChatScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.chat_history = MDBoxLayout(
            orientation='vertical', size_hint_y=None, spacing=dp(15), padding=dp(10)
        )
        self.chat_history.bind(minimum_height=self.chat_history.setter('height'))
        self.chat_scroll.add_widget(self.chat_history)
        self.main_layout.add_widget(self.chat_scroll)

        self.reschedule_banner = MDBoxLayout(
            orientation='horizontal', size_hint_y=None, height=0, opacity=0, 
            md_bg_color=BLUE_LIGHT, padding=[dp(10), 0, dp(5), 0]
        )
        self.lbl_reschedule = MDLabel(text="", font_style="Label", role="medium", theme_text_color="Custom", text_color=BLUE_COLOR)
        btn_cancel_reschedule = MDIconButton(icon="close", theme_icon_color="Custom", icon_color=BLUE_COLOR, on_release=self.cancel_reschedule)
        
        self.reschedule_banner.add_widget(self.lbl_reschedule)
        self.reschedule_banner.add_widget(btn_cancel_reschedule)
        self.main_layout.add_widget(self.reschedule_banner)

        # b. Thêm viền đen 1.15px bo tròn hai đầu (nửa hình tròn) cho khung chat
        self.input_container = MDBoxLayout(
            orientation='horizontal', size_hint_y=None, height=dp(56),
            padding=[dp(12), dp(4), dp(12), dp(4)], md_bg_color=WHITE_COLOR
        )
        self.input_area = MDBoxLayout(
            orientation='horizontal', size_hint_y=None, height=dp(48), 
            padding=[dp(14), dp(2), dp(6), dp(2)], spacing=dp(5)
        )
        with self.input_area.canvas.before:
            Color(*GRAY_BG)
            self.input_bg = RoundedRectangle()
            Color(*BLACK_COLOR)
            self.input_border = Line(width=1.15)
        self.input_area.bind(pos=self._update_input_shape, size=self._update_input_shape)
        
        self.txt_input = ChatInputField(
            on_send_callback=self.send_message,
            multiline=True, hint_text="Type a scheduling request...", 
            background_color=[0,0,0,0], foreground_color=BLACK_COLOR,
            font_size=dp(15), padding=[dp(5), dp(10), dp(5), dp(10)]
        )
        self.txt_input.bind(minimum_height=self.auto_resize_input)
        
        self.btn_send = MDIconButton(
            icon="send", theme_icon_color="Custom", icon_color=BLUE_COLOR, pos_hint={"center_y": 0.5},
            on_release=self.send_message
        )
        
        self.input_area.add_widget(self.txt_input)
        self.input_area.add_widget(self.btn_send)
        self.input_container.add_widget(self.input_area)
        self.main_layout.add_widget(self.input_container)

        # Thanh điều hướng (Nav bar) cố định dưới cùng
        nav_bar = MDBoxLayout(
            orientation='horizontal', size_hint_y=None, height=dp(50), 
            padding=[dp(10), dp(5), dp(10), dp(5)], spacing=dp(10)
        )
        nav_bar.add_widget(NavTab(text="Calendar", target_screen="calendar_home", is_active=False))
        nav_bar.add_widget(NavTab(text="Search", target_screen="search_home", is_active=False))
        nav_bar.add_widget(NavTab(text="AI Assistant", target_screen="chat_home", is_active=True))
        self.main_layout.add_widget(nav_bar)

        if self.chat_sessions:
            self.load_chat_session(len(self.chat_sessions) - 1)
        elif not self.current_session_messages:
            self.append_ai_message("Hello! How can I help optimize your schedule this week?")

    def _update_input_shape(self, *args):
        # Bo 4 góc vừa phải (dp(14)) để khung nhập nhiều dòng trông vuông vắn, không cắt góc chữ
        r = dp(14)
        self.input_bg.pos = self.input_area.pos
        self.input_bg.size = self.input_area.size
        self.input_bg.radius = [r, r, r, r]
        self.input_border.rounded_rectangle = [
            self.input_area.x, self.input_area.y, self.input_area.width, self.input_area.height, r
        ]

    # ==========================================================================
    # LOGIC KẾT NỐI API SERVER VÀ XỬ LÝ NHẬN DỮ LIỆU THỰC TẾ
    # ==========================================================================
    def auto_resize_input(self, instance, min_height):
        new_height = min(max(dp(48), min_height + dp(10)), dp(120))
        self.input_area.height = new_height
        if hasattr(self, "input_container"):
            self.input_container.height = new_height + dp(8)

    def scroll_to_bottom(self, *args):
        self.chat_scroll.scroll_y = 0

    def trigger_reschedule_mode(self, card_instance, target_slot_indices=None):
        self.active_reschedule_proposal = card_instance
        self.active_reschedule_slot_indices = list(target_slot_indices) if target_slot_indices else None
        title = card_instance.proposal.get('task_title', card_instance.proposal.get('title', 'event'))
        if self.active_reschedule_slot_indices:
            slots_label = ", ".join(f"Slot {idx + 1}" for idx in self.active_reschedule_slot_indices)
            self.lbl_reschedule.text = f"Rescheduling {slots_label} for: {title}"
        else:
            self.lbl_reschedule.text = f"Requesting reschedule for: {title}"
        self.reschedule_banner.height = dp(35)
        self.reschedule_banner.opacity = 1
        self.txt_input.focus = True

    def _clear_reschedule_banner(self):
        self.active_reschedule_proposal = None
        self.active_reschedule_slot_indices = None
        if hasattr(self, "reschedule_banner"):
            self.reschedule_banner.height = 0
            self.reschedule_banner.opacity = 0

    def _mark_reset_backend_context(self):
        # defer context reset until next new root prompt so reopening/switching chats does not abandon proposals
        self._reset_backend_context = True

    def cancel_reschedule(self, *args):
        self._clear_reschedule_banner()

    def send_message(self, *args):
        user_text = self.txt_input.text.strip()
        if not user_text:
            return
        self._sync_user_session_storage()
        
        # Đặt tiêu đề nếu là tin nhắn đầu tiên của user trong đoạn chat này
        if not any(m.get('is_user') for m in self.current_session_messages):
            self.current_session_title = user_text
            
        self.current_session_messages.append({"type": "text", "text": user_text, "is_user": True})
        self.chat_history.add_widget(ChatBubble(text=user_text, is_user=True))
        self.save_current_session()
        self.txt_input.text = ""
        self.txt_input.focus = True
        Clock.schedule_once(self.scroll_to_bottom, 0.1)

        # 1. Keep reschedule card alive until server returns a replacement proposal
        reschedule_id = None
        reschedule_slot_indices = None
        self._pending_reschedule_card = None
        should_reset_ctx = self._reset_backend_context
        if self.active_reschedule_proposal:
            self._pending_reschedule_card = self.active_reschedule_proposal
            reschedule_id = self._pending_reschedule_card.proposal.get("id")
            reschedule_slot_indices = self.active_reschedule_slot_indices
            self.active_reschedule_slot_indices = None
            self._pending_reschedule_card.show_status("Requesting reschedule...")
            self.reschedule_banner.height = 0
            self.reschedule_banner.opacity = 0
            should_reset_ctx = False
        else:
            # active cards remain usable until backend confirms abandoned_proposals > 0
            self.active_reschedule_slot_indices = None

        # 2. Gửi request trực tiếp đến Backend Server
        self._reset_backend_context = False
        self._last_text = user_text  # kept so a timeout can still open the manual picker
        api.understand(
            user_text,
            on_success=self.on_api_success,
            on_failure=self.on_api_failure,
            on_error=self.on_api_error,
            reschedule_proposal_id=reschedule_id,
            reset_context=should_reset_ctx,
            target_slot_indices=reschedule_slot_indices,
        )

    def _redirect_to(self, target_screen):
        app = MDApp.get_running_app()
        if app and app.root and hasattr(app.root, "current"):
            app.root.current = target_screen

    def _format_slot_vn(self, slot):
        try:
            st = datetime.fromisoformat(slot["start_time"])
            et = datetime.fromisoformat(slot["end_time"])
            wd = WEEKDAYS_EN[st.weekday()]
            return f"{wd} ({st.day}/{st.month}): {st.strftime('%H:%M')} - {et.strftime('%H:%M')}"
        except Exception:
            return str(slot)

    def _build_fallback_card(self, title, duration, slots, open_picker_fn):
        card = MDBoxLayout(
            orientation='vertical',
            size_hint_x=0.95,
            pos_hint={"center_x": 0.5},
            padding=dp(12),
            spacing=dp(8),
            adaptive_height=True,
        )
        with card.canvas.before:
            Color(*WHITE_COLOR)
            bg_rect = RoundedRectangle(radius=[dp(8)])
            Color(0.9, 0.4, 0, 1)
            border = Line(rounded_rectangle=[0, 0, 0, 0, dp(8)], width=1.2)
        card.bind(
            pos=lambda *_a: (
                setattr(bg_rect, "pos", card.pos),
                setattr(border, "rounded_rectangle", [card.x, card.y, card.width, card.height, dp(8)]),
            ),
            size=lambda *_a: (
                setattr(bg_rect, "size", card.size),
                setattr(border, "rounded_rectangle", [card.x, card.y, card.width, card.height, dp(8)]),
            ),
        )
        summary = (
            f"{len(slots)} free slot(s) found. Tap 'Open Slot Picker' to choose or 'Discard' to dismiss."
            if slots else "Tap 'Open Slot Picker' to choose a time manually or 'Discard' to dismiss."
        )
        card.add_widget(MDLabel(text=f"Manual slot selection: {title}", bold=True, font_style="Title", role="medium", adaptive_height=True))
        card.add_widget(MDLabel(text=f"Duration: {duration} mins\n{summary}", font_style="Body", role="medium", adaptive_height=True))

        status_lbl = MDLabel(text="", theme_text_color="Custom", text_color=BLUE_COLOR, bold=True, adaptive_height=True, opacity=0)
        btn_row = MDBoxLayout(orientation='horizontal', spacing=dp(8), adaptive_height=True)
        btn_open = MDButton(
            MDButtonText(text="Open Slot Picker", theme_text_color="Custom", text_color=WHITE_COLOR, font_style="Label", role="small"),
            style="filled", theme_bg_color="Custom", md_bg_color=BLUE_COLOR, size_hint_x=0.65,
        )
        btn_discard = MDButton(
            MDButtonText(text="Discard", theme_text_color="Custom", text_color=WHITE_COLOR, font_style="Label", role="small"),
            style="filled", theme_bg_color="Custom", md_bg_color=[0.75, 0.15, 0.15, 1], size_hint_x=0.35,
        )

        def _mark_closed(msg):
            btn_open.disabled = True
            btn_discard.disabled = True
            btn_row.opacity = 0
            btn_row.height = 0
            status_lbl.text = msg
            status_lbl.opacity = 1

        btn_open.bind(on_release=lambda *_a: open_picker_fn(_mark_closed))
        btn_discard.bind(on_release=lambda *_a: _mark_closed("Discarded"))
        btn_row.add_widget(btn_open)
        btn_row.add_widget(btn_discard)
        card.add_widget(btn_row)
        card.add_widget(status_lbl)
        return card, _mark_closed

    def _trigger_fallback_ui(self, title, duration, slots, busy=True, window=None, retry_window=None):
        raw_slots = slots or []
        has_be_ranking = any(
            isinstance(s, dict) and (s.get("reason_tags") or s.get("score") is not None)
            for s in raw_slots
        )
        slots = (
            list(raw_slots)
            if has_be_ranking
            else slice_slots_to_duration(raw_slots, int(duration or 60), requested_window=window)
        )
        self.append_ai_message(
            "AI Assistant is busy. Use the card below to pick a free time slot."
            if busy else "Please select a free slot using the card below:"
        )

        def _open_modal(mark_closed_cb):
            def on_scheduled(selected_slot):
                chosen_title = (selected_slot.get("title") if isinstance(selected_slot, dict) else None) or title
                slot_str = self._format_slot_vn(selected_slot)
                mark_closed_cb(f"Scheduled: {slot_str}")
                self.append_ai_message(f"[Confirmed] Selected slot {slot_str} for '{chosen_title}'.")
                Clock.schedule_once(self.scroll_to_bottom, 0.2)

            ManualFallbackModal(
                task_title=title,
                duration=duration,
                available_slots=slots,
                ai_busy=busy,
                requested_window=window,
                retry_window=retry_window,
                on_scheduled=on_scheduled,
                on_canceled=None,
            ).open()

        card, _mark_closed = self._build_fallback_card(title, duration, slots, _open_modal)
        self.chat_history.add_widget(card)
        _open_modal(_mark_closed)
        Clock.schedule_once(self.scroll_to_bottom, 0.2)

    def _disable_active_cards(self, status_msg):
        for card in self.active_cards[:]:
            card.disable_card(status_msg)
        if getattr(api, "access_token", None):
            store.refresh_suggestions(api)

    def append_proposal_card(self, proposal, message=None, ai_busy=False):
        """render a new proposal card in chat and persist it to the current thread."""
        self.append_ai_message(message or "I propose this time slot:")
        msg_entry = {"type": "proposal", "proposal": dict(proposal), "disabled": False, "status": "", "ai_busy": bool(ai_busy)}
        new_card = ProposalCard(proposal_data=proposal, chat_screen=self, ai_busy=ai_busy)
        new_card._session_msg = msg_entry
        self.current_session_messages.append(msg_entry)
        self.chat_history.add_widget(new_card)
        self.active_cards.append(new_card)
        self.save_current_session(immediate=True)
        if getattr(api, "access_token", None):
            store.refresh_suggestions(api)
        Clock.schedule_once(self.scroll_to_bottom, 0.2)

    def on_api_success(self, req, result):
        """Xử lý dữ liệu trả về từ máy chủ Backend"""
        if not result:
            self.append_ai_message("Received information but server returned no actionable content.")
            return

        # 1. Nhánh Redirect (nếu người dùng hỏi lạc sang tra cứu lịch hoặc hỏi quy chế học vụ)
        redirect_target = result.get("redirect_target")
        redirect_label = result.get("redirect_button_label") or "Switch tab"
        if redirect_target:
            pending_resched = getattr(self, "_pending_reschedule_card", None)
            if pending_resched is not None:
                pending_resched.show_status("")
                self._pending_reschedule_card = None
                self._clear_reschedule_banner()
            msg = result.get("message") or "You may want to search schedules or query academic regulations."
            self.append_ai_message(msg)
            nav_btn = MDButton(
                MDButtonText(
                    text=f"Switch to {redirect_label}",
                    theme_text_color="Custom", text_color=WHITE_COLOR,
                ),
                style="filled",
                theme_bg_color="Custom", md_bg_color=BLUE_COLOR,
                size_hint=(None, None),
                size=(dp(220), dp(40)),
                pos_hint={"center_x": 0.5},
                on_release=lambda *_: self._redirect_to(redirect_target)
            )
            self.chat_history.add_widget(nav_btn)
            Clock.schedule_once(self.scroll_to_bottom, 0.2)
            return

        # /assistant/understand tra ve {"nlu": {...}, "abandoned_proposals": n, "message": str|None}
        nlu = result.get("nlu") or {}
        if nlu.get("fallback_mode"):
            print(f"[AI FALLBACK] {nlu.get('fallback_reason')}")

        proposal = result.get("proposal")
        pending_resched = getattr(self, "_pending_reschedule_card", None)
        if result.get("abandoned_proposals", 0) > 0 and pending_resched is None:
            self._disable_active_cards("Superseded by newer request")
        if proposal:  # server found a free slot -> show the Accept / Reject / Reschedule card
            if pending_resched is not None:
                pending_resched.disable_card("Rescheduled")
                self._pending_reschedule_card = None
                self._clear_reschedule_banner()
            self.append_proposal_card(
                proposal,
                message=result.get("message") or "I propose this time slot:",
                ai_busy=bool(nlu.get("fallback_mode")),
            )
            return

        if nlu.get("needs_clarification") and nlu.get("clarification_question"):
            if pending_resched is not None:
                pending_resched.show_status("Awaiting clarification for reschedule...")
                self.trigger_reschedule_mode(pending_resched)
                self._pending_reschedule_card = None
            self.append_ai_message(nlu["clarification_question"])
            Clock.schedule_once(self.scroll_to_bottom, 0.2)
            return

        if nlu.get("fallback_mode"):
            if pending_resched is not None:
                pending_resched.show_status("AI busy; you can still Confirm, Reject, or Reschedule.")
                self._pending_reschedule_card = None
                self._clear_reschedule_banner()
            task_title = nlu.get("title") or "New activity"
            duration = int(nlu.get("duration_minutes") or 60)
            window = (
                (nlu["requested_start"], nlu["requested_end"])
                if nlu.get("requested_start") and nlu.get("requested_end")
                else None
            )
            precomputed_slots = result.get("available_slots") or []
            if precomputed_slots:
                self._trigger_fallback_ui(task_title, duration, precomputed_slots, busy=True, window=window)
            else:
                self._open_manual_picker(nlu)
            return

        if pending_resched is not None:
            pending_resched.show_status("No replacement slot found. You can Confirm, Reject, or Reschedule again.")
            self._pending_reschedule_card = None
            self._clear_reschedule_banner()
        self.append_ai_message(result.get("message") or nlu.get("clarification_question")
                               or "I could not fully understand your request. Could you please specify more details?")
        Clock.schedule_once(self.scroll_to_bottom, 0.2)

    def _open_manual_picker(self, nlu):
        title = nlu.get("title") or "Activity"
        duration = nlu.get("duration_minutes") or 60
        now_vn = datetime.now(VN_TZ)
        start = nlu.get("window_start") or now_vn.date().isoformat()
        # no explicit end (e.g. offline fallback): show a whole week of free gaps
        end = nlu.get("window_end") or (date.fromisoformat(start) + timedelta(days=6)).isoformat()
        start_dt = datetime.combine(date.fromisoformat(start), datetime.min.time(), tzinfo=VN_TZ)
        end_dt = datetime.combine(date.fromisoformat(end), datetime.max.time().replace(microsecond=0), tzinfo=VN_TZ)
        if end_dt >= now_vn and start_dt < now_vn:
            start_dt = now_vn.replace(second=0, microsecond=0)
        
        busy = bool(nlu.get("fallback_mode"))
        window = (nlu["requested_start"], nlu["requested_end"]) if nlu.get("requested_start") and nlu.get("requested_end") else None
        win_pair = (start_dt.isoformat(), end_dt.isoformat())
        dur = max(15, min(int(duration), 720))

        self.append_ai_message(
            "AI Assistant is busy. Please select a free slot from the table below!"
            if busy else "Please select a free slot from the table below:"
        )

        def _open_modal(mark_closed_cb):
            def on_scheduled(selected_slot):
                chosen_title = (selected_slot.get("title") if isinstance(selected_slot, dict) else None) or title
                slot_str = self._format_slot_vn(selected_slot)
                mark_closed_cb(f"Scheduled: {slot_str}")
                self.append_ai_message(f"[Confirmed] Selected slot {slot_str} for '{chosen_title}'.")
                Clock.schedule_once(self.scroll_to_bottom, 0.2)

            def _fetch(modal_ref):
                def _ok(_r, res):
                    raw = res.get("available_slots", []) if isinstance(res, dict) else []
                    sliced = slice_slots_to_duration(raw, int(duration or 60), requested_window=window)
                    modal_ref.set_state("slots" if sliced else "empty", slots=sliced)

                def _fail(_r, _err):
                    modal_ref.set_state(
                        "error",
                        error_message="Could not reach server to load free slots.\nRetry, use cached offline slots, or pick a time manually.",
                    )

                api.get_free_slots(
                    start_dt.isoformat(), end_dt.isoformat(), dur,
                    on_success=_ok,
                    on_failure=_fail,
                    on_error=_fail,
                )

            modal = ManualFallbackModal(
                task_title=title,
                duration=duration,
                available_slots=[],
                ai_busy=busy,
                requested_window=window,
                retry_window=win_pair,
                initial_state="loading",
                on_retry_fetch=_fetch,
                on_scheduled=on_scheduled,
                on_canceled=None,
            )
            modal.open()
            _fetch(modal)

        card, _mark_closed = self._build_fallback_card(title, duration, [], _open_modal)
        self.chat_history.add_widget(card)
        _open_modal(_mark_closed)
        Clock.schedule_once(self.scroll_to_bottom, 0.2)

    def on_api_failure(self, req, result):
        code = getattr(req, "resp_status", "?")
        pending_resched = getattr(self, "_pending_reschedule_card", None)
        if pending_resched is not None:
            detail = (result.get("detail") if isinstance(result, dict) else "") or ""
            if code == 404 or (code == 409 and detail.lower().startswith("proposal is already")):
                pending_resched.disable_card(pending_resched._failure_text(result))
                self._clear_reschedule_banner()
            else:
                pending_resched.show_status("Reschedule failed. You can still Confirm, Reject, or retry.")
            self._pending_reschedule_card = None
        text = f"Sorry, the request was rejected by the server (Status: {code})."
        if code == 401:
            text += " Session expired, please log in again."
        else:
            err_detail = format_api_error(result, "")
            if err_detail:
                text += f" Details: {err_detail}"
            
        print(f"[API FAILURE] {str(getattr(req, 'url', '')).split('?', 1)[0]} -> {code}")
        self.append_ai_message(text)
        Clock.schedule_once(self.scroll_to_bottom, 0.2)

    def on_api_error(self, req, error):
        pending_resched = getattr(self, "_pending_reschedule_card", None)
        if pending_resched is not None:
            pending_resched.show_status("Connection error during reschedule. Buttons remain active.")
            self._pending_reschedule_card = None
        if is_timeout(error) and getattr(self, "_last_text", None):
            # P1-9: the AI request timed out -> manual picker will append its single busy bubble
            self._open_manual_picker(parse_request(self._last_text))
            Clock.schedule_once(self.scroll_to_bottom, 0.2)
            return
        self.append_ai_message(f"Cannot connect to server ({api.base_url}). Please check your network connection.")
        Clock.schedule_once(self.scroll_to_bottom, 0.2)

    def append_ai_message(self, text):
        self.current_session_messages.append({"type": "text", "text": text, "is_user": False})
        self.chat_history.add_widget(ChatBubble(text=text, is_user=False))
        self.save_current_session()

    def save_current_session(self, immediate=False):
        """Lưu đoạn chat hiện tại vào danh sách lịch sử nếu người dùng đã nhắn tin"""
        if not any(m.get('is_user') for m in self.current_session_messages):
            return
        if not self._loaded_user_key:
            self._loaded_user_key = self._db_user_key()
        session_data = {
            "id": self.current_session_id,
            "title": self.current_session_title,
            "messages": list(self.current_session_messages),
        }
        existing_idx = next(
            (i for i, s in enumerate(self.chat_sessions) if s.get("id") == self.current_session_id),
            None,
        )
        if existing_idx is not None:
            self.chat_sessions[existing_idx] = session_data
        else:
            self.chat_sessions.append(session_data)
        self.is_current_session_saved = True
        self._save_chat_history_to_db(immediate=immediate, user_key=self._loaded_user_key)

    def start_new_chat(self, *args):
        self._sync_user_session_storage()
        self.save_current_session(immediate=True)
        self._mark_reset_backend_context()
        self._reset_active_chat_ui(add_greeting=True)

    def load_chat_session(self, index):
        """Được gọi khi người dùng bấm vào 1 đoạn chat trong sidebar"""
        self._sync_user_session_storage()
        self.save_current_session(immediate=True)
        
        if 0 <= index < len(self.chat_sessions):
            selected = self.chat_sessions.pop(index)
            self.chat_history.clear_widgets()
            self.current_session_id = selected.get("id") or str(uuid.uuid4())
            selected["id"] = self.current_session_id
            self.current_session_title = selected.get("title", "Conversation")
            self.current_session_messages = selected.get("messages", [])
            self.active_cards = []
            self._clear_reschedule_banner()
            self._mark_reset_backend_context()
                
            active_cards_to_sync = []
            for msg in self.current_session_messages:
                if msg.get("type") == "proposal" and isinstance(msg.get("proposal"), dict):
                    card = ProposalCard(proposal_data=msg["proposal"], chat_screen=self, ai_busy=bool(msg.get("ai_busy")))
                    card._session_msg = msg
                    self.chat_history.add_widget(card)
                    if msg.get("disabled"):
                        card.disable_card(msg.get("status") or "", save=False)
                    else:
                        self.active_cards.append(card)
                        if msg.get("status"):
                            card.show_status(msg["status"])
                        active_cards_to_sync.append(card)
                else:
                    self.chat_history.add_widget(ChatBubble(text=msg.get("text", ""), is_user=bool(msg.get("is_user"))))

            self._sync_active_cards_batch(active_cards_to_sync)
            self.chat_sessions.append(selected)
            self.is_current_session_saved = True
            self._save_chat_history_to_db(user_key=self._loaded_user_key)
            Clock.schedule_once(self.scroll_to_bottom, 0.1)

    @staticmethod
    def _sync_active_cards_batch(cards):
        """Sync active proposal cards in one list_pending_proposals call to avoid N+1 requests."""
        if not cards or not getattr(api, "access_token", None):
            return
        if len(cards) == 1:
            cards[0].sync_status_from_server()
            return

        def _on_ok(_req, res):
            pending_by_id = {
                item.get("id"): item
                for item in (res if isinstance(res, list) else [])
                if isinstance(item, dict) and item.get("id") is not None
            }
            for card in cards:
                if card._permanently_disabled:
                    continue
                pid = card.proposal.get("id")
                if pid in pending_by_id:
                    card.refresh_from_proposal(pending_by_id[pid])
                else:
                    card.sync_status_from_server()

        api.list_pending_proposals(on_success=_on_ok, on_failure=lambda *_: None, on_error=lambda *_: None)

    def delete_chat_session(self, index):
        """
        Xóa một phiên trò chuyện khỏi danh sách và cập nhật trực tiếp vào database cục bộ.
        """
        self._sync_user_session_storage()
        if 0 <= index < len(self.chat_sessions):
            deleted = self.chat_sessions.pop(index)
            self._save_chat_history_to_db(immediate=True, user_key=self._loaded_user_key)
            
            is_active_session = (
                deleted.get("id") == self.current_session_id
                or (self.is_current_session_saved and not deleted.get("id") and self.current_session_title == deleted.get("title"))
            )
            if is_active_session:
                self._mark_reset_backend_context()
                self._reset_active_chat_ui(add_greeting=True)

            # Tải lại danh sách lịch sử ngay trên menu
            self.history_menu.load_history(
                self.chat_sessions,
                callback=self.load_chat_session,
                delete_callback=self.delete_chat_session
            )

    def open_history(self):
        self.save_current_session()
        self.history_menu.load_history(
            self.chat_sessions,
            callback=self.load_chat_session,
            delete_callback=self.delete_chat_session
        )
        self.history_menu.open()


if __name__ == "__main__":
    Window.size = (360, 640)
    class TestApp(MDApp):
        def build(self):
            self.theme_cls.theme_style = "Light"
            return ChatAssistantScreen(name="chat_home")
    TestApp().run()
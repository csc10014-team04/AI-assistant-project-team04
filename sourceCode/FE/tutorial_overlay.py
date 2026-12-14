"""
FILE: tutorial_overlay.py
CHỨC NĂNG:
- Hiển thị chuỗi hướng dẫn trực quan (Spotlight Walkthrough) bằng tiếng Anh ngay trên ứng dụng.
- Kế thừa FloatLayout (không dùng ModalView để loại bỏ hoàn toàn nền tối mặc định của ModalView).
- Vẽ viền xanh nổi bật đúng toạ độ Window quanh component mục tiêu:
  + Search Screen: 1 khung bao trọn cả thanh tìm kiếm/lọc và 2 tab chế độ (My Schedule / Academic Q&A).
  + Chat Screen: khung chính ở ô nhập chat và khung phụ quanh 2 nút New Chat (+) & History.
- Các bước Modal dùng chính các Modal thật (AddEventModal, EventDetailModal, ImportStep1Modal, TasksQueueModal)
  với nền backdrop trong suốt và cache sẵn để chuyển qua lại mượt mà, đồng bộ 100% giao diện thật.
"""

import time
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Line, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.modalview import ModalView
from kivy.uix.relativelayout import RelativeLayout
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText, MDIconButton
from kivymd.uix.label import MDLabel

WHITE_COLOR = [1, 1, 1, 1]
BLUE_COLOR = [0, 51 / 255, 204 / 255, 1]


class SpotlightTutorialOverlay(FloatLayout):
    """
    Lớp phủ hướng dẫn trực quan gắn trực tiếp lên Window (FloatLayout):
    - Không làm tối màn hình.
    - Có 2 nút mũi tên Trái / Phải căn giữa theo trục Y màn hình để chuyển bước.
    - Mở các Modal thật (tắt nền tối backdrop và cache lại) cho các bước hướng dẫn Modal.
    """

    def __init__(self, sidebar=None, **kwargs):
        super().__init__(**kwargs)
        self.sidebar = sidebar
        self.size_hint = (1, 1)

        self.current_index = 0
        self._active_modal = None
        self._modal_cache = {}
        self._saved_sidebar_bg = None
        self._target_box = (0, 0, 0, 0)
        self._extra_box = None
        self._current_targets = None
        self._extra_targets = []
        self._bound_targets = []
        self._last_nav_at = 0.0
        self._reapply_trigger = Clock.create_trigger(lambda _dt: self._apply_spotlight_current(), 0)
        self._steps = self._build_steps()

        # Vẽ viền đỏ trên canvas.before của overlay để nằm dưới thẻ giải thích (card) nhưng vẫn nổi trên màn hình/modal nền
        with self.canvas.before:
            self._hi_color = Color(0.90, 0.12, 0.12, 1)
            self._hi_border = Line(width=2.5)
            self._extra_color = Color(0.90, 0.12, 0.12, 1)
            self._extra_border = Line(width=2.5)

        # Nút mũi tên Trái / Phải căn giữa theo trục Y của màn hình
        self.btn_prev = MDIconButton(
            icon="chevron-left",
            theme_icon_color="Custom",
            icon_color=WHITE_COLOR,
            theme_bg_color="Custom",
            md_bg_color=[0, 0, 0, 0.55],
            pos_hint={"x": 0.015, "center_y": 0.5},
            on_release=lambda *_: self.prev_step(),
        )
        self.btn_next = MDIconButton(
            icon="chevron-right",
            theme_icon_color="Custom",
            icon_color=WHITE_COLOR,
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            pos_hint={"right": 0.985, "center_y": 0.5},
            on_release=lambda *_: self.next_step(),
        )

        # Nút đóng hướng dẫn ở góc trên bên phải
        self.btn_close = MDIconButton(
            icon="close",
            theme_icon_color="Custom",
            icon_color=WHITE_COLOR,
            theme_bg_color="Custom",
            md_bg_color=[0, 0, 0, 0.55],
            pos_hint={"right": 0.98, "top": 0.98},
            on_release=lambda *_: self.close_tutorial(),
        )

        # Thẻ giải thích ngắn nằm ngay cạnh component đang được làm nổi bật
        self.card = MDBoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(6),
            size_hint=(None, None),
            md_bg_color=WHITE_COLOR,
            radius=[dp(12)],
        )
        with self.card.canvas.before:
            Color(0, 0, 0, 0.18)
            self._card_shadow = RoundedRectangle(radius=[dp(12)])
            Color(*WHITE_COLOR)
            self._card_bg = RoundedRectangle(radius=[dp(12)])
        self.card.bind(pos=self._sync_card_bg, size=self._sync_card_bg)

        top_row = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(24), spacing=dp(6))
        self.lbl_title = MDLabel(
            text="",
            bold=True,
            font_style="Title",
            role="small",
            theme_text_color="Custom",
            text_color=BLUE_COLOR,
            size_hint_x=1,
            pos_hint={"center_y": 0.5},
        )
        self.lbl_counter = MDLabel(
            text="1 / 10",
            font_style="Label",
            role="small",
            theme_text_color="Hint",
            halign="right",
            size_hint_x=None,
            width=dp(52),
            pos_hint={"center_y": 0.5},
        )
        top_row.add_widget(self.lbl_title)
        top_row.add_widget(self.lbl_counter)

        self.lbl_desc = MDLabel(
            text="",
            font_style="Body",
            role="small",
            theme_text_color="Custom",
            text_color=[0.15, 0.17, 0.22, 1],
            size_hint_y=None,
        )
        self.lbl_desc.bind(
            width=lambda inst, w: setattr(inst, "text_size", (max(dp(100), w), None)),
            texture_size=lambda inst, ts: setattr(inst, "height", ts[1]),
        )

        btn_done_row = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(32))
        self.btn_skip = MDButton(
            MDButtonText(text="Close Guide", theme_text_color="Custom", text_color=BLUE_COLOR),
            style="text",
            size_hint_y=None,
            height=dp(30),
            on_release=lambda *_: self.close_tutorial(),
        )
        btn_done_row.add_widget(self.btn_skip)

        self.card.add_widget(top_row)
        self.card.add_widget(self.lbl_desc)
        self.card.add_widget(btn_done_row)

        self.add_widget(self.card)
        self.add_widget(self.btn_prev)
        self.add_widget(self.btn_next)
        self.add_widget(self.btn_close)

        Window.bind(size=self._on_window_resize)

    def _sync_card_bg(self, inst, *_args):
        self._card_shadow.pos = (inst.x + dp(1), inst.y - dp(2))
        self._card_shadow.size = inst.size
        self._card_bg.pos = inst.pos
        self._card_bg.size = inst.size

    def _on_window_resize(self, *_args):
        if self.parent is not None:
            Clock.schedule_once(lambda _dt: self._apply_spotlight_current(), 0.05)
            Clock.schedule_once(lambda _dt: self._apply_spotlight_current(), 0.25)

    def _build_steps(self):
        """10-step visual walkthrough in English: Sidebar -> Calendar (Month, Week) -> Search -> Chat -> History -> Real Modals."""
        return [
            {
                "title": "Sidebar Menu",
                "desc": "Configure Snooze Time, switch Study Program (CLC / Regular), set Sleep Schedule, Break & Max Continuous session, and tap the gear icon below for Account Settings or Log out.",
                "prepare": self._prep_sidebar,
            },
            {
                "title": "Calendar - Month View",
                "desc": "Color bars indicate event types: Blue (Class), Red (Exam), Green (Event), Purple (Task), Orange (Deadline), and '!' marks Important items. Tap any day cell to open its Week View.",
                "prepare": self._prep_calendar_month,
            },
            {
                "title": "Calendar - Week View",
                "desc": "View your hourly schedule and top Deadline banners. Tap any event block or deadline to open Event Detail Modal, or tap a translucent '?' block to jump to AI Chat.",
                "prepare": self._prep_calendar_week,
            },
            {
                "title": "Search Screen",
                "desc": "Search your personal schedule by keyword, use the filter funnel icon for advanced filters, or switch between My Schedule and Academic Q&A tabs.",
                "prepare": self._prep_search,
            },
            {
                "title": "AI Chat Assistant",
                "desc": "Type scheduling requests in the bottom box. Use the top-right '+' button to start a new chat and the clock icon to open Chat History.",
                "prepare": self._prep_chat,
            },
            {
                "title": "Chat History Sidebar",
                "desc": "Browse saved chat sessions. Tap a conversation to reload it, or tap the red trash icon on the right to delete it.",
                "prepare": self._prep_history,
            },
            {
                "title": "Add Event Modal",
                "desc": "Create a manual event (Class, Exam, Event, Task, or Deadline), pick date and 15-minute aligned times, set priority, and check for schedule conflicts.",
                "prepare": lambda: self._prep_real_modal("add_event"),
            },
            {
                "title": "Event Detail Modal",
                "desc": "Inspect event details, edit time or location, toggle Important (!), configure the Reminder Offset before start time, or delete the event.",
                "prepare": lambda: self._prep_real_modal("event_detail"),
            },
            {
                "title": "Import Scheduling",
                "desc": "Import your timetable from CSV, TXT, PDF, or image files. The app validates rows, lets you fix errors, and checks conflicts before saving.",
                "prepare": lambda: self._prep_real_modal("import"),
            },
            {
                "title": "Priority Tasks Queue",
                "desc": "Add flexible tasks with priority levels (High, Medium, Low) and tap AUTO-SCHEDULE ALL to let the AI place them into your free slots.",
                "prepare": lambda: self._prep_real_modal("priority_queue"),
            },
        ]

    # ------------------------------------------------------------------
    # QUẢN LÝ MÀN HÌNH & MODAL THẬT (CACHE SẴN, KHÔNG NỀN TỐI)
    # ------------------------------------------------------------------
    def _close_active_modal(self):
        if self._active_modal is not None:
            try:
                ModalView.dismiss(self._active_modal)
            except Exception:
                pass
            self._active_modal = None

    def _restore_sidebar_bg(self):
        if self.sidebar is not None and self._saved_sidebar_bg is not None:
            self.sidebar.background_color = self._saved_sidebar_bg
            self._saved_sidebar_bg = None

    def _dismiss_sidebar_if_open(self):
        self._restore_sidebar_bg()
        if self.sidebar is not None and self.sidebar.parent is not None:
            try:
                ModalView.dismiss(self.sidebar)
            except Exception:
                pass

    def _switch_screen(self, name):
        app = MDApp.get_running_app()
        if app and getattr(app, "root", None) and app.root.has_screen(name):
            app.root.current = name
            scr = app.root.get_screen(name)
            try:
                app.root.do_layout()
                scr.do_layout()
            except Exception:
                pass
            return scr
        return None

    def _prep_sidebar(self):
        self._close_active_modal()
        self._extra_targets = []
        if self.sidebar is not None:
            if self._saved_sidebar_bg is None:
                self._saved_sidebar_bg = list(self.sidebar.background_color)
            self.sidebar.background_color = [0, 0, 0, 0]
            if self.sidebar.parent is None:
                self.sidebar.open()
            from kivy.animation import Animation
            Animation.cancel_all(self.sidebar.main_container)
            self.sidebar.main_container.x = 0
            Clock.schedule_once(lambda _dt: self._bring_to_front(), 0.02)
            return getattr(self.sidebar, "scroll", None) or getattr(self.sidebar, "main_container", None)
        return None

    def _prep_calendar_month(self):
        self._close_active_modal()
        self._dismiss_sidebar_if_open()
        self._extra_targets = []
        scr = self._switch_screen("calendar_home")
        if scr is not None:
            if hasattr(scr, "content_sm") and hasattr(scr, "btn_menu"):
                scr.content_sm.current = "month_view"
                scr.btn_menu.icon = "menu"
                scr.render_month_view()
            return getattr(scr, "content_sm", None) or getattr(scr, "top_menu", None)
        return None

    def _prep_calendar_week(self):
        self._close_active_modal()
        self._dismiss_sidebar_if_open()
        self._extra_targets = []
        scr = self._switch_screen("calendar_home")
        if scr is not None:
            from datetime import timedelta
            if not hasattr(scr, "current_week_start"):
                scr.current_week_start = scr.today - timedelta(days=scr.today.weekday())
            if hasattr(scr, "content_sm") and hasattr(scr, "btn_menu"):
                scr.render_week_view()
                scr.content_sm.current = "week_view"
                scr.btn_menu.icon = "arrow-left"
            return getattr(scr, "content_sm", None) or getattr(scr, "top_menu", None)
        return None

    def _prep_search(self):
        self._close_active_modal()
        self._dismiss_sidebar_if_open()
        self._extra_targets = []
        scr = self._switch_screen("search_home")
        if scr is not None:
            targets = [w for w in (getattr(scr, "top_search_bar", None), getattr(scr, "mode_bar_outer", None)) if w is not None]
            return targets or getattr(scr, "txt_search", None) or scr
        return None

    def _prep_chat(self):
        self._close_active_modal()
        self._dismiss_sidebar_if_open()
        scr = self._switch_screen("chat_home")
        if scr is not None:
            top_pair = [w for w in (getattr(scr, "btn_new_chat", None), getattr(scr, "btn_history", None)) if w is not None]
            self._extra_targets = [top_pair] if top_pair else []
            return getattr(scr, "input_area", None) or scr
        self._extra_targets = []
        return None

    def _prep_history(self):
        self._close_active_modal()
        self._dismiss_sidebar_if_open()
        self._extra_targets = []
        self._switch_screen("chat_home")
        from chat_history_sidebar import ChatHistorySideBar
        from kivy.animation import Animation
        if "history" not in self._modal_cache:
            hist = ChatHistorySideBar()
            hist.background_color = [0, 0, 0, 0]
            hist.load_history([
                {"title": "Schedule Calculus II review"},
                {"title": "Move gym session to Friday"},
                {"title": "Plan final exam week"},
            ])
            self._modal_cache["history"] = hist
        hist = self._modal_cache["history"]
        self._active_modal = hist
        hist.open()
        Animation.cancel_all(hist.main_container)
        hist.main_container.x = Window.width - hist.menu_width
        Clock.schedule_once(lambda _dt: self._bring_to_front(), 0.02)
        return getattr(hist, "main_container", hist)

    def _prep_real_modal(self, key):
        """Mở Modal thật (được cache sẵn để không tạo lại nhiều lần) với nền trong suốt."""
        self._close_active_modal()
        self._dismiss_sidebar_if_open()
        self._extra_targets = []

        if key not in self._modal_cache:
            if key == "add_event":
                from event_modals import AddEventModal
                m = AddEventModal()
            elif key == "event_detail":
                from event_modals import EventDetailModal
                from event_store import store
                sample = store.events[0] if store.events else {
                    "title": "Sample Class",
                    "kind": "CLASS",
                    "room": "B4-202",
                    "start_time": "2026-12-07T08:00:00+07:00",
                    "end_time": "2026-12-07T09:30:00+07:00",
                    "priority": 2,
                    "is_important": True,
                }
                m = EventDetailModal(event=sample)
            elif key == "import":
                from event_modals import ImportStep1Modal
                m = ImportStep1Modal()
            else:
                from event_modals import TasksQueueModal
                m = TasksQueueModal()
            m.background_color = [0, 0, 0, 0]
            m.auto_dismiss = False
            self._modal_cache[key] = m

        modal = self._modal_cache[key]
        self._active_modal = modal
        modal.open()
        Clock.schedule_once(lambda _dt: self._bring_to_front(), 0.02)
        return modal.children[0] if modal.children else modal

    def _bring_to_front(self):
        """Đưa lớp phủ hướng dẫn lên trên cùng của Window."""
        if self.parent is Window:
            Window.remove_widget(self)
            Window.add_widget(self)

    # ------------------------------------------------------------------
    # ĐIỀU KHIỂN BƯỚC & VẼ VIỀN NỔI BẬT
    # ------------------------------------------------------------------
    def start(self, step_index=0):
        self.current_index = max(0, min(step_index, len(self._steps) - 1))
        if self.parent is None:
            Window.add_widget(self)
        self._show_step(self.current_index)

    def next_step(self):
        now = time.monotonic()
        if now - self._last_nav_at < 0.3:
            return
        self._last_nav_at = now
        if self.current_index < len(self._steps) - 1:
            self.current_index += 1
            self._show_step(self.current_index)
        else:
            self.close_tutorial()

    def prev_step(self):
        now = time.monotonic()
        if now - self._last_nav_at < 0.3:
            return
        self._last_nav_at = now
        if self.current_index > 0:
            self.current_index -= 1
            self._show_step(self.current_index)

    def _unbind_targets(self):
        for w in self._bound_targets:
            try:
                w.unbind(pos=self._reapply_trigger, size=self._reapply_trigger)
            except Exception:
                pass
        self._bound_targets = []

    def _bind_targets(self, targets):
        for group in targets:
            if not group:
                continue
            items = group if isinstance(group, (list, tuple)) else [group]
            for w in items:
                if w is not None and w not in self._bound_targets:
                    try:
                        w.bind(pos=self._reapply_trigger, size=self._reapply_trigger)
                        self._bound_targets.append(w)
                    except Exception:
                        pass

    def _show_step(self, idx):
        self._unbind_targets()
        step = self._steps[idx]
        self.lbl_title.text = step["title"]
        self.lbl_desc.text = step["desc"]
        self.lbl_counter.text = f"{idx + 1} / {len(self._steps)}"
        self.btn_prev.disabled = (idx == 0)
        self.btn_prev.opacity = 0.35 if idx == 0 else 1.0
        self.btn_next.icon = "check" if idx == len(self._steps) - 1 else "chevron-right"

        self._current_targets = step["prepare"]()
        self._bind_targets([self._current_targets, *self._extra_targets])
        Clock.schedule_once(lambda _dt: self._apply_spotlight_current(), 0.05)
        Clock.schedule_once(lambda _dt: self._apply_spotlight_current(), 0.20)

    def on_touch_down(self, touch):
        # Chặn mọi chạm xuyên xuống màn hình/modal bên dưới khi hướng dẫn đang mở
        super().on_touch_down(touch)
        return True

    @staticmethod
    def _union_window_box(targets, W, H):
        """Tính khung bao hợp nhất (hx, hy, hw, hh) trên Window cho 1 hoặc danh sách widget."""
        if not targets:
            return None
        items = targets if isinstance(targets, (list, tuple)) else [targets]
        boxes = []
        for t in items:
            if t is not None and t.get_root_window() is not None and t.width > 4 and t.height > 4:
                wx, wy = t.to_window(0, 0) if isinstance(t, RelativeLayout) else t.to_window(t.x, t.y)
                boxes.append((wx, wy, wx + t.width, wy + t.height))
        if not boxes:
            return None
        pad = dp(5)
        x1 = max(0, min(b[0] for b in boxes) - pad)
        y1 = max(0, min(b[1] for b in boxes) - pad)
        x2 = min(W, max(b[2] for b in boxes) + pad)
        y2 = min(H, max(b[3] for b in boxes) + pad)
        return (x1, y1, max(0, x2 - x1), max(0, y2 - y1))

    @staticmethod
    def _layout_tree(widget):
        if widget is None:
            return
        if hasattr(widget, "do_layout"):
            try:
                widget.do_layout()
            except Exception:
                pass
        for child in getattr(widget, "children", ()):
            SpotlightTutorialOverlay._layout_tree(child)

    def _force_targets_layout(self):
        app = MDApp.get_running_app()
        root = getattr(app, "root", None)
        if root is not None:
            try:
                root.do_layout()
                curr_scr = getattr(root, "current_screen", None)
                if curr_scr is not None:
                    curr_scr.pos = root.pos
                    curr_scr.size = root.size
                    self._layout_tree(curr_scr)
            except Exception:
                pass
        if self._active_modal is not None:
            self._layout_tree(self._active_modal)
        if self.sidebar is not None and self.sidebar.parent is not None:
            self._layout_tree(self.sidebar)

    def _apply_spotlight_current(self):
        self._force_targets_layout()
        W, H = Window.size
        box = self._union_window_box(self._current_targets, W, H)
        if box is None:
            box = (W * 0.15, H * 0.35, W * 0.70, H * 0.30)

        hx, hy, hw, hh = box
        self._target_box = box
        self._hi_border.rounded_rectangle = [hx, hy, hw, hh, dp(8)]

        extra_box = self._union_window_box(self._extra_targets[0], W, H) if self._extra_targets else None
        self._extra_box = extra_box
        if extra_box is not None:
            self._extra_color.a = 1
            self._extra_border.rounded_rectangle = [extra_box[0], extra_box[1], extra_box[2], extra_box[3], dp(8)]
        else:
            self._extra_color.a = 0
            self._extra_border.rounded_rectangle = [0, 0, 0, 0, 0]

        self._position_card(hx, hy, hw, hh, W, H)

    def _position_card(self, hx, hy, hw, hh, W, H):
        """
        Đặt thẻ giải thích không che component (ưu tiên ngoài vùng khoanh: dưới -> trên -> phải -> trái).
        Với component cao gần hết màn hình (Calendar/Modal trên mobile), thu gọn thẻ sát mép đáy để ít che nhất.
        """
        card_w = min(dp(260), max(dp(180), W - dp(108)))
        inner_w = max(dp(120), card_w - dp(24))
        self.lbl_desc.text_size = (inner_w, None)
        self.lbl_desc.texture_update()
        desc_h = self.lbl_desc.texture_size[1]
        self.lbl_desc.height = desc_h
        # padding (24) + spacing (12) + top_row (24) + btn_done_row (32) + buffer (8) = dp(100)
        card_h = max(dp(120), desc_h + dp(100))
        self.card.size = (card_w, card_h)

        margin = dp(8)
        safe_left = dp(52)
        safe_right = W - dp(52)

        def _clamp_x(x_val):
            return max(safe_left, min(safe_right - card_w, x_val))

        # 1. Đặt ngay bên dưới vùng khoanh nếu đủ chỗ (0% che component)
        if hy >= card_h + margin * 2:
            cx = _clamp_x(hx + (hw - card_w) / 2.0)
            cy = hy - card_h - margin
        # 2. Đặt ngay bên trên vùng khoanh nếu đủ chỗ (0% che component)
        elif H - (hy + hh) >= card_h + margin * 2:
            cx = _clamp_x(hx + (hw - card_w) / 2.0)
            cy = hy + hh + margin
        # 3. Đặt bên phải vùng khoanh (vd: SideBarMenu trên màn hình rộng)
        elif W - (hx + hw) >= card_w + dp(56):
            cx = min(safe_right - card_w, hx + hw + margin)
            cy = max(dp(14), min(H - card_h - dp(14), hy + (hh - card_h) / 2.0))
        # 4. Đặt bên trái vùng khoanh (vd: ChatHistorySideBar trên màn hình rộng)
        elif hx >= card_w + dp(56):
            cx = max(safe_left, hx - card_w - margin)
            cy = max(dp(14), min(H - card_h - dp(14), hy + (hh - card_h) / 2.0))
        # 5. Nếu component chiếm gần hết màn hình (Calendar/Modal trên mobile): neo gọn sát mép đáy
        else:
            cx = _clamp_x((W - card_w) / 2.0)
            cy = dp(10)

        self.card.pos = (cx, cy)

    def close_tutorial(self):
        self._unbind_targets()
        self._close_active_modal()
        self._restore_sidebar_bg()
        if self.parent is Window:
            Window.remove_widget(self)

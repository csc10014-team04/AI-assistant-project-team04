import calendar
from event_modals import AddEventModal, ImportStep1Modal, ImportStep2Modal, ImportStep3Modal, SuggestedProposalActionModal
from api_client import api, format_api_error
from event_store import store
from notifier import reminder_scheduler, VN_TZ

# Import SideBarMenu để hiển thị menu khi người dùng bấm nút 3 gạch
from side_bar_menu import SideBarMenu

from datetime import datetime, date, timedelta
from kivy.core.window import Window
from kivy.utils import platform

from collections import defaultdict

from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle, Line, Rectangle
from kivy.uix.modalview import ModalView
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import ScreenManager, SlideTransition, Screen
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.screenmanager import SlideTransition
from kivy.uix.label import Label

from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDIconButton, MDButton, MDButtonText
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDIcon
from kivymd.uix.menu import MDDropdownMenu



# ==============================================================================
# 1. HẰNG SỐ MÀU SẮC
# ==============================================================================
WHITE_COLOR = [1, 1, 1, 1]
BLACK_COLOR = [0, 0, 0, 1]
GRAY_TEXT   = [0.5, 0.5, 0.5, 1]
LIGHT_GRAY  = [0.93, 0.93, 0.93, 1]
LIGHT_BLUE  = [0.85, 0.93, 1.0, 1]
BLUE_COLOR  = [0, 51/255, 204/255, 1]
BTN_ADD_BG  = [25/255, 90/255, 220/255, 1]

# MÀU SỰ KIỆN THEO QUY TẮC "KIND"
# [CẦN BACKEND XỬ LÝ]: Đảm bảo trường "kind" trả về đúng 1 trong 4 loại này hoặc "DEADLINE"
EV_CLASS    = [0/255, 102/255, 204/255, 1]     # Lớp học
EV_EXAM     = [204/255, 0/255, 0/255, 1]       # Thi cử
EV_EVENT    = [0/255, 153/255, 51/255, 1]      # Sự kiện chung
EV_TASK     = [153/255, 51/255, 255/255, 1]    # Bài tập/Công việc
EV_DEADLINE = [255/255, 153/255, 0/255, 1]     # Hạn chót
EV_SUGGESTED = [120/255, 130/255, 150/255, 1]  # Slot AI gợi ý, chưa được Accept
# TỪ ĐIỂN MAP MÀU VÀ THỨ TỰ ƯU TIÊN SỰ KIỆN TRONG Ô LỊCH
KIND_COLORS = {
    "CLASS": EV_CLASS,
    "EXAM": EV_EXAM,
    "EVENT": EV_EVENT,
    "TASK": EV_TASK,
    "DEADLINE": EV_DEADLINE,
    "SUGGESTED": EV_SUGGESTED
}

# Thứ tự vẽ vạch màu từ trên xuống dưới
KIND_ORDER = {
    "CLASS": 1,
    "EXAM": 2,
    "EVENT": 3,
    "TASK": 4,
    "DEADLINE": 5,
    "SUGGESTED": 6
}
# ==============================================================================
# 2. CÁC WIDGET TÙY CHỈNH (COMPONENTS)
# ==============================================================================
class EventIndicatorLine(MDBoxLayout):
    """Đường gạch ngang nhỏ thể hiện loại sự kiện trong ngày."""
    def __init__(self, color, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = dp(3) # Độ dày của vạch
        
        # --- THÊM 3 DÒNG NÀY ĐỂ FIX LỖI TRÊN PC ---
        self.size_hint_x = None              # Tắt tính năng tự giãn ngang
        self.width = dp(25)                  # Cố định chiều dài vạch (giống Android)
        self.pos_hint = {"center_x": 0.5}    # Căn giữa vạch vào chính giữa ô ngày
        
        with self.canvas.before:
            Color(*color)
            self.bg_rect = RoundedRectangle(radius=[dp(1.5)])
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size

class HoverClickLabel(ButtonBehavior, MDBoxLayout):
    """
    Nút tiêu đề hiển thị Tháng/Năm hoặc khoảng ngày tuần:
    - Có hiệu ứng đổi màu hover chuột trên PC.
    - Click vào mở hộp thoại chọn Tháng/Năm nhanh (MonthYearSelectorModal).
    - Tự động co dãn vừa khít theo độ dài văn bản (adaptive_size) và căn giữa thanh tiêu đề.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint = (None, None)
        self.adaptive_size = True
        self.pos_hint = {"center_y": 0.5}
        self.padding = [dp(6), dp(4), dp(6), dp(4)]
        
        self.lbl = MDLabel(
            text="",
            theme_text_color="Custom",
            text_color=WHITE_COLOR,
            halign="center",
            valign="center",
            bold=True,
            font_style="Title",
            role="medium",
            font_size=dp(17),
            size_hint=(None, None),
            adaptive_size=True,
            pos_hint={"center_y": 0.5}
        )
        self.add_widget(self.lbl)
        self._is_bound = False

    @property
    def text(self):
        return self.lbl.text

    @text.setter
    def text(self, val):
        self.lbl.text = val
        self.lbl.texture_update()
        self.lbl.size = self.lbl.texture_size

    def on_parent(self, widget, parent):
        if parent and not self._is_bound:
            Window.bind(mouse_pos=self._on_mouse_pos)
            self._is_bound = True
        elif not parent and self._is_bound:
            Window.unbind(mouse_pos=self._on_mouse_pos)
            self._is_bound = False

    def _on_mouse_pos(self, window, pos):
        if not self.get_root_window():
            return
        target = LIGHT_GRAY if self.collide_point(*pos) else WHITE_COLOR
        if self.lbl.text_color != target:
            self.lbl.text_color = target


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

class DayNode(MDCard):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.elevation = 1
        self.radius = [dp(6)]
        self.md_bg_color = WHITE_COLOR
        
        self.container = MDRelativeLayout()
        self.add_widget(self.container)
        
        self.main_layout = MDBoxLayout(
            orientation='vertical', 
            padding=[dp(2), dp(2), dp(2), dp(4)],
            size_hint=(1, 1) # Bắt buộc phải là (1,1) để đẩy các vạch màu xuống đúng chân node
        )
        self.container.add_widget(self.main_layout)
        
        self.lbl = MDLabel(
            text="", 
            halign="center", 
            theme_text_color="Custom", 
            text_color=BLACK_COLOR
        )
        self.main_layout.add_widget(self.lbl)
        
        self.indicator_box = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(18),
            spacing=dp(2),
            padding=[dp(6), 0, dp(6), 0]
        )
        self.main_layout.add_widget(self.indicator_box)
        
        # SỬ DỤNG LABEL THUẦN: Ép size chính xác, hỗ trợ viền mỏng không gây lỗi
        self.icon_important = Label(
            text="!", 
            color=[1, 0, 0, 1],         # Chữ màu đỏ
            outline_color=[0, 0, 0, 1], # Viền màu đen
            outline_width=1,            # Nét viền 1px
            bold=True,
            font_size=dp(14),           # Kích thước chữ nhỏ gọn
            size_hint=(None, None),
            size=(dp(14), dp(14)),      # Khung chứa ép sát chữ
            pos_hint={"right": 0.95, "top": 0.95}, 
            opacity=0 
        )
        self.container.add_widget(self.icon_important)
        
        self.day_date = None
        self._touch_down_pos = None
        self.register_event_type('on_release')

    def update_data(self, day_date, is_current_month, is_today):
        self.day_date = day_date
        self.opacity = 1 
        self.lbl.text = str(day_date.day)
        
        if is_today:
            self.md_bg_color = LIGHT_BLUE
        elif not is_current_month:
            self.md_bg_color = LIGHT_GRAY
        else:
            self.md_bg_color = WHITE_COLOR

        self.lbl.text_color = BLACK_COLOR if is_current_month else GRAY_TEXT

    def set_events(self, events_list):
        self.indicator_box.clear_widgets()
        self.icon_important.opacity = 0  
        
        if not events_list:
            return
            
        has_important = any(ev.get("is_important", False) for ev in events_list)
        if has_important:
            self.icon_important.opacity = 1
        
        unique_kinds = set(ev.get("kind", "TASK") for ev in events_list)
        sorted_kinds = sorted(unique_kinds, key=lambda k: KIND_ORDER.get(k, 99))
        
        for kind in sorted_kinds:
            color = KIND_COLORS.get(kind, EV_TASK)
            self.indicator_box.add_widget(EventIndicatorLine(color=color))
            
        spacer = MDBoxLayout()
        self.indicator_box.add_widget(spacer)

    def on_touch_down(self, touch):
        if getattr(touch, "is_mouse_scrolling", False):
            return False
        if self.collide_point(*touch.pos) and self.opacity > 0:
            self._touch_down_pos = tuple(touch.pos)
            touch.grab(self)
            return True
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        if touch.grab_current is self:
            touch.ungrab(self)
            down_pos = self._touch_down_pos
            self._touch_down_pos = None
            if down_pos is not None and not getattr(touch, "is_mouse_scrolling", False):
                if (
                    self.collide_point(*touch.pos)
                    and self.opacity > 0
                    and max(abs(touch.x - down_pos[0]), abs(touch.y - down_pos[1])) < dp(10)
                ):
                    self.dispatch('on_release')
            return True
        return super().on_touch_up(touch)

    def on_release(self, *args):
        pass


MONTH_NAMES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


class MonthItemButton(ButtonBehavior, MDBoxLayout):
    """
    Nút chọn Tháng trong Modal:
    - Căn giữa hoàn toàn trong ô lưới, tự co giãn theo tỷ lệ cột (size_hint=(1, 1)).
    - Nền bo góc, viền mỏng thanh lịch.
    - Đổi màu nhấn nổi bật nếu là tháng đang xem.
    """
    def __init__(self, month_num, is_selected=False, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint = (1, 1)
        self.padding = dp(4)
        self.month_num = month_num

        bg_color = LIGHT_BLUE if is_selected else WHITE_COLOR
        border_color = BLUE_COLOR if is_selected else [0.82, 0.86, 0.92, 1]
        
        with self.canvas.before:
            Color(*bg_color)
            self.bg_rect = RoundedRectangle(radius=[dp(8)])
            Color(*border_color)
            self.border_line = Line(rounded_rectangle=[0, 0, 0, 0, dp(8)], width=1.1)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

        self.lbl = MDLabel(
            text=MONTH_NAMES_EN[month_num - 1],
            halign="center",
            valign="center",
            theme_text_color="Custom",
            text_color=BLUE_COLOR if is_selected else BLACK_COLOR,
            bold=True,
            font_style="Body",
            role="medium"
        )
        self.lbl.bind(size=self.lbl.setter('text_size'))
        self.add_widget(self.lbl)

    def update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border_line.rounded_rectangle = [self.x, self.y, self.width, self.height, dp(8)]


class MonthYearSelectorModal(ModalView):
    """
    Popup chọn Tháng/Năm nhanh:
    - Thiết kế Responsive: Căn gọn gàng ở giữa màn hình trên PC, không bị kéo dãn bè ngang.
    - Lưới 12 nút tháng chia đều đối xứng hoàn hảo (3 cột x 4 hàng), không bị lệch sang trái.
    - Cho phép chọn nhanh tháng từ 1 đến 12 và chuyển đổi năm qua lại.
    """
    def __init__(self, start_year, on_month_selected, current_month=None, **kwargs):
        super().__init__(**kwargs)
        is_pc = (platform not in ['android', 'ios']) and (Window.width >= dp(700))
        if is_pc:
            self.size_hint = (None, None)
            self.width = min(dp(440), Window.width * 0.9)
            self.height = min(dp(440), Window.height * 0.85)
        else:
            self.size_hint = (0.88, 0.6)
            
        self.auto_dismiss = True
        self.start_year = start_year
        self.current_modal_year = start_year
        self.current_month = current_month
        self.on_month_selected = on_month_selected
        self.setup_ui()

    def setup_ui(self):
        self.clear_widgets()
        main_layout = MDBoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10))
        with main_layout.canvas.before:
            Color(*WHITE_COLOR)
            self.bg_rect = RoundedRectangle(radius=[dp(10)])
        main_layout.bind(pos=self.update_bg, size=self.update_bg)

        # Header chọn năm căn giữa cân đối
        header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(50),
            pos_hint={"center_x": 0.5}
        )
        header.add_widget(Widget(size_hint_x=1))
        btn_prev = MDIconButton(icon="chevron-left", pos_hint={"center_y": 0.5})
        btn_prev.bind(on_release=lambda x: self.change_year(-1))
        
        self.lbl_year = MDLabel(
            text=f"{self.current_modal_year}",
            halign="center",
            bold=True,
            font_style="Title",
            role="large",
            adaptive_width=True,
            size_hint_x=None,
            pos_hint={"center_y": 0.5}
        )
        btn_next = MDIconButton(icon="chevron-right", pos_hint={"center_y": 0.5})
        btn_next.bind(on_release=lambda x: self.change_year(1))
        
        header.add_widget(btn_prev)
        header.add_widget(self.lbl_year)
        header.add_widget(btn_next)
        header.add_widget(Widget(size_hint_x=1))
        main_layout.add_widget(header)

        # Lưới 12 nút tháng: Chia đều 3 cột đối xứng, lấp đầy không gian ô lưới
        cols = 3 if Window.width >= dp(400) else 2
        grid = MDGridLayout(
            cols=cols,
            spacing=dp(10),
            padding=[dp(10), dp(10), dp(10), dp(10)],
            size_hint=(1, 1)
        )
        for m in range(1, 13):
            is_active = (m == self.current_month and self.current_modal_year == self.start_year)
            btn_month = MonthItemButton(month_num=m, is_selected=is_active)
            btn_month.bind(on_release=lambda instance, m=m: self.select_month(m))
            grid.add_widget(btn_month)
            
        main_layout.add_widget(grid)
        self.add_widget(main_layout)

    def update_bg(self, instance, val):
        self.bg_rect.pos = instance.pos
        self.bg_rect.size = instance.size

    def change_year(self, delta):
        self.current_modal_year += delta
        self.setup_ui()

    def select_month(self, month):
        self.on_month_selected(month, self.current_modal_year)
        self.dismiss()


class WeekTimeSlotRow(MDBoxLayout):
    """Một hàng trong timeline Lịch Tuần (mỗi 1 giờ XX:00)."""
    def __init__(self, hour, minute=0, hour_height=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        # Chiều cao mỗi khung giờ (mặc định dp(120) cho Mobile, sẽ co giãn tự động trên PC)
        self.height = hour_height if hour_height is not None else dp(120)
        
        time_str = f"{hour:02d}:00"

        # Thu gọn bề ngang cột giờ từ 38dp xuống 32dp để nhường tối đa không gian cho 7 cột ngày
        # Cố định chiều cao nhỏ và pos_hint top=1 + bind text_size để nhãn giờ nằm sát vạch đỉnh khung giờ (tránh bị căn giữa lệch 30 phút)
        self.lbl_time = MDLabel(
            text=time_str, size_hint=(None, None), width=dp(32), height=dp(18),
            pos_hint={"top": 1}, halign="center", valign="top",
            theme_text_color="Custom", text_color=BLACK_COLOR,
            font_style="Label", role="small", font_size=dp(9), bold=True
        )
        self.lbl_time.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.add_widget(self.lbl_time)
        
        self.days_area = MDGridLayout(cols=7)
        line_width = 1.0
        for i in range(7):
            cell = MDBoxLayout()
            with cell.canvas.before:
                Color(*LIGHT_GRAY)
                cell.bottom_line = Line(points=[0, 0, 0, 0], width=line_width)
                cell.vertical_line = Line(points=[0, 0, 0, 0], width=1)
                
            trigger = Clock.create_trigger(lambda dt, c=cell: self._update_cell_lines(c), 0)
            cell.bind(pos=trigger, size=trigger)
            self.days_area.add_widget(cell)
            
        self.add_widget(self.days_area)

    @staticmethod
    def _update_cell_lines(c):
        x, y = c.pos
        w, h = c.size
        c.bottom_line.points = [x, y, x + w, y]
        c.vertical_line.points = [x, y, x, y + h]


# ==============================================================================
# 3. WIDGET SỰ KIỆN & DEADLINE BANNER (QUY TẮC BE)
# ==============================================================================
class EventBlock(ButtonBehavior, FloatLayout):
    """
    Khối hiển thị sự kiện trên Timeline (Ví dụ: Lớp học, Tập Gym).
    - Sử dụng FloatLayout để dấu chấm than (is_important) nổi độc lập ở góc trên bên phải.
    - Có vách ngăn nằm ngang chia đôi phần dấu chấm than (trên) và phần chữ thông tin (dưới),
      giúp chữ hoàn toàn nằm bên dưới vách ngăn, không bị chèn hay đè lên dấu chấm than.
    - Định dạng hiển thị sự kiện: ({Địa điểm})\n{tên sự kiện} (ngoại trừ DEADLINE).
    - Tối ưu kích cỡ font (8.5dp trên Mobile, 10.5dp trên PC) và căn lề tối giản để đảm bảo
      trên Android hiển thị được ít nhất 5-6 ký tự/từ trên một dòng mà không bị ngắt dòng sớm ở ký tự thứ 5.
    """
    def __init__(self, event_data, col_index, **kwargs):
        super().__init__(**kwargs)
        
        self.size_hint = (None, None)
        self.size = (0, 0)
        
        self.event_data = event_data
        self.col_index = col_index
        
        self.kind = event_data.get("kind", "TASK")
        
        # Đổi cách hiển thị: "({Địa điểm})\n{tên sự kiện}" nếu có địa điểm/phòng
        raw_title = event_data.get("title", "Event")
        if self.kind == "SUGGESTED":
            raw_title = f"? {raw_title}"
        room = event_data.get("room")
        if room and str(room).strip() and str(room).lower() not in ("none", "null"):
            self.title = f"({str(room).strip()})\n{raw_title}"
        else:
            self.title = raw_title

        self.is_hard = bool(
            event_data["is_hard"] if "is_hard" in event_data else (self.kind in ["CLASS", "EXAM"])
        )
        
        if self.kind == "CLASS": base_color = EV_CLASS
        elif self.kind == "EXAM": base_color = EV_EXAM
        elif self.kind == "EVENT": base_color = EV_EVENT
        elif self.kind == "SUGGESTED": base_color = EV_SUGGESTED
        else: base_color = EV_TASK

        # a suggestion is see-through so it never looks like a booked event
        bg_color = [base_color[0], base_color[1], base_color[2], 0.45 if self.kind == "SUGGESTED" else 0.85]
        
        with self.canvas.before:
            # 1. Đổ bóng giả
            Color(0, 0, 0, 0.2)
            self.shadow = RoundedRectangle(radius=[dp(4)])
            
            # 2. Nền chính của thẻ
            Color(*bg_color)
            self.bg_rect = RoundedRectangle(radius=[dp(4)])
            
            # 3. Dải màu nhấn đậm bên trái (Accent Line - thu gọn 2.5dp)
            Color(*base_color[:3], 1.0)
            self.accent_line = RoundedRectangle(radius=[dp(4), 0, 0, dp(4)])
            
            # 4. Viền mỏng bao quanh
            Color(0, 0, 0, 0.5)
            self.border = Line(width=1.0)

            # 5. Vách ngăn nằm ngang chia phần dấu chấm than (trên) và phần chữ thông tin (dưới)
            Color(1, 1, 1, 0.55)
            self.divider_line = Line(width=1.0)
            
        self.bind(pos=self.update_canvas, size=self.update_canvas)

        has_imp = event_data.get("is_important", False)
        
        # Kích thước font responsive: Mobile dùng 8.5dp để hiển thị được 5-6 chữ/dòng
        is_mobile = Window.width < dp(600)
        font_size = dp(8.5) if is_mobile else dp(10.5)

        # Nhãn tiêu đề sự kiện: Nằm bên dưới vách ngăn nằm ngang, căn lề trên cùng của vùng chữ
        self.lbl_title = MDLabel(
            text=self.title, 
            theme_text_color="Custom", 
            text_color=WHITE_COLOR,
            font_style="Label",
            role="small",
            font_size=font_size,
            bold=True, 
            halign="left", 
            valign="top",
            size_hint=(None, None),
            padding=[dp(2.5), dp(1), dp(1), dp(1)]
        )
        self.add_widget(self.lbl_title)

        # Dấu chấm than float góc trên bên phải nhỏ gọn, nằm ở dải phía trên vách ngăn nằm ngang
        self.icon_important = Label(
            text="!",
            color=[1, 0, 0, 1],
            outline_color=[0, 0, 0, 1],
            outline_width=1,
            bold=True,
            font_size=dp(11),
            size_hint=(None, None),
            size=(dp(12), dp(12)),
            pos_hint={"right": 0.98, "top": 0.98},
            opacity=1 if has_imp else 0,
        )
        self.add_widget(self.icon_important)

    def update_canvas(self, *args):
        self.shadow.pos = [self.x + dp(1.5), self.y - dp(1.5)]
        self.shadow.size = self.size
        
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        
        self.accent_line.pos = self.pos
        self.accent_line.size = [dp(2.5), self.height]
        
        self.border.rounded_rectangle = [self.x, self.y, self.width, self.height, dp(4)]

        # Cập nhật toạ độ vách ngăn nằm ngang cách đỉnh dp(16)
        top_bar_h = dp(16)
        divider_y = self.y + self.height - top_bar_h
        if self.icon_important.opacity > 0 and self.height > top_bar_h + dp(5):
            # Vẽ đường vách ngăn ngang bên dưới dấu chấm than
            self.divider_line.points = [self.x + dp(3), divider_y, self.x + self.width - dp(1), divider_y]
            # Vùng chữ nằm hoàn toàn bên dưới vách ngăn, tận dụng tối đa chiều ngang (trừ 3dp viền/padding)
            self.lbl_title.pos = [self.x, self.y]
            self.lbl_title.size = [self.width, max(dp(10), self.height - top_bar_h)]
            self.lbl_title.text_size = (max(dp(10), self.width - dp(3)), max(dp(10), self.lbl_title.height - dp(2)))
        else:
            self.divider_line.points = [0, 0, 0, 0]
            self.lbl_title.pos = [self.x, self.y]
            self.lbl_title.size = [self.width, self.height]
            self.lbl_title.text_size = (max(dp(10), self.width - dp(3)), max(dp(10), self.lbl_title.height - dp(2)))

    def on_release(self):
        if self.kind == "SUGGESTED":
            if self.event_data.get("proposal_id") is not None:
                SuggestedProposalActionModal(event_data=self.event_data).open()
                return
            app = MDApp.get_running_app()
            root = getattr(app, "root", None)
            if root is not None and root.has_screen("chat_home"):
                root.current = "chat_home"
            return
        from event_modals import EventDetailModal
        EventDetailModal(event=self.event_data).open()


class DeadlineListModal(ModalView):
    """
    Popup nhỏ hiển thị danh sách các Deadline trong cùng một ngày khi người dùng bấm vào banner 'DLS:{số lượng}'.
    Chỉ hiển thị tên Deadline. Khi bấm vào tên của Deadline nào thì mới hiện modal chi tiết của Deadline đó.
    """
    def __init__(self, deadlines, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.85, None)
        self.auto_dismiss = True
        self.background_color = [0, 0, 0, 0.5]

        num_items = len(deadlines)
        self.height = min(dp(90 + num_items * 48), dp(400))

        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(14),
            spacing=dp(8),
            md_bg_color=WHITE_COLOR,
            radius=[dp(12)]
        )

        # Header tiêu đề
        layout.add_widget(MDLabel(
            text="Deadlines List",
            font_style="Title",
            role="medium",
            bold=True,
            adaptive_height=True,
            halign="center"
        ))

        # Danh sách cuộn chứa tên các Deadline
        scroll = ScrollView(size_hint=(1, 1))
        list_box = MDBoxLayout(orientation='vertical', spacing=dp(6), adaptive_height=True)

        for dl in deadlines:
            title = dl.get("title", "Deadline") if isinstance(dl, dict) else str(dl)
            is_imp = dl.get("is_important", False) if isinstance(dl, dict) else False

            btn = MDButton(
                style="outlined",
                size_hint_x=1,
                size_hint_y=None,
                height=dp(42),
                on_release=lambda _, ev=dl: self._open_detail(ev)
            )
            # Thêm [!] nếu là deadline quan trọng
            btn_text = f"[!] {title}" if is_imp else title
            btn.add_widget(MDButtonText(
                text=btn_text,
                font_style="Body",
                role="medium",
                bold=is_imp
            ))
            list_box.add_widget(btn)

        scroll.add_widget(list_box)
        layout.add_widget(scroll)

        # Nút Đóng
        layout.add_widget(MDButton(
            MDButtonText(text="CLOSE"),
            style="text",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(36),
            on_release=self.dismiss
        ))

        self.add_widget(layout)

    def _open_detail(self, event_data):
        self.dismiss()
        from event_modals import EventDetailModal
        EventDetailModal(event=event_data).open()


class DeadlineBanner(ButtonBehavior, MDBoxLayout):
    """
    Banner nhỏ hiển thị Deadline, neo phía trên cùng của mỗi cột ngày.
    - Hiển thị dấu chấm than nhỏ màu đỏ viền đen ở đầu bên trái nếu có sự kiện is_important.
    - Nếu 1 deadline: hiển thị tên sự kiện, rút gọn 1-2 chữ đầu nếu dài.
    - Nếu >1 deadline: Mẫu: "DLS:{số lượng sự kiện}".
    - Bấm vào: Nếu 1 deadline -> mở trực tiếp EventDetailModal; nếu >1 deadline -> xổ popup DeadlineListModal.
    """
    def __init__(self, deadlines, **kwargs):
        super().__init__(**kwargs)
        self.deadlines = deadlines if isinstance(deadlines, list) else [deadlines]
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(22)
        self.padding = [dp(4), 0, dp(4), 0]
        self.spacing = dp(2)
        
        with self.canvas.before:
            Color(*EV_DEADLINE)
            self.bg_rect = RoundedRectangle(radius=[dp(4)])
            Color(0, 0, 0, 0.3)
            self.border = Line(width=1)
            
        self.bind(pos=self.update_canvas, size=self.update_canvas)

        count = len(self.deadlines)
        has_important = any(ev.get("is_important", False) for ev in self.deadlines if isinstance(ev, dict))

        # Dấu chấm than nhỏ màu đỏ viền đen ở đầu bên trái banner nếu có sự kiện is_important
        if has_important:
            self.icon_important = Label(
                text="!",
                color=[1, 0, 0, 1],
                outline_color=[0, 0, 0, 1],
                outline_width=1,
                bold=True,
                font_size=dp(13),
                size_hint=(None, 1),
                width=dp(10),
                halign="center",
                valign="middle"
            )
            self.add_widget(self.icon_important)

        if count == 1:
            ev = self.deadlines[0]
            raw_title = ev.get("title", "Deadline") if isinstance(ev, dict) else str(ev)
            words = raw_title.strip().split()
            if len(words) > 2:
                display_text = f"{words[0]} {words[1]}..."
            elif len(raw_title) > 12:
                display_text = f"{raw_title[:10]}..."
            else:
                display_text = raw_title
        else:
            display_text = f"DLS:{count}"

        self.lbl_title = MDLabel(
            text=display_text, 
            theme_text_color="Custom", 
            text_color=WHITE_COLOR,
            font_style="Label",
            role="small",
            bold=True, 
            halign="center",
            valign="middle"
        )
        self.add_widget(self.lbl_title)

    def update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border.rounded_rectangle = [self.x, self.y, self.width, self.height, dp(4)]

    def on_release(self):
        if not self.deadlines:
            return
        if len(self.deadlines) > 1:
            # Xổ ra danh sách hiển thị tên các deadline trong ngày
            DeadlineListModal(deadlines=self.deadlines).open()
        else:
            from event_modals import EventDetailModal
            EventDetailModal(event=self.deadlines[0]).open()


# ==============================================================================
# 4. MÀN HÌNH CHÍNH: CALENDAR HOME SCREEN
# ==============================================================================
class CalendarHomeScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.md_bg_color = WHITE_COLOR
        self.today = date.today()
        self.display_month = self.today.month
        self.display_year = self.today.year
        self.current_week_start = self.today - timedelta(days=self.today.weekday())
        self._preview_proposal_ids = []
        self._preview_unscheduled = []
        self._preview_active = False
        self._preview_synced = False
        self._confirming_batch = False
        # Đăng ký lắng nghe thay đổi từ store để tự động vẽ lại lịch ngay khi có cập nhật
        store.on_change(self._redraw_events)
        
        Clock.schedule_once(self.build_ui, 0)

    def build_ui(self, dt):
        """Khởi tạo toàn bộ khung giao diện của ứng dụng."""
        # Khởi tạo SideBarMenu dùng chung cho màn hình này
        self.side_menu = SideBarMenu()
        self.main_layout = MDBoxLayout(orientation='vertical')
        self.add_widget(self.main_layout)

        # --- A. THANH MENU CHỨC NĂNG TRÊN CÙNG ---
        # Sử dụng MDRelativeLayout để khóa cụm nút tiêu đề chính xác 100% tại trục giữa màn hình (center_x = 0.5)
        self.top_menu = MDRelativeLayout(
            size_hint_y=None, height=dp(56),
            md_bg_color=BLUE_COLOR
        )
        with self.top_menu.canvas.before:
            Color(*BLUE_COLOR)
            self.top_menu_bg = Rectangle(pos=self.top_menu.pos, size=self.top_menu.size)
        self.top_menu.bind(pos=self._update_top_menu_bg, size=self._update_top_menu_bg)
        
        # 1. Nút Menu bên trái (neo sát mép trái)
        self.btn_menu = MDIconButton(
            icon="menu", theme_icon_color="Custom", icon_color=WHITE_COLOR,
            pos_hint={"x": 0.015, "center_y": 0.5}
        )
        self.btn_menu.bind(on_release=self.on_menu_or_back)
        self.top_menu.add_widget(self.btn_menu)
        
        # 2. Cụm chuyển đổi nhanh Tháng/Năm: Khóa tuyệt đối tại vị trí chính giữa màn hình (center_x = 0.5)
        self.center_nav = MDBoxLayout(
            orientation='horizontal',
            size_hint=(None, None),
            height=dp(56),
            spacing=dp(4),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        self.center_nav.bind(minimum_width=self.center_nav.setter('width'))

        self.btn_prev = MDIconButton(
            icon="chevron-left", theme_icon_color="Custom", icon_color=WHITE_COLOR,
            pos_hint={"center_y": 0.5}
        )
        self.btn_prev.bind(on_release=lambda x: self.change_time_period(-1))
        
        self.lbl_month_year = HoverClickLabel()
        self.lbl_month_year.bind(on_release=self.open_month_selector)
        
        self.btn_next = MDIconButton(
            icon="chevron-right", theme_icon_color="Custom", icon_color=WHITE_COLOR,
            pos_hint={"center_y": 0.5}
        )
        self.btn_next.bind(on_release=lambda x: self.change_time_period(1))
        
        self.center_nav.add_widget(self.btn_prev)
        self.center_nav.add_widget(self.lbl_month_year)
        self.center_nav.add_widget(self.btn_next)
        self.top_menu.add_widget(self.center_nav)
        
        # 3. Nút Thêm sự kiện bên phải (neo sát mép phải)
        self.btn_add_box = MDBoxLayout(
            size_hint=(None, None), size=(dp(36), dp(36)),
            pos_hint={"right": 0.985, "center_y": 0.5}
        )
        with self.btn_add_box.canvas.before:
            Color(*BTN_ADD_BG)
            self.add_bg_rect = RoundedRectangle(radius=[dp(6)])
        self.btn_add_box.bind(pos=self.update_add_btn_bg, size=self.update_add_btn_bg)
            
        self.btn_add = MDIconButton(
            icon="plus", theme_icon_color="Custom", icon_color=WHITE_COLOR,
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        self.btn_add.bind(on_release=self.open_add_menu)
        self.btn_add_box.add_widget(self.btn_add)
        self.top_menu.add_widget(self.btn_add_box)
        
        self.main_layout.add_widget(self.top_menu)

        # Banner xem trước đề xuất hàng loạt từ Priority Tasks Queue ngay trên Lịch Tuần
        self.preview_banner = MDBoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=0,
            opacity=0,
            disabled=True,
            padding=[dp(10), dp(6)],
            spacing=dp(8),
        )
        with self.preview_banner.canvas.before:
            Color(0.90, 0.94, 1.0, 1.0)
            self._preview_banner_bg = Rectangle(pos=self.preview_banner.pos, size=self.preview_banner.size)
        self.preview_banner.bind(
            pos=lambda inst, val: setattr(self._preview_banner_bg, "pos", val),
            size=lambda inst, val: setattr(self._preview_banner_bg, "size", val),
        )
        self.lbl_preview_info = MDLabel(
            text="",
            font_style="Body",
            role="small",
            bold=True,
            theme_text_color="Custom",
            text_color=[0.08, 0.22, 0.55, 1],
            valign="middle",
        )
        self.btn_preview_confirm_all = MDButton(
            MDButtonText(
                text="Confirm All",
                theme_text_color="Custom",
                text_color=WHITE_COLOR,
                font_style="Label",
                role="small",
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=[0, 153 / 255, 76 / 255, 1],
            theme_width="Custom",
            size_hint=(None, None),
            width=dp(106),
            height=dp(36),
            pos_hint={"center_y": 0.5},
            on_release=self._confirm_all_preview,
        )
        btn_preview_close = MDButton(
            MDButtonText(
                text="Close",
                font_style="Label",
                role="small",
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint=(None, None),
            width=dp(70),
            height=dp(36),
            pos_hint={"center_y": 0.5},
            on_release=self._close_preview_banner,
        )
        self.preview_banner.add_widget(self.lbl_preview_info)
        self.preview_banner.add_widget(self.btn_preview_confirm_all)
        self.preview_banner.add_widget(btn_preview_close)
        self.main_layout.add_widget(self.preview_banner)

        menu_items = [
            {"text": "Add Event", "on_release": lambda x="Add Event": self.add_menu_callback(x)},
            {"text": "Import Schedule", "on_release": lambda x="Import Schedule": self.add_menu_callback(x)}
        ]
        self.add_menu = MDDropdownMenu(caller=self.btn_add_box, items=menu_items, width_mult=4)

        # --- B. CONTENT (Sử dụng ScreenManager) ---
        self.content_sm = ScreenManager(size_hint_y=1, transition=SlideTransition())
        
        # B.1 LỊCH THÁNG
        self.month_screen = Screen(name="month_view")
        self.month_layout = MDBoxLayout(orientation='vertical', padding=[dp(10), dp(15), dp(10), dp(10)], spacing=dp(5))
        
        days_header = MDGridLayout(cols=7, size_hint_y=None, height=dp(30))
        for wd in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
            days_header.add_widget(MDLabel(text=wd, halign="center", bold=True, theme_text_color="Custom", text_color=GRAY_TEXT))
        self.month_layout.add_widget(days_header)
        
        self.days_grid = MDGridLayout(cols=7, spacing=dp(5))
        self.day_nodes = []
        for _ in range(42):
            node = DayNode()
            node.bind(on_release=self.on_day_selected)
            self.days_grid.add_widget(node)
            self.day_nodes.append(node)

        self.month_layout.add_widget(self.days_grid)
        self.month_screen.add_widget(self.month_layout)
        
        # B.2 LỊCH TUẦN
        self.week_screen = Screen(name="week_view")
        self.week_layout = MDBoxLayout(orientation='vertical')
        
        self.week_header_container = RelativeLayout(size_hint_y=None, height=dp(70))
        self.week_days_box = MDBoxLayout(orientation='horizontal', padding=[dp(32), dp(5), 0, dp(5)])
        self.week_day_labels = []
        self.deadline_boxes = []
        
        for i in range(7):
            col = MDBoxLayout(orientation='vertical')
            lbl = MDLabel(text="", halign="center", theme_text_color="Custom", text_color=BLACK_COLOR, size_hint_y=None, height=dp(35))
            dl_box = MDBoxLayout(orientation='vertical', spacing=dp(2))
            self.week_day_labels.append(lbl)
            self.deadline_boxes.append(dl_box)
            col.add_widget(lbl)
            col.add_widget(dl_box)
            self.week_days_box.add_widget(col)
            
        self.week_header_container.add_widget(self.week_days_box)
        
        self.btn_week_prev = MDIconButton(icon="chevron-left", pos_hint={"center_y": 0.5, "x": 0})
        self.btn_week_prev.bind(on_release=lambda x: self.shift_week_view_by_day(-1))
        self.week_header_container.add_widget(self.btn_week_prev)
        
        self.btn_week_next = MDIconButton(icon="chevron-right", pos_hint={"center_y": 0.5, "right": 1})
        self.btn_week_next.md_bg_color = [1, 1, 1, 0.7]
        self.btn_week_next.bind(on_release=lambda x: self.shift_week_view_by_day(1))
        self.week_header_container.add_widget(self.btn_week_next)
        
        self.week_layout.add_widget(self.week_header_container)
        
        # TIMELINE SCROLL OVERLAY
        self.timeline_scroll = ScrollView(do_scroll_x=False, do_scroll_y=True)
        self.hour_height = self._compute_week_hour_height()
        self.timeline_height = self.hour_height * 24
        self.timeline_container = RelativeLayout(size_hint_y=None, height=self.timeline_height)
        
        self.timeline_grid = MDBoxLayout(orientation='vertical', size_hint=(1, 1))
        for h in range(24):
            self.timeline_grid.add_widget(WeekTimeSlotRow(hour=h, hour_height=self.hour_height))
                
        self.event_overlay = FloatLayout(size_hint=(1, 1))
        self._recalc_overlay_trigger = Clock.create_trigger(
            lambda dt: self.recalculate_event_positions(self.event_overlay, self.event_overlay.size), 0
        )
        self.event_overlay.bind(size=self._recalc_overlay_trigger)
        # Tự động điều chỉnh tỷ lệ chiều cao khung giờ khi kích thước viewport/cửa sổ thay đổi (đặc biệt khi phóng to trên PC)
        self.timeline_scroll.bind(height=self._on_week_viewport_resize)
        Window.bind(size=self._on_week_viewport_resize)
        
        self.timeline_container.add_widget(self.timeline_grid)
        self.timeline_container.add_widget(self.event_overlay)
        
        self.timeline_scroll.add_widget(self.timeline_container)
        self.week_layout.add_widget(self.timeline_scroll)
        self.week_screen.add_widget(self.week_layout)
        
        self.content_sm.add_widget(self.month_screen)
        self.content_sm.add_widget(self.week_screen)
        self.main_layout.add_widget(self.content_sm)

        # --- C. THANH ĐIỀU HƯỚNG DƯỚI ---
        nav_bar = MDBoxLayout(
            orientation='horizontal', size_hint_y=None, height=dp(50), 
            padding=[dp(10), dp(5), dp(10), dp(5)], spacing=dp(10)
        )
        # Tab Lịch đang active nên is_active=True
        nav_bar.add_widget(NavTab(text="Calendar", target_screen="calendar_home", is_active=True))
        nav_bar.add_widget(NavTab(text="Search", target_screen="search_home", is_active=False))
        nav_bar.add_widget(NavTab(text="AI Assistant", target_screen="chat_home", is_active=False))
        
        self.main_layout.add_widget(nav_bar) # Đảm bảo main_layout của bạn là khung chứa chính
        self.render_month_view()

    # ==========================================================================
    # 5. HÀM XỬ LÝ LOGIC & DỮ LIỆU
    # ==========================================================================
    def _update_top_menu_bg(self, instance, val):
        if hasattr(self, 'top_menu_bg'):
            self.top_menu_bg.pos = instance.pos
            self.top_menu_bg.size = instance.size

    def update_add_btn_bg(self, instance, val):
        self.add_bg_rect.pos = instance.pos
        self.add_bg_rect.size = instance.size

    def open_add_menu(self, *args):
        self.add_menu.open()
        
    def add_menu_callback(self, action):
        self.add_menu.dismiss()
        if action in ("Thêm sự kiện", "Add Event"):
            AddEventModal().open()
        elif action in ("Import lịch", "Import Schedule"):
            ImportStep1Modal().open()

    def update_top_title(self):
        if self.content_sm.current == "month_view":
            self.lbl_month_year.text = f"{MONTH_NAMES_EN[self.display_month - 1]} {self.display_year}"
        else:
            if hasattr(self, 'current_week_start'):
                end_date = self.current_week_start + timedelta(days=6)
                if self.current_week_start.year == end_date.year:
                    self.lbl_month_year.text = f"{self.current_week_start.day}/{self.current_week_start.month} -> {end_date.day}/{end_date.month} / {self.current_week_start.year}"
                else:
                    self.lbl_month_year.text = f"{self.current_week_start.day}/{self.current_week_start.month}/{self.current_week_start.year} -> {end_date.day}/{end_date.month}/{end_date.year}"

    # ---- events come from the backend (event_store.py) -------------------------------------
    def on_pre_enter(self, *args):
        # Vẽ ngay bằng dữ liệu có sẵn trong store cache để hiệu ứng chuyển tab mượt mà, không giật lag
        self._redraw_events()

    def on_enter(self, *args):
        # Sau khi hiệu ứng chuyển tab hoàn tất mới đồng bộ làm mới dữ liệu từ backend
        Clock.schedule_once(lambda dt: store.refresh(api), 0.05)

    def _redraw_events(self):
        if hasattr(self, "preview_banner"):
            self._update_preview_banner()
        if not hasattr(self, "day_nodes") or not hasattr(self, "content_sm"):
            return  # the widgets are built a moment after the screen is created
        if self.content_sm.current == "week_view":
            self.render_week_view()
        else:
            self.render_month_view()


    def on_menu_or_back(self, *args):
        # Nếu đang ở chế độ xem tuần, nút này đóng vai trò là nút "Back"
        if self.content_sm.current == "week_view":
            if self._preview_active:
                self._close_preview_banner(discard_remaining=True)
            self.content_sm.transition.direction = 'right'
            self.content_sm.current = "month_view"
            self.btn_menu.icon = "menu"
            # Vẽ lại lịch tháng ngay từ cache; chỉ tải thêm từ server nếu tháng hiển thị nằm ngoài khoảng đã cache
            self.render_month_view()
            Clock.schedule_once(lambda dt: self._ensure_loaded_for(datetime(self.display_year, self.display_month, 1).date()), 0.05)
        # Nếu đang ở chế độ xem tháng (icon là menu), tiến hành mở SideBarMenu
        else:
            self.side_menu.open()

    def on_day_selected(self, instance):
        if instance.day_date:
            self.current_week_start = instance.day_date - timedelta(days=instance.day_date.weekday())
            self.render_week_view()
            self.content_sm.transition.direction = 'left'
            self.content_sm.current = "week_view"
            self.btn_menu.icon = "arrow-left"
            Clock.schedule_once(lambda dt: self._ensure_loaded_for(self.current_week_start), 0.05)

    def render_month_view(self):
        self.update_top_title()
        cal = calendar.Calendar(firstweekday=0) 
        month_days = cal.monthdatescalendar(self.display_year, self.display_month)
        flat_days = [day_date for week in month_days for day_date in week]

        # [TÍNH TOÁN DỮ LIỆU] Tra cứu O(1) theo ngày từ cache của EventStore
        events_by_date = store.by_date()
        suggestions_by_date = store.suggestions_by_date()

        # Đẩy dữ liệu hiển thị vào Node
        for i, node in enumerate(self.day_nodes):
            if i < len(flat_days):
                day_date = flat_days[i]
                node.update_data(day_date, day_date.month == self.display_month, day_date == self.today)
                
                # Gọi hàm set_events để Node vẽ các vạch ngang
                day_events = events_by_date.get(day_date, []) + suggestions_by_date.get(day_date, [])
                node.set_events(day_events)
            else:
                node.opacity = 0
                node.set_events([]) # Xóa vạch nếu ô Lịch bị ẩn đi

    def render_week_view(self):
        # Cập nhật tỷ lệ khung giờ phù hợp với thiết bị/kích thước cửa sổ trước khi vẽ tuần
        self._apply_week_scale()
        weekdays_en = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i in range(7):
            current_day = self.current_week_start + timedelta(days=i)
            lbl = self.week_day_labels[i]
            wd_str = weekdays_en[current_day.weekday()]
            
            lbl.text = f"{wd_str}\n{current_day.day}"
            lbl.text_color = BLUE_COLOR if current_day == self.today else BLACK_COLOR
            lbl.bold = (current_day == self.today)
                
        self.update_top_title()
        self.load_week_events()

    def load_week_events(self):
        """Draw the events of the displayed week. They come from event_store.store (the backend, or demo events when nobody is logged in)."""
        # Xóa sạch các widget sự kiện cũ trên UI trước khi vẽ tuần mới
        self.event_overlay.clear_widgets()
        for dl_box in self.deadline_boxes:
            dl_box.clear_widgets()
            
        deadlines_by_col = {c: [] for c in range(7)}

        # --- LỌC & XỬ LÝ CHUYỂN ĐỔI DỮ LIỆU (chỉ duyệt 7 ngày của tuần hiện tại qua index) ---
        events_by_date = store.by_date()
        suggestions_by_date = store.suggestions_by_date()
        for col_index in range(7):
            col_date = self.current_week_start + timedelta(days=col_index)
            # suggestions first, so real events are drawn on top of them
            for raw_ev in [*suggestions_by_date.get(col_date, []), *events_by_date.get(col_date, [])]:
                start_dt = datetime.fromisoformat(raw_ev["start_time"])
                end_dt = datetime.fromisoformat(raw_ev["end_time"])

                # Tính toán giờ và thời lượng để vẽ UI
                start_h = start_dt.hour
                start_m = start_dt.minute
                duration = int((end_dt - start_dt).total_seconds() / 60)

                # Gắn các thông số tính toán được
                processed_ev = raw_ev.copy()
                processed_ev["col"] = col_index
                processed_ev["start_h"] = start_h
                processed_ev["start_m"] = start_m
                processed_ev["duration"] = duration

                # Gom deadline theo cột ngày hoặc vẽ lên Timeline
                if processed_ev["kind"] == "DEADLINE":
                    deadlines_by_col[col_index].append(processed_ev)
                else:
                    self.event_overlay.add_widget(EventBlock(event_data=processed_ev, col_index=col_index))

        # Hiển thị DeadlineBanner theo quy tắc 1 deadline vs nhiều deadlines
        for col, dls in deadlines_by_col.items():
            if dls and col < len(self.deadline_boxes):
                self.deadline_boxes[col].add_widget(DeadlineBanner(deadlines=dls))
                
        # Gọi UI tính toán lại toạ độ Y và chiều cao sau khi render
        Clock.schedule_once(lambda dt: self.recalculate_event_positions(self.event_overlay, self.event_overlay.size), 0)



        
    def _compute_week_hour_height(self):
        """
        Tính chiều cao (px) cho mỗi khung 1 giờ trên Lịch Tuần:
        - Trên Android: giữ cố định dp(120) (= dp(2)/phút) để dễ đọc và thao tác chạm trên màn hình nhỏ.
        - Trên PC: nếu cửa sổ đang ở kích thước giả lập nhỏ (< 600dp rộng và < 720dp cao), giữ dp(120);
          khi người dùng mở rộng/phóng to cửa sổ PC, tự động thu gọn khoảng cách giờ (trong khoảng dp(36)..dp(64))
          dựa theo chiều cao vùng hiển thị để nhìn được phần lớn cả ngày (~18 giờ) cùng lúc.
        """
        if platform == "android":
            return dp(120)
        if Window.width < dp(600) and Window.height < dp(720):
            return dp(120)
        if hasattr(self, "timeline_scroll") and self.timeline_scroll.height > dp(100):
            avail_h = self.timeline_scroll.height
        else:
            avail_h = max(dp(400), Window.height - dp(160))
        target_h = avail_h / 18.0
        return max(dp(36), min(dp(64), target_h))

    def _on_week_viewport_resize(self, *args):
        """Callback khi cửa sổ hoặc vùng cuộn Lịch Tuần thay đổi kích thước."""
        self._apply_week_scale()

    def _apply_week_scale(self):
        """Áp dụng chiều cao khung giờ mới cho toàn bộ lưới Lịch Tuần và tính lại vị trí sự kiện."""
        if not hasattr(self, "timeline_grid") or not hasattr(self, "timeline_container"):
            return
        new_h = self._compute_week_hour_height()
        if abs(getattr(self, "hour_height", 0) - new_h) < 0.5:
            return
        self.hour_height = new_h
        self.timeline_height = new_h * 24
        self.timeline_container.height = self.timeline_height
        for row in self.timeline_grid.children:
            if isinstance(row, WeekTimeSlotRow):
                row.height = new_h
        if hasattr(self, "_recalc_overlay_trigger"):
            self._recalc_overlay_trigger()

    def recalculate_event_positions(self, instance, size):
        """Tính toán toạ độ (x, y) và size cho các widget EventBlock trong lưới Timeline."""
        total_width = size[0]
        if total_width <= dp(60):
            return
        time_col_w = dp(32)
        col_width = (total_width - time_col_w) / 7.0 
        hour_h = getattr(self, "hour_height", dp(120))
        pixels_per_min = hour_h / 60.0
        
        for child in self.event_overlay.children:
            if isinstance(child, EventBlock):
                ev = child.event_data
                child.size_hint = (None, None)
                child.width = col_width - dp(2) # Bớt 2dp để tạo khoảng trống giữa các cột và tối đa hóa chiều rộng chữ
                child.x = time_col_w + (child.col_index * col_width) + dp(1)
                child.height = ev["duration"] * pixels_per_min
                
                # Tính toạ độ Y từ dưới lên theo kiến trúc toạ độ của Kivy
                start_min_from_midnight = ev["start_h"] * 60 + ev["start_m"]
                y_from_top = start_min_from_midnight * pixels_per_min
                child.y = self.timeline_height - y_from_top - child.height

    def _ensure_loaded_for(self, target_val):
        target_d = target_val.date() if isinstance(target_val, datetime) else target_val
        store.ensure_date_loaded(api, target_d)

    def change_time_period(self, delta):
        if self.content_sm.current == "month_view":
            self.change_month(delta)
        else:
            if hasattr(self, 'current_week_start'):
                self.current_week_start += timedelta(days=7 * delta)
                self._ensure_loaded_for(self.current_week_start)
                self.render_week_view()

    def shift_week_view_by_day(self, delta_days):
        if hasattr(self, 'current_week_start'):
            self.current_week_start += timedelta(days=delta_days)
            self._ensure_loaded_for(self.current_week_start)
            self.render_week_view()

    def change_month(self, delta):
        new_month = self.display_month + delta
        if new_month > 12:
            self.display_month, self.display_year = 1, self.display_year + 1
        elif new_month < 1:
            self.display_month, self.display_year = 12, self.display_year - 1
        else:
            self.display_month = new_month
        self._ensure_loaded_for(datetime(self.display_year, self.display_month, 1).date())
        self.render_month_view()

    def open_month_selector(self, *args):
        MonthYearSelectorModal(
            self.display_year,
            self.on_month_selected_from_modal,
            current_month=self.display_month
        ).open()

    def on_month_selected_from_modal(self, selected_month, selected_year):
        self.display_month = selected_month
        self.display_year = selected_year
        self._ensure_loaded_for(datetime(self.display_year, self.display_month, 1).date())
        self.render_month_view()

    def enter_batch_preview(self, proposals, unscheduled=None):
        """Chuyển thẳng sang Lịch Tuần hiển thị các khối SUGGESTED để chỉnh sửa hoặc xác nhận hàng loạt."""
        ids = []
        seen = set()
        first_date = None
        for prop in proposals or []:
            pid = prop.get("id")
            if pid is not None and pid not in seen:
                seen.add(pid)
                ids.append(pid)
            st_raw = prop.get("start_time")
            if st_raw and first_date is None:
                try:
                    dt = datetime.fromisoformat(str(st_raw).replace("Z", "+00:00"))
                    dt = dt.astimezone(VN_TZ) if dt.tzinfo else dt.replace(tzinfo=VN_TZ)
                    first_date = dt.date()
                except Exception:
                    pass
        self._preview_proposal_ids = ids
        self._preview_unscheduled = unscheduled or []
        self._preview_active = bool(ids)
        self._preview_synced = False
        if first_date is not None:
            self.current_week_start = first_date - timedelta(days=first_date.weekday())
        if hasattr(self, "content_sm") and hasattr(self, "btn_menu"):
            self.content_sm.transition.direction = "left"
            self.content_sm.current = "week_view"
            self.btn_menu.icon = "arrow-left"
        self._update_preview_banner()
        self._redraw_events()
        target_d = first_date or self.today
        Clock.schedule_once(lambda _dt: (store.ensure_date_loaded(api, target_d), store.refresh_suggestions(api)), 0.05)

    def _active_preview_ids(self) -> list[int]:
        if not self._preview_proposal_ids:
            return []
        if store.suggestions:
            live_ids = {s.get("proposal_id") for s in store.suggestions if s.get("proposal_id") is not None}
            return [pid for pid in self._preview_proposal_ids if pid in live_ids]
        return list(self._preview_proposal_ids)

    def _update_preview_banner(self):
        if not hasattr(self, "preview_banner"):
            return
        if not self._preview_active:
            self.preview_banner.height = 0
            self.preview_banner.opacity = 0
            self.preview_banner.disabled = True
            return
        live_ids = {s.get("proposal_id") for s in (store.suggestions or []) if s.get("proposal_id") is not None}
        if not self._preview_synced and any(pid in live_ids for pid in self._preview_proposal_ids):
            self._preview_synced = True
        if self._preview_synced:
            remaining = [pid for pid in self._preview_proposal_ids if pid in live_ids]
            self._preview_proposal_ids = remaining
            if not remaining and not self._confirming_batch:
                self._preview_active = False
                self.preview_banner.height = 0
                self.preview_banner.opacity = 0
                self.preview_banner.disabled = True
                return
        else:
            remaining = list(self._preview_proposal_ids)
        unsched_note = f" ({len(self._preview_unscheduled)} could not fit)" if self._preview_unscheduled else ""
        self.lbl_preview_info.text = (
            f"Previewing {len(remaining)} suggested task(s){unsched_note}. "
            "Tap any gray block on the calendar to move/remove."
        )
        self.preview_banner.height = dp(58)
        self.preview_banner.opacity = 1
        self.preview_banner.disabled = False

    def _close_preview_banner(self, *_args, discard_remaining: bool = True):
        was_active = self._preview_active
        self._preview_active = False
        self._preview_synced = False
        self._preview_proposal_ids = []
        self._preview_unscheduled = []
        self._update_preview_banner()
        if discard_remaining and was_active:
            store.suggestions = []
            store._suggestions_by_date_cache = None
            self._redraw_events()
            api.abandon_pending_proposals(
                on_success=lambda *_: store.refresh_suggestions(api),
                on_failure=lambda *_: store.refresh_suggestions(api),
                on_error=lambda *_: store.refresh_suggestions(api),
            )

    def _confirm_all_preview(self, *_args):
        remaining = self._active_preview_ids()
        if not remaining or self._confirming_batch:
            return
        self._confirming_batch = True
        self.btn_preview_confirm_all.disabled = True
        errors = []
        queue = list(remaining)

        def _next():
            if not queue:
                self._confirming_batch = False
                self.btn_preview_confirm_all.disabled = False
                store.refresh(api)
                store.refresh_suggestions(api)
                if errors:
                    self.lbl_preview_info.text = f"Confirmed with {len(errors)} error(s): {errors[0]}"
                else:
                    self._close_preview_banner(discard_remaining=False)
                return
            pid = queue.pop(0)
            api.confirm_proposal(
                pid,
                on_success=lambda _r, res: (reminder_scheduler.schedule_from_confirm(res), _next()),
                on_failure=lambda _r, res: (errors.append(format_api_error(res)), _next()),
                on_error=lambda _r, err: (errors.append(str(err)), _next()),
            )

        _next()

    def reset_view(self):
        """reset calendar view back to current month on logout/account switch."""
        if self._preview_active:
            self._close_preview_banner(discard_remaining=False)
        now = datetime.now()
        self.display_year = now.year
        self.display_month = now.month
        if hasattr(self, "content_sm") and hasattr(self, "btn_menu"):
            self.content_sm.transition.direction = 'right'
            self.content_sm.current = "month_view"
            self.btn_menu.icon = "menu"
        self._redraw_events()


if __name__ == "__main__":
    Window.size = (360, 640)

    class TestApp(MDApp):
        def build(self):
            self.theme_cls.theme_style = "Light"
            self.theme_cls.primary_palette = "Blue"
            return CalendarHomeScreen(name="calendar_home")

    TestApp().run()
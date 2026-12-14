"""
FILE: side_bar_menu.py
CHỨC NĂNG:
- Cung cấp một khung menu bên (Sidebar) có thể trượt ra từ mép trái màn hình.
- Tích hợp thông tin tài khoản cố định ở dưới cùng và nút Đăng xuất.
- Tích hợp hộp thoại tùy chọn xếp lịch (Schedule Preferences).
"""
from kivy.uix.modalview import ModalView
from kivy.utils import platform
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.animation import Animation
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.uix.scrollview import ScrollView
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.clock import Clock
from kivy.uix.gridlayout import GridLayout

import re
import datetime
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner, SpinnerOption
from kivy.uix.dropdown import DropDown
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDIconButton, MDButton, MDButtonText
from kivymd.app import MDApp
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText


from api_client import api, format_api_error
from event_store import store

WHITE_COLOR = [1, 1, 1, 1]
BLUE_COLOR = [0, 51/255, 204/255, 1]
LIGHT_GRAY = [0.95, 0.95, 0.95, 1]
BLACK_COLOR = [0,0,0,1]
RED_ERROR_COLOR = [0.78, 0.08, 0.08, 1]
PROGRAM_LABELS = {"CLC": "Program: CLC (High Quality)", "DAI_TRA": "Program: Regular"}


def _perform_local_signout(sidebar=None, call_logout_api=True):
    """Cancel alarms, reset UI screens safely without racing /assistant/reset, and switch to auth."""
    if sidebar is not None:
        try:
            sidebar.dismiss()
        except Exception:
            pass
    try:
        from notifier import reminder_scheduler
        reminder_scheduler.cancel_all()
    except Exception:
        pass
    app = MDApp.get_running_app()
    if app and app.root:
        for scr_name, method_name in (("chat_home", "reset_state"), ("search_home", "reset_state"), ("calendar_home", "reset_view")):
            try:
                scr = app.root.get_screen(scr_name)
                if hasattr(scr, method_name):
                    if scr_name == "chat_home":
                        getattr(scr, method_name)(sync_server=False)
                    else:
                        getattr(scr, method_name)()
            except Exception:
                pass
    if call_logout_api:
        api.logout()
    else:
        api.clear_session()
    store.use_demo()
    if app and app.root:
        app.root.current = "auth_screen"


class AccountSettingsModal(ModalView):
    """Modal for changing username, password, or permanently deleting the account."""
    def __init__(self, sidebar=None, **kwargs):
        super().__init__(**kwargs)
        self.sidebar = sidebar
        self.size_hint = (0.92, 0.85)
        self.auto_dismiss = True
        self.background_color = [0, 0, 0, 0.5]

        root = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=WHITE_COLOR,
            radius=[dp(14)],
        )
        root.add_widget(MDLabel(
            text="Account Settings",
            bold=True,
            font_style="Title",
            role="medium",
            theme_text_color="Custom",
            text_color=BLUE_COLOR,
            size_hint_y=None,
            height=dp(30),
        ))

        scroll = ScrollView(size_hint=(1, 1))
        body = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(10))

        # 1. Change Username
        body.add_widget(MDLabel(text="Change Username", bold=True, font_style="Label", role="large", adaptive_height=True))
        self.tf_new_user = MDTextField(
            MDTextFieldHintText(text="New username (min 3 chars)"),
            text=getattr(api, "username", "") or "",
            mode="outlined",
        )
        self.tf_user_pw = MDTextField(
            MDTextFieldHintText(text="Current password (if set)"),
            password=True,
            mode="outlined",
        )
        btn_user = MDButton(
            MDButtonText(text="Update Username", theme_text_color="Custom", text_color=WHITE_COLOR),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            size_hint_x=1,
            on_release=self._do_update_username,
        )
        body.add_widget(self.tf_new_user)
        body.add_widget(self.tf_user_pw)
        body.add_widget(btn_user)

        # 2. Change Password
        body.add_widget(MDLabel(text="Change Password", bold=True, font_style="Label", role="large", adaptive_height=True))
        self.tf_cur_pw = MDTextField(
            MDTextFieldHintText(text="Current password"),
            password=True,
            mode="outlined",
        )
        self.tf_new_pw = MDTextField(
            MDTextFieldHintText(text="New password (min 8 chars, letters + numbers)"),
            password=True,
            mode="outlined",
        )
        btn_pw = MDButton(
            MDButtonText(text="Change Password", theme_text_color="Custom", text_color=WHITE_COLOR),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            size_hint_x=1,
            on_release=self._do_change_password,
        )
        body.add_widget(self.tf_cur_pw)
        body.add_widget(self.tf_new_pw)
        body.add_widget(btn_pw)

        # 3. Danger Zone: Delete Account
        body.add_widget(MDLabel(
            text="Danger Zone: Delete Account",
            bold=True,
            font_style="Label",
            role="large",
            theme_text_color="Custom",
            text_color=RED_ERROR_COLOR,
            adaptive_height=True,
        ))
        self.tf_del_pw = MDTextField(
            MDTextFieldHintText(text="Current password to confirm (if set)"),
            password=True,
            mode="outlined",
        )
        btn_del = MDButton(
            MDButtonText(text="Delete Account Permanently", theme_text_color="Custom", text_color=WHITE_COLOR),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=RED_ERROR_COLOR,
            size_hint_x=1,
            on_release=self._do_delete_account,
        )
        body.add_widget(self.tf_del_pw)
        body.add_widget(btn_del)

        scroll.add_widget(body)
        root.add_widget(scroll)

        self.lbl_status = MDLabel(
            text="",
            font_style="Body",
            role="small",
            theme_text_color="Custom",
            text_color=RED_ERROR_COLOR,
            size_hint_y=None,
            height=0,
        )
        root.add_widget(self.lbl_status)

        btn_close = MDButton(
            MDButtonText(
                text="Close",
                theme_text_color="Custom",
                text_color=BLUE_COLOR,
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
            on_release=self.dismiss,
        )
        root.add_widget(btn_close)
        self.add_widget(root)

    def _set_status(self, msg, is_error=True):
        self.lbl_status.text_color = RED_ERROR_COLOR if is_error else [0, 0.55, 0.15, 1]
        self.lbl_status.text = msg
        self.lbl_status.height = dp(24) if msg else 0

    def _do_update_username(self, *_):
        new_u = (self.tf_new_user.text or "").strip()
        pw = self.tf_user_pw.text or ""
        if len(new_u) < 3:
            self._set_status("Username must be at least 3 characters.")
            return
        self._set_status("Updating username...", is_error=False)

        def _ok(req, res):
            uname = res.get("username") if isinstance(res, dict) and res.get("username") else new_u
            api.save_session(
                token=api.access_token,
                user_id=api.user_id,
                display_name=api.display_name,
                username=uname,
                refresh_token=api.refresh_token,
            )
            if self.sidebar and hasattr(self.sidebar, "user_widget"):
                self.sidebar.user_widget.lbl_username.text = _format_user_subtitle(uname, api.user_id)
            self.tf_user_pw.text = ""
            self._set_status("Username updated!", is_error=False)

        api.update_username(
            new_u,
            pw or None,
            on_success=_ok,
            on_failure=lambda req, res: self._set_status(format_api_error(res, "Failed to update username.")),
            on_error=lambda req, err: self._set_status("Cannot connect to server."),
        )

    def _do_change_password(self, *_):
        cur_pw = self.tf_cur_pw.text or ""
        new_pw = self.tf_new_pw.text or ""
        if not cur_pw or len(new_pw) < 8:
            self._set_status("Enter current password and a new password (>= 8 chars).")
            return
        self._set_status("Changing password...", is_error=False)

        def _ok(req, res):
            if isinstance(res, dict) and res.get("access_token"):
                api.save_session(
                    token=res.get("access_token"),
                    user_id=res.get("user_id") or api.user_id,
                    display_name=api.display_name,
                    username=api.username,
                    refresh_token=res.get("refresh_token") or api.refresh_token,
                )
            self.tf_cur_pw.text = ""
            self.tf_new_pw.text = ""
            self._set_status("Password changed successfully!", is_error=False)

        api.change_password(
            cur_pw,
            new_pw,
            on_success=_ok,
            on_failure=lambda req, res: self._set_status(format_api_error(res, "Failed to change password.")),
            on_error=lambda req, err: self._set_status("Cannot connect to server."),
        )

    def _do_delete_account(self, *_):
        pw = self.tf_del_pw.text or None
        self._set_status("Deleting account...", is_error=False)

        def _ok(req, res):
            self.dismiss()
            _perform_local_signout(sidebar=self.sidebar, call_logout_api=False)

        api.delete_account(
            current_password=pw,
            confirm=True,
            on_success=_ok,
            on_failure=lambda req, res: self._set_status(format_api_error(res, "Failed to delete account.")),
            on_error=lambda req, err: self._set_status("Cannot connect to server."),
        )


def _mask_username(username: str) -> str:
    """Che bớt ký tự ở giữa username để tăng riêng tư khi hiển thị trên Sidebar."""
    n = len(username)
    if n <= 1:
        return "*"
    if n <= 4:
        return username[0] + "*" * (n - 1)
    return username[:2] + "*" * (n - 3) + username[-1]


def _format_user_subtitle(username, user_id) -> str:
    """
    Định dạng dòng phụ hiển thị dưới Display Name trong SideBarMenu (che bớt username):
    - Có username và có user_id: '@us***e • ID: <id>'
    - Có username nhưng không có user_id: '@us***e'
    - Không có username: 'ID: <id>' nếu có user_id, ngược lại '@username'
    """
    uname = (username or "").strip() if isinstance(username, str) else username
    if uname:
        masked = _mask_username(str(uname))
        return f"@{masked} • ID: {user_id}" if user_id else f"@{masked}"
    return f"ID: {user_id}" if user_id else "@username"


# ==============================================================================
# WIDGET THÔNG TIN TÀI KHOẢN (CỐ ĐỊNH DƯỚI CÙNG)
# ==============================================================================
class UserAccountWidget(MDBoxLayout):
    """
    Khối thông tin tài khoản cố định ở đáy SideBarMenu:
    - Khung mở rộng phía trên (mặc định ẩn) chứa 2 nút: Account Settings và Log out.
    - Hàng hiển thị bên dưới gồm: tên hiển thị + @username ở bên trái (không còn bấm được)
      và nút bánh răng (MDIconButton icon='cog') ở bên phải để bật/tắt khung tùy chọn tài khoản.
    """
    def __init__(self, sidebar=None, **kwargs):
        super().__init__(**kwargs)
        self.sidebar = sidebar
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.height = dp(60)
        self.padding = dp(10)
        self.md_bg_color = LIGHT_GRAY
        
        self.account_btn = MDButton(
            MDButtonText(text="Account Settings", text_color=BLUE_COLOR),
            style="outlined", size_hint_x=1, pos_hint={"center_x": 0.5},
            opacity=0, disabled=True
        )
        self.account_btn.bind(on_release=self.open_account_settings)

        # Nút đăng xuất (mặc định ẩn)
        self.logout_btn = MDButton(
            MDButtonText(text="Log out", text_color=[1, 0, 0, 1]),
            style="outlined", size_hint_x=1, pos_hint={"center_x": 0.5},
            opacity=0, disabled=True
        )
        self.logout_btn.bind(on_release=self.do_logout)
        self.logout_container = MDBoxLayout(orientation="vertical", size_hint_y=None, height=0, opacity=0, spacing=dp(6))
        self.logout_container.add_widget(self.account_btn)
        self.logout_container.add_widget(self.logout_btn)
        
        # Hàng ngang chứa thông tin user (bên trái) và nút bánh răng Account Settings (bên phải)
        self.user_row = MDBoxLayout(orientation='horizontal', spacing=dp(6))

        # Nhãn tên hiển thị và username (chỉ hiển thị, không còn chức năng bấm)
        self.info_box = MDBoxLayout(orientation='vertical', size_hint_x=1)
        disp = api.display_name or getattr(api, "username", None) or "User"
        uname_display = _format_user_subtitle(getattr(api, "username", None), api.user_id)
        self.lbl_display = MDLabel(text=disp, bold=True, font_style="Body", role="medium")
        self.lbl_username = MDLabel(text=uname_display, theme_text_color="Hint", font_style="Label", role="small")
        self.info_box.add_widget(self.lbl_display)
        self.info_box.add_widget(self.lbl_username)

        # Nút bánh răng dùng icon Material 'cog' của KivyMD đặt bên phải nhãn tên
        self.btn_account_gear = MDIconButton(
            icon="cog",
            theme_icon_color="Custom",
            icon_color=BLUE_COLOR,
            pos_hint={"center_y": 0.5},
            on_release=self.toggle_account_menu,
        )

        self.user_row.add_widget(self.info_box)
        self.user_row.add_widget(self.btn_account_gear)

        self.add_widget(self.logout_container)
        self.add_widget(self.user_row)

    def _set_expanded(self, expanded):
        self.logout_container.height = dp(88) if expanded else 0
        self.logout_container.opacity = 1 if expanded else 0
        for btn in (self.account_btn, self.logout_btn):
            btn.disabled = not expanded
            btn.opacity = 1 if expanded else 0
        self.height = dp(148) if expanded else dp(60)

    def toggle_account_menu(self, *args):
        """Bật/tắt khung chứa nút Account Settings và Log out khi bấm vào nút bánh răng."""
        self._set_expanded(self.logout_container.height == 0)

    def open_account_settings(self, instance):
        self._set_expanded(False)
        AccountSettingsModal(sidebar=self.sidebar).open()

    def do_logout(self, instance):
        _perform_local_signout(sidebar=self.sidebar, call_logout_api=True)



# ==============================================================================
# BỘ CHỌN GIỜ BẰNG GRID 4 CỘT (00:00 - 23:45, Bước nhảy 15 phút)
# ==============================================================================
class SimpleTimePicker(ModalView):
    """
    Bộ chọn giờ từ 00:00 đến 23:45 theo bước nhảy 15 phút (:00, :15, :30, :45) bằng Grid 4 cột.
    Thay thế Spinner cũ theo yêu cầu người dùng:
      - Cột 1: XX:00
      - Cột 2: XX:15
      - Cột 3: XX:30
      - Cột 4: XX:45
    """
    def __init__(self, mode="start", current_time="23:30", title=None, callback=None, **kwargs):
        super().__init__(**kwargs)
        is_mobile = (platform in ['android', 'ios']) or (Window.width < dp(600))
        if is_mobile:
            self.size_hint = (0.92, 0.8)
        else:
            self.size_hint = (None, 0.8)
            self.width = min(dp(480), Window.width * 0.85)
        self.auto_dismiss = True
        self.mode = mode
        self.callback = callback

        default_title = "Select Bedtime" if mode == "start" else "Select Wake-up Time"
        display_title = title or default_title

        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(14),
            spacing=dp(8),
            md_bg_color=WHITE_COLOR,
            radius=[dp(12)]
        )
        layout.add_widget(MDLabel(
            text=display_title,
            bold=True,
            font_style="Title",
            role="medium",
            adaptive_height=True,
            halign="center"
        ))

        scroll = ScrollView(size_hint=(1, 1))
        grid = GridLayout(cols=4, spacing=dp(6), size_hint_y=None)
        grid.bind(minimum_height=grid.setter('height'))

        # Dải lựa chọn từ 00:00 đến 23:45 với 4 mốc: :00, :15, :30, :45
        for h in range(24):
            for m in (0, 15, 30, 45):
                time_str = f"{h:02d}:{m:02d}"
                is_curr = (time_str == current_time)
                btn = Button(
                    text=time_str,
                    font_size=dp(13),
                    bold=is_curr,
                    background_normal='',
                    background_color=BLUE_COLOR if is_curr else [0.93, 0.94, 0.97, 1],
                    color=WHITE_COLOR if is_curr else [0.1, 0.1, 0.1, 1],
                    size_hint_y=None,
                    height=dp(36),
                    on_release=lambda _, ts=time_str: self._choose(ts)
                )
                grid.add_widget(btn)

        scroll.add_widget(grid)
        layout.add_widget(scroll)

        btn_cancel = Button(
            text="CANCEL",
            font_size=dp(13),
            background_normal='',
            background_color=[0.9, 0.9, 0.9, 1],
            color=[0.3, 0.3, 0.3, 1],
            size_hint_y=None,
            height=dp(38),
            on_release=self.dismiss
        )
        layout.add_widget(btn_cancel)
        self.add_widget(layout)

    def _choose(self, time_str):
        if self.callback:
            h, m = map(int, time_str.split(":"))
            t_obj = datetime.time(hour=h, minute=m)
            # Hỗ trợ truyền datetime.time object hoặc time string
            try:
                self.callback(t_obj, self.mode)
            except Exception:
                try:
                    self.callback(time_str, self.mode)
                except Exception:
                    pass
        self.dismiss()


# ==============================================================================
# BỘ CHỌN THỜI LƯỢNG BẰNG SPIN THỜI GIAN (SPINNER VÀ STEPPER 15 PHÚT)
# ==============================================================================
class DownwardDropDown(DropDown):
    """
    DropDown ép buộc luôn mở xổ xuống bên dưới widget gắn kèm,
    giới hạn chiều cao max_height để không bị tràn màn hình.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.max_height = dp(160)
        self.auto_width = False

    def _reposition(self, *args):
        widget = self.attach_to
        if not widget or not widget.get_root_window():
            return
        wx, wy = widget.to_window(widget.x, widget.y)
        self.x = wx
        self.width = widget.width
        # Luôn luôn mở xổ xuống bên dưới nút bấm
        self.y = wy - self.height


class DownwardSpinnerOption(SpinnerOption):
    """
    Các mục lựa chọn trong danh sách xổ xuống:
    - Nền sáng nhẹ, chữ đen rõ ràng
    - Chiều cao 38dp, viền phân cách
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_color = [0.95, 0.96, 0.98, 1]
        self.color = [0, 0, 0, 1]
        self.size_hint_y = None
        self.height = dp(38)
        self.font_size = dp(14)


class DurationSpinnerModal(ModalView):
    """
    Modal chọn thời lượng (phút) đồng bộ giao diện Wheel Picker giống Time30mPickerModal
    (Bedtime / Wake-up Time):
    - Dùng _WheelColumn + _attach_wheel_highlight để cuộn chọn giá trị mượt mà.
    - Giữ nguyên dải giá trị (start_min..max_min theo bước step_min, mặc định 15 phút).
    - Nút Confirm / Cancel dùng MDButton đồng bộ với Time30mPickerModal.
    """
    def __init__(self, title="Select Duration", current_val=30, start_min=0, max_min=120, step_min=15, on_select=None, **kwargs):
        super().__init__(**kwargs)
        from event_modals import _WheelColumn, _attach_wheel_highlight

        is_mobile = (platform in ['android', 'ios']) or (Window.width < dp(600))
        if is_mobile:
            self.size_hint = (0.90, None)
        else:
            self.size_hint = (None, None)
            self.width = min(dp(420), Window.width * 0.85)
        self.height = dp(350)

        self.auto_dismiss = True
        self.on_select = on_select
        self.start_min = start_min
        self.max_min = max_min
        self.step_min = step_min

        self.valid_values = list(range(start_min, max_min + 1, step_min))
        try:
            curr_int = int(current_val)
        except (ValueError, TypeError):
            curr_int = start_min
        if curr_int not in self.valid_values:
            curr_int = self.valid_values[0]
        self.selected_val = curr_int
        init_idx = self.valid_values.index(self.selected_val)

        layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=WHITE_COLOR,
            radius=[dp(14)],
        )
        layout.add_widget(MDLabel(
            text=title,
            font_style="Label",
            role="large",
            theme_text_color="Secondary",
            adaptive_height=True,
        ))
        self.lbl_summary = MDLabel(
            text=f"{self.selected_val} mins",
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

        items = [(v, f"{v} mins") for v in self.valid_values]
        self.col_dur = _WheelColumn(
            items,
            initial_index=init_idx,
            on_index_change=self._on_wheel_change,
        )
        wheel_box.add_widget(self.col_dur)
        layout.add_widget(wheel_box)

        btn_row = MDBoxLayout(orientation="horizontal", spacing=dp(10), size_hint_y=None, height=dp(42))
        btn_ok = MDButton(
            MDButtonText(
                text="Confirm",
                theme_text_color="Custom",
                text_color=WHITE_COLOR,
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            theme_width="Custom",
            size_hint_x=1,
            on_release=lambda *_: self._confirm(),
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
            on_release=self.dismiss,
        )
        btn_row.add_widget(btn_ok)
        btn_row.add_widget(btn_cancel)
        layout.add_widget(btn_row)
        self.add_widget(layout)

    def _on_wheel_change(self, _idx, item):
        self.selected_val = int(item[0])
        self.lbl_summary.text = f"{self.selected_val} mins"

    def _confirm(self, *args):
        if self.on_select:
            self.on_select(self.selected_val)
        self.dismiss()


# Alias tương thích ngược
DurationGridPickerModal = DurationSpinnerModal


# ==============================================================================
# HỘP THOẠI TÙY CHỌN XẾP LỊCH
# ==============================================================================
class SchedulePreferencesDialog(ModalView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.9, 0.8)
        self.background_color = [0, 0, 0, 0.6]

        self.break_minutes = 15
        self.max_continuous_minutes = 180

        layout = MDBoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15), md_bg_color=WHITE_COLOR, radius=[dp(12)])
        layout.add_widget(MDLabel(text="Scheduling Preferences", font_style="Title", role="large", bold=True, size_hint_y=None, height=dp(40)))

        scroll = ScrollView(size_hint=(1, 1))
        content = MDBoxLayout(orientation='vertical', spacing=dp(20), adaptive_height=True)

        # 1. Giờ đi ngủ & thức dậy (Grid 4 cột 15 phút)
        bedtime_box = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50), spacing=dp(10))
        self.lbl_start_sleep = MDButtonText(text="Sleep: 23:30")
        self.lbl_end_sleep = MDButtonText(text="Wake: 06:30")
        self.btn_start_sleep = MDButton(self.lbl_start_sleep, style="outlined", size_hint_x=0.5, on_release=lambda x: self.show_time_picker("start"))
        self.btn_end_sleep = MDButton(self.lbl_end_sleep, style="outlined", size_hint_x=0.5, on_release=lambda x: self.show_time_picker("end"))
        bedtime_box.add_widget(self.btn_start_sleep)
        bedtime_box.add_widget(self.btn_end_sleep)
        content.add_widget(bedtime_box)

        # 2. Thời gian nghỉ giữa ca (Grid 5 cột: 0 - 120 phút)
        self.lbl_break = MDButtonText(text=f"Break: {self.break_minutes} mins")
        self.btn_break = MDButton(
            self.lbl_break,
            style="outlined",
            size_hint_x=1,
            on_release=self.show_break_picker
        )
        content.add_widget(self.btn_break)

        # 3. Thời lượng liên tục tối đa (Grid 5 cột: 30 - 720 phút)
        self.lbl_max_duration = MDButtonText(text=f"Max block: {self.max_continuous_minutes} mins")
        self.btn_max_duration = MDButton(
            self.lbl_max_duration,
            style="outlined",
            size_hint_x=1,
            on_release=self.show_max_duration_picker
        )
        content.add_widget(self.btn_max_duration)

        scroll.add_widget(content)
        layout.add_widget(scroll)

        # Nút lưu & hủy
        btn_box = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50), spacing=dp(10))
        btn_save = MDButton(MDButtonText(text="SAVE PREFERENCES", text_color=WHITE_COLOR), style="filled", md_bg_color=BLUE_COLOR, size_hint_x=1, on_release=self.save_preferences)
        btn_cancel = MDButton(MDButtonText(text="CANCEL"), style="outlined", size_hint_x=1, on_release=self.dismiss)
        btn_box.add_widget(btn_save)
        btn_box.add_widget(btn_cancel)
        layout.add_widget(btn_box)

        self.add_widget(layout)

    @property
    def tf_break(self):
        class _TfProxy:
            def __init__(proxy_self, parent):
                proxy_self.parent = parent
            @property
            def text(proxy_self):
                return str(proxy_self.parent.break_minutes)
            @text.setter
            def text(proxy_self, val):
                try:
                    proxy_self.parent.break_minutes = int(val)
                    if hasattr(proxy_self.parent, "lbl_break"):
                        proxy_self.parent.lbl_break.text = f"Break: {val} mins"
                except Exception:
                    pass
        return _TfProxy(self)

    @property
    def tf_max_duration(self):
        class _TfProxy:
            def __init__(proxy_self, parent):
                proxy_self.parent = parent
            @property
            def text(proxy_self):
                return str(proxy_self.parent.max_continuous_minutes)
            @text.setter
            def text(proxy_self, val):
                try:
                    proxy_self.parent.max_continuous_minutes = int(val)
                    if hasattr(proxy_self.parent, "lbl_max_duration"):
                        proxy_self.parent.lbl_max_duration.text = f"Max block: {val} mins"
                except Exception:
                    pass
        return _TfProxy(self)

    def show_time_picker(self, mode):
        from event_modals import Time30mPickerModal
        lbl = self.lbl_start_sleep if mode == "start" else self.lbl_end_sleep
        btn_text = lbl.text if lbl else ""
        match = re.search(r"(\d{1,2}:\d{2})", btn_text)
        curr_time = match.group(1) if match else ("23:30" if mode == "start" else "06:30")
        Time30mPickerModal(
            title="Select Bedtime" if mode == "start" else "Select Wake-up Time",
            current_time=curr_time,
            on_select=lambda ts, m=mode: self.on_time_save(ts, m),
        ).open()

    def on_time_save(self, time_obj, mode):
        time_str = time_obj.strftime("%H:%M") if hasattr(time_obj, "strftime") else str(time_obj)
        if mode == "start":
            self.lbl_start_sleep.text = f"Sleep: {time_str}"
        else:
            self.lbl_end_sleep.text = f"Wake: {time_str}"

    def show_break_picker(self, instance):
        picker = DurationGridPickerModal(
            title="Break duration between sessions (mins)",
            current_val=self.break_minutes,
            start_min=0,
            max_min=360,
            step_min=15,
            on_select=self.on_break_save
        )
        picker.open()

    def on_break_save(self, val):
        self.break_minutes = int(val)
        if hasattr(self, 'lbl_break'):
            self.lbl_break.text = f"Break: {self.break_minutes} mins"

    def show_max_duration_picker(self, instance):
        picker = DurationGridPickerModal(
            title="Max continuous session (mins)",
            current_val=self.max_continuous_minutes,
            start_min=15,
            max_min=720,
            step_min=15,
            on_select=self.on_max_duration_save
        )
        picker.open()

    def on_max_duration_save(self, val):
        self.max_continuous_minutes = int(val)
        if hasattr(self, 'lbl_max_duration'):
            self.lbl_max_duration.text = f"Max block: {self.max_continuous_minutes} mins"

    def save_preferences(self, instance):
        start_txt = self.lbl_start_sleep.text if hasattr(self, "lbl_start_sleep") else "Sleep: 23:30"
        end_txt = self.lbl_end_sleep.text if hasattr(self, "lbl_end_sleep") else "Wake: 06:30"
        payload = {
            "sleep_schedule": f"{start_txt} - {end_txt}",
            "min_break_minutes": self.break_minutes,
            "max_continuous_minutes": self.max_continuous_minutes,
        }
        pref_key = f"user_preferences_{api.user_id or 'guest'}"
        try:
            api.store.put(pref_key, **payload)
        except Exception:
            pass
        api.save_preferences(
            payload,
            on_success=lambda req, res: print("Preferences saved:", res),
            on_failure=lambda req, res: print("Server rejected preferences, kept locally."),
            on_error=lambda req, err: print("Offline when saving preferences, kept locally."),
        )
        self.dismiss()

# ==============================================================================
# LỚP SIDEBAR CHÍNH
# ==============================================================================
class SideBarMenu(ModalView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self._is_animating_close = False
        self.bind(on_pre_dismiss=self.animate_close)
        self.background = "" 
        self.background_color = [0, 0, 0, 0.5]
        self.size_hint = (1, 1) 
        
        # Giá trị mặc định cho cấu hình xếp lịch
        self.break_minutes = 15
        self.max_continuous_minutes = 180 
        
        is_mobile_mode = (platform in ['android', 'ios']) or (Window.width < dp(800))
        self.menu_width = Window.width * 0.8 if is_mobile_mode else Window.width * 0.25

        # Khung nội dung chính (đặt trong FloatLayout để ModalView/AnchorLayout không căn giữa 1 frame khi mở)
        self.main_container = MDBoxLayout(
            orientation='vertical',
            md_bg_color=WHITE_COLOR,
            size_hint=(None, 1),
            width=self.menu_width,
            x=-self.menu_width,
        )
        
        with self.main_container.canvas.before:
            Color(*WHITE_COLOR)
            self.bg_rect = RoundedRectangle(radius=[0, dp(15), dp(15), 0])
        self.main_container.bind(pos=self.update_canvas, size=self.update_canvas)

        # 1. BLOCK MÀU XANH Ở TRÊN CÙNG (Nút trở về & Tiêu đề "Menu")
        self.header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(56),
            padding=[dp(6), dp(4), dp(12), dp(4)],
            spacing=dp(8),
            md_bg_color=BLUE_COLOR,
        )
        with self.header.canvas.before:
            Color(*BLUE_COLOR)
            self.header_bg = RoundedRectangle(radius=[0, dp(15), 0, 0])
        self.header.bind(pos=self._update_header_canvas, size=self._update_header_canvas)

        btn_back = MDIconButton(
            icon="arrow-left",
            theme_icon_color="Custom",
            icon_color=WHITE_COLOR,
            pos_hint={"center_y": 0.5}
        )
        btn_back.bind(on_release=lambda x: self.dismiss())
        
        lbl_title = MDLabel(
            text="Menu",
            bold=True,
            font_style="Title",
            role="medium",
            theme_text_color="Custom",
            text_color=WHITE_COLOR,
            pos_hint={"center_y": 0.5}
        )
        # Nút dấu chấm hỏi ở bên phải block trên cùng của SideBarMenu
        self.btn_help = MDIconButton(
            icon="help-circle-outline",
            theme_icon_color="Custom",
            icon_color=WHITE_COLOR,
            pos_hint={"center_y": 0.5},
            on_release=self._open_help_modal,
        )
        self.header.add_widget(btn_back)
        self.header.add_widget(lbl_title)
        self.header.add_widget(self.btn_help)
        
        # 2. MENU CUỘN - TÙY CHỌN XẾP LỊCH XỔ XUỐNG TRỰC TIẾP
        self.scroll = ScrollView(size_hint=(1, 1))
        self.menu_list = MDBoxLayout(orientation='vertical', adaptive_height=True, padding=dp(12), spacing=dp(10))
        
        # Ô chức năng: Thời gian báo lại (chỉ cho phép nhập số, gồm 2 ô: Giờ và Phút)
        snooze_title = MDLabel(
            text="Snooze Time",
            bold=True,
            font_style="Title",
            role="small",
            theme_text_color="Custom",
            text_color=BLUE_COLOR,
            size_hint_y=None,
            height=dp(28)
        )
        self.menu_list.add_widget(snooze_title)

        snooze_row = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(48), spacing=dp(8))
        self.tf_snooze_h = MDTextField(
            MDTextFieldHintText(text="Hours"),
            text="0",
            mode="outlined",
            size_hint_x=0.5,
            input_filter="int"
        )
        self.tf_snooze_m = MDTextField(
            MDTextFieldHintText(text="Mins"),
            text="5",
            mode="outlined",
            size_hint_x=0.5,
            input_filter="int"
        )
        self.tf_snooze_h.bind(text=self._on_snooze_changed)
        self.tf_snooze_m.bind(text=self._on_snooze_changed)
        snooze_row.add_widget(self.tf_snooze_h)
        snooze_row.add_widget(self.tf_snooze_m)
        self.menu_list.add_widget(snooze_row)

        btn_tasks_queue = MDButton(
            MDButtonText(text="Priority Tasks Queue", text_color=BLUE_COLOR),
            style="outlined",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(42),
            on_release=self._open_tasks_queue,
        )
        self.menu_list.add_widget(btn_tasks_queue)

        # Header Tùy chọn xếp lịch
        pref_title = MDLabel(
            text="Scheduling Preferences",
            bold=True,
            font_style="Title",
            role="small",
            theme_text_color="Custom",
            text_color=BLUE_COLOR,
            size_hint_y=None,
            height=dp(30)
        )
        self.menu_list.add_widget(pref_title)

        # 0. Chương trình học (CLC / đại trà); cố định theo bậc học, chỉ cho phép chỉnh lại 1 lần nếu chọn nhầm
        self.study_program = "CLC"
        self.study_program_locked = False
        self._server_study_program = "CLC"
        self.lbl_program = MDButtonText(
            text=PROGRAM_LABELS[self.study_program],
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        self.btn_program = MDButton(
            self.lbl_program,
            style="outlined",
            theme_width="Custom",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(42),
            on_release=self.toggle_program,
        )
        self.menu_list.add_widget(self.btn_program)

        # 1. Giờ đi ngủ & thức dậy
        self.menu_list.add_widget(MDLabel(
            text="Sleep Schedule:",
            font_style="Body",
            role="small",
            theme_text_color="Hint",
            size_hint_y=None,
            height=dp(20)
        ))
        bedtime_box = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(42), spacing=dp(8))
        self.lbl_start_sleep = MDButtonText(text="Sleep: 23:30")
        self.lbl_end_sleep = MDButtonText(text="Wake: 06:30")
        self.btn_start_sleep = MDButton(
            self.lbl_start_sleep,
            style="outlined",
            size_hint_x=0.5,
            on_release=lambda x: self.show_time_picker("start")
        )
        self.btn_end_sleep = MDButton(
            self.lbl_end_sleep,
            style="outlined",
            size_hint_x=0.5,
            on_release=lambda x: self.show_time_picker("end")
        )
        bedtime_box.add_widget(self.btn_start_sleep)
        bedtime_box.add_widget(self.btn_end_sleep)
        self.menu_list.add_widget(bedtime_box)

        # 2. Thời gian nghỉ đệm (0 - 360 phút)
        self.menu_list.add_widget(MDLabel(
            text="Break between sessions (buffer time for rest, snacks, or transit):",
            font_style="Body",
            role="small",
            theme_text_color="Hint",
            size_hint_y=None,
            height=dp(20)
        ))
        self.lbl_break = MDButtonText(text=f"{self.break_minutes} mins")
        self.btn_break = MDButton(
            self.lbl_break,
            style="outlined",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(42),
            on_release=self.show_break_picker
        )
        self.menu_list.add_widget(self.btn_break)

        # 3. Thời lượng liên tục tối đa (15 - 720 phút)
        self.menu_list.add_widget(MDLabel(
            text="Max continuous session (longest focus block you're comfortable with (for flexible, soft tasks)):",
            font_style="Body",
            role="small",
            theme_text_color="Hint",
            size_hint_y=None,
            height=dp(20)
        ))
        self.lbl_max_duration = MDButtonText(text=f"{self.max_continuous_minutes} mins")
        self.btn_max_duration = MDButton(
            self.lbl_max_duration,
            style="outlined",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(42),
            on_release=self.show_max_duration_picker
        )
        self.menu_list.add_widget(self.btn_max_duration)

        # Trạng thái lưu
        self.lbl_pref_status = MDLabel(
            text="",
            font_style="Label",
            role="small",
            theme_text_color="Custom",
            text_color=[0, 0.6, 0, 1],
            size_hint_y=None,
            height=dp(20)
        )
        self.menu_list.add_widget(self.lbl_pref_status)

        # Nút Lưu
        btn_save = MDButton(
            MDButtonText(
                text="SAVE PREFERENCES",
                theme_text_color="Custom",
                text_color=WHITE_COLOR,
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            ),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            theme_width="Custom",
            size_hint_x=1,
            size_hint_y=None,
            height=dp(42),
            on_release=self.save_preferences
        )
        self.menu_list.add_widget(btn_save)
        self.scroll.add_widget(self.menu_list)

        # 3. THÔNG TIN TÀI KHOẢN (Cố định dưới cùng)
        self.user_widget = UserAccountWidget(sidebar=self)
        
        self.main_container.add_widget(self.header)
        self.main_container.add_widget(self.scroll)
        self.main_container.add_widget(self.user_widget)

        self._drawer_host = FloatLayout(size_hint=(1, 1))
        self._drawer_host.add_widget(self.main_container)
        self.add_widget(self._drawer_host)

    def _update_header_canvas(self, *args):
        if hasattr(self, 'header_bg') and hasattr(self, 'header'):
            self.header_bg.pos = self.header.pos
            self.header_bg.size = self.header.size

    def _on_snooze_changed(self, instance, value):
        from notifier import set_snooze_interval
        try:
            h = int(self.tf_snooze_h.text.strip() or 0)
        except ValueError:
            h = 0
        try:
            m = int(self.tf_snooze_m.text.strip() or 0)
        except ValueError:
            m = 5
        total_mins = max(1, h * 60 + m)
        set_snooze_interval(total_mins)
        # Lưu vào local store vĩnh viễn để ghi nhớ thời gian báo lại
        try:
            api.store.put("snooze_settings", hours=h, minutes=m, total_mins=total_mins)
        except Exception:
            pass

    @property
    def tf_break(self):
        """Proxy thuộc tính để đảm bảo tương thích ngược nếu có code cũ gọi self.tf_break.text."""
        class _TfProxy:
            def __init__(proxy_self, parent):
                proxy_self.parent = parent
            @property
            def text(proxy_self):
                return str(proxy_self.parent.break_minutes)
            @text.setter
            def text(proxy_self, val):
                try:
                    proxy_self.parent.break_minutes = int(val)
                    if hasattr(proxy_self.parent, "btn_break") and proxy_self.parent.btn_break.children:
                        proxy_self.parent.btn_break.children[0].text = f"{val} mins"
                except Exception:
                    pass
        return _TfProxy(self)

    @property
    def tf_max_duration(self):
        """Proxy thuộc tính để đảm bảo tương thích ngược nếu có code cũ gọi self.tf_max_duration.text."""
        class _TfProxy:
            def __init__(proxy_self, parent):
                proxy_self.parent = parent
            @property
            def text(proxy_self):
                return str(proxy_self.parent.max_continuous_minutes)
            @text.setter
            def text(proxy_self, val):
                try:
                    proxy_self.parent.max_continuous_minutes = int(val)
                    if hasattr(proxy_self.parent, "btn_max_duration") and proxy_self.parent.btn_max_duration.children:
                        proxy_self.parent.btn_max_duration.children[0].text = f"{val} mins"
                except Exception:
                    pass
        return _TfProxy(self)

    def show_time_picker(self, mode):
        """Mở modal chọn giờ dạng bánh xe (00..23 x 00, 15, 30, 45)."""
        from event_modals import Time30mPickerModal
        btn = self.btn_start_sleep if mode == "start" else self.btn_end_sleep
        btn_text = btn.children[0].text if btn.children else ""
        match = re.search(r"(\d{1,2}:\d{2})", btn_text)
        curr_time = match.group(1) if match else ("23:30" if mode == "start" else "06:30")
        Time30mPickerModal(
            title="Select Bedtime" if mode == "start" else "Select Wake-up Time",
            current_time=curr_time,
            on_select=lambda ts, m=mode: self.on_time_save(ts, m),
        ).open()

    def on_time_save(self, time_obj, mode):
        """Cập nhật nhãn nút giờ ngủ / thức dậy sau khi người dùng chọn mốc thời gian."""
        time_str = time_obj.strftime("%H:%M") if hasattr(time_obj, "strftime") else str(time_obj)
        if mode == "start":
            self.lbl_start_sleep.text = f"Sleep: {time_str}"
        else:
            self.lbl_end_sleep.text = f"Wake: {time_str}"

    def set_program(self, value, locked=None):
        if value in PROGRAM_LABELS and hasattr(self, "lbl_program"):
            self.study_program = value
            if locked is not None:
                self.study_program_locked = bool(locked)
            suffix = " (Locked)" if self.study_program_locked else " (Tap to change)"
            self.lbl_program.text = f"{PROGRAM_LABELS[value]}{suffix}"
            if hasattr(self, "btn_program"):
                self.btn_program.disabled = bool(self.study_program_locked)

    def toggle_program(self, *args):
        """prompt once before switching program so users cannot flip CLC/Regular repeatedly."""
        if self.study_program_locked:
            return
        target = "DAI_TRA" if self.study_program == "CLC" else "CLC"
        target_name = "Regular (Dai Tra)" if target == "DAI_TRA" else "CLC (High Quality)"

        dlg = ModalView(size_hint=(0.86, None), height=dp(170), auto_dismiss=False, background_color=[0, 0, 0, 0.55])
        card = MDBoxLayout(
            orientation="vertical",
            size_hint_y=None,
            adaptive_height=True,
            padding=dp(16),
            spacing=dp(10),
            md_bg_color=WHITE_COLOR,
            radius=[dp(12)],
        )
        card.bind(height=lambda _inst, h: setattr(dlg, "height", h))
        card.add_widget(MDLabel(text="Confirm Study Program Change", bold=True, font_style="Title", role="medium", adaptive_height=True))
        card.add_widget(MDLabel(
            text=f"Your study program is normally fixed for your degree. Only switch to {target_name} if you selected the wrong program at sign-up (locked after saving).",
            font_style="Body",
            role="small",
            adaptive_height=True,
        ))
        btn_row = MDBoxLayout(orientation="horizontal", spacing=dp(8), size_hint_y=None, height=dp(42))

        def _confirm_switch(*_a):
            dlg.dismiss()
            self.set_program(target, locked=self.study_program_locked)

        btn_row.add_widget(MDButton(
            MDButtonText(text="Confirm Switch", theme_text_color="Custom", text_color=WHITE_COLOR),
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=BLUE_COLOR,
            size_hint_x=0.55,
            on_release=_confirm_switch,
        ))
        btn_row.add_widget(MDButton(
            MDButtonText(text="Cancel", theme_text_color="Custom", text_color=BLUE_COLOR),
            style="outlined",
            size_hint_x=0.45,
            on_release=lambda *_a: dlg.dismiss(),
        ))
        card.add_widget(btn_row)
        dlg.add_widget(card)
        dlg.open()

    def _open_help_modal(self, *args):
        """Khởi chạy hướng dẫn trực quan (Spotlight Tutorial) theo thứ tự các màn hình và modal."""
        from tutorial_overlay import SpotlightTutorialOverlay
        SpotlightTutorialOverlay(sidebar=self).start(0)

    def _open_tasks_queue(self, *args):
        """Dismiss sidebar and open the Priority Tasks Queue modal."""
        self.dismiss()
        from event_modals import TasksQueueModal
        TasksQueueModal().open()

    def show_break_picker(self, *args):
        """Mở modal chọn thời gian nghỉ giữa ca (0 - 360 phút, scale 15 phút)."""
        picker = DurationGridPickerModal(
            title="Break duration between sessions (mins)",
            current_val=self.break_minutes,
            start_min=0,
            max_min=360,
            step_min=15,
            on_select=self.on_break_save
        )
        picker.open()

    def on_break_save(self, val):
        """Lưu giá trị thời gian nghỉ giữa ca được chọn."""
        self.break_minutes = int(val)
        if hasattr(self, 'lbl_break'):
            self.lbl_break.text = f"{self.break_minutes} mins"

    def show_max_duration_picker(self, *args):
        """Mở modal chọn thời lượng liên tục tối đa (15 - 720 phút, scale 15 phút)."""
        picker = DurationGridPickerModal(
            title="Max continuous session (mins)",
            current_val=self.max_continuous_minutes,
            start_min=15,
            max_min=720,
            step_min=15,
            on_select=self.on_max_duration_save
        )
        picker.open()

    def on_max_duration_save(self, val):
        """Lưu giá trị thời lượng liên tục tối đa được chọn."""
        self.max_continuous_minutes = int(val)
        if hasattr(self, 'lbl_max_duration'):
            self.lbl_max_duration.text = f"{self.max_continuous_minutes} mins"

    def save_preferences(self, instance):
        """Lưu cấu hình xếp lịch vào Local Store và gửi cập nhật lên Backend Server."""
        start_txt = self.lbl_start_sleep.text if hasattr(self, "lbl_start_sleep") else "Sleep: 23:30"
        end_txt = self.lbl_end_sleep.text if hasattr(self, "lbl_end_sleep") else "Wake: 06:30"
        m_start = re.search(r"(\d{1,2}:\d{2})", start_txt)
        m_end = re.search(r"(\d{1,2}:\d{2})", end_txt)
        s_start = m_start.group(1) if m_start else "23:30"
        s_end = m_end.group(1) if m_end else "06:30"

        payload = {
            "sleep_start": s_start,
            "sleep_end": s_end,
            "min_break_minutes": int(self.break_minutes),
            "max_block_minutes": int(self.max_continuous_minutes),
            "study_program": getattr(self, "study_program", "CLC"),
        }
        local_record = dict(payload)
        local_record["sleep_schedule"] = f"{start_txt} - {end_txt}"
        pref_key = f"user_preferences_{api.user_id or 'guest'}"
        try:
            api.store.put(pref_key, **local_record)
        except Exception:
            pass

        def on_ok(req, res):
            if isinstance(res, dict):
                self._server_study_program = res.get("study_program") or self.study_program
                self.set_program(self._server_study_program, locked=bool(res.get("study_program_locked", False)))
                try:
                    cur_cache = dict(local_record)
                    cur_cache["study_program_locked"] = self.study_program_locked
                    api.store.put(pref_key, **cur_cache)
                except Exception:
                    pass
                srv_s = res.get("sleep_start")
                srv_e = res.get("sleep_end")
                if srv_s and hasattr(self, "lbl_start_sleep"):
                    self.lbl_start_sleep.text = f"Sleep: {srv_s}"
                if srv_e and hasattr(self, "lbl_end_sleep"):
                    self.lbl_end_sleep.text = f"Wake: {srv_e}"
                if res.get("min_break_minutes") is not None:
                    self.break_minutes = int(res["min_break_minutes"])
                    if hasattr(self, "lbl_break"):
                        self.lbl_break.text = f"{self.break_minutes} mins"
                if res.get("max_block_minutes") is not None:
                    self.max_continuous_minutes = int(res["max_block_minutes"])
                    if hasattr(self, "lbl_max_duration"):
                        self.lbl_max_duration.text = f"{self.max_continuous_minutes} mins"
            self.lbl_pref_status.text_color = [0, 0.6, 0, 1]
            self.lbl_pref_status.text = "Preferences saved successfully!"
            Clock.schedule_once(lambda dt: setattr(self.lbl_pref_status, "text", ""), 3)

        def on_fail(req, res):
            self.lbl_pref_status.text_color = RED_ERROR_COLOR
            self.lbl_pref_status.text = format_api_error(res, "Invalid preferences.")
            Clock.schedule_once(lambda dt: setattr(self.lbl_pref_status, "text", ""), 4)

        def on_local_only(req, err):
            self.lbl_pref_status.text_color = [0.85, 0.45, 0, 1]
            self.lbl_pref_status.text = "Saved locally only (server offline)."
            Clock.schedule_once(lambda dt: setattr(self.lbl_pref_status, "text", ""), 4)

        api.save_preferences(
            payload,
            on_success=on_ok,
            on_failure=on_fail,
            on_error=on_local_only,
        )

    def load_preferences(self):
        """Tải cấu hình xếp lịch từ Local Store dự phòng và đồng bộ với Backend Server."""
        pref_key = f"user_preferences_{api.user_id or 'guest'}"
        try:
            if api.store.exists(pref_key):
                data = api.store.get(pref_key)
                self.set_program(data.get("study_program"), locked=bool(data.get("study_program_locked", False)))
                if data.get("sleep_start") and hasattr(self, "lbl_start_sleep"):
                    self.lbl_start_sleep.text = f"Sleep: {data['sleep_start']}"
                if data.get("sleep_end") and hasattr(self, "lbl_end_sleep"):
                    self.lbl_end_sleep.text = f"Wake: {data['sleep_end']}"
                sched = data.get("sleep_schedule", "")
                if " - " in sched and not (data.get("sleep_start") and data.get("sleep_end")):
                    parts = sched.split(" - ")
                    if len(parts) == 2 and hasattr(self, "lbl_start_sleep") and hasattr(self, "lbl_end_sleep"):
                        self.lbl_start_sleep.text = parts[0]
                        self.lbl_end_sleep.text = parts[1]
                if data.get("min_break_minutes") is not None:
                    self.break_minutes = int(data["min_break_minutes"])
                    if hasattr(self, 'lbl_break'):
                        self.lbl_break.text = f"{self.break_minutes} mins"
                max_blk = data.get("max_block_minutes")
                if max_blk is None:
                    max_blk = data.get("max_continuous_minutes")
                if max_blk is not None:
                    self.max_continuous_minutes = int(max_blk)
                    if hasattr(self, 'lbl_max_duration'):
                        self.lbl_max_duration.text = f"{self.max_continuous_minutes} mins"
        except Exception:
            pass

        # Đồng bộ từ Backend Server nếu đã có token đăng nhập
        def on_server_pref(req, res):
            if isinstance(res, dict):
                self._server_study_program = res.get("study_program") or self.study_program
                self.set_program(self._server_study_program, locked=bool(res.get("study_program_locked", False)))
                s_start = res.get("sleep_start", "23:30")
                s_end = res.get("sleep_end", "06:30")
                if hasattr(self, "lbl_start_sleep"):
                    self.lbl_start_sleep.text = f"Sleep: {s_start}"
                if hasattr(self, "lbl_end_sleep"):
                    self.lbl_end_sleep.text = f"Wake: {s_end}"
                if "min_break_minutes" in res and res["min_break_minutes"] is not None:
                    self.break_minutes = int(res["min_break_minutes"])
                    if hasattr(self, 'lbl_break'):
                        self.lbl_break.text = f"{self.break_minutes} mins"
                if "max_block_minutes" in res and res["max_block_minutes"] is not None:
                    self.max_continuous_minutes = int(res["max_block_minutes"])
                    if hasattr(self, 'lbl_max_duration'):
                        self.lbl_max_duration.text = f"{self.max_continuous_minutes} mins"

        if getattr(api, "access_token", None) or getattr(api, "token", None):
            api.get_preferences(
                on_success=on_server_pref,
                on_failure=lambda req, res: None,
                on_error=lambda req, err: None,
            )

    def update_canvas(self, *args):
        self.bg_rect.pos = self.main_container.pos
        self.bg_rect.size = self.main_container.size

    def open(self, *args, **kwargs):
        self._is_animating_close = False
        self.main_container.x = -self.menu_width
        # Cập nhật lại thông tin user & preferences mỗi lần mở menu
        self.load_preferences()
        if api.store.exists("snooze_settings"):
            try:
                s_data = api.store.get("snooze_settings")
                self.tf_snooze_h.text = str(s_data.get("hours", 0))
                self.tf_snooze_m.text = str(s_data.get("minutes", 5))
            except Exception:
                pass
        disp = api.display_name or getattr(api, "username", None) or "User"
        uname_display = _format_user_subtitle(getattr(api, "username", None), api.user_id)
        self.user_widget.lbl_display.text = disp
        self.user_widget.lbl_username.text = uname_display
        self.user_widget._set_expanded(False)

        super().open(*args, **kwargs)
        anim = Animation(x=0, duration=0.25, t='out_quad')
        anim.start(self.main_container)

    def animate_close(self, instance):
        if self._is_animating_close:
            return False 
        self._is_animating_close = True
        anim = Animation(x=-self.menu_width, duration=0.2, t='in_quad')
        anim.bind(on_complete=lambda *args: self.dismiss())
        anim.start(self.main_container)
        return True 

    def on_touch_down(self, touch):
        # Tự động gập nút Tài khoản & Đăng xuất nếu bấm ra ngoài vùng UserAccountWidget
        if not self.user_widget.collide_point(*touch.pos):
            self.user_widget._set_expanded(False)
        return super().on_touch_down(touch)

# ==============================================================================
# HÀM TEST ĐỘC LẬP
# ==============================================================================
if __name__ == "__main__":
    from kivymd.uix.screen import MDScreen
    Window.size = (360, 640)

    class TestApp(MDApp):
        def build(self):
            self.theme_cls.theme_style = "Light"
            screen = MDScreen(md_bg_color=[0.9, 0.9, 0.9, 1])
            btn = MDButton(
                MDButtonText(text="Open Sidebar Menu"),
                pos_hint={"center_x": 0.5, "center_y": 0.5},
                on_release=lambda x: SideBarMenu().open()
            )
            screen.add_widget(btn)
            return screen

    TestApp().run()
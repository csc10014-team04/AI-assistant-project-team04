[app]

# Tên ứng dụng hiển thị trên thiết bị và định danh package Android
title = University Life Assistant
package.name = universityassistant
package.domain = org.team04

# Thư mục mã nguồn gốc (chứa main.py) và các phần mở rộng file được đóng gói vào APK
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,xml

# Biểu tượng ứng dụng (sử dụng file icon trong assets/)
# Lưu ý: Buildozer/Android yêu cầu định dạng .png; nếu build báo lỗi với .ico, cần chuyển icon.ico -> icon.png
icon.filename = %(source.dir)s/assets/icon.png

# Phiên bản ứng dụng
version = 1.0.0

# Danh sách thư viện Python & Android bridge cần đóng gói (chuẩn Python 3.12.10, Kivy 2.3.1, KivyMD 2.0.0)
# - requests, urllib3, certifi, charset-normalizer, idna: gọi HTTP API tới Backend FastAPI
# - plyer, pyjnius: cầu nối gọi API native Android (chọn file, thông báo, AlarmManager)
# - materialyoucolor, materialshapes, asyncgui, asynckivy, pillow: phụ thuộc bắt buộc của KivyMD 2.0.0 & xử lý ảnh
requirements = python3==3.11.11,kivy==2.3.1,kivymd==2.0.0,requests,urllib3,certifi,charset-normalizer,idna,plyer,materialyoucolor==3.0.4,materialshapes==0.3,asyncgui==0.6.3,asynckivy==0.6.4,pyjnius,pillow

# Cấu hình hướng màn hình dọc (portrait) và không ẩn thanh trạng thái hệ thống
orientation = portrait
fullscreen = 0

# Quyền Android cần thiết:
# - INTERNET, ACCESS_NETWORK_STATE: kết nối mạng và kiểm tra trạng thái kết nối tới Backend
# - POST_NOTIFICATIONS: bắt buộc trên Android 13+ (API 33+) để hiển thị thông báo nhắc lịch
# - SCHEDULE_EXACT_ALARM, USE_EXACT_ALARM: đặt báo thức nhắc giờ học/deadline chính xác từng phút
# - RECEIVE_BOOT_COMPLETED, WAKE_LOCK: khôi phục lịch nhắc khi khởi động lại máy và đánh thức thiết bị
android.permissions = INTERNET,ACCESS_NETWORK_STATE,POST_NOTIFICATIONS,SCHEDULE_EXACT_ALARM,USE_EXACT_ALARM,RECEIVE_BOOT_COMPLETED,WAKE_LOCK

# Phiên bản Android SDK / API mục tiêu (Android 14 - API 34) và tối thiểu (Android 8.0 - API 26)
android.api = 34
android.minapi = 26
android.ndk = 25b
android.archs = arm64-v8a,armeabi-v7a
android.accept_sdk_license = True

# Đưa file cấu hình bảo mật mạng vào thư mục res/xml của gói build Android
# (cho phép HTTP nội bộ khi test với Backend FastAPI trên LAN / Emulator)
android.add_resources = android_res/xml/network_security_config.xml:xml/network_security_config.xml

# URL Backend được cấu hình động lúc chạy qua biến môi trường ASSISTANT_API_URL hoặc auth_session.json.

[buildozer]

# Mức độ chi tiết log khi build (2 = hiển thị đầy đủ tiến trình debug)
log_level = 2
warn_on_root = 1

[app]

# Tﾃｪn 盻ｩng d盻･ng hi盻ハ th盻・trﾃｪn thi蘯ｿt b盻・vﾃ ﾄ黛ｻ杵h danh package Android
title = University Life Assistant
package.name = universityassistant
package.domain = org.team04

# Thﾆｰ m盻･c mﾃ｣ ngu盻渡 g盻祖 (ch盻ｩa main.py) vﾃ cﾃ｡c ph蘯ｧn m盻・r盻冢g file ﾄ柁ｰ盻｣c ﾄ妥ｳng gﾃｳi vﾃo APK
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,xml

# Bi盻ブ tﾆｰ盻｣ng 盻ｩng d盻･ng (s盻ｭ d盻･ng file icon trong assets/)
# Lﾆｰu ﾃｽ: Buildozer/Android yﾃｪu c蘯ｧu ﾄ黛ｻ杵h d蘯｡ng .png; n蘯ｿu build bﾃ｡o l盻擁 v盻嬖 .ico, c蘯ｧn chuy盻ハ icon.ico -> icon.png
icon.filename = %(source.dir)s/assets/icon.png

# Phiﾃｪn b蘯｣n 盻ｩng d盻･ng
version = 1.0.0

# Danh sﾃ｡ch thﾆｰ vi盻㌻ Python & Android bridge c蘯ｧn ﾄ妥ｳng gﾃｳi (chu蘯ｩn Python 3.12.10, Kivy 2.3.1, KivyMD 2.0.0)
# - requests, urllib3, certifi, charset-normalizer, idna: g盻絞 HTTP API t盻嬖 Backend FastAPI
# - plyer, pyjnius: c蘯ｧu n盻訴 g盻絞 API native Android (ch盻肱 file, thﾃｴng bﾃ｡o, AlarmManager)
# - materialyoucolor, materialshapes, asyncgui, asynckivy, pillow: ph盻･ thu盻冂 b蘯ｯt bu盻冂 c盻ｧa KivyMD 2.0.0 & x盻ｭ lﾃｽ 蘯｣nh
requirements = python3==3.12.10,hostpython3==3.12.10,kivy==2.3.1,kivymd==2.0.0,requests,urllib3,certifi,charset-normalizer,idna,plyer,materialyoucolor==3.0.4,materialshapes==0.3,asyncgui==0.6.3,asynckivy==0.6.4,pyjnius,pillow

# C蘯･u hﾃｬnh hﾆｰ盻嬾g mﾃn hﾃｬnh d盻皇 (portrait) vﾃ khﾃｴng 蘯ｩn thanh tr蘯｡ng thﾃ｡i h盻・th盻創g
orientation = portrait
fullscreen = 0

# Quy盻］ Android c蘯ｧn thi蘯ｿt:
# - INTERNET, ACCESS_NETWORK_STATE: k蘯ｿt n盻訴 m蘯｡ng vﾃ ki盻ノ tra tr蘯｡ng thﾃ｡i k蘯ｿt n盻訴 t盻嬖 Backend
# - POST_NOTIFICATIONS: b蘯ｯt bu盻冂 trﾃｪn Android 13+ (API 33+) ﾄ黛ｻ・hi盻ハ th盻・thﾃｴng bﾃ｡o nh蘯ｯc l盻議h
# - SCHEDULE_EXACT_ALARM, USE_EXACT_ALARM: ﾄ黛ｺｷt bﾃ｡o th盻ｩc nh蘯ｯc gi盻・h盻皇/deadline chﾃｭnh xﾃ｡c t盻ｫng phﾃｺt
# - RECEIVE_BOOT_COMPLETED, WAKE_LOCK: khﾃｴi ph盻･c l盻議h nh蘯ｯc khi kh盻殃 ﾄ黛ｻ冢g l蘯｡i mﾃ｡y vﾃ ﾄ妥｡nh th盻ｩc thi蘯ｿt b盻・
android.permissions = INTERNET,ACCESS_NETWORK_STATE,POST_NOTIFICATIONS,SCHEDULE_EXACT_ALARM,USE_EXACT_ALARM,RECEIVE_BOOT_COMPLETED,WAKE_LOCK,FOREGROUND_SERVICE,READ_EXTERNAL_STORAGE,READ_MEDIA_IMAGES,READ_MEDIA_VIDEO,READ_MEDIA_AUDIO

# Background service phát thông báo kể cả khi app bị đóng (p4a foreground service)
android.services = notification_service:service/main.py:foreground

# Phiﾃｪn b蘯｣n Android SDK / API m盻･c tiﾃｪu (Android 14 - API 34) vﾃ t盻訴 thi盻ブ (Android 8.0 - API 26)
android.api = 34
android.minapi = 26
android.ndk = 27b
android.archs = arm64-v8a,armeabi-v7a
android.accept_sdk_license = True

# ﾄ脆ｰa file c蘯･u hﾃｬnh b蘯｣o m蘯ｭt m蘯｡ng vﾃo thﾆｰ m盻･c res/xml c盻ｧa gﾃｳi build Android
# (cho phﾃｩp HTTP n盻冓 b盻・khi test v盻嬖 Backend FastAPI trﾃｪn LAN / Emulator)
android.add_resources = android_res/xml/network_security_config.xml:xml/network_security_config.xml

# URL Backend ﾄ柁ｰ盻｣c c蘯･u hﾃｬnh ﾄ黛ｻ冢g lﾃｺc ch蘯｡y qua bi蘯ｿn mﾃｴi trﾆｰ盻拵g ASSISTANT_API_URL ho蘯ｷc auth_session.json.

[buildozer]

# M盻ｩc ﾄ黛ｻ・chi ti蘯ｿt log khi build (2 = hi盻ハ th盻・ﾄ黛ｺｧy ﾄ黛ｻｧ ti蘯ｿn trﾃｬnh debug)
log_level = 2
warn_on_root = 1



@echo off
setlocal
set "FE_DIR=%~dp0"
set "ROOT_DIR=%FE_DIR%..\.."
set "DEPLOY_DIR=%FE_DIR%..\Database\assistant_deploy"
set "BE_DIR=%FE_DIR%..\BE"
set "EXE_PATH=%FE_DIR%dist\UniversityLifeAssistant.exe"

if not exist "%EXE_PATH%" (
    echo [ERROR] Khong tim thay "%EXE_PATH%".
    pause
    exit /b 1
)

echo [1/3] Khoi dong Backend local (127.0.0.1:8080)...
if exist "%DEPLOY_DIR%\docker-compose.yml" (
    pushd "%DEPLOY_DIR%"
    if exist "docker-compose.dev.yml" (
        docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d backend mysql
    ) else (
        docker compose up -d backend mysql
    )
    popd
) else if exist "%ROOT_DIR%\.venv\Scripts\python.exe" (
    pushd "%BE_DIR%"
    start "UniversityLifeAssistant-BE" /min "%ROOT_DIR%\.venv\Scripts\python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8080 --workers 1
    popd
)

echo [2/3] Dang cho Backend san sang tai http://127.0.0.1:8080/health ...
powershell -NoProfile -Command "for ($i=0; $i -lt 30; $i++) { try { $r = Invoke-WebRequest -Uri 'http://127.0.0.1:8080/health' -TimeoutSec 2 -UseBasicParsing; if ($r.StatusCode -eq 200) { exit 0 } } catch {}; Start-Sleep -Seconds 1 }; exit 1"
if errorlevel 1 (
    echo [WARN] Backend chua phan hoi sau 30s, van tiep tuc mo app...
) else (
    echo [OK] Backend da san sang!
)

echo [3/3] Dang mo UniversityLifeAssistant.exe...
start "" "%EXE_PATH%"
endlocal

@echo off
echo.
echo =====================================================
echo    ARCHESTRA PLATFORM STARTUP
echo    API Chaos Guardian - Production Orchestration
echo =====================================================
echo.

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker is not running!
    echo Please start Docker Desktop and wait for it to initialize.
    echo.
    pause
    exit /b 1
)

echo [OK] Docker is running
echo.

REM Check if container already exists
docker ps -a --filter "name=archestra-platform" --format "{{.Names}}" | findstr "archestra-platform" >nul 2>&1
if not errorlevel 1 (
    echo [INFO] Stopping existing Archestra container...
    docker stop archestra-platform >nul 2>&1
    docker rm archestra-platform >nul 2>&1
)

echo [INFO] Pulling latest Archestra platform image...
docker pull archestra/platform:latest

echo.
echo [INFO] Starting Archestra Platform...
echo.
echo    Web UI:      http://localhost:3000
echo    MCP Gateway: http://localhost:9000
echo.

docker run --name archestra-platform ^
    -p 9000:9000 -p 3000:3000 ^
    -e ARCHESTRA_QUICKSTART=true ^
    -v /var/run/docker.sock:/var/run/docker.sock ^
    -v archestra-postgres-data:/var/lib/postgresql/data ^
    -v archestra-app-data:/app/data ^
    archestra/platform

echo.
echo [STOPPED] Archestra Platform has stopped.
pause

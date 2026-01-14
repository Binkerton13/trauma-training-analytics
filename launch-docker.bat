@echo off
echo ============================================
echo   Trauma Training Analytics - Docker Launch
echo ============================================
echo.
echo Checking for Docker...
docker --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not installed or not running!
    echo.
    echo Please install Docker Desktop from:
    echo https://www.docker.com/products/docker-desktop/
    echo.
    pause
    exit /b 1
)

echo Docker found! Starting application...
echo.
echo This may take a few minutes on first run...
echo.

docker-compose up

echo.
echo Application stopped.
pause

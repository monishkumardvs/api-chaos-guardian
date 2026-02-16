@echo off
echo.
echo =====================================================
echo    DEMO API + ARCHESTRA QUICK START
echo =====================================================
echo.

REM Start Demo API in background
echo [1/2] Starting Demo API on port 3001...
start /B cmd /c "cd demo-app && node server.js"
timeout /t 2 /nobreak >nul

echo [2/2] Opening Archestra Platform...
echo.
echo =====================================================
echo    ARCHESTRA UI: http://localhost:3000
echo    DEMO API:     http://localhost:3001
echo =====================================================
echo.
echo Press any key to open Archestra in your browser...
pause >nul

start http://localhost:3000

echo.
echo Archestra should open in your browser.
echo.
echo NEXT STEPS:
echo 1. Add your LLM API key in Settings
echo 2. Go to MCP Registry and add our 3 agents
echo 3. Create the API Chaos Guardian agent
echo 4. Test in Chat!
echo.
pause

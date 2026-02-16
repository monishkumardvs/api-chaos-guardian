@echo off
REM API Chaos Guardian - Legacy Orchestrator (without Archestra)
REM Use this if you want to run the original orchestrator

echo.
echo ============================================================
echo   API CHAOS GUARDIAN - LEGACY ORCHESTRATOR
echo ============================================================
echo.
echo Running original orchestrator (without Archestra features)
echo For Archestra version, use: run_guardian.bat
echo.
echo ============================================================
echo.

cd /d "C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian"

python orchestrator.py

pause

@echo off
REM API Chaos Guardian - Archestra Orchestrator Launcher
REM This script runs the Archestra-enhanced orchestrator

echo.
echo ============================================================
echo   API CHAOS GUARDIAN - ARCHESTRA ORCHESTRATOR
echo ============================================================
echo.
echo Starting orchestrator with Archestra features:
echo   - Full execution tracing
echo   - Policy enforcement
echo   - Observability dashboard integration
echo.
echo ============================================================
echo.

REM Change to project directory
cd /d "C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian"

REM Run Archestra orchestrator
python archestra_orchestrator.py

echo.
echo ============================================================
echo Workflow complete!
echo.
echo Generated files:
echo   - archestra_trace.json (execution trace)
echo   - workflow_report_archestra.json (full report)
echo.
echo Next: Open dashboard.html to visualize results
echo ============================================================
echo.

pause

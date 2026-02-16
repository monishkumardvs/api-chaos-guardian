@echo off
echo ========================================
echo   Starting Demo API Server
echo ========================================
echo.
echo API will run at: http://localhost:3000
echo.
echo Endpoints:
echo   - GET /users
echo   - GET /posts
echo   - GET /comments
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

cd demo-app
node server.js

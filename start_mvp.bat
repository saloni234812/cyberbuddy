@echo off
echo 🚀 Starting Cybersecurity MVP...
echo.

echo 📊 Starting Backend Server...
start "MVP Backend" cmd /k "python backend/mvp_main.py"

echo.
echo ⏳ Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo 🌐 Starting Frontend Server...
start "MVP Frontend" cmd /k "cd frontend && npm start"

echo.
echo ✅ MVP is starting up!
echo 📱 Frontend: http://localhost:3000
echo 🔧 Backend API: http://localhost:8000
echo 📖 API Docs: http://localhost:8000/docs
echo.
echo 🎯 Login Credentials:
echo    Email: admin@example.com
echo    Password: admin123
echo.
pause


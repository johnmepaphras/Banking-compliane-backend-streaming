@echo off
echo Starting STR Demo App...

:: Start the backend in a new window so it runs in the background
echo Starting FastAPI Backend...
start "Backend" cmd /c "cd backend && uv run uvicorn app.main:app --reload --port 8000"

:: Start the frontend in a new window so it runs in the background
echo Starting React Frontend...
start "Frontend" cmd /c "cd frontend && npm run dev -- --port 3000"

echo Demo running at http://localhost:3000
echo Close the newly opened command prompt windows to stop the servers.
pause
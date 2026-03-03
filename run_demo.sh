#!/bin/bash
# run_demo.sh
echo "Starting STR Demo App..."
cd backend
uv run uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!
cd ../frontend
npm run dev -- --port 3000 &
FRONTEND_PID=$!
echo "Demo running at http://localhost:3000"
wait
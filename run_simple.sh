#!/bin/bash

echo "🤖 Running Simple RoboRag (No Complex Dependencies)"
echo "=================================================="

# Backend setup
echo "🔧 Setting up backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate and install
echo "Installing simple dependencies..."
source venv/bin/activate
pip install --upgrade pip
pip install -r ../simple_requirements.txt

echo "✅ Backend setup complete"

# Start backend
echo "🚀 Starting backend server on http://localhost:8000"
source venv/bin/activate && python simple_main.py &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start frontend
echo "🔧 Starting frontend..."
cd ../frontend
echo "Starting frontend server on http://localhost:3000"
BROWSER=none npm start &
FRONTEND_PID=$!

echo ""
echo "🎉 RoboRag is now running!"
echo "📱 Frontend: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping RoboRag services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ All services stopped"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for processes
wait

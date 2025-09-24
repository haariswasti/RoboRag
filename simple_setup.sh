#!/bin/bash

echo "🤖 Simple RoboRag Setup"
echo "======================="

# Check if Python 3.9 is available
if command -v python3.9 &> /dev/null; then
    PYTHON_CMD="python3.9"
elif command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
else
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

echo "Using Python: $PYTHON_CMD"

# Backend setup
echo "🔧 Setting up backend..."
cd backend

# Remove existing venv if it exists
if [ -d "venv" ]; then
    echo "Removing existing virtual environment..."
    rm -rf venv
fi

# Create new virtual environment
echo "Creating Python virtual environment..."
$PYTHON_CMD -m venv venv

# Activate and install
echo "Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip
pip install fastapi uvicorn pydantic sentence-transformers scikit-learn numpy python-multipart

echo "✅ Backend setup complete"
echo ""

# Frontend setup
echo "🔧 Setting up frontend..."
cd ../frontend

# Remove node_modules if it exists
if [ -d "node_modules" ]; then
    echo "Removing existing node_modules..."
    rm -rf node_modules
fi

# Install dependencies
echo "Installing frontend dependencies..."
npm install

echo "✅ Frontend setup complete"
echo ""

echo "🚀 Setup complete! Now run:"
echo ""
echo "Terminal 1 (Backend):"
echo "cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo ""
echo "Terminal 2 (Frontend):"
echo "cd frontend && BROWSER=none npm start"
echo ""
echo "Then open http://localhost:3000 in your browser"

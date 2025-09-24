#!/bin/bash

echo "🤖 Manual Setup for RoboRag"
echo "============================="

# Backend setup
echo "🔧 Setting up backend..."
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Upgrade pip and install build tools
pip install --upgrade pip
pip install setuptools wheel

# Install dependencies
pip install -r requirements.txt

echo "✅ Backend setup complete"
echo ""

# Frontend setup
echo "🔧 Setting up frontend..."
cd ../frontend

# Install dependencies
npm install

echo "✅ Frontend setup complete"
echo ""

echo "🚀 Setup complete! Now run:"
echo ""
echo "Terminal 1 (Backend):"
echo "cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo ""
echo "Terminal 2 (Frontend):"
echo "cd frontend && npm start"
echo ""
echo "Then open http://localhost:3000 in your browser"

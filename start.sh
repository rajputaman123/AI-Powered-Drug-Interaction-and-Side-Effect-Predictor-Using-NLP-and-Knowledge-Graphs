#!/bin/bash

echo "🧬 Starting RxGuard AI — Drug Interaction Predictor"
echo "=================================================="

# Start Backend
echo ""
echo "🐍 Starting Flask Backend (port 5000)..."
cd backend
pip install -r requirements.txt -q
python app.py &
BACKEND_PID=$!
echo "✅ Backend started (PID: $BACKEND_PID)"

# Wait for backend to be ready
sleep 2

# Start Frontend
echo ""
echo "⚛️  Starting React Frontend (port 3000)..."
cd ../frontend
npm install --silent
npm start &
FRONTEND_PID=$!
echo "✅ Frontend starting (PID: $FRONTEND_PID)"

echo ""
echo "=================================================="
echo "🚀 App running at: http://localhost:3000"
echo "📡 API running at: http://localhost:5000"
echo "=================================================="
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for interrupt
trap "echo ''; echo 'Stopping services...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" SIGINT SIGTERM
wait

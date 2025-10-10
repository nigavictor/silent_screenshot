#!/bin/bash

# Start the AI Interview Assistant Server

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "🚀 Starting AI Interview Assistant"
echo "=========================================="
echo ""

# Check if already running
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  Server already running on port 8080"
    echo ""
    PID=$(lsof -t -i:8080)
    echo "Process ID: $PID"
    echo ""
    read -p "Do you want to restart? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Stopping existing server..."
        kill $PID 2>/dev/null
        sleep 2
    else
        echo "Keeping existing server running"
        echo ""
        IP=$(hostname -I | awk '{print $1}')
        echo "Access at:"
        echo "  Computer: http://localhost:8080"
        echo "  Phone:    http://$IP:8080"
        echo ""
        exit 0
    fi
fi

# Check virtual environment
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    exit 1
fi

echo "✅ Starting server..."
echo ""

# Activate virtual environment and start server
source venv/bin/activate

# Start in background
nohup uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload > server.log 2>&1 &

# Wait a moment for startup
sleep 3

# Check if started successfully
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    IP=$(hostname -I | awk '{print $1}')
    PID=$(lsof -t -i:8080)
    
    echo "=========================================="
    echo "✅ Server Started Successfully!"
    echo "=========================================="
    echo ""
    echo "📊 Server Info:"
    echo "  Process ID: $PID"
    echo "  Port: 8080"
    echo "  Log file: server.log"
    echo ""
    echo "🌐 Access URLs:"
    echo "  Computer: http://localhost:8080"
    echo "  Phone:    http://$IP:8080"
    echo ""
    echo "🎯 Interview Context:"
    echo "  Resume: Victor Niga (Loaded ✅)"
    echo "  Job: mindit.io Data Engineer (Loaded ✅)"
    echo ""
    echo "=========================================="
    echo "📝 To stop server: ./stop_server.sh"
    echo "📋 View logs: tail -f server.log"
    echo "=========================================="
    echo ""
else
    echo "❌ Failed to start server"
    echo "Check server.log for errors:"
    echo "  tail -20 server.log"
    echo ""
    exit 1
fi


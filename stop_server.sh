#!/bin/bash

# Stop the AI Interview Assistant Server

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "⏹️  Stopping AI Interview Assistant"
echo "=========================================="
echo ""

# Check if server is running
if ! lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "ℹ️  Server is not running on port 8080"
    echo ""
    exit 0
fi

# Get process ID
PID=$(lsof -t -i:8080)

echo "Found server process: $PID"
echo "Stopping server..."
echo ""

# Kill the process
kill $PID 2>/dev/null

# Wait for it to stop
sleep 2

# Verify it stopped
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  Server didn't stop gracefully, forcing..."
    kill -9 $PID 2>/dev/null
    sleep 1
fi

# Final check
if ! lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "=========================================="
    echo "✅ Server Stopped Successfully!"
    echo "=========================================="
    echo ""
    echo "📝 To start again: ./start_server.sh"
    echo ""
else
    echo "❌ Failed to stop server"
    echo "Try manually: kill -9 $PID"
    echo ""
    exit 1
fi


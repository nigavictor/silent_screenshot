#!/bin/bash

# Stop ALL AI Interview Assistant Services
# Stops: HTTP server, HTTPS server, ngrok, background tasks

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "🛑 Stopping ALL Services"
echo "=========================================="
echo ""

STOPPED=0

# Stop ngrok
if [ -f ".ngrok.pid" ]; then
    NGROK_PID=$(cat .ngrok.pid)
    if ps -p $NGROK_PID > /dev/null 2>&1; then
        echo "Stopping ngrok (PID: $NGROK_PID)..."
        kill $NGROK_PID 2>/dev/null
        sleep 1
        rm .ngrok.pid
        echo "✅ ngrok stopped"
        STOPPED=$((STOPPED + 1))
    else
        rm .ngrok.pid
        echo "ℹ️  ngrok PID file found but process not running"
    fi
elif pgrep -f "ngrok http" > /dev/null; then
    echo "Stopping ngrok..."
    pkill -f "ngrok http"
    sleep 1
    echo "✅ ngrok stopped"
    STOPPED=$((STOPPED + 1))
else
    echo "ℹ️  ngrok was not running"
fi

echo ""

# Stop HTTP server (port 8080)
if [ -f ".server.pid" ]; then
    SERVER_PID=$(cat .server.pid)
    if ps -p $SERVER_PID > /dev/null 2>&1; then
        echo "Stopping HTTP server (PID: $SERVER_PID)..."
        kill $SERVER_PID 2>/dev/null
        sleep 2
        
        # Force kill if still running
        if ps -p $SERVER_PID > /dev/null 2>&1; then
            kill -9 $SERVER_PID 2>/dev/null
        fi
        
        rm .server.pid
        echo "✅ HTTP server stopped"
        STOPPED=$((STOPPED + 1))
    else
        rm .server.pid
        echo "ℹ️  Server PID file found but process not running"
    fi
elif lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    PID=$(lsof -t -i:8080)
    echo "Stopping HTTP server (port 8080, PID: $PID)..."
    kill $PID 2>/dev/null
    sleep 2
    
    # Force kill if still running
    if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
        kill -9 $PID 2>/dev/null
    fi
    
    echo "✅ HTTP server stopped"
    STOPPED=$((STOPPED + 1))
else
    echo "ℹ️  HTTP server was not running"
fi

echo ""

# Stop HTTPS server (port 8443)
if lsof -Pi :8443 -sTCP:LISTEN -t >/dev/null 2>&1; then
    PID=$(lsof -t -i:8443)
    echo "Stopping HTTPS server (port 8443, PID: $PID)..."
    kill $PID 2>/dev/null
    sleep 2
    
    # Force kill if still running
    if lsof -Pi :8443 -sTCP:LISTEN -t >/dev/null 2>&1; then
        kill -9 $PID 2>/dev/null
    fi
    
    echo "✅ HTTPS server stopped"
    STOPPED=$((STOPPED + 1))
else
    echo "ℹ️  HTTPS server was not running"
fi

echo ""

# Stop background screenshot task
if pgrep -f "background_screenshot_task" > /dev/null; then
    PID=$(pgrep -f "background_screenshot_task")
    echo "Stopping background screenshot task (PID: $PID)..."
    kill $PID 2>/dev/null
    sleep 1
    echo "✅ Background screenshot task stopped"
    STOPPED=$((STOPPED + 1))
else
    echo "ℹ️  Background screenshot task was not running"
fi

echo ""

# Stop silent_snap if running
if pgrep -f "silent_snap" > /dev/null; then
    PID=$(pgrep -f "silent_snap")
    echo "Stopping silent_snap (PID: $PID)..."
    kill $PID 2>/dev/null
    sleep 1
    echo "✅ silent_snap stopped"
    STOPPED=$((STOPPED + 1))
else
    echo "ℹ️  silent_snap was not running"
fi

echo ""

# Check for any remaining uvicorn processes
if pgrep -f "uvicorn" > /dev/null; then
    echo "⚠️  Found remaining uvicorn processes, cleaning up..."
    pkill -f "uvicorn"
    sleep 1
    echo "✅ Remaining processes stopped"
    STOPPED=$((STOPPED + 1))
fi

# Clean up any stale PID files
rm -f .server.pid .ngrok.pid 2>/dev/null

echo ""
echo "=========================================="

if [ $STOPPED -gt 0 ]; then
    echo "✅ All Services Stopped ($STOPPED processes)"
else
    echo "ℹ️  No Services Were Running"
fi

echo "=========================================="
echo ""
echo "📝 To start again:"
echo "  ./start.sh"
echo ""
echo "📊 To check status:"
echo "  ./status.sh"
echo ""
echo "✅ All background processes terminated."
echo ""


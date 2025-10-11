#!/bin/bash

# Start AI Interview Assistant with ALL Services (Daemonized)
# - Local HTTP server (port 8080)
# - ngrok tunnel (for phone access with audio)
# All services run in background, terminal can be closed

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "🚀 Starting AI Interview Assistant"
echo "=========================================="
echo ""

# Check if ngrok is installed
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok is not installed"
    echo ""
    echo "Install with:"
    echo "  sudo snap install ngrok"
    echo "Or:"
    echo "  wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz"
    echo "  tar xvzf ngrok-v3-stable-linux-amd64.tgz"
    echo "  sudo mv ngrok /usr/local/bin/"
    echo ""
    echo "Then sign up at: https://dashboard.ngrok.com/signup"
    echo "And run: ngrok config add-authtoken YOUR_TOKEN"
    echo ""
    exit 1
fi

echo "✅ ngrok is installed"
echo ""

# Check if local server is running
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "✅ Local server already running on port 8080"
else
    echo "🚀 Starting local server (daemon mode)..."
    source venv/bin/activate
    nohup uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload > server.log 2>&1 &
    SERVER_PID=$!
    echo $SERVER_PID > .server.pid
    disown $SERVER_PID
    echo "Server started (PID: $SERVER_PID)"
    sleep 3
    
    if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
        echo "✅ Local server started"
    else
        echo "❌ Failed to start local server"
        echo "Check server.log for errors"
        exit 1
    fi
fi

echo ""

# Check if ngrok is already running
if pgrep -f "ngrok http" > /dev/null; then
    echo "✅ ngrok already running"
    echo ""
    PID=$(pgrep -f "ngrok http")
    echo "Process ID: $PID"
    echo ""
    
    # Try to get URL
    NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | grep -o '"public_url":"https://[^"]*' | cut -d'"' -f4 | head -1)
    
    if [ ! -z "$NGROK_URL" ]; then
        echo "📱 ngrok URL: $NGROK_URL"
    else
        echo "Visit: http://localhost:4040 (ngrok dashboard)"
    fi
    echo ""
else
    echo "🌐 Starting ngrok tunnel (daemon mode)..."
    echo ""
    
    # Start ngrok in background (detached from terminal)
    nohup ngrok http 8080 --log=stdout > ngrok.log 2>&1 &
    NGROK_PID=$!
    echo $NGROK_PID > .ngrok.pid
    disown $NGROK_PID
    
    echo "ngrok started (PID: $NGROK_PID)"
    
    # Wait for ngrok to start
    sleep 3
    
    # Get the ngrok URL
    NGROK_URL=""
    for i in {1..10}; do
        NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | grep -o '"public_url":"https://[^"]*' | cut -d'"' -f4 | head -1)
        if [ ! -z "$NGROK_URL" ]; then
            break
        fi
        sleep 1
    done
    
    if [ -z "$NGROK_URL" ]; then
        echo "⚠️  Could not get ngrok URL automatically"
        echo ""
        echo "Check manually at: http://localhost:4040"
        echo "Or check: cat ngrok.log"
        echo ""
        NGROK_URL="(Check http://localhost:4040 for URL)"
    fi
fi

IP=$(hostname -I | awk '{print $1}')

echo ""
echo "=========================================="
echo "✅ AI Interview Assistant Running!"
echo "=========================================="
echo ""
echo "📱 ACCESS URLS:"
echo ""
echo "🖥️  On This Computer:"
echo "   http://localhost:8080"
echo ""
echo "📱 On Your Phone (FULL audio features!):"
echo "   $NGROK_URL"
echo ""
echo "🏠 On LAN (limited features):"
echo "   http://$IP:8080"
echo ""
echo "=========================================="
echo "🎯 Features Available:"
echo "  ✅ Screenshot Analysis"
echo "  ✅ Voice Recognition (phone only)"
echo "  ✅ Tab Audio Capture (phone only)"
echo "  ✅ Quick Actions"
echo "  ✅ Conversation History"
echo "  ✅ Search & Filter"
echo "  ✅ Follow-up Questions"
echo ""
echo "=========================================="
echo "📊 Management:"
echo ""
echo "  Status:  ./status.sh"
echo "  Stop:    ./stop.sh"
echo ""
echo "  ngrok dashboard: http://localhost:4040"
echo "  Server logs:     tail -f server.log"
echo "  ngrok logs:      tail -f ngrok.log"
echo ""
echo "=========================================="
echo ""
echo "💡 Tip: Bookmark the ngrok URL on your phone!"
echo ""
echo "=========================================="
echo "✅ Services Running in Background"
echo "=========================================="
echo ""
echo "🎊 You can now CLOSE THIS TERMINAL safely!"
echo "    Services will continue running."
echo ""
echo "🛑 To stop later, run: ./stop.sh"
echo ""


#!/bin/bash

# Check status of AI Interview Assistant

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "📊 AI Interview Assistant Status"
echo "=========================================="
echo ""

# Check local server
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    SERVER_PID=$(lsof -t -i:8080)
    echo "✅ Local Server: RUNNING"
    echo "   Process ID: $SERVER_PID"
    echo "   Port: 8080"
    echo "   URL: http://localhost:8080"
else
    echo "❌ Local Server: NOT RUNNING"
fi

echo ""

# Check ngrok
if pgrep -f "ngrok http" > /dev/null; then
    NGROK_PID=$(pgrep -f "ngrok http")
    echo "✅ ngrok: RUNNING"
    echo "   Process ID: $NGROK_PID"
    
    # Try to get ngrok URL
    NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | grep -o '"public_url":"https://[^"]*' | cut -d'"' -f4 | head -1)
    
    if [ ! -z "$NGROK_URL" ]; then
        echo "   Public URL: $NGROK_URL"
        echo ""
        echo "📱 Access from phone:"
        echo "   $NGROK_URL"
    else
        echo "   Dashboard: http://localhost:4040"
        echo "   (Check dashboard for URL)"
    fi
else
    echo "❌ ngrok: NOT RUNNING"
fi

echo ""

# Check context
if [ -f "interview_context.json" ]; then
    echo "✅ Interview Context: LOADED"
    
    if command -v jq &> /dev/null; then
        RESUME_LEN=$(jq -r '.resume | length' interview_context.json 2>/dev/null || echo "0")
        JD_LEN=$(jq -r '.job_description | length' interview_context.json 2>/dev/null || echo "0")
        
        if [ "$RESUME_LEN" -gt 100 ]; then
            echo "   ✅ Resume: Loaded ($RESUME_LEN chars)"
        else
            echo "   ⚠️  Resume: Empty or short"
        fi
        
        if [ "$JD_LEN" -gt 100 ]; then
            echo "   ✅ Job Description: Loaded ($JD_LEN chars)"
        else
            echo "   ⚠️  Job Description: Empty or short"
        fi
    else
        echo "   ✅ File exists"
    fi
else
    echo "⚠️  Interview Context: NOT FOUND"
    echo "   Run: ./setup_context.sh"
fi

echo ""

# Check history
if [ -f "history.jsonl" ]; then
    HISTORY_COUNT=$(wc -l < history.jsonl)
    echo "✅ History: $HISTORY_COUNT entries"
else
    echo "ℹ️  History: No entries yet"
fi

echo ""
echo "=========================================="
echo "📋 Commands:"
echo "  Start:  ./start.sh"
echo "  Stop:   ./stop.sh"
echo "  Status: ./status.sh"
echo "=========================================="
echo ""


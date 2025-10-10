#!/bin/bash

# Check AI Interview Assistant Server Status

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "📊 AI Interview Assistant - Server Status"
echo "=========================================="
echo ""

# Check if server is running
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    PID=$(lsof -t -i:8080)
    IP=$(hostname -I | awk '{print $1}')
    
    echo "✅ Server is RUNNING"
    echo ""
    echo "📊 Details:"
    echo "  Process ID: $PID"
    echo "  Port: 8080"
    echo "  Uptime: $(ps -p $PID -o etime= | xargs)"
    echo "  Memory: $(ps -p $PID -o rss= | awk '{printf "%.1f MB", $1/1024}')"
    echo ""
    echo "🌐 Access URLs:"
    echo "  Computer: http://localhost:8080"
    echo "  Phone:    http://$IP:8080"
    echo ""
    echo "🎯 Context Status:"
    if [ -f "interview_context.json" ]; then
        echo "  ✅ interview_context.json exists"
        RESUME_LEN=$(jq -r '.resume | length' interview_context.json 2>/dev/null || echo "0")
        JD_LEN=$(jq -r '.job_description | length' interview_context.json 2>/dev/null || echo "0")
        if [ "$RESUME_LEN" -gt 100 ]; then
            echo "  ✅ Resume loaded ($RESUME_LEN chars)"
        else
            echo "  ⚠️  Resume empty or short"
        fi
        if [ "$JD_LEN" -gt 100 ]; then
            echo "  ✅ Job description loaded ($JD_LEN chars)"
        else
            echo "  ⚠️  Job description empty or short"
        fi
    else
        echo "  ⚠️  No context file found"
    fi
    echo ""
    echo "📋 Commands:"
    echo "  Stop:       ./stop_server.sh"
    echo "  View logs:  tail -f server.log"
    echo "  Restart:    ./stop_server.sh && ./start_server.sh"
    echo ""
else
    echo "❌ Server is NOT running"
    echo ""
    echo "📝 To start: ./start_server.sh"
    echo ""
fi

echo "=========================================="


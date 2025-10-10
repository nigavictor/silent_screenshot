#!/bin/bash

# Mobile Setup Script for Interview Assistant
# This script helps you quickly set up for mobile access

echo "=========================================="
echo "📱 Mobile Interview Assistant Setup"
echo "=========================================="
echo ""

# Get IP address
echo "🔍 Finding your computer's IP address..."
IP=$(hostname -I | awk '{print $1}')

if [ -z "$IP" ]; then
    echo "❌ Could not determine IP address"
    echo "Please run: hostname -I"
    exit 1
fi

echo "✅ Your IP address: $IP"
echo ""

# Check if port 8080 is available
echo "🔍 Checking if port 8080 is available..."
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  Port 8080 is already in use"
    echo "The server might already be running, or another app is using the port"
    echo ""
    read -p "Do you want to kill the process and restart? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Killing process on port 8080..."
        kill -9 $(lsof -t -i:8080) 2>/dev/null
        echo "✅ Process killed"
    fi
else
    echo "✅ Port 8080 is available"
fi
echo ""

# Check firewall
echo "🔍 Checking firewall status..."
if command -v ufw &> /dev/null; then
    UFW_STATUS=$(sudo ufw status | grep "8080" | grep "ALLOW")
    if [ -z "$UFW_STATUS" ]; then
        echo "⚠️  Firewall might block port 8080"
        read -p "Do you want to allow port 8080 in firewall? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            sudo ufw allow 8080
            echo "✅ Firewall rule added"
        fi
    else
        echo "✅ Firewall allows port 8080"
    fi
else
    echo "ℹ️  UFW firewall not found (may not be needed)"
fi
echo ""

# Check if venv exists
echo "🔍 Checking virtual environment..."
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found"
    echo "Please run: python3 -m venv venv"
    exit 1
fi
echo "✅ Virtual environment found"
echo ""

# Display connection info
echo "=========================================="
echo "📱 MOBILE CONNECTION INFO"
echo "=========================================="
echo ""
echo "1️⃣  On your PHONE:"
echo "   - Connect to the SAME WiFi network as this computer"
echo "   - Open a web browser"
echo "   - Go to: http://$IP:8080"
echo ""
echo "2️⃣  Or scan this QR code (if you have a QR generator):"
echo "   URL: http://$IP:8080"
echo ""
echo "=========================================="
echo ""

# Ask if user wants to start server
read -p "Start the server now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Starting FastAPI server..."
    echo "=========================================="
    echo "Access from your phone at: http://$IP:8080"
    echo "Press Ctrl+C to stop the server"
    echo "=========================================="
    echo ""
    
    # Activate venv and start server
    source venv/bin/activate
    uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload
else
    echo ""
    echo "ℹ️  To start the server later, run:"
    echo "   source venv/bin/activate"
    echo "   uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload"
    echo ""
    echo "📱 Then access from phone at: http://$IP:8080"
    echo ""
fi


#!/bin/bash

# Setup HTTPS with Self-Signed Certificate
# This enables microphone/audio access from phone over LAN

echo "=========================================="
echo "🔒 HTTPS Setup for Mobile Audio Access"
echo "=========================================="
echo ""

CERT_DIR="/home/hduser/projects/silent_screenshot/ssl"
CERT_FILE="$CERT_DIR/cert.pem"
KEY_FILE="$CERT_DIR/key.pem"

# Create SSL directory
mkdir -p "$CERT_DIR"

# Check if certificates already exist
if [ -f "$CERT_FILE" ] && [ -f "$KEY_FILE" ]; then
    echo "⚠️  SSL certificates already exist"
    echo "Location: $CERT_DIR"
    echo ""
    read -p "Regenerate certificates? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Using existing certificates"
        echo ""
        IP=$(hostname -I | awk '{print $1}')
        echo "✅ HTTPS will be available at:"
        echo "   https://$IP:8443"
        echo ""
        exit 0
    fi
fi

# Get IP address
IP=$(hostname -I | awk '{print $1}')

echo "📋 Generating SSL certificate..."
echo "IP Address: $IP"
echo ""

# Generate self-signed certificate
openssl req -x509 -newkey rsa:4096 -nodes \
    -keyout "$KEY_FILE" \
    -out "$CERT_FILE" \
    -days 365 \
    -subj "/C=KE/ST=Kisumu/L=Kisumu/O=Interview Assistant/CN=$IP" \
    -addext "subjectAltName=IP:$IP,DNS:localhost" \
    2>/dev/null

if [ $? -eq 0 ]; then
    echo "✅ SSL Certificate generated successfully!"
    echo ""
    echo "=========================================="
    echo "📋 Certificate Details:"
    echo "=========================================="
    echo "Certificate: $CERT_FILE"
    echo "Private Key: $KEY_FILE"
    echo "Valid for: 365 days"
    echo "IP Address: $IP"
    echo ""
    echo "=========================================="
    echo "📱 MOBILE SETUP INSTRUCTIONS:"
    echo "=========================================="
    echo ""
    echo "To use audio/mic features on phone, you MUST trust the certificate:"
    echo ""
    echo "🤖 ANDROID (Chrome):"
    echo "1. On phone, open: https://$IP:8443"
    echo "2. You'll see 'Your connection is not private'"
    echo "3. Click 'Advanced'"
    echo "4. Click 'Proceed to $IP (unsafe)'"
    echo "5. Bookmark the page!"
    echo "6. Now audio/mic features will work! ✅"
    echo ""
    echo "🍎 iOS (Safari):"
    echo "1. On phone, open: https://$IP:8443"
    echo "2. Tap 'Show Details'"
    echo "3. Tap 'visit this website'"
    echo "4. Confirm"
    echo "5. Now audio/mic features will work! ✅"
    echo ""
    echo "=========================================="
    echo "🚀 START SERVER WITH HTTPS:"
    echo "=========================================="
    echo ""
    echo "Run: ./start_server_https.sh"
    echo ""
    echo "Then access:"
    echo "  Computer: https://localhost:8443"
    echo "  Phone:    https://$IP:8443"
    echo ""
    echo "=========================================="
    echo ""
else
    echo "❌ Failed to generate certificate"
    echo ""
    echo "Make sure openssl is installed:"
    echo "  sudo apt-get install openssl"
    echo ""
    exit 1
fi


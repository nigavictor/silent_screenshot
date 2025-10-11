# 🔒 HTTPS Setup - Manual Instructions

## 🎯 Goal

Enable audio features on your phone by setting up HTTPS (secure connection).

---

## 📝 **Run These Commands**

### **Step 1: Create SSL Directory**

```bash
cd /home/hduser/projects/silent_screenshot
mkdir -p ssl
```

### **Step 2: Generate SSL Certificate**

```bash
# Get your IP address (note this down)
IP=$(hostname -I | awk '{print $1}')
echo "Your IP: $IP"

# Generate self-signed certificate
openssl req -x509 -newkey rsa:4096 -nodes \
    -keyout ssl/key.pem \
    -out ssl/cert.pem \
    -days 365 \
    -subj "/C=KE/ST=Kisumu/L=Kisumu/O=Interview/CN=$IP" \
    -addext "subjectAltName=IP:$IP,DNS:localhost"
```

### **Step 3: Verify Certificates Created**

```bash
ls -lh ssl/
```

Should show:
```
cert.pem  (certificate file)
key.pem   (private key file)
```

### **Step 4: Start HTTPS Server**

```bash
source venv/bin/activate

uvicorn ai_viewer:app \
    --host 0.0.0.0 \
    --port 8443 \
    --ssl-keyfile=ssl/key.pem \
    --ssl-certfile=ssl/cert.pem \
    --reload
```

Or use the script:
```bash
./start_server_https.sh
```

---

## 📱 **Access from Phone**

### **Get Your IP Address:**

On PC, run:
```bash
hostname -I | awk '{print $1}'
```

Example output: `192.168.1.181`

### **On Your Phone:**

**Open browser and go to:**
```
https://192.168.1.181:8443
```
(Replace with your actual IP)

### **Trust the Certificate:**

**Android Chrome:**
1. See: "Your connection is not private"
2. Tap "Advanced"
3. Tap "Proceed to 192.168.1.181 (unsafe)"
4. ✅ Page loads!

**iOS Safari:**
1. See security warning
2. Tap "Show Details"  
3. Tap "visit this website"
4. Tap "Visit Website" to confirm
5. ✅ Page loads!

---

## ✅ **What This Enables**

**On Phone with HTTPS:**
- ✅ Tab audio capture (if joining interview on phone)
- ✅ Voice recognition (your mic)
- ✅ Screenshot viewing
- ✅ Typing questions
- ✅ Quick Actions
- ✅ All features work!

**Without HTTPS (HTTP only):**
- ✅ Screenshot ✅
- ✅ Typing ✅
- ✅ Quick Actions ✅
- ❌ Tab audio capture ❌
- ❌ Voice recognition ❌

---

## 🎯 **Interview Scenarios**

### **Scenario 1: Browser Interview, No Screen Share**
```
Best: PC with http://localhost:8080
Use: Tab audio capture on PC
Phone: Not needed
```

### **Scenario 2: Browser Interview, Screen Share Required**
```
Option A: Share specific window (hide AI app)
Option B: Use phone with https://IP:8443

If using phone:
- Phone has ALL features with HTTPS ✅
- Tab audio capture available
- Typing always works
```

### **Scenario 3: Desktop App Interview (Zoom Desktop)**
```
PC: Zoom Desktop (screen sharing)
Phone: https://IP:8443 (HTTPS)

On phone:
- Typing questions (primary method)
- Screenshot viewing (if auto-capture enabled)
- Quick Actions
```

---

## 🧪 **Test Procedure**

### **After Setting Up HTTPS:**

**1. Test Basic Access:**
```
Phone → https://YOUR_IP:8443
Should load main page ✅
```

**2. Test Typing:**
```
Type question in box
Should get answer ✅
```

**3. Test Tab Audio (If Available):**
```
Open YouTube on phone
Switch to AI app tab
Click 🎧
Select YouTube tab
Check "Share audio"
Should work! ✅
```

---

## ⚠️ **Important Notes**

### **Certificate Warnings are Normal:**
- Self-signed certificates trigger warnings
- This is expected and safe (it's your own computer)
- Click through the warning once
- Browser remembers for that session

### **Port Numbers:**
- HTTP: Port 8080
- HTTPS: Port 8443
- Both can run simultaneously!

### **Firewall:**
If phone can't connect, allow port:
```bash
sudo ufw allow 8443
```

---

## 🔧 **Troubleshooting**

### **Certificate Generation Fails:**
```bash
# Install openssl if missing
sudo apt-get install openssl

# Try again
./setup_https.sh
```

### **Server Won't Start:**
```bash
# Check if port is in use
lsof -i :8443

# Kill if needed
pkill -f "uvicorn.*8443"

# Try again
./start_server_https.sh
```

### **Phone Shows "Can't Connect":**
```bash
# Check server is running
lsof -i :8443

# Check firewall
sudo ufw allow 8443

# Check same WiFi network
# Phone and PC must be on same WiFi!
```

### **Still See "Not Secure" Block:**
```
# Make sure you're using HTTPS (not HTTP)
Use: https://192.168.1.181:8443 ✅
Not: http://192.168.1.181:8080 ❌
```

---

## 🎊 **Summary**

**To enable audio on phone:**
1. Generate SSL certificate (`./setup_https.sh`)
2. Start HTTPS server (`./start_server_https.sh`)
3. Access from phone: `https://YOUR_IP:8443`
4. Trust certificate (one click)
5. All features work! ✅

**This solves the screen sharing problem:**
- PC for screen sharing
- Phone for AI assistance
- Full audio features on phone with HTTPS
- Professional, seamless workflow

---

## 🚀 **Quick Start**

```bash
# On PC terminal:
cd /home/hduser/projects/silent_screenshot

# Generate certificate (one time)
./setup_https.sh

# Start HTTPS server
./start_server_https.sh

# Note your IP (shows in output)

# On phone:
# Open: https://YOUR_IP:8443
# Trust certificate
# Test it works!
```

---

**With HTTPS, your phone has FULL feature access including tab audio capture!** 🎯✨

**Run the setup commands above and test on your phone!** 📱



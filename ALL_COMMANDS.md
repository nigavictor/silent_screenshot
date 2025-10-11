# 📋 All Commands - Complete Reference

## 🚀 **Server Management**

### **⭐ UNIVERSAL COMMANDS (Use These!):**
```bash
./start_with_ngrok.sh      # Start server + ngrok (phone gets audio!)
./status_with_ngrok.sh     # Check status & get all URLs
./stop_all.sh              # Stop EVERYTHING (all servers, ngrok, tasks)
```

### **Specific Stop Commands:**
```bash
./stop_all.sh              # Stops everything (recommended!)
./stop_with_ngrok.sh       # Stop server + ngrok only
./stop_server.sh           # Stop HTTP server only
```

### **Alternative (PC Only or LAN):**
```bash
./start_server.sh          # Start server (HTTP only)
./server_status.sh         # Check server status
./stop_server.sh           # Stop server
```

### **HTTPS (Self-Signed Certificate):**
```bash
./setup_https.sh           # Generate SSL certificates
./start_server_https.sh    # Start with HTTPS (port 8443)
# Stop: pkill -f "uvicorn.*8443"
```

### **Mobile Helper:**
```bash
./mobile_setup.sh          # Interactive mobile setup script
```

---

## 🎯 **Context Management**

```bash
# Edit context files
nano my_resume.txt         # Edit your resume
nano job_description.txt   # Edit job description

# Load context into system
./setup_context.sh         # Load from files

# Verify context loaded
cat interview_context.json | jq
```

---

## 🧪 **Testing**

```bash
# Test features
python3 test_features.py   # Automated feature tests

# Check server logs
tail -f server.log         # HTTP server logs
tail -f server_https.log   # HTTPS server logs
tail -f ngrok.log          # ngrok logs

# Check ngrok dashboard
# Browser: http://localhost:4040
```

---

## 🔧 **Audio Setup (Advanced)**

```bash
# Audio loopback (for capturing system audio)
./setup_audio_loopback.sh  # Setup virtual audio

# Remove loopback
pactl unload-module module-loopback
```

---

## 📊 **System Status**

```bash
# Check what's running
lsof -i :8080              # HTTP server
lsof -i :8443              # HTTPS server
lsof -i :4040              # ngrok dashboard
ps aux | grep ngrok        # ngrok process
ps aux | grep uvicorn      # Server process

# Network info
hostname -I                # Get your IP address
ifconfig                   # Network interfaces
```

---

## 🛑 **Emergency Stop**

```bash
# Kill all services
pkill -f uvicorn           # Stop all servers
pkill -f ngrok             # Stop ngrok
pkill -f background_screenshot  # Stop auto-screenshot

# Or use the scripts
./stop_with_ngrok.sh       # Cleanest way
./stop_server.sh           # Alternative
```

---

## 📁 **File Locations**

### **Configuration:**
```
.env                       # API keys, settings
my_resume.txt             # Your resume
job_description.txt       # Job description  
interview_context.json    # Auto-generated context
```

### **Logs:**
```
server.log                # HTTP server logs
server_https.log          # HTTPS server logs
ngrok.log                 # ngrok logs
```

### **SSL (if using HTTPS):**
```
ssl/cert.pem              # SSL certificate
ssl/key.pem               # SSL private key
```

### **Data:**
```
snaps/                    # Screenshots
history.jsonl             # AI response history
```

---

## 🎨 **All Available Scripts**

### **Server Management:**
- `start_with_ngrok.sh` ⭐ - **RECOMMENDED** (full features)
- `stop_with_ngrok.sh` - Stop everything
- `status_with_ngrok.sh` - Check status + URLs
- `start_server.sh` - Start HTTP only
- `stop_server.sh` - Stop HTTP server
- `server_status.sh` - HTTP server status
- `start_server_https.sh` - Start with self-signed SSL
- `mobile_setup.sh` - Interactive mobile helper

### **Setup:**
- `setup_context.sh` - Load resume/JD
- `setup_https.sh` - Generate SSL certificates
- `setup_audio_loopback.sh` - Audio routing (advanced)

### **Testing:**
- `test_features.py` - Feature tests
- Static files: `mic_test.html`, `test_voice.html`

---

## 📚 **All Documentation Files**

### **Getting Started:**
- `README.md` - Main overview
- `INTERVIEW_QUICK_START.md` ⭐ - **ONE PAGE REFERENCE**
- `FINAL_SETUP_SUMMARY.md` - Production ready guide

### **Features:**
- `TAB_AUDIO_CAPTURE_GUIDE.md` - Tab capture complete
- `CONTINUOUS_MODE_GUIDE.md` - Continuous mode explained
- `COMPLETE_FEATURE_GUIDE.md` - All features
- `NGROK_SETUP_GUIDE.md` ⭐ - **ngrok setup**

### **Context:**
- `CONTEXT_MANAGEMENT.md` - Resume/JD management
- `VOICE_INTERVIEW_GUIDE.md` - Voice features

### **Mobile:**
- `MOBILE_GUIDE.md` - Mobile setup
- `PHONE_AUDIO_SOLUTION.md` - Phone audio solutions
- `MOBILE_OPTIMIZATIONS.md` - Technical details
- `MOBILE_QUICK_REF.md` - Quick reference

### **Interview Prep:**
- `INTERVIEW_CHECKLIST.md` - Day-of checklist
- `INTERVIEW_MODE.md` - Interview features
- `FINAL_INTERVIEW_SETUP.md` - Ready guide

### **Technical:**
- `AUDIO_SOLUTIONS.md` - Echo cancellation explained
- `HTTPS_MANUAL_SETUP.md` - Manual HTTPS
- `TEST_TAB_CAPTURE.md` - Testing guide
- `UI_GUIDE.md` - UI layout guide
- `README_IMPROVEMENTS.md` - What we built

---

## ⚡ **Most Used Commands**

### **Daily Interview Use:**
```bash
# Start everything
./start_with_ngrok.sh

# Check status & URLs
./status_with_ngrok.sh

# Stop when done
./stop_with_ngrok.sh
```

### **Update Context:**
```bash
nano my_resume.txt
nano job_description.txt
./setup_context.sh
```

### **Quick Status Check:**
```bash
./status_with_ngrok.sh     # Full info + ngrok URL
```

---

## 🎯 **Interview Day Checklist**

```bash
# 15 minutes before interview
./start_with_ngrok.sh

# Note ngrok URL (shown in output)
# Open on phone
# Test one question
# You're ready! ✅

# After interview
./stop_with_ngrok.sh
```

---

## 📱 **Phone Access (Two Methods)**

### **Method 1: ngrok (RECOMMENDED - Full Features)**
```bash
./start_with_ngrok.sh
# Use ngrok URL on phone
# ALL features work! ✅
```

### **Method 2: LAN (Limited Features)**  
```bash
./start_server.sh
# Use http://YOUR_IP:8080 on phone
# No audio features ⚠️
```

---

## 🎊 **Summary**

**One command for everything:**
```bash
./start_with_ngrok.sh
```

**You get:**
- ✅ Server running
- ✅ ngrok tunnel (HTTPS)
- ✅ Phone with full audio
- ✅ Context loaded
- ✅ Ready for interviews!

**To stop:**
```bash
./stop_with_ngrok.sh
```

---

**Keep this file bookmarked for quick command reference!** 📋✨


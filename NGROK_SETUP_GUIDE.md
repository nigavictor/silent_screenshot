# 🌐 ngrok Setup - Complete Guide

## 🎯 What is ngrok?

ngrok creates a **secure HTTPS tunnel** from the internet to your local server, enabling:
- ✅ Real HTTPS (no certificate warnings!)
- ✅ All audio features on phone (tab capture, voice)
- ✅ Access from anywhere (not just LAN)
- ✅ Professional SSL certificate
- ✅ Easy to use

**Perfect for interviews when you need to share your PC screen!**

---

## 🚀 Quick Setup (5 Minutes)

### **Step 1: Install ngrok**

**Option A: Using snap (Easiest)**
```bash
sudo snap install ngrok
```

**Option B: Manual download**
```bash
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz
tar xvzf ngrok-v3-stable-linux-amd64.tgz
sudo mv ngrok /usr/local/bin/
```

**Verify installation:**
```bash
ngrok version
```

### **Step 2: Sign Up (Free Account)**

1. Go to: https://dashboard.ngrok.com/signup
2. Sign up with email or GitHub (free!)
3. Copy your authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken

### **Step 3: Configure ngrok**

```bash
ngrok config add-authtoken YOUR_TOKEN_HERE
```

(Replace `YOUR_TOKEN_HERE` with your actual token from dashboard)

### **Step 4: Start Everything**

```bash
cd /home/hduser/projects/silent_screenshot
./start_with_ngrok.sh
```

**This will:**
- ✅ Start local server (port 8080)
- ✅ Start ngrok tunnel
- ✅ Show you the HTTPS URL
- ✅ Enable full phone access!

---

## 📱 **Using on Phone**

### **Access URL:**

When you run `./start_with_ngrok.sh`, you'll see:
```
📱 On Your Phone (with FULL audio features!):
   https://xxxx-xxxx-xxxx.ngrok-free.app
```

**On your phone:**
1. Open browser
2. Go to that ngrok URL
3. No security warnings! ✅
4. All features work! ✅

**Test features:**
- Click 🎧 (tab audio capture) - works! ✅
- Click 🎤 (voice recognition) - works! ✅
- Type questions - works! ✅
- Screenshot - works! ✅
- Everything works! 🎉

---

## 🎯 **Interview Workflow with ngrok**

### **Before Interview:**

```bash
# 1. Start services
./start_with_ngrok.sh

# 2. Note the ngrok URL shown
# Example: https://tomeka-swirly-onita.ngrok-free.dev/

# 3. On phone, open that URL
# 4. Bookmark it!
# 5. Test tab audio capture works
# 6. Ready! ✅
```

### **During Interview:**

**Scenario: Sharing PC Screen**
```
PC: Zoom Desktop (sharing screen)
Phone: ngrok URL (AI assistant with full features)

When question asked:
1. Phone: Click 🎧 (if browser tab available)
   OR type question
2. Get answer
3. Respond naturally
```

**Scenario: Not Sharing Screen**
```
PC: Zoom in browser + AI app in another tab
Use: Tab audio capture on PC (localhost:8080)
Phone: Optional backup
```

---

## 💡 **ngrok Features**

### **Dashboard:**
```
Access: http://localhost:4040

Shows:
- Active tunnel URL
- Request history
- Traffic statistics
- Replay requests (for debugging)
```

### **Free Tier Limits:**
- ✅ 1 tunnel at a time
- ✅ Random URL (changes each start)
- ✅ 40 connections/minute (plenty for interviews!)
- ✅ HTTPS included
- ⚠️ URL changes when you restart ngrok

### **Paid Tier Benefits ($8/month):**
- Custom subdomain (same URL every time)
- Multiple tunnels
- More connections
- Reserved domains

**For interviews: Free tier is perfect!** ✅

---

## 🔧 **Management Commands**

```bash
# Start server + ngrok
./start_with_ngrok.sh

# Check status (shows URLs)
./status_with_ngrok.sh

# Stop everything
./stop_with_ngrok.sh

# Restart
./stop_with_ngrok.sh && ./start_with_ngrok.sh
```

---

## 📊 **URL Overview**

| URL | Device | Protocol | Audio Features | When to Use |
|-----|--------|----------|---------------|-------------|
| `http://localhost:8080` | PC | HTTP | ✅ All work | PC interviews |
| `http://192.168.1.181:8080` | Phone | HTTP | ❌ Blocked | LAN only (no audio) |
| `https://xxx.ngrok-free.app` | **Phone** | **HTTPS** | ✅ **All work** | **Best for phone!** |

---

## 🎊 **Why This is Perfect**

### **Solves All Problems:**

1. ✅ **Phone audio features** - ngrok provides HTTPS
2. ✅ **No certificate warnings** - Real SSL certificate
3. ✅ **Screen sharing scenario** - Phone has full access
4. ✅ **Easy to use** - One command to start
5. ✅ **Reliable** - Industry-standard tool
6. ✅ **Free** - No cost for interviews

### **Professional Quality:**

- Used by developers worldwide
- Trusted SSL certificates
- Fast and reliable
- Great for demos and testing
- Perfect for your use case!

---

## 🐛 **Troubleshooting**

### **"ngrok not found"**
```bash
# Install ngrok
sudo snap install ngrok

# Or download manually (see Step 1 above)
```

### **"Please sign up"**
```bash
# Sign up at: https://dashboard.ngrok.com/signup
# Get authtoken
# Run: ngrok config add-authtoken YOUR_TOKEN
```

### **"Tunnel connection failed"**
```bash
# Check local server is running
./status_with_ngrok.sh

# Restart
./stop_with_ngrok.sh
./start_with_ngrok.sh
```

### **"URL changes every restart"**
```
This is normal for free tier
Bookmark new URL on phone each time
Or upgrade to paid for fixed URL
```

---

## 🎯 **Best Practices**

### **For Interviews:**

1. **Start early** - Run `./start_with_ngrok.sh` 15 min before
2. **Test on phone** - Verify URL works
3. **Bookmark** - Save ngrok URL on phone
4. **Keep running** - Don't restart during interview
5. **Monitor** - Check `http://localhost:4040` if issues

### **Security:**

- ✅ ngrok URLs are random/hard to guess
- ✅ Only you know the URL
- ✅ Tunnel closes when you stop ngrok
- ✅ No data stored by ngrok (just tunneling)
- ✅ Safe for interview use

---

## 📱 **Phone Features (via ngrok)**

**What Works with ngrok HTTPS:**
- ✅ Tab audio capture (🎧) - Continuous mode!
- ✅ Voice recognition (🎤) - Your mic
- ✅ Screenshot viewing
- ✅ Typing questions
- ✅ Quick Actions
- ✅ History search
- ✅ Copy to clipboard
- ✅ ALL features! 🎉

---

## 🎊 **Summary**

### **Setup (One Time):**
```bash
# Install ngrok
sudo snap install ngrok

# Sign up and get authtoken
# Configure: ngrok config add-authtoken TOKEN

# Done! ✅
```

### **Each Interview:**
```bash
# Start
./start_with_ngrok.sh

# Note the ngrok URL
# Open on phone
# Use during interview!

# Stop after
./stop_with_ngrok.sh
```

---

## 🚀 **You're Ready!**

**With ngrok:**
- ✅ Phone has FULL audio features
- ✅ Works when sharing PC screen
- ✅ Professional HTTPS
- ✅ No certificate warnings
- ✅ Easy to manage (one command)

**Test it on your phone RIGHT NOW:**
- Open: https://tomeka-swirly-onita.ngrok-free.dev/
- Try tab audio capture (🎧)
- Try typing questions
- All features should work! ✅

---

**ngrok is the perfect solution for phone access with full audio capabilities!** 🎯✨

See also: `PHONE_AUDIO_SOLUTION.md` for complete phone setup details.


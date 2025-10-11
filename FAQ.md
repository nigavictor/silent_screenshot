# ❓ FAQ - Frequently Asked Questions

## 🔄 **Can I Close My Terminal?**

### **✅ YES! Services run in background!**

**How it works:**
```bash
./start_with_ngrok.sh
# Services start with nohup + disown
# Detached from terminal
# You can close terminal immediately! ✅
```

**What happens:**
- Server runs in background
- ngrok runs in background
- Logs saved to files
- PID tracked in .server.pid and .ngrok.pid
- Terminal closure doesn't affect services

**To stop later:**
```bash
# Open new terminal
./stop_all.sh
```

**See:** `BACKGROUND_SERVICES_GUIDE.md` for details

---

## 🌐 **What If My IP Changes?**

### **Depends on method:**

**ngrok (RECOMMENDED):**
```
✅ NO reconfiguration needed!
ngrok tunnels to localhost (not IP)
Works regardless of LAN IP changes
```

**HTTP (LAN):**
```
✅ NO reconfiguration needed!
Server binds to 0.0.0.0 (all interfaces)
Just use new IP: hostname -I
Scripts auto-detect current IP
```

**HTTPS (Self-Signed):**
```
⚠️ Certificate needs regeneration
Run: ./setup_https.sh (30 seconds)
Certificate is IP-specific
```

**Summary:**
- **Best:** Use ngrok - IP-independent ✅
- **OK:** Use HTTP - auto-adapts ✅
- **Avoid:** HTTPS self-signed - needs regen ⚠️

---

## 📱 **How Do I Use on Phone?**

### **Full Features (Audio Works):**
```bash
./start_with_ngrok.sh
# Use ngrok URL on phone
# https://xxxx.ngrok-free.app
# ALL features work! ✅
```

### **Limited Features (No Audio):**
```bash
./start_server.sh
# Use LAN IP on phone
# http://192.168.1.181:8080
# Screenshot, typing work
# Audio blocked (no HTTPS)
```

---

## 🎧 **Tab Audio Capture Not Working?**

**Checklist:**
- [ ] Using browser for interview (not desktop app)?
- [ ] Clicked 🎧 button?
- [ ] Selected correct tab?
- [ ] ✅ Checked "Share audio" checkbox?
- [ ] Tab actually has audio playing?
- [ ] Using Chrome or Edge (not Firefox)?

**On phone:**
- [ ] Using ngrok HTTPS URL?
- [ ] Not using LAN HTTP URL?

---

## 🎯 **Context Not Loading?**

**Check files exist:**
```bash
ls -lh my_resume.txt job_description.txt
```

**Reload context:**
```bash
./setup_context.sh
```

**Verify loaded:**
```bash
cat interview_context.json | jq
```

**In app:**
- Click 🎯 button
- Should show Victor's resume + job description
- Button should be GREEN if loaded

---

## 🔄 **Services Already Running?**

**Scripts handle this automatically:**
```bash
./start_with_ngrok.sh
# If already running:
# - Asks if you want to restart
# - Or keeps existing and shows URLs
```

**Manual check:**
```bash
./status_with_ngrok.sh
# Shows what's running
```

**Force restart:**
```bash
./stop_all.sh
./start_with_ngrok.sh
```

---

## 📸 **Screenshot Not Working?**

**Check:**
- X11 running (not Wayland)
- mss library installed
- Permissions OK

**Test:**
```bash
python3 -c "from mss import mss; mss().shot()"
```

**In app:**
- Click 📸 button
- Should capture screen
- Wait 15-30 seconds for analysis

---

## 🎤 **Voice Recognition Issues?**

**Microphone permission:**
- Check browser settings
- Allow microphone for localhost
- Use localhost (not IP) for mic features

**Echo cancellation:**
- Your voice works ✅
- Computer speakers blocked ❌
- Use tab audio capture instead!

---

## 🕓 **History Shows "Invalid Date"?**

**Fixed in latest version!**

**If still seeing it:**
```bash
# Refresh browser
Ctrl+Shift+R

# Check you're using latest code
git pull  # If using git
```

**Should show:**
- Proper dates: "10/2/2025, 8:11:27 AM"
- Meaningful summaries
- Search box
- Tag filters

---

## 🔍 **ngrok URL Changes Every Time?**

**This is normal for free tier:**
- URL changes when you restart ngrok
- Stays same during session
- Doesn't change if IP changes

**Solutions:**
- Bookmark new URL each session
- Upgrade to ngrok paid ($8/mo) for fixed URL
- Use QR code generator to share URL quickly

**Workaround:**
```bash
# Get current ngrok URL anytime
./status_with_ngrok.sh
# Shows current URL
```

---

## 💾 **Where Is Data Stored?**

**Context:**
```
my_resume.txt          - Your resume (edit this)
job_description.txt    - Job description (edit this)
interview_context.json - Auto-generated (don't edit)
```

**History:**
```
history.jsonl          - All AI responses + conversations
```

**Screenshots:**
```
snaps/                 - All screenshots (.png files)
```

**Logs:**
```
server.log            - HTTP server logs
server_https.log      - HTTPS server logs (if using)
ngrok.log             - ngrok logs
```

**Temporary:**
```
.server.pid           - Server PID (auto-managed)
.ngrok.pid            - ngrok PID (auto-managed)
```

---

## 🔧 **How to Update Resume/Job?**

```bash
# Edit files
nano my_resume.txt
nano job_description.txt

# Reload
./setup_context.sh

# Restart for changes to take effect
./stop_all.sh
./start_with_ngrok.sh

# Or just restart server (faster)
kill $(cat .server.pid)
# Server auto-restarts with --reload flag
```

---

## 🎊 **Common Commands**

```bash
# === DAILY USE ===
./start_with_ngrok.sh     # Start (close terminal after!)
./status_with_ngrok.sh    # Check status
./stop_all.sh             # Stop everything

# === CONTEXT ===
nano my_resume.txt        # Edit
./setup_context.sh        # Load

# === TROUBLESHOOTING ===
tail -f server.log        # Watch server
tail -f ngrok.log         # Watch ngrok
./stop_all.sh             # Clean restart
./start_with_ngrok.sh     # Start fresh
```

---

## 🎯 **Best Practices**

### **Before Interview:**
- Start services 15 minutes early
- Test on phone (verify ngrok URL)
- Verify context loaded (🎯 button green)
- Test one question end-to-end
- Close terminal ✅

### **During Interview:**
- Access via browser only (no terminal)
- Use the features you practiced
- Stay natural and think independently

### **After Interview:**
- Open new terminal
- Run: `./stop_all.sh`
- Review history if helpful

---

## 🔥 **Quick Answers**

| Question | Answer |
|----------|--------|
| Can I close terminal? | ✅ YES! (services run in background) |
| What if IP changes? | ✅ ngrok: no issue; HTTP: auto-adapts; HTTPS: regen cert |
| Phone audio not working? | Use ngrok URL (https), not LAN (http) |
| Services still running? | Check: `./status_with_ngrok.sh` |
| How to stop everything? | Run: `./stop_all.sh` |
| Where are logs? | `server.log`, `ngrok.log` |

---

## 🎊 **Summary**

**Background Services:**
- ✅ Properly daemonized
- ✅ Terminal-independent
- ✅ Survive shell closure
- ✅ Clean management
- ✅ PID tracking

**IP Changes:**
- ✅ ngrok: Unaffected
- ✅ HTTP: Auto-adapts
- ⚠️ HTTPS: Regenerate cert

**Management:**
- ✅ One command to start
- ✅ One command to stop
- ✅ One command to check
- ✅ Simple and clean

---

**You can start services, close terminal, and everything keeps running!** ✨🎯

**See also:**
- `BACKGROUND_SERVICES_GUIDE.md` - Detailed technical info
- `ALL_COMMANDS.md` - Command reference
- `CHEAT_SHEET.md` - Quick reference


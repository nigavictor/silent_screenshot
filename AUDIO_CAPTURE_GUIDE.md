# 🔊 Capture Computer Audio for Speech Recognition

## The Problem
You want to capture the **interviewer's voice coming from your computer** (Zoom/Teams audio), not your microphone.

## Why This Is Hard
- Regular microphone: Captures room sound (your voice)
- Echo cancellation: Blocks speaker output from reaching mic
- You need: Internal audio routing (speaker → virtual mic)

---

## ✅ SOLUTION 1: Audio Loopback (System-Level)

### What It Does:
Creates a virtual microphone that captures your computer's speaker output.

### Setup Steps:

**1. Install PulseAudio Utils:**
```bash
sudo apt-get install pulseaudio-utils
```

**2. Create Loopback:**
```bash
pactl load-module module-loopback latency_msec=1
```

**3. Verify It Was Created:**
```bash
pactl list short modules | grep loop
```

Should show something like:
```
42    module-loopback    ...
```

**4. Select in Chrome:**
```
1. Go to: chrome://settings/content/microphone
2. Find: localhost:8080
3. Select microphone: "Monitor of [Your Speaker]" or "Loopback"
```

**5. Test:**
```
1. Play YouTube video
2. Click 🎤 in app
3. Should transcribe the video audio!
```

**6. Remove Loopback Later:**
```bash
pactl unload-module module-loopback
```

### Pros/Cons:
✅ Captures system audio perfectly
✅ Works for any computer audio
⚠️ Requires system setup
⚠️ May cause echo feedback
⚠️ Need headphones to monitor your own voice

---

## ✅ SOLUTION 2: Screen Share API (Easier!)

### What It Does:
Uses browser's screen sharing feature which can also capture audio.

### How It Works:
Instead of microphone, use screen capture with audio option.

This would require modifying the app to use:
```javascript
navigator.mediaDevices.getDisplayMedia({ audio: true, video: false })
```

But this is more complex to implement.

---

## ✅ SOLUTION 3: Virtual Audio Cable

### Manual Setup:
1. Create virtual audio device
2. Route speaker output to it
3. Select it as microphone in browser

### Commands:
```bash
# Load null sink (virtual speaker)
pactl load-module module-null-sink sink_name=virtual_speaker

# Load loopback from your speaker to virtual speaker
pactl load-module module-loopback source=auto sink=virtual_speaker

# Create monitor of virtual speaker (this becomes your virtual mic)
# This is automatic - the monitor will appear in mic list
```

---

## 🎯 RECOMMENDED APPROACH

### For Your Interview TODAY:

**Since audio loopback requires setup and testing:**

**Option A: Quick Test Loopback**
```bash
# Try this quick command:
pactl load-module module-loopback latency_msec=1

# If it works:
# - Chrome → Settings → Microphone → Select "Monitor of..."
# - Test with YouTube video
# - If captures video audio = works for interview!
```

**Option B: Use Typing (Reliable)**
```
Since interview is soon:
1. Use screenshot for code (📸)
2. Type questions in follow-up box
3. Works 100% reliably
4. No audio configuration needed
5. Actually better for virtual interviews
```

---

## 🎤 How Each Method Captures Audio

### Current Setup (Your Mic):
```
Your voice → Room air → Microphone → Speech Recognition ✅
Interviewer (speakers) → Echo cancellation → ❌ Blocked
```

### With Audio Loopback:
```
Interviewer (Zoom) → Computer audio → Virtual Mic → Speech Recognition ✅
Your voice → Real mic → Zoom (for responding) ✅
```

### With Typing:
```
Interviewer speaks → You listen → You type → AI answers ✅
100% reliable, no audio complexity!
```

---

## 💡 Quick Decision Matrix

| Method | Setup Time | Reliability | Ready for Today? |
|--------|------------|-------------|------------------|
| Audio Loopback | 10-15 min | 90% | Maybe |
| Typing | 0 min | 100% | ✅ YES |
| Your current mic | 0 min | 30% | No (echo cancel) |

---

## 🚀 Your Choice:

**Option 1: Try audio loopback now (10-15 min)**
```bash
sudo apt-get install pulseaudio-utils
pactl load-module module-loopback latency_msec=1
# Then configure Chrome to use "Monitor of..." mic
```

**Option 2: Use typing (immediate, reliable)**
```
Already works perfectly!
Screenshot + typing = professional workflow
```

What would you like to do?


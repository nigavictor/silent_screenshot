# 🎯 AI Interview Assistant - Cheat Sheet

## ⚡ **Essential Commands**

```bash
./start.sh           # Start everything (daemon mode)
./status.sh          # Check status & get URLs
./stop.sh            # Stop everything
./clear_context.sh   # Clear resume/JD context
```

---

## 📱 **Access URLs**

| Device | URL |
|--------|-----|
| PC | `http://localhost:8080` |
| Phone (ngrok) | `https://xxxx.ngrok-free.app` |

*ngrok URL shown when you run `./start.sh`*

---

## 🎨 **Buttons**

### **Header Buttons:**
| Button | Function |
|--------|----------|
| 🎯 | Context (resume/JD) |
| 🎧 Orange→Green→Red | Tab audio (interviewer's voice) |
| 🎤 | Your mic (verbal questions) |
| 📸 | Screenshot only |
| 🕓 | History |

### **Main Action Buttons:**
| Button | Function |
|--------|----------|
| 📸 Snap | Take screenshot & analyze |
| 📸🎤 Combo | Screenshot + speak question |
| 🔄 Reload | Reload latest response |

### **📱 Mobile FABs (Left Bottom - NEW!):**
```
📸🎤 (Top)      - Combo (screenshot + speak)
🎤 (Middle)     - Microphone (speak only)
📸 (Bottom)     - Screenshot (visual only)

Position: Bottom-left corner
Perfect for: Left thumb reach! 👍
```

---

## 🎧 **Tab Audio Workflow**

```
Setup once:  🎧 → Select tab → Share → GREEN
Each question: GREEN → 🔴 Record → 🔴 Stop → Answer
```

---

## ⚡ **Quick Actions**

```
🔍 Simpler   💡 Example    ⏱️ Complexity
🐛 Edge      📝 Step       🎯 Practice
```

---

## 🎯 **Interview Workflows**

### **Visual + Verbal (Combo):**
```
📸🎤 Combo → 🔴 Speak question → Get answer → Respond
Time: ~30 sec | Best for: "Explain this code"
```

### **Code Question:**
```
📸 Screenshot → Review → Quick Action → Respond
```

### **Verbal Question:**
```
🎧 Record → Answer → Respond
OR
🎤 Mic → Speak → Answer → Respond
OR
Type question → Answer → Respond
```

---

## ⏱️ **Timing**

- Combo (📸🎤): 25-35 sec (fastest for visual+verbal!)
- Tab audio: 25-45 sec
- Screenshot: 15-30 sec
- Voice/Mic: 15-30 sec
- Typing: 15-30 sec
- Quick Actions: Instant

---

## 💡 **Pro Tips**

✅ Use Quick Actions first (fastest)
✅ Paraphrase AI answers (don't read)
✅ Add personal examples
✅ Think independently
✅ Stay natural

---

## 🆘 **Quick Fixes**

| Problem | Solution |
|---------|----------|
| Button not working | Refresh page |
| Slow response | Normal (AI takes time) |
| ngrok URL changed | Run `./status.sh` |
| Tab audio fails | Check "Share audio" ✅ |

---

## 🎊 **For Screen Sharing**

```
PC: Share specific window (not screen)
Phone: ngrok URL (all features work!)
```

---

**Keep this open during interviews!** 📋✨


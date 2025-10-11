# 📸🎤 Combo Snap Feature

## 🎯 **What is Combo Snap?**

**Combo Snap** combines **screenshot** + **your microphone** in one smooth workflow!

Perfect for when the interviewer:
- 🖥️ **Shows** something on screen (code, diagram, design)
- 🗣️ **Asks** you a question about it verbally

You capture **both the visual and your spoken question** together!

---

## 🚀 **How to Use**

### **Button Locations:**
- **Header:** `📸🎤 Combo` button (middle of main actions)
- **Mobile FAB:** `📸🎤` floating button (top-left, for thumb access)

### **Workflow:**

```
1. Tap "📸🎤 Combo" button (header or mobile FAB)
   ↓
2. Screenshot taken automatically
   ↓
3. Button changes to "🔴 Speak Now"
   ↓
4. Speak your question: "How would I optimize this?"
   ↓
5. Tap 🔴 button again (or wait for auto-stop)
   ↓
6. AI analyzes screenshot + your question together
   ↓
7. Get comprehensive answer!
```

---

## 🎬 **Example Scenarios**

### **Scenario 1: Code Review**
```
Interviewer: Shares screen with buggy code

You:
1. Tap 📸🎤 Combo
2. Say: "What's the bug in this function?"
3. Tap 🔴 to stop
4. Wait 20-30 seconds
5. Get answer pointing out the specific bug
```

### **Scenario 2: System Design**
```
Interviewer: Shows architecture diagram

You:
1. Tap 📸🎤 Combo
2. Say: "How would I scale this database layer?"
3. Tap 🔴 to stop
4. Get answer specific to that diagram
```

### **Scenario 3: Algorithm Question**
```
Interviewer: Displays algorithm on screen

You:
1. Tap 📸🎤 Combo
2. Say: "Can I optimize this to O(n log n)?"
3. Tap 🔴 to stop
4. Get optimized solution with explanation
```

---

## 🔄 **Button States**

| State | Display | Action |
|-------|---------|--------|
| **Ready** | `📸🎤 Combo` (Purple) | Tap to start |
| **Taking Screenshot** | `⏳ Snapping...` (Purple, disabled) | Wait... |
| **Recording** | `🔴 Speak Now` (Red) | Speak your question |
| **Processing** | Loading spinner | Wait for AI |

---

## ⚡ **Key Features**

### **1. Screenshot First**
```
✅ Captures screen immediately
✅ Saves the visual context
✅ No delay - instant snap
```

### **2. Then Your Voice**
```
✅ Uses YOUR microphone (not tab audio)
✅ You control duration (tap to stop)
✅ Auto-stops after silence
✅ Same behavior as regular mic button
```

### **3. Combined Analysis**
```
✅ AI sees the screenshot
✅ AI reads your spoken question
✅ Answer considers both contexts
✅ More accurate and relevant
```

---

## 🆚 **Comparison with Other Buttons**

| Button | Captures | Use When |
|--------|----------|----------|
| **📸 Snap** | Screenshot only | Visual question |
| **🎤 Mic** | Your voice only | Verbal question |
| **📸🎤 Combo** | Screenshot + Your voice | Visual + your question |
| **🎧 Tab Audio** | Interviewer's audio | Listening to interviewer |

---

## 💡 **When to Use Combo**

### **✅ Use Combo When:**
```
✅ Interviewer shows code/diagram
✅ You want to ask about what you see
✅ Question needs visual context
✅ "Explain this", "Optimize this", "Debug this"
✅ You need to clarify what's on screen
```

### **❌ Don't Use Combo When:**
```
❌ Just taking screenshot (use 📸 Snap)
❌ Just asking verbal question (use 🎤 Mic)
❌ Capturing interviewer's voice (use 🎧 Tab Audio)
```

---

## 🎯 **Technical Flow**

```javascript
Step 1: User taps 📸🎤 Combo
    ↓
Step 2: Take screenshot via /screenshot endpoint
    ↓
Step 3: Get image_hash from latest response
    ↓
Step 4: Start speech recognition (Web Speech API)
    ↓
Step 5: User speaks question
    ↓
Step 6: User taps 🔴 or auto-stops after silence
    ↓
Step 7: Send as follow-up to screenshot via /ask_followup
    ↓
Step 8: AI analyzes:
        - Screenshot content
        - Your spoken question
        - Your resume/JD context
    ↓
Step 9: Display answer with conversation history
    ↓
Step 10: Saved to history with conversation badge
```

---

## 📊 **Advantages**

### **Over Separate Actions:**
```
Before (2 actions):
1. 📸 Screenshot → Get analysis
2. 🎤 Mic → Ask follow-up

Time: ~60 seconds
Result: Two separate responses
```

```
After (Combo):
1. 📸🎤 Combo → Speak question

Time: ~30 seconds
Result: One comprehensive response with full context
```

**Time saved: 50%!** ⚡

---

## 🎨 **UI/UX Details**

### **Button Location:**
```
Header buttons:
[📸 Snap] [📸🎤 Combo] [🔄 Refresh] [▶️ Auto] [⏹️ Stop]
```

### **Visual Feedback:**
```
Purple → Taking screenshot
Red → Recording voice
Spinner → Processing AI
Reset → Ready for next
```

### **Audio Feedback:**
```
✅ Haptic feedback on tap
✅ Visual state changes
✅ Clear button text
```

---

## 🧪 **Testing Guide**

### **Test 1: Basic Combo**
```bash
1. Open interview assistant
2. Tap 📸🎤 Combo
3. Wait for 🔴 Speak Now
4. Say: "Test question"
5. Tap 🔴 to stop
6. Verify: AI response includes screenshot analysis
```

### **Test 2: Auto-Stop**
```bash
1. Tap 📸🎤 Combo
2. Wait for 🔴 Speak Now
3. Say: "Test"
4. Wait 2 seconds (silence)
5. Verify: Auto-stops and processes
```

### **Test 3: Cancel**
```bash
1. Tap 📸🎤 Combo
2. Wait for 🔴 Speak Now
3. Tap 🔴 immediately (without speaking)
4. Verify: Cancels and resets
```

---

## 🆘 **Troubleshooting**

### **Screenshot Not Taken:**
```
Issue: Button stays on "⏳ Snapping..."
Fix: Refresh page, check backend is running
```

### **Microphone Not Working:**
```
Issue: No speech recognition
Fix: 
  - Check browser permissions (Chrome/Edge only)
  - Use HTTPS (ngrok URL on phone)
  - Allow microphone access
```

### **Answer Not Appearing:**
```
Issue: Processing but no response
Fix:
  - Check console (F12) for errors
  - Verify Replicate API token
  - Check server logs: tail -f server.log
```

### **Button Stuck in Red:**
```
Issue: Button stays "🔴 Speak Now"
Fix: Refresh page, tap button again
```

---

## ⏱️ **Timing Expectations**

| Step | Duration | Notes |
|------|----------|-------|
| Screenshot | < 1 sec | Instant |
| Your question | 2-10 sec | You control |
| AI processing | 20-30 sec | Normal |
| **Total** | **25-40 sec** | ✅ Efficient |

---

## 🎊 **Pro Tips**

### **1. Be Specific:**
```
❌ "What about this?"
✅ "How would I handle null values in this function?"
```

### **2. Keep It Short:**
```
❌ Long rambling question
✅ Clear, concise question (5-10 seconds)
```

### **3. Wait for Red:**
```
⏳ Screenshot first
🔴 Then speak
✅ Better accuracy
```

### **4. Use Follow-ups:**
```
First combo: Get initial answer
Then type follow-ups: Dive deeper
✅ Conversation history maintained
```

---

## 🔒 **Privacy & Security**

```
✅ YOUR voice only (not interviewer)
✅ No audio stored on server
✅ Transcription via Web Speech API (browser-based)
✅ Only transcribed text sent to backend
✅ Screenshot saved locally only
✅ All processing via Replicate API (secure)
```

---

## 📝 **Summary**

**Combo Snap = Screenshot + Your Mic**

**Perfect for:**
- Visual questions
- Code reviews
- Diagram explanations
- Algorithm discussions
- Any "explain this" scenario

**Workflow:**
```
Tap 📸🎤 → Snap → Speak → Get Answer
```

**Time:** 25-40 seconds
**Efficiency:** 50% faster than separate actions
**Result:** Comprehensive context-aware answer

---

**Try it in your next interview!** 🚀✨


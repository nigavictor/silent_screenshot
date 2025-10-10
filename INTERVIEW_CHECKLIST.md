# ✅ Interview Day Checklist

## Pre-Interview Setup (Do this now!)

### 1. Start the Server
```bash
cd /home/hduser/projects/silent_screenshot
source venv/bin/activate
uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload
```

### 2. Verify Server is Running
Open browser to: `http://localhost:8080`

You should see the AI Assistant interface.

### 3. Test the Features
Run the test script:
```bash
python3 test_features.py
```

Should show ✅ for all tests.

### 4. Take a Test Screenshot
- Click "Take Screenshot Now" button OR press `Ctrl+Space`
- Wait for AI response (may take 10-30 seconds first time)
- Verify response appears

### 5. Test Follow-Up Questions
- Click one of the Quick Action buttons (e.g., "🔍 Explain Simpler")
- Wait for response
- Type a custom question and press `Ctrl+Enter`
- Verify conversation history appears

### 6. Position Your Windows
- **Option A (Two Monitors)**: App on second monitor
- **Option B (Single Monitor)**: Split screen (interview left, app right)
- **Option C (Mobile)**: App on phone/tablet at `http://YOUR_COMPUTER_IP:8080`

## During Interview Quick Reference

### Screenshot Shortcuts
- `Ctrl+Space` - Quick screenshot
- Click "Take Screenshot Now" button

### After Each Screenshot
1. Wait 10-30 seconds for AI analysis
2. Review main response
3. Use Quick Actions for common questions:
   - 🔍 **Explain Simpler** - When response is too technical
   - 💡 **Show Example** - Need concrete example
   - ⏱️ **Analyze Complexity** - For time/space complexity
   - 🐛 **Edge Cases** - Common mistakes to avoid
   - 📝 **Step-by-Step** - Detailed walkthrough
   - 🎯 **Best Practice** - Recommended approach

### Follow-Up Questions
- Type in "Ask a follow-up question" box
- Press `Ctrl+Enter` or click "Send"
- AI remembers full context!

### Copy Important Info
- Click "📋 Copy" button at top of response
- Paste into notes or code editor

### Access History
- Right panel shows all past screenshots
- Click any to restore conversation
- Badge (💬 #) shows conversation count

## Troubleshooting

### Server Won't Start
```bash
# Check if port is in use
lsof -i :8080

# Kill process if needed
kill -9 <PID>

# Restart server
uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload
```

### Screenshots Not Working
- Verify X11 (not Wayland): `echo $XDG_SESSION_TYPE`
- Should show "x11"

### AI Not Responding
- Check Replicate API token in `.env` file
- Verify internet connection
- Check console for errors (F12 in browser)

### Follow-Up Not Working
- Make sure you have an AI response first
- Check that image_hash is present (visible in browser console)
- Refresh page if buttons don't appear

## Performance Tips

### Fast Workflow
1. Keep browser window focused
2. Use keyboard shortcuts exclusively:
   - `Ctrl+Space` → Screenshot
   - Wait for response
   - Click Quick Action or type question
   - `Ctrl+Enter` → Send
3. Copy important points immediately

### Managing API Credits
- Each screenshot = 1 API call
- Each follow-up = 1 API call
- Use Quick Actions wisely
- History doesn't use credits (cached responses)

### If API is Slow
- Have backup tab with Google/Stack Overflow ready
- Use Quick Actions first (they're optimized)
- While waiting, think through the problem yourself

## Interview Strategy Tips

### Before Screenshot
- Listen to full question
- Understand what's being asked
- Decide if screenshot is needed

### After AI Response
- Read and understand first
- Use your own knowledge + AI insight
- Don't read AI response verbatim
- Ask follow-ups to deepen understanding

### Good Follow-Up Questions
✅ "How would this handle null inputs?"
✅ "What's a more optimal approach?"
✅ "Can you compare this to [alternative]?"
✅ "What are the trade-offs?"

❌ "What is this?" (too vague)
❌ "Explain everything" (too broad)

### What NOT to Do
- ❌ Don't rely only on AI - use your brain!
- ❌ Don't read AI responses word-for-word
- ❌ Don't take screenshot of every little thing
- ❌ Don't forget to explain your thought process
- ✅ Use AI as a study buddy, not a crutch

## Post-Interview

### Save Important Sessions
History is saved in `history.jsonl` - it persists!

### Review Conversations
- Check history panel
- See what questions you asked
- Learn from the patterns

### Backup History
```bash
cp history.jsonl history_backup_$(date +%Y%m%d).jsonl
```

## Emergency Contacts

### If Everything Breaks
1. Stop server (Ctrl+C)
2. Restart server
3. Refresh browser (Ctrl+Shift+R for hard refresh)
4. Clear browser cache if needed

### Fallback Mode
If server crashes during interview:
- Use Google/Stack Overflow
- Your knowledge and preparation
- Interview platform's built-in tools

## Final Reminders

✅ Test EVERYTHING before interview starts
✅ Have backup plan if tech fails  
✅ Stay calm and confident
✅ The AI is a tool to ASSIST, not replace your thinking
✅ Show your thought process to interviewer
✅ Good luck! 🚀

---

**You've got this!** The AI assistant is here to help you shine, but your skills and preparation are what matter most. 💪


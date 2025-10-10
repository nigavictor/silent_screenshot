# 🎯 Interview Mode - New Features Guide

## What's New?

Your AI Silent Screenshot Assistant now has powerful **context-aware conversation features** specifically designed for interview scenarios!

## 🚀 Key Features

### 1. **Follow-Up Questions** 💬
After any AI response, you can now ask follow-up questions that maintain full context!

**How to use:**
- After getting an AI response, type your question in the "Ask a follow-up question" box
- Press `Send` or use `Ctrl+Enter` to submit
- The AI will remember the original screenshot AND previous conversation

**Example conversation:**
```
AI: "This is a binary search implementation..."
You: "What's the time complexity?"
AI: "O(log n) because..."
You: "Can you show an example with an array?"
AI: "Sure! Let's use [1,2,3,4,5]..."
```

### 2. **Quick Action Buttons** ⚡
Six pre-configured buttons for common interview questions:

- 🔍 **Explain Simpler** - Get a simplified explanation
- 💡 **Show Example** - Request a concrete example
- ⏱️ **Analyze Complexity** - Get time/space complexity analysis
- 🐛 **Edge Cases** - Learn about common mistakes and edge cases
- 📝 **Step-by-Step** - Get a detailed walkthrough
- 🎯 **Best Practice** - Learn the recommended approach

**How to use:** Just click any button after receiving an AI response!

### 3. **Conversation History** 🗂️
All your follow-up questions and answers are saved and displayed in a conversation thread.

**Features:**
- Automatic scrolling to latest message
- Visual distinction between your questions and AI responses
- Preserved in history for future reference
- Badge showing conversation count in history panel

### 4. **Copy to Clipboard** 📋
One-click copy of the entire AI response for quick reference elsewhere.

**How to use:** Click the "📋 Copy" button at the top of the AI response

### 5. **Keyboard Shortcuts** ⌨️
Work faster with these shortcuts:

- `Ctrl+Space` - Take a quick screenshot
- `Ctrl+Enter` - Send follow-up question (when input is focused)
- `Ctrl+R` - Refresh latest response

### 6. **History with Conversations** 🕓
The history panel now shows:
- 💬 Badge with conversation count
- Click any history item to restore full conversation
- Continue conversations from past screenshots

## 🎬 Typical Interview Workflow

### Scenario 1: Coding Challenge
1. Interviewer shares code on screen
2. Press `Ctrl+Space` for instant screenshot
3. Review AI's code explanation
4. Click "⏱️ Analyze Complexity" for quick complexity info
5. Ask follow-up: "What's a more optimal approach?"

### Scenario 2: Algorithm Question
1. Take screenshot of algorithm problem
2. AI explains the solution approach
3. Click "📝 Step-by-Step" to understand the implementation
4. Ask: "How would this handle large inputs?"
5. Click "🐛 Edge Cases" to learn what to watch out for

### Scenario 3: System Design Discussion
1. Screenshot system architecture diagram
2. AI analyzes the design
3. Ask: "What are the scalability concerns?"
4. Follow up: "How would you handle data consistency?"
5. All context is maintained throughout the conversation!

## 🔧 Technical Details

### Backend Changes
- New `/ask_followup` endpoint for contextual questions
- Conversation history stored in `history.jsonl` per screenshot
- AI receives full conversation context in each request

### Data Structure
Each history entry now includes:
```json
{
  "timestamp": "2025-10-10_14-30-00",
  "image_hash": "abc123...",
  "screenshot_path": "/path/to/snap.png",
  "summary": "Code explanation",
  "ai_response": "This code implements...",
  "tags": ["Code"],
  "conversations": [
    {
      "role": "user",
      "message": "What's the complexity?",
      "timestamp": "2025-10-10_14-31-00"
    },
    {
      "role": "assistant",
      "message": "The time complexity is O(n)...",
      "timestamp": "2025-10-10_14-31-05"
    }
  ]
}
```

## 💡 Pro Tips

1. **Use Quick Actions First** - They're pre-optimized for common interview scenarios
2. **Be Specific** - Follow-up questions work best when specific: "Explain the merge step" vs "Explain that"
3. **Chain Questions** - Build on previous answers: "Now compare that to quicksort"
4. **History Navigation** - Click past entries to resume conversations from earlier in the interview
5. **Copy Important Points** - Use the copy button to save critical information quickly
6. **Keyboard Shortcuts** - Master `Ctrl+Space` and `Ctrl+Enter` for fluid workflow

## 🎯 Interview Day Checklist

- [ ] Start the FastAPI server: `uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload`
- [ ] Test screenshot with `Ctrl+Space`
- [ ] Verify AI response appears
- [ ] Test a follow-up question
- [ ] Check Quick Action buttons work
- [ ] Position window on second monitor or split screen
- [ ] Have history panel visible for quick reference
- [ ] Consider starting timer for continuous capture (optional)

## 🆘 Troubleshooting

**Q: Follow-up button doesn't appear?**
A: Make sure you have at least one AI response loaded first

**Q: AI doesn't remember context?**
A: Verify the image_hash is being stored (check browser console)

**Q: Conversation history not showing?**
A: Refresh the page - conversations are loaded on page load

**Q: Keyboard shortcuts not working?**
A: Make sure the page has focus (click somewhere on the page)

## 🎊 Good Luck!

You're now equipped with a powerful AI assistant that can help you during your interview. Remember:
- The tool is there to assist, not replace your thinking
- Use it for quick clarifications and deeper understanding
- Build on the AI's responses with your own insights

**Best of luck with your interview!** 🚀


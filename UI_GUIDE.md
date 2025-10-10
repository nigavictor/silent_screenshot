# 🎨 UI Layout Guide

## Main Interface Components

```
┌─────────────────────────────────────────────────────────────────────────┐
│  🧠 AI Assistant                [Buttons: Screenshot/Timer/Refresh/etc] │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  Latest AI Response                              📋 Copy Button  │  │
│  │  ──────────────────────────────────────────────────────────────  │  │
│  │  Timestamp: 2025-10-10 14:30:00                                 │  │
│  │  Tags: [MCQ] [Code]                                             │  │
│  │  Summary: This is a binary search implementation...             │  │
│  │                                                                  │  │
│  │  Full AI Response:                                              │  │
│  │  ┌────────────────────────────────────────────────────────────┐ │  │
│  │  │ [Code]                                                     │ │  │
│  │  │ This code implements a binary search algorithm...          │ │  │
│  │  │ Time complexity: O(log n)                                  │ │  │
│  │  │ ...                                                        │ │  │
│  │  └────────────────────────────────────────────────────────────┘ │  │
│  │                                                                  │  │
│  │  ⚡ Quick Actions:                                               │  │
│  │  [🔍 Explain Simpler] [💡 Show Example] [⏱️ Analyze Complexity] │  │
│  │  [🐛 Edge Cases] [📝 Step-by-Step] [🎯 Best Practice]          │  │
│  │                                                                  │  │
│  │  ─────────────────────────────────────────────────────────────  │  │
│  │                                                                  │  │
│  │  💬 Conversation                                                 │  │
│  │  ┌────────────────────────────────────────────────────────────┐ │  │
│  │  │ You asked:                                                 │ │  │
│  │  │ What's the space complexity?                               │ │  │
│  │  └────────────────────────────────────────────────────────────┘ │  │
│  │  ┌────────────────────────────────────────────────────────────┐ │  │
│  │  │ AI responded:                                              │ │  │
│  │  │ The space complexity is O(1) because...                    │ │  │
│  │  └────────────────────────────────────────────────────────────┘ │  │
│  │                                                                  │  │
│  │  ─────────────────────────────────────────────────────────────  │  │
│  │                                                                  │  │
│  │  Ask a follow-up question:                                      │  │
│  │  ┌──────────────────────────────────────────────────┐ [Send]   │  │
│  │  │ Type your question... (Ctrl+Enter to send)       │          │  │
│  │  └──────────────────────────────────────────────────┘          │  │
│  │  💡 Tip: Use Ctrl+Space for quick screenshot, Ctrl+Enter send  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────┐
│  🕓 History          │
├─────────────────────┤
│                     │
│  ┌───────────────┐  │
│  │ 14:30:00      │  │
│  │ [Code] 💬 3   │  │  ← Badge shows 3 conversations
│  │ Binary search │  │
│  └───────────────┘  │
│                     │
│  ┌───────────────┐  │
│  │ 14:25:00      │  │
│  │ [MCQ]         │  │
│  │ Time complex. │  │
│  └───────────────┘  │
│                     │
│  ...                │
│                     │
└─────────────────────┘
```

## Interaction Flow

### 1. Taking a Screenshot
```
User Action → Screenshot Button OR Ctrl+Space
       ↓
Screenshot saved to snaps/
       ↓
AI analyzes image (shows spinner)
       ↓
Response displayed with tags
       ↓
Quick Actions + Follow-up input appear
```

### 2. Using Quick Actions
```
Click Quick Action Button (e.g., "🔍 Explain Simpler")
       ↓
Pre-defined question sent automatically
       ↓
User's question added to conversation
       ↓
AI responds with context (shows spinner)
       ↓
AI response added to conversation
       ↓
Ready for next question
```

### 3. Follow-up Questions
```
Type question in input box
       ↓
Press Enter OR Click Send
       ↓
Question immediately appears in conversation
       ↓
AI processes with FULL context:
  - Original screenshot
  - Original AI analysis
  - All previous Q&A in this conversation
       ↓
AI response appears in conversation
       ↓
Conversation auto-scrolls to bottom
```

### 4. Using History
```
Click history item
       ↓
Loads that screenshot's analysis
       ↓
Shows all past conversations for that screenshot
       ↓
Can continue conversation from where you left off!
```

## Color Coding

- **Blue** - User messages, primary actions, tags
- **Gray** - AI responses, secondary info
- **Green** - Success states, conversation badges
- **Purple** - Multi-snap features
- **Yellow** - Warning/attention items
- **Red** - Errors, stop actions

## Responsive Design

### Desktop (> 768px)
- History panel always visible on right
- Full button labels
- Side-by-side layout

### Mobile/Tablet (< 768px)
- History panel slides in from right
- Overlay dims background
- Stacked layout
- Touch-friendly button sizes

## Keyboard Shortcuts Summary

| Shortcut | Action |
|----------|--------|
| `Ctrl+Space` | Take screenshot |
| `Ctrl+Enter` | Send follow-up question (when input focused) |
| `Ctrl+R` | Refresh latest response |

## Button States

### Screenshot Button
- **Default**: Blue background
- **Hover**: Darker blue
- **Loading**: Disabled, shows spinner

### Quick Action Buttons
- **Default**: Light colored background (varies)
- **Hover**: Slight raise effect, darker background
- **Active**: Scale down slightly

### Copy Button
- **Default**: "📋 Copy"
- **After Click**: "✅ Copied!" (2 seconds)
- **Returns to**: "📋 Copy"

## Loading States

1. **Initial Page Load**: Fetches latest AI response + history
2. **Taking Screenshot**: Spinner with "AI is thinking..."
3. **Follow-up Question**: User message appears immediately, then spinner
4. **Multi-snap Processing**: Spinner while stitching + analyzing

## Empty States

- **No Screenshots**: "No screenshot found"
- **No Conversations**: Conversation container hidden
- **No History**: Empty history panel
- **Error**: Red error message displayed

## Tips for Interview Use

1. **Position**: Place on second monitor or split-screen
2. **Size**: Can resize browser to focus on main response area
3. **History**: Keep visible to quickly reference past questions
4. **Quick Actions**: Use these first - they're optimized!
5. **Follow-ups**: Chain questions to dig deeper
6. **Copy**: Use copy button to paste into notes/code editor


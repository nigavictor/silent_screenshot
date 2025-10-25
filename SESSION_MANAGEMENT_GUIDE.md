# 📁 Session Management Guide

## Overview
The Interview AI Assistant now supports **session-based organization** similar to ChatGPT projects. Each interview session is completely isolated with its own history, context, and screenshots.

## 🎯 Benefits
- **Isolated Interviews**: Each company/role has its own session
- **Clean Organization**: No mixing of different interview contexts
- **Easy Switching**: Quick access to previous interview sessions
- **Complete History**: All Q&A, screenshots, and context per session
- **Conversation Awareness**: AI remembers previous questions and answers within each session

## 🚀 How to Use

### Creating a New Session
1. Click **"➕ New"** in the Session Management panel
2. Enter session name (e.g., "Google Interview", "Microsoft Interview")
3. Session is automatically created and activated

### Switching Sessions
1. Click **"🔄 Switch"** in the Session Management panel
2. Select from the list of available sessions
3. All data (history, context, screenshots) switches to that session

### Session Structure
Each session contains:
```
sessions/
├── session_20241201_143022_Google_Interview/
│   ├── history.jsonl          # All Q&A for this session
│   ├── context.json           # Resume & job description
│   └── screenshots/           # All screenshots from this interview
│       ├── snap_2024-12-01_14-30-25.png
│       └── snap_2024-12-01_14-35-10.png
└── session_20241201_150000_Microsoft_Interview/
    ├── history.jsonl
    ├── context.json
    └── screenshots/
```

## 📋 Session Features

### Isolated Data
- **History**: Each session has its own conversation history
- **Context**: Resume and job description are session-specific
- **Screenshots**: Images are stored in session folders
- **AI Responses**: All responses are tied to the specific session
- **Conversation Memory**: AI remembers previous Q&A within the same session

### Session Management
- **Auto-creation**: First session is created automatically
- **Session Info**: Shows current session name in the UI
- **Easy Switching**: Switch between sessions without losing data
- **Clean Organization**: Each interview is completely separate

## 🎯 Use Cases

### Multiple Interviews
- **Google Interview**: Session 1 with Google-specific context
- **Microsoft Interview**: Session 2 with Microsoft-specific context
- **Amazon Interview**: Session 3 with Amazon-specific context

### Different Roles
- **Frontend Developer**: Session for frontend role
- **Backend Developer**: Session for backend role
- **Full Stack**: Session for full-stack role

### Practice Sessions
- **Mock Interview 1**: Practice session with specific company
- **Mock Interview 2**: Practice session with different company
- **Technical Prep**: Session for technical interview prep

## 🔧 Technical Details

### Session ID Format
```
session_YYYYMMDD_HHMMSS_Session_Name
```

### File Structure
- **history.jsonl**: JSON Lines format for conversation history
- **context.json**: JSON format for resume and job description
- **screenshots/**: Directory for all session screenshots

### API Endpoints
- `GET /sessions` - List all sessions
- `POST /sessions/create` - Create new session
- `POST /sessions/switch` - Switch to session
- `GET /sessions/{id}/history` - Get session history
- `DELETE /sessions/{id}` - Delete session

## 🎉 Benefits for Interviews

1. **Clean Separation**: No confusion between different interviews
2. **Context Preservation**: Each session maintains its own context
3. **Easy Navigation**: Quick switching between interview sessions
4. **Complete History**: Full conversation history per interview
5. **Organized Screenshots**: All images organized by session
6. **Conversation Flow**: AI remembers and references previous questions and answers

## 🧠 Conversation Memory

The AI now has **conversation awareness** within each session:

### How It Works
- **Recent Context**: AI sees the last 3 Q&A pairs from the current session
- **Follow-up Questions**: AI can reference previous answers when responding
- **Natural Flow**: Responses feel more like a real conversation
- **Session Isolation**: Each session's conversation is completely separate

### Example Flow
1. **Q1**: "What is React?" → **A1**: "React is a JavaScript library..."
2. **Q2**: "How does it work?" → **A2**: "Building on what I said about React being a library, it works by..."
3. **Q3**: "Can you give an example?" → **A3**: "Sure! Here's a simple example of the React component I mentioned..."

The AI now maintains conversation context within each session, making responses more natural and connected! 🚀

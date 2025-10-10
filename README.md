# Silent Screenshot AI Assistant

This app silently captures screenshots on Ubuntu (X11) and sends them to Replicate (GPT-4.1-mini) for explanation. Results are displayed in a local FastAPI web interface accessible via mobile.

## Features
- Silent background screenshot every N seconds
- Manual capture button
- AI response via Replicate
- History and deduplication
- Multi-snap (scrolling screenshot) functionality
- Mobile-friendly web interface
- **🆕 Context-aware follow-up questions** - Ask clarifying questions with full context
- **🆕 Quick action buttons** - Pre-configured questions for common interview scenarios
- **🆕 Conversation history** - Full dialogue tracking per screenshot
- **🆕 Tab Audio Capture** 🎧 - Capture interview tab audio directly (bypasses echo cancellation!)
- **🆕 Voice Interview Assistant** 🎤 - Capture verbal questions with speech recognition
- **🆕 Resume/JD Context** 🎯 - Personalized answers based on your background
- **🆕 Keyboard shortcuts** - Fast workflow with `Ctrl+Space`, `Ctrl+Enter`
- **🆕 Copy to clipboard** - Quick copy of AI responses
- **🆕 History search & filters** - Find past questions easily

## Setup and Running the Application

Follow these steps to get your AI Silent Screenshot Assistant up and running:

### 1. Environment Variables
Create a `.env` file in the root of your project directory (`/home/hduser/projects/silent_screenshot`) with the following content. **Remember to replace `YOUR_REPLICATE_API_TOKEN` with your actual Replicate API token.**

```dotenv
INTERVAL_SEC=10
REPLICATE_API_TOKEN=YOUR_REPLICATE_API_TOKEN
REPLICATE_AI_MODEL="openai/gpt-4.1-mini"
REPLICATE_TIMEOUT=60
```

### 2. Virtual Environment and Dependencies
It's highly recommended to use a Python virtual environment to manage dependencies. From your project root directory in the terminal:

Create a virtual environment (if you haven't already):
```bash
python3 -m venv venv
```

Activate the virtual environment:
```bash
source venv/bin/activate
```

Install the required Python packages:
```bash
pip install fastapi uvicorn mss python-dotenv replicate Pillow jinja2 python-multipart
```

### 3. Running the FastAPI Web Application
After setting up the environment and installing dependencies, run the FastAPI server from your project root directory with the virtual environment activated:

```bash
uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload
```

*   `uvicorn`: The ASGI server that runs your FastAPI application.
*   `ai_viewer`: Refers to your `ai_viewer.py` file.
*   `app`: Refers to the `FastAPI()` instance named `app` within `ai_viewer.py`.
*   `--host 0.0.0.0`: Makes the application accessible from other devices on your local network.
*   `--port 8080`: Sets the application to run on port 8080.
*   `--reload`: (For development) Automatically restarts the server when code changes are detected.

### 4. Accessing the Application
Once the server starts, open your web browser and navigate to:

`http://YOUR_MACHINE_IP_ADDRESS:8080`

Replace `YOUR_MACHINE_IP_ADDRESS` with the actual IP address of the machine where you're running the server (e.g., `192.168.1.100` or `127.0.0.1` for local access).

### 5. Controlling the Screenshot Loop
The continuous background screenshot task is managed by the FastAPI application. **Do NOT run `python background_screenshot_task.py` manually in a separate terminal if you intend to control it via the UI.**

Use the buttons in the web interface:
*   **"Start Timer"**: Launches the background screenshot task.
*   **"Stop Timer"**: Terminates the background screenshot task.

Enjoy your AI Silent Screenshot Assistant!

## 🎯 Interview Mode Features

The app now includes powerful features specifically designed for interview scenarios! See [INTERVIEW_MODE.md](INTERVIEW_MODE.md) for detailed guide.

## 📱 Mobile Access (Recommended for Interviews!)

Access the app from your phone over your local network for a hands-free interview experience!

### Quick Mobile Setup:
```bash
./mobile_setup.sh
```

This script will:
- ✅ Find your computer's IP address
- ✅ Check firewall settings
- ✅ Start the server
- ✅ Show connection URL for your phone

**Or manually:**
1. Find your IP: `hostname -I | awk '{print $1}'`
2. Start server: `uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload`
3. On phone: Open `http://YOUR_IP:8080`

**Mobile Features:**
- 📱 Touch-optimized interface (48px buttons)
- 👆 Pull-to-refresh gesture
- ◀️▶️ Swipe gestures for history
- 📌 Sticky Quick Action buttons
- ⚡ Haptic feedback
- 🔌 Connection status indicator
- 📵 No-zoom design for better UX

See [MOBILE_GUIDE.md](MOBILE_GUIDE.md) for complete mobile setup and usage guide.

### Quick Start for Interviews:

1. **Take a screenshot** of interview question/code
2. **Review AI analysis** - Get instant explanation
3. **Click Quick Action buttons** for common questions:
   - 🔍 Explain Simpler
   - 💡 Show Example  
   - ⏱️ Analyze Complexity
   - 🐛 Edge Cases
   - 📝 Step-by-Step
   - 🎯 Best Practice
4. **Ask follow-up questions** - Maintains full context of conversation
5. **Use keyboard shortcuts**:
   - `Ctrl+Space` - Quick screenshot
   - `Ctrl+Enter` - Send follow-up question

### Testing the New Features:

```bash
# Run the test script to verify everything works
python test_features.py
```

## 🎧 Tab Audio Capture (NEW! - BEST SOLUTION!)

**Capture interviewer's voice directly from browser tab - NO echo cancellation issues!**

### How It Works:
1. **Join interview in BROWSER** (Zoom Web, Teams Web, Google Meet)
2. **Click 🎧 button** once to connect (button turns GREEN)
3. **For EACH question:**
   - Click 🎧 GREEN → Recording starts (🔴)
   - Let interviewer ask question
   - Click 🔴 to stop → Transcribes with Whisper AI
   - Get personalized answer!
4. **No re-authorization!** Button stays connected for entire interview ✨

### Continuous Mode (NEW!):
✅ **Select tab ONCE** at interview start  
✅ **Record unlimited questions** with 2 clicks each  
✅ **No repeated dialogs** - seamless workflow  
✅ **Button turns GREEN** when connected  
✅ **Right-click to disconnect** when done

### Why This Works:
- ✅ **Bypasses echo cancellation** - Digital capture, no speakers/mic
- ✅ **No system configuration** - Works in browser
- ✅ **Accurate transcription** - Whisper AI via Replicate
- ✅ **Crystal clear audio** - Direct from tab, no room noise
- ✅ **Works on any computer** - Browser-based

### Requirements:
- Browser-based interview (Zoom Web, Teams Web, Google Meet)
- Chrome or Edge browser
- Your existing Replicate API token

See [TAB_AUDIO_CAPTURE_GUIDE.md](TAB_AUDIO_CAPTURE_GUIDE.md) for complete guide and testing instructions.

---

## 🎤 Voice Interview Assistant (NEW!)

**Capture verbal interview questions and get personalized answers!**

### How It Works:
1. **Setup Context**: Click 🎯 button, add your resume and job description
2. **Capture Question**: Click 🎤 button, speak the interview question
3. **Get Answer**: AI provides personalized response based on your background
4. **Respond Naturally**: Use the answer as a guide, not a script!

### Features:
- 🎙️ **Speech Recognition** - Uses Web Speech API (works in Chrome/Edge)
- 🎯 **Context-Aware** - Answers tailored to your resume and job requirements
- 📱 **Mobile Ready** - Works on phone for hands-free interview assistance
- 🔴 **Visual Feedback** - Button pulses red while listening
- 📋 **Copy Answers** - Quick copy for notes

### Quick Start (File-Based - RECOMMENDED):
```bash
# 1. Setup context from files (easiest!)
./setup_context.sh         # Creates templates
nano my_resume.txt         # Edit your resume
nano job_description.txt   # Edit job description
./setup_context.sh         # Load context

# 2. Use voice during interview
Click 🎤 → Speak question → Get personalized answer
```

### Quick Start (UI-Based):
```
1. Click 🎯 → Paste resume & job description → Save
2. Click 🎤 → Speak question → Wait for answer
3. Read answer in purple box → Paraphrase naturally!
```

**See [CONTEXT_MANAGEMENT.md](CONTEXT_MANAGEMENT.md) for best practices on managing resume/JD files.**

See [VOICE_INTERVIEW_GUIDE.md](VOICE_INTERVIEW_GUIDE.md) for complete guide with examples and best practices.

**⚠️ Note**: Use responsibly! This is meant to help you prepare and respond, not to replace your thinking.


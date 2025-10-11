import os
import time
import base64
import replicate
import json
from pathlib import Path
from fastapi import FastAPI, BackgroundTasks, Request, UploadFile, File
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
import asyncio
import subprocess
from datetime import datetime
from typing import List
from pydantic import BaseModel
import httpx
import tempfile

from screenshot_utils import take_screenshot, get_image_hash, stitch_images

# === Load environment variables ===
load_dotenv()
REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")
REPLICATE_AI_MODEL = os.getenv("REPLICATE_AI_MODEL")
REPLICATE_TIMEOUT = int(os.getenv("REPLICATE_TIMEOUT", 60))

# === Set Replicate API token globally ===
os.environ["REPLICATE_API_TOKEN"] = REPLICATE_API_TOKEN

# === FastAPI app ===
app = FastAPI()
SNAPS_DIR = Path(__file__).parent / "snaps"
HISTORY_FILE = Path(__file__).parent / "history.jsonl"
CONTEXT_FILE = Path(__file__).parent / "interview_context.json"

# Mount static files (CSS, JS) and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

screenshot_task_process = None # To hold the background screenshot process

# Interview context storage
interview_context = {
    "resume": "",
    "job_description": ""
}

# Load interview context if exists
def load_interview_context():
    global interview_context
    if CONTEXT_FILE.exists():
        with open(CONTEXT_FILE, "r") as f:
            interview_context = json.load(f)
    return interview_context

def save_interview_context():
    with open(CONTEXT_FILE, "w") as f:
        json.dump(interview_context, f, indent=2)

# Load context on startup
load_interview_context()

# === History Management ===
def load_history():
    if not HISTORY_FILE.exists():
        return []
    with open(HISTORY_FILE, "r") as f:
        return [json.loads(line) for line in f]

def add_history_entry(entry):
    with open(HISTORY_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

# === AI solver class ===
class AIAptitudeSolver:
    def __init__(self):
        self.model = REPLICATE_AI_MODEL
        self.history = load_history()
    
    def process_replicate_response(self, prediction):
        """Process Replicate API response, handling FileOutput objects."""
        if isinstance(prediction, list):
            # Filter out non-string items (like FileOutput objects) and join strings
            text_parts = [str(item) if isinstance(item, str) else "" for item in prediction]
            response = "".join(text_parts).strip()
        else:
            response = str(prediction).strip()
        return response

    def run_ocr_model(self, image_path: str) -> str:
        image_hash = get_image_hash(Path(image_path))

        # Check for duplicate in history
        for entry in self.history:
            if entry["image_hash"] == image_hash:
                print(f"🖼️ Duplicate image hash found. Returning historical response for {image_hash[:8]}...")
                return entry["ai_response"]

        # If not a duplicate, proceed with Replicate API call
        # Convert image to base64 Data URL
        with open(image_path, "rb") as f:
            image_bytes = f.read()
        image_b64 = base64.b64encode(image_bytes).decode()
        image_data_url = f"data:image/png;base64,{image_b64}"

        # Prepare prompt and inputs
        input_data = {
            "prompt": (
                "You are an assistant helping someone prepare for aptitude tests, job interviews, or coding challenges. "
                "Analyze the image carefully. "
                "If code is present, your primary task is to explain what the code does, its purpose, and how it works, even if no explicit question is asked. "
                "If there is also an explicit question related to the code, answer that question based on the code provided. "
                "If no code is present but there is a question, answer the question and provide a step-by-step explanation. "
                "If it's a multiple-choice question, indicate the correct letter. "
                "If the image is unclear, doesn't contain discernible code, or a clear question, respond with 'Unable to determine the content from the image. Please provide a clearer screenshot or a specific question.' "
                "Keep your response concise and focused on the primary content you identify. "
                "Also, try to identify if the content is a Multiple Choice Question (MCQ), involves Code, or if there's an Error/issue presented. "
                "Prepend the most relevant tag(s) like [MCQ], [Code], [Error] to your summary if applicable. If you identify code, always include [Code] in the tags."
            ),
            "image_input": [image_data_url],
            "system_prompt": "You are a helpful test prep tutor."
        }

        print("🚀 Sending screenshot to Replicate...")
        try:
            prediction = replicate.run(self.model, input=input_data, timeout=REPLICATE_TIMEOUT)
            response = self.process_replicate_response(prediction)
            print("✅ Response received")

            # Extract summary and tags from the response
            first_line = response.split('\n')[0]
            summary = first_line
            tags = []
            if "[MCQ]" in first_line: tags.append("MCQ")
            if "[Code]" in first_line: tags.append("Code")
            if "[Error]" in first_line: tags.append("Error")

            # Add to history
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            history_entry = {
                "timestamp": timestamp,
                "image_hash": image_hash,
                "screenshot_path": str(image_path),
                "summary": summary,
                "ai_response": response,
                "tags": tags
            }
            add_history_entry(history_entry)
            self.history.append(history_entry) # Update in-memory history

            return response
        except Exception as e:
            print("❌ Replicate call failed:", e)
            return f"Error: {e}"

    def ask_followup(self, image_hash: str, question: str) -> dict:
        """Ask a follow-up question about a previously analyzed screenshot."""
        # Find the history entry for this image
        history_entry = None
        for entry in self.history:
            if entry["image_hash"] == image_hash:
                history_entry = entry
                break
        
        if not history_entry:
            return {"error": "Screenshot not found in history"}
        
        # Get the image path and load it
        image_path = history_entry["screenshot_path"]
        if not Path(image_path).exists():
            return {"error": "Screenshot file not found"}
        
        # Convert image to base64
        with open(image_path, "rb") as f:
            image_bytes = f.read()
        image_b64 = base64.b64encode(image_bytes).decode()
        image_data_url = f"data:image/png;base64,{image_b64}"
        
        # Build conversation context
        conversations = history_entry.get("conversations", [])
        context_messages = []
        
        # Add the original AI response as context
        context_messages.append(f"Original analysis: {history_entry['ai_response']}")
        
        # Add previous conversations
        for conv in conversations:
            if conv["role"] == "user":
                context_messages.append(f"User asked: {conv['message']}")
            else:
                context_messages.append(f"Assistant responded: {conv['message']}")
        
        # Build the prompt with context
        context_text = "\n".join(context_messages) if context_messages else "No previous conversation."
        
        prompt = (
            f"You are continuing a conversation about this image. Here's the context:\n\n"
            f"{context_text}\n\n"
            f"The user now asks: {question}\n\n"
            f"Please provide a helpful, concise response based on the image and conversation context. "
            f"If the question is about clarification, simplification, examples, or deeper explanation, focus on that aspect."
        )
        
        input_data = {
            "prompt": prompt,
            "image_input": [image_data_url],
            "system_prompt": "You are a helpful test prep and coding interview tutor having a conversation with a student."
        }
        
        print(f"🚀 Sending follow-up question to Replicate...")
        try:
            prediction = replicate.run(self.model, input=input_data, timeout=REPLICATE_TIMEOUT)
            response = self.process_replicate_response(prediction)
            print("✅ Follow-up response received")
            
            # Add this conversation to the history entry
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            if "conversations" not in history_entry:
                history_entry["conversations"] = []
            
            history_entry["conversations"].append({
                "role": "user",
                "message": question,
                "timestamp": timestamp
            })
            history_entry["conversations"].append({
                "role": "assistant",
                "message": response,
                "timestamp": timestamp
            })
            
            # Update the history file (rewrite entire file)
            self._update_history_file()
            
            return {
                "response": response,
                "timestamp": timestamp,
                "conversation_history": history_entry["conversations"]
            }
        except Exception as e:
            print("❌ Follow-up call failed:", e)
            return {"error": f"Error: {e}"}
    
    def _update_history_file(self):
        """Rewrite the entire history file with current in-memory history."""
        with open(HISTORY_FILE, "w") as f:
            for entry in self.history:
                f.write(json.dumps(entry) + "\n")
    
    def combo_analyze(self, image_hash: str, question: str, resume: str = "", job_description: str = "") -> dict:
        """Analyze a screenshot with a spoken question (combo mode)."""
        print(f"📸🎤 combo_analyze called with hash: {image_hash[:16]}...")
        
        try:
            # Find the screenshot file by hash
            screenshot_files = sorted(SNAPS_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime, reverse=True)
            image_path = None
            
            print(f"🔍 Searching through {len(screenshot_files)} screenshots...")
            
            # Search only the 10 most recent files for performance
            for filepath in screenshot_files[:10]:
                try:
                    file_hash = get_image_hash(str(filepath))
                    if file_hash == image_hash:
                        image_path = filepath
                        print(f"✅ Found matching screenshot: {filepath.name}")
                        break
                except Exception as e:
                    print(f"⚠️ Error hashing {filepath.name}: {e}")
                    continue
            
            if not image_path:
                print(f"❌ Screenshot not found for hash: {image_hash[:16]}...")
                return {"error": f"Screenshot file not found for hash {image_hash[:16]}"}
            
            if not image_path.exists():
                print(f"❌ Screenshot file doesn't exist: {image_path}")
                return {"error": "Screenshot file not found"}
            
            # Convert image to base64
            with open(image_path, "rb") as f:
                image_bytes = f.read()
            image_b64 = base64.b64encode(image_bytes).decode()
            image_data_url = f"data:image/png;base64,{image_b64}"
        except Exception as e:
            print(f"❌ Error in combo_analyze (file handling): {e}")
            import traceback
            traceback.print_exc()
            return {"error": f"Error loading screenshot: {str(e)}"}
        
        # Build context from resume and JD
        context_parts = []
        if resume:
            context_parts.append(f"CANDIDATE'S RESUME:\n{resume}")
        if job_description:
            context_parts.append(f"JOB DESCRIPTION:\n{job_description}")
        
        context_text = "\n\n".join(context_parts) if context_parts else ""
        
        # Build comprehensive prompt
        if context_text:
            prompt = (
                f"You are helping a candidate during a job interview. Here is the relevant context:\n\n"
                f"{context_text}\n\n"
                f"The interviewer is showing something on screen (see the image) and the candidate asks: \"{question}\"\n\n"
                f"Please provide a concise, professional answer that:\n"
                f"1. Analyzes what's shown in the image\n"
                f"2. Addresses the specific question asked\n"
                f"3. Highlights relevant experience from the resume (if applicable)\n"
                f"4. Keeps the answer under 2 minutes when spoken\n\n"
                f"Focus on being helpful, accurate, and interview-appropriate."
            )
        else:
            prompt = (
                f"You are helping during an interview. "
                f"The interviewer is showing something on screen (see the image) and asks: \"{question}\"\n\n"
                f"Please analyze the image and provide a concise, professional answer to the question."
            )
        
        input_data = {
            "prompt": prompt,
            "image_input": [image_data_url],
            "system_prompt": "You are an expert interview coach helping analyze visual content and answering questions professionally."
        }
        
        print(f"📸🎤 Processing combo (image + question): '{question[:50]}...'")
        try:
            prediction = replicate.run(self.model, input=input_data, timeout=REPLICATE_TIMEOUT)
            response = self.process_replicate_response(prediction)
            print("✅ Combo answer generated")
            
            # Save to history
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            
            # Extract summary
            summary_lines = response.split('\n')
            summary = summary_lines[0] if summary_lines else response
            if len(summary) > 100:
                summary = summary[:100] + "..."
            
            # Add to history as a combo entry
            history_entry = {
                "timestamp": timestamp,
                "image_hash": image_hash,
                "screenshot_path": str(image_path),
                "summary": f"[Combo] {summary}",
                "ai_response": response,
                "tags": ["Combo", "Code"],  # Assume code, adjust as needed
                "question": question  # Store the spoken question
            }
            add_history_entry(history_entry)
            self.history.append(history_entry)
            
            return {
                "answer": response,
                "question": question,
                "image_hash": image_hash,
                "timestamp": timestamp
            }
        except Exception as e:
            print("❌ Combo analysis failed:", e)
            return {"error": f"Error: {e}"}
    
    def answer_voice_question(self, question: str, resume: str = "", job_description: str = "") -> dict:
        """Answer a verbal interview question with resume and job description context."""
        
        # Build context from resume and JD
        context_parts = []
        if resume:
            context_parts.append(f"CANDIDATE'S RESUME:\n{resume}")
        if job_description:
            context_parts.append(f"JOB DESCRIPTION:\n{job_description}")
        
        context_text = "\n\n".join(context_parts) if context_parts else ""
        
        # Build comprehensive prompt
        if context_text:
            prompt = (
                f"You are helping a candidate during a job interview. Here is the relevant context:\n\n"
                f"{context_text}\n\n"
                f"The interviewer just asked: \"{question}\"\n\n"
                f"Please provide a concise, professional answer that:\n"
                f"1. Directly addresses the question\n"
                f"2. Highlights relevant experience from the resume (if applicable)\n"
                f"3. Aligns with the job requirements (if applicable)\n"
                f"4. Is conversational and natural (suitable for verbal response)\n"
                f"5. Keeps the answer under 2 minutes when spoken\n\n"
                f"Focus on being helpful, accurate, and interview-appropriate."
            )
        else:
            prompt = (
                f"You are helping a candidate during a job interview. "
                f"The interviewer asked: \"{question}\"\n\n"
                f"Please provide a concise, professional answer that is suitable for a verbal response in an interview. "
                f"Keep it under 2 minutes when spoken."
            )
        
        input_data = {
            "prompt": prompt,
            "system_prompt": "You are an expert interview coach helping a candidate answer questions professionally and concisely."
        }
        
        print(f"🎤 Processing voice question: '{question[:50]}...'")
        try:
            prediction = replicate.run(self.model, input=input_data, timeout=REPLICATE_TIMEOUT)
            response = self.process_replicate_response(prediction)
            print("✅ Voice answer generated")
            
            # Save to history
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            
            # Create a unique hash for voice questions (use question text)
            import hashlib
            question_hash = hashlib.sha256(question.encode()).hexdigest()
            
            # Extract summary (first line or first 100 chars)
            summary_lines = response.split('\n')
            summary = summary_lines[0] if summary_lines else response
            if len(summary) > 100:
                summary = summary[:100] + "..."
            
            # Add to history
            history_entry = {
                "timestamp": timestamp,
                "image_hash": f"voice_{question_hash}",  # Unique identifier for voice questions
                "screenshot_path": "N/A (voice question)",
                "summary": f"[Voice Q] {summary}",
                "ai_response": response,
                "tags": ["Voice"],
                "question": question  # Store the original question
            }
            add_history_entry(history_entry)
            self.history.append(history_entry)
            
            return {
                "answer": response,
                "question": question,
                "timestamp": timestamp
            }
        except Exception as e:
            print("❌ Voice question failed:", e)
            return {"error": f"Error: {e}"}

# === Utility: get latest image ===
def latest_image_path():
    files = sorted(SNAPS_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime)
    return files[-1] if files else None

# === Route: Minimal UI (no image, just AI output) ===
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# === Route: Latest screenshot file (used by /ai internally) ===
@app.get("/latest.png")
def get_latest_png():
    path = latest_image_path()
    if not path:
        return JSONResponse({"error": "No screenshot found"}, status_code=404)
    return FileResponse(path, media_type="image/png")

# === Route: AI result ===
@app.get("/ai")
def get_ai_output():
    path = latest_image_path()
    if not path:
        return {"output": "No screenshot found"}

    solver = AIAptitudeSolver()
    try:
        result = solver.run_ocr_model(str(path))
        # Find the history entry for the latest screenshot
        latest_hash = get_image_hash(path)
        history_entry = next((entry for entry in solver.history if entry["image_hash"] == latest_hash), None)
        
        if history_entry:
            return {
                "output": history_entry["ai_response"],
                "timestamp": history_entry["timestamp"],
                "summary": history_entry["summary"],
                "tags": history_entry.get("tags", []),
                "image_hash": latest_hash,
                "conversations": history_entry.get("conversations", [])
            }
        else:
            # This case should ideally not happen if run_ocr_model always adds to history
            return {"output": result, "timestamp": "N/A", "summary": "N/A", "tags": [], "image_hash": latest_hash, "conversations": []}
    except Exception as e:
        result = f"Error: {e}"

    return {"output": result, "timestamp": "N/A", "summary": "N/A", "tags": [], "image_hash": "", "conversations": []}

# === Route: Take On-Demand Screenshot ===
@app.post("/screenshot")
async def take_ondemand_screenshot():
    try:
        filepath = take_screenshot()
        image_hash = get_image_hash(filepath)
        return JSONResponse({"message": "Screenshot taken successfully", "filepath": str(filepath), "hash": image_hash})
    except Exception as e:
        return JSONResponse({"error": f"Failed to take screenshot: {e}"}, status_code=500)

# === Route: Start Screenshot Loop ===
@app.post("/start_screenshot_loop")
async def start_screenshot_loop():
    global screenshot_task_process
    if screenshot_task_process and screenshot_task_process.poll() is None:
        return JSONResponse({"message": "Screenshot loop is already running"}, status_code=400)
    
    try:
        screenshot_task_process = subprocess.Popen(["python", "background_screenshot_task.py"])
        return JSONResponse({"message": "Screenshot loop started"})
    except Exception as e:
        return JSONResponse({"error": f"Failed to start screenshot loop: {e}"}, status_code=500)

# === Route: Stop Screenshot Loop ===
@app.post("/stop_screenshot_loop")
async def stop_screenshot_loop():
    global screenshot_task_process
    if screenshot_task_process and screenshot_task_process.poll() is None:
        screenshot_task_process.terminate()
        screenshot_task_process.wait()
        screenshot_task_process = None
        return JSONResponse({"message": "Screenshot loop stopped"})
    else:
        return JSONResponse({"message": "Screenshot loop is not running"}, status_code=400)

# Pydantic model for multi-snap request body
class MultiSnapRequest(BaseModel):
    image_paths: List[str]

# Pydantic model for follow-up question request
class FollowUpRequest(BaseModel):
    question: str
    image_hash: str

# Pydantic model for voice question request
class VoiceQuestionRequest(BaseModel):
    question: str

# Pydantic model for context update
class ContextUpdateRequest(BaseModel):
    resume: str = ""
    job_description: str = ""

# === Route: Process Multi-Snap ===
@app.post("/process_multi_snap")
async def process_multi_snap(request: MultiSnapRequest):
    if not request.image_paths:
        return JSONResponse({"error": "No images provided for multi-snap processing"}, status_code=400)

    try:
        # Define a temporary path for the stitched image
        stitched_image_path = SNAPS_DIR / f"stitched_snap_{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.png"
        
        # Stitch the images
        image_paths_for_stitching = [Path(p) for p in request.image_paths]
        stitched_filepath = stitch_images(image_paths_for_stitching, stitched_image_path)

        # Process the stitched image with the AI
        solver = AIAptitudeSolver()
        result = solver.run_ocr_model(str(stitched_filepath))

        # The run_ocr_model already handles history and returns the formatted response
        # We need to retrieve the latest history entry to return the full data
        latest_history = solver.history[-1] if solver.history else {"output": result, "timestamp": "N/A", "summary": "N/A", "tags": []}
        
        return JSONResponse({
            "output": latest_history["ai_response"],
            "timestamp": latest_history["timestamp"],
            "summary": latest_history["summary"],
            "tags": latest_history.get("tags", [])
        })
    except Exception as e:
        print("❌ Multi-snap processing failed:", e)
        return JSONResponse({"error": f"Failed to process multi-snap: {e}"}, status_code=500)

@app.get("/history")
async def get_history():
    return JSONResponse(load_history())

# === Route: Ask Follow-up Question ===
@app.post("/ask_followup")
async def ask_followup(request: FollowUpRequest):
    if not request.question or not request.question.strip():
        return JSONResponse({"error": "Question cannot be empty"}, status_code=400)
    
    solver = AIAptitudeSolver()
    result = solver.ask_followup(request.image_hash, request.question)
    
    if "error" in result:
        return JSONResponse({"error": result["error"]}, status_code=400)
    
    return JSONResponse(result)

# === Route: Get Conversations for a Specific Screenshot ===
@app.get("/conversations/{image_hash}")
async def get_conversations(image_hash: str):
    history = load_history()
    for entry in history:
        if entry["image_hash"] == image_hash:
            return JSONResponse({
                "conversations": entry.get("conversations", []),
                "summary": entry.get("summary", ""),
                "timestamp": entry.get("timestamp", "")
            })
    return JSONResponse({"error": "Screenshot not found"}, status_code=404)

# === Route: Update Interview Context ===
@app.post("/update_context")
async def update_context(request: ContextUpdateRequest):
    global interview_context
    interview_context["resume"] = request.resume
    interview_context["job_description"] = request.job_description
    save_interview_context()
    return JSONResponse({
        "message": "Interview context updated successfully",
        "has_resume": bool(request.resume),
        "has_job_description": bool(request.job_description)
    })

# === Route: Get Interview Context ===
@app.get("/get_context")
async def get_context():
    return JSONResponse(interview_context)

# === Route: Answer Voice Question ===
@app.post("/combo_snap")
async def combo_snap(request: FollowUpRequest):
    """Analyze screenshot with spoken question (combo mode)."""
    print(f"📸🎤 Combo snap request received:")
    print(f"  - image_hash: {request.image_hash}")
    print(f"  - question: {request.question[:50] if request.question else 'None'}...")
    
    if not request.question or not request.question.strip():
        print("❌ Question is empty")
        return JSONResponse({"error": "Question cannot be empty"}, status_code=400)
    
    if not request.image_hash:
        print("❌ Image hash is missing")
        return JSONResponse({"error": "Image hash is required"}, status_code=400)
    
    solver = AIAptitudeSolver()
    result = solver.combo_analyze(
        request.image_hash,
        request.question,
        interview_context.get("resume", ""),
        interview_context.get("job_description", "")
    )
    
    if "error" in result:
        return JSONResponse({"error": result["error"]}, status_code=400)
    
    return JSONResponse(result)

@app.post("/voice_question")
async def voice_question(request: VoiceQuestionRequest):
    if not request.question or not request.question.strip():
        return JSONResponse({"error": "Question cannot be empty"}, status_code=400)
    
    solver = AIAptitudeSolver()
    result = solver.answer_voice_question(
        request.question,
        interview_context.get("resume", ""),
        interview_context.get("job_description", "")
    )
    
    if "error" in result:
        return JSONResponse({"error": result["error"]}, status_code=500)
    
    return JSONResponse(result)

# === Route: Transcribe Audio (Tab Capture) ===
@app.post("/transcribe_audio")
async def transcribe_audio(audio: UploadFile = File(...)):
    """Transcribe audio file using Replicate's Whisper model."""
    try:
        # Save uploaded audio to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as temp_audio:
            content = await audio.read()
            temp_audio.write(content)
            temp_audio_path = temp_audio.name
        
        print(f"🎤 Transcribing audio file ({len(content)} bytes)...")
        
        # Use Replicate's Whisper model for transcription
        with open(temp_audio_path, "rb") as f:
            output = replicate.run(
                "openai/whisper:4d50797290df275329f202e48c76360b3f22b08d28c196cbc54600319435f8d2",
                input={
                    "audio": f,
                    "model": "large-v3"
                }
            )
        
        # Extract transcription text
        if isinstance(output, dict):
            transcription = output.get("transcription", "") or output.get("text", "")
        elif isinstance(output, str):
            transcription = output
        else:
            transcription = str(output)
        
        # Clean up temp file
        os.unlink(temp_audio_path)
        
        print(f"✅ Transcribed: '{transcription[:100]}...'")
        
        return JSONResponse({
            "transcription": transcription.strip(),
            "success": True
        })
        
    except Exception as e:
        print(f"❌ Transcription failed: {e}")
        # Clean up temp file if it exists
        try:
            if 'temp_audio_path' in locals():
                os.unlink(temp_audio_path)
        except:
            pass
        return JSONResponse({
            "error": f"Transcription failed: {str(e)}",
            "success": False
        }, status_code=500)

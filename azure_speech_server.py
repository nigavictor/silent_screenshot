# Azure Speech REST API Implementation (No 30s limit)
import asyncio
import json
import aiohttp
import base64
from typing import Optional

class AzureSpeechServer:
    def __init__(self, subscription_key: str, region: str):
        self.subscription_key = subscription_key
        self.region = region
        self.base_url = f"https://{region}.stt.speech.microsoft.com"
        self.is_listening = False
        
    def initialize(self) -> bool:
        """Initialize Azure Speech REST API"""
        try:
            print("✅ Azure Speech REST API initialized successfully")
            return True
            
        except Exception as error:
            print(f"❌ Failed to initialize Azure Speech REST API: {error}")
            return False
    
    async def recognize_from_audio_data(self, audio_data: bytes) -> Optional[str]:
        """Recognize speech from audio data using Azure REST API (no time limits)."""
        import time
        start_time = time.time()
        print(f"🔄 Processing audio with Azure REST API: {len(audio_data)} bytes")
        
        try:
            # Convert audio to WAV format for Azure REST API
            import tempfile
            import os
            from pydub import AudioSegment
            
            # Determine file extension based on audio data
            file_extension = ".webm"
            if audio_data.startswith(b'RIFF'):
                file_extension = ".wav"
            elif audio_data.startswith(b'\x00\x00\x00\x20ftypmp41'):
                file_extension = ".mp4"
            
            # Save original audio
            with tempfile.NamedTemporaryFile(suffix=file_extension, delete=False) as temp_file:
                temp_file.write(audio_data)
                original_file_path = temp_file.name
            
            wav_file_path = None
            try:
                print(f"🔄 Converting audio: {original_file_path} ({len(audio_data)} bytes, format: {file_extension})")
                
                # Load audio and convert to WAV
                audio = AudioSegment.from_file(original_file_path)
                
                # Convert to mono, 16kHz, 16-bit for Azure REST API
                audio = audio.set_channels(1).set_frame_rate(16000).set_sample_width(2)
                
                # Save as WAV
                wav_file_path = original_file_path.replace(file_extension, ".wav")
                audio.export(wav_file_path, format="wav")
                
                conversion_time = time.time() - start_time
                print(f"✅ Converted to WAV: {wav_file_path} (conversion: {conversion_time:.2f}s)")
                
                # Read WAV file data
                with open(wav_file_path, 'rb') as wav_file:
                    wav_data = wav_file.read()
                
                # Make request to Azure Speech REST API
                url = f"{self.base_url}/speech/recognition/conversation/cognitiveservices/v1?language=en-US"
                headers = {
                    "Ocp-Apim-Subscription-Key": self.subscription_key,
                    "Content-Type": "audio/wav"
                }
                
                print(f"🔄 Sending request to Azure REST API: {url}")
                print(f"🔄 Audio data size: {len(wav_data)} bytes")
                
                azure_start_time = time.time()
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, headers=headers, data=wav_data) as response:
                        azure_end_time = time.time()
                        azure_latency = azure_end_time - azure_start_time
                        print(f"⏱️ LATENCY: Azure REST API call completed in {azure_latency:.2f}s")
                        
                        if response.status == 200:
                            result = await response.json()
                            if 'DisplayText' in result:
                                text = result['DisplayText']
                                total_time = time.time() - start_time
                                print(f"✅ Speech recognized (REST API): '{text}' (total: {total_time:.2f}s)")
                                return text
                            else:
                                print("❌ No speech recognized in response")
                                return None
                        else:
                            error_text = await response.text()
                            print(f"❌ Azure REST API error {response.status}: {error_text}")
                            return None
                            
            finally:
                # Clean up temporary files
                try:
                    os.unlink(original_file_path)
                except:
                    pass
                try:
                    if wav_file_path and os.path.exists(wav_file_path):
                        os.unlink(wav_file_path)
                except:
                    pass
                
        except Exception as error:
            print(f"❌ Error in speech recognition: {error}")
            return None
    
    def get_status(self) -> dict:
        """Get current status"""
        return {
            "initialized": True,  # REST API doesn't need initialization
            "is_listening": self.is_listening,
            "subscription_key": self.subscription_key[:10] + "..." if self.subscription_key else None,
            "region": self.region,
            "api_type": "REST API (No time limits)"
        }

# Global instance
azure_speech_server = None

def initialize_azure_speech():
    """Initialize the global Azure Speech server"""
    global azure_speech_server
    
    try:
        # Load configuration - US East resource
        subscription_key = "Dy6XJS9TRskksSBkBA9nIaX7qSXRzM8KqWKEAZkr5PI2wBzJhwwgJQQJ99BJACYeBjFXJ3w3AAAYACOGyNx5"
        region = "eastus"  # US East region
        
        azure_speech_server = AzureSpeechServer(subscription_key, region)
        
        if azure_speech_server.initialize():
            print("✅ Azure Speech Server initialized successfully")
            return True
        else:
            print("❌ Failed to initialize Azure Speech Server")
            return False
            
    except Exception as error:
        print(f"❌ Error initializing Azure Speech Server: {error}")
        return False

def get_azure_speech_status():
    """Get Azure Speech server status"""
    if azure_speech_server:
        return azure_speech_server.get_status()
    else:
        return {"initialized": False, "error": "Not initialized"}

async def recognize_speech_from_audio(audio_data: bytes) -> Optional[str]:
    """Recognize speech from audio data"""
    if not azure_speech_server:
        print("❌ Azure Speech server not initialized")
        return None
    
    return await azure_speech_server.recognize_from_audio_data(audio_data)

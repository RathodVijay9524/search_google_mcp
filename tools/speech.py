"""
Speech Tools Module
Provides text-to-speech and speech-to-text capabilities
"""

import json
import os
import base64
from typing import Dict, Any
import requests


def text_to_speech_local(text: str, output_path: str = None, lang: str = "en") -> Dict[str, Any]:
    """
    Convert text to speech using local pyttsx3 library (offline)
    
    Args:
        text: Text to convert to speech
        output_path: Path to save audio file (optional)
        lang: Language code (default: en)
    
    Returns:
        Dictionary with audio file info or base64 audio data
    """
    try:
        import pyttsx3
        
        engine = pyttsx3.init()
        
        # Set properties
        engine.setProperty('rate', 150)  # Speed
        engine.setProperty('volume', 0.9)  # Volume
        
        if output_path:
            # Save to file
            engine.save_to_file(text, output_path)
            engine.runAndWait()
            
            # Get file size
            file_size = os.path.getsize(output_path) if os.path.exists(output_path) else 0
            
            return {
                "status": "success",
                "method": "local_pyttsx3",
                "text": text,
                "output_file": output_path,
                "file_size": file_size,
                "language": lang,
                "message": f"Audio saved to {output_path}"
            }
        else:
            # Just speak (for testing)
            engine.say(text)
            engine.runAndWait()
            
            return {
                "status": "success",
                "method": "local_pyttsx3",
                "text": text,
                "message": "Text spoken successfully (no file saved)"
            }
            
    except ImportError:
        return {
            "status": "error",
            "error": "pyttsx3 not installed",
            "message": "Install with: pip install pyttsx3"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Text-to-speech failed: {str(e)}"
        }


def text_to_speech_google(text: str, output_path: str = None, lang: str = "en") -> Dict[str, Any]:
    """
    Convert text to speech using Google Text-to-Speech (requires gtts)
    
    Args:
        text: Text to convert
        output_path: Path to save MP3 file
        lang: Language code (en, es, fr, de, etc.)
    
    Returns:
        Dictionary with audio file info
    """
    try:
        from gtts import gTTS
        
        # Create TTS object
        tts = gTTS(text=text, lang=lang, slow=False)
        
        # Save to file
        if not output_path:
            output_path = "output_speech.mp3"
        
        tts.save(output_path)
        
        # Get file size
        file_size = os.path.getsize(output_path) if os.path.exists(output_path) else 0
        
        # Read file as base64 (for web transmission)
        with open(output_path, 'rb') as f:
            audio_base64 = base64.b64encode(f.read()).decode('utf-8')
        
        return {
            "status": "success",
            "method": "google_tts",
            "text": text,
            "output_file": output_path,
            "file_size": file_size,
            "language": lang,
            "audio_base64": audio_base64[:100] + "...",  # Truncate for display
            "message": f"Audio saved to {output_path}"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "gtts not installed",
            "message": "Install with: pip install gtts"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Google TTS failed: {str(e)}"
        }


def speech_to_text_local(audio_path: str) -> Dict[str, Any]:
    """
    Convert speech to text using SpeechRecognition library (supports multiple engines)
    
    Args:
        audio_path: Path to audio file (WAV, MP3, etc.)
    
    Returns:
        Dictionary with transcribed text
    """
    try:
        import speech_recognition as sr
        
        # Initialize recognizer
        recognizer = sr.Recognizer()
        
        # Load audio file
        with sr.AudioFile(audio_path) as source:
            audio_data = recognizer.record(source)
        
        # Recognize speech using Google Speech Recognition (free, no API key needed)
        try:
            text = recognizer.recognize_google(audio_data)
            
            return {
                "status": "success",
                "method": "google_speech_recognition",
                "audio_file": audio_path,
                "transcription": text,
                "language": "en-US",
                "confidence": "high",
                "message": "Speech transcribed successfully"
            }
            
        except sr.UnknownValueError:
            return {
                "status": "error",
                "error": "Speech not understood",
                "message": "Could not understand audio"
            }
        except sr.RequestError as e:
            return {
                "status": "error",
                "error": "API request failed",
                "message": f"Could not request results: {str(e)}"
            }
            
    except ImportError:
        return {
            "status": "error",
            "error": "SpeechRecognition not installed",
            "message": "Install with: pip install SpeechRecognition"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Speech-to-text failed: {str(e)}"
        }


def speech_to_text_whisper(audio_path: str, model_size: str = "base") -> Dict[str, Any]:
    """
    Convert speech to text using OpenAI Whisper (local, high accuracy)
    
    Args:
        audio_path: Path to audio file
        model_size: Model size (tiny, base, small, medium, large)
    
    Returns:
        Dictionary with transcription
    """
    try:
        import whisper
        
        # Load model
        model = whisper.load_model(model_size)
        
        # Transcribe
        result = model.transcribe(audio_path)
        
        return {
            "status": "success",
            "method": "openai_whisper",
            "model": model_size,
            "audio_file": audio_path,
            "transcription": result["text"],
            "language": result.get("language", "unknown"),
            "segments": len(result.get("segments", [])),
            "message": "Speech transcribed successfully with Whisper"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "Whisper not installed",
            "message": "Install with: pip install openai-whisper"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Whisper transcription failed: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def text_to_speech_json(text: str, output_path: str = None, lang: str = "en", method: str = "google") -> str:
    """
    Convert text to speech - JSON output
    
    Args:
        text: Text to convert
        output_path: Output file path
        lang: Language code
        method: "google" or "local"
    
    Returns:
        JSON string with result
    """
    if method == "google":
        result = text_to_speech_google(text, output_path, lang)
    else:
        result = text_to_speech_local(text, output_path, lang)
    
    return json.dumps(result, indent=2)


def speech_to_text_json(audio_path: str, method: str = "google") -> str:
    """
    Convert speech to text - JSON output
    
    Args:
        audio_path: Path to audio file
        method: "google" (fast) or "whisper" (accurate)
    
    Returns:
        JSON string with transcription
    """
    if method == "whisper":
        result = speech_to_text_whisper(audio_path)
    else:
        result = speech_to_text_local(audio_path)
    
    return json.dumps(result, indent=2)


def get_available_voices() -> str:
    """
    Get list of available TTS voices/languages
    
    Returns:
        JSON string with available options
    """
    voices = {
        "status": "success",
        "google_tts_languages": {
            "en": "English",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
            "it": "Italian",
            "pt": "Portuguese",
            "ru": "Russian",
            "ja": "Japanese",
            "ko": "Korean",
            "zh": "Chinese",
            "hi": "Hindi",
            "ar": "Arabic"
        },
        "whisper_models": {
            "tiny": "Fastest, least accurate",
            "base": "Fast, good accuracy (recommended)",
            "small": "Medium speed, better accuracy",
            "medium": "Slower, high accuracy",
            "large": "Slowest, highest accuracy"
        },
        "supported_audio_formats": ["wav", "mp3", "flac", "ogg", "m4a"],
        "message": "Multiple languages and models available"
    }
    
    return json.dumps(voices, indent=2)

# 🎙️ Speech Tools - Spring AI Integration Guide

## Overview

Your MCP server now has **Text-to-Speech (TTS)** and **Speech-to-Text (STT)** capabilities that Spring AI can use for voice interactions!

---

## 🛠️ Available Speech Tools

### 1. **text_to_speech** - Convert Text to Audio
Converts chatbot responses to speech audio files

### 2. **speech_to_text** - Convert Audio to Text  
Transcribes user voice input to text

### 3. **get_voices** - List Available Options
Lists supported languages and models

---

## 📋 **How Spring AI Uses Speech Tools**

### Architecture Flow

```
User Voice Input
       ↓
[Spring Boot Controller]
       ↓
[Save Audio File] → audio_input.wav
       ↓
[Call MCP: speech_to_text] → "Hello, what's the weather?"
       ↓
[Spring AI Chat] → Process request
       ↓
[AI Response] → "The weather in London is 20°C, sunny"
       ↓
[Call MCP: text_to_speech] → response.mp3
       ↓
[Return Audio to User]
```

---

## 💻 **Spring Boot Implementation**

### Step 1: Create Speech Service

```java
@Service
public class SpeechService {
    
    @Autowired
    private McpClient mcpClient;
    
    /**
     * Convert user audio to text (Speech-to-Text)
     */
    public String transcribeAudio(String audioFilePath) {
        Map<String, Object> params = Map.of(
            "audio_path", audioFilePath,
            "method", "google"  // or "whisper" for better accuracy
        );
        
        String result = mcpClient.callTool("speech_to_text", params);
        
        // Parse JSON response
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        if ("success".equals(json.get("status").getAsString())) {
            return json.get("transcription").getAsString();
        }
        
        throw new RuntimeException("Transcription failed: " + json.get("error"));
    }
    
    /**
     * Convert text to speech audio (Text-to-Speech)
     */
    public String generateSpeech(String text, String outputPath) {
        Map<String, Object> params = Map.of(
            "text", text,
            "output_path", outputPath,
            "lang", "en",
            "method", "google"
        );
        
        String result = mcpClient.callTool("text_to_speech", params);
        
        // Parse JSON response
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        if ("success".equals(json.get("status").getAsString())) {
            return json.get("output_file").getAsString();
        }
        
        throw new RuntimeException("TTS failed: " + json.get("error"));
    }
}
```

---

### Step 2: Create Voice Chat Controller

```java
@RestController
@RequestMapping("/api/voice")
public class VoiceChatController {
    
    @Autowired
    private SpeechService speechService;
    
    @Autowired
    private ChatClient chatClient;  // Spring AI
    
    /**
     * Voice chat endpoint
     * User uploads audio → Get text response + audio response
     */
    @PostMapping("/chat")
    public ResponseEntity<VoiceChatResponse> voiceChat(
            @RequestParam("audio") MultipartFile audioFile) throws IOException {
        
        // 1. Save uploaded audio
        String inputPath = "/tmp/user_audio_" + System.currentTimeMillis() + ".wav";
        audioFile.transferTo(new File(inputPath));
        
        // 2. Transcribe audio to text (STT)
        String userMessage = speechService.transcribeAudio(inputPath);
        log.info("User said: {}", userMessage);
        
        // 3. Get AI response using Spring AI
        String aiResponse = chatClient.prompt()
            .user(userMessage)
            .call()
            .content();
        
        log.info("AI response: {}", aiResponse);
        
        // 4. Convert AI response to speech (TTS)
        String outputPath = "/tmp/ai_response_" + System.currentTimeMillis() + ".mp3";
        String audioFilePath = speechService.generateSpeech(aiResponse, outputPath);
        
        // 5. Return both text and audio
        VoiceChatResponse response = new VoiceChatResponse();
        response.setUserText(userMessage);
        response.setAiText(aiResponse);
        response.setAudioUrl("/api/voice/audio/" + new File(audioFilePath).getName());
        
        return ResponseEntity.ok(response);
    }
    
    /**
     * Serve generated audio files
     */
    @GetMapping("/audio/{filename}")
    public ResponseEntity<Resource> getAudio(@PathVariable String filename) {
        File file = new File("/tmp/" + filename);
        Resource resource = new FileSystemResource(file);
        
        return ResponseEntity.ok()
            .contentType(MediaType.parseMediaType("audio/mpeg"))
            .header(HttpHeaders.CONTENT_DISPOSITION, 
                    "attachment; filename=\"" + filename + "\"")
            .body(resource);
    }
}
```

---

### Step 3: Response Model

```java
@Data
public class VoiceChatResponse {
    private String userText;      // What user said (transcribed)
    private String aiText;         // AI response text
    private String audioUrl;       // URL to download AI audio response
}
```

---

## 🌐 **Frontend Integration (React Example)**

```javascript
import React, { useState } from 'react';

function VoiceChat() {
  const [recording, setRecording] = useState(false);
  const [audioBlob, setAudioBlob] = useState(null);
  const [response, setResponse] = useState(null);
  
  // Start recording
  const startRecording = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const mediaRecorder = new MediaRecorder(stream);
    const chunks = [];
    
    mediaRecorder.ondataavailable = (e) => chunks.push(e.data);
    mediaRecorder.onstop = () => {
      const blob = new Blob(chunks, { type: 'audio/wav' });
      setAudioBlob(blob);
      sendAudioToServer(blob);
    };
    
    mediaRecorder.start();
    setRecording(true);
    
    // Stop after 10 seconds (or add stop button)
    setTimeout(() => {
      mediaRecorder.stop();
      setRecording(false);
    }, 10000);
  };
  
  // Send audio to Spring Boot
  const sendAudioToServer = async (blob) => {
    const formData = new FormData();
    formData.append('audio', blob, 'recording.wav');
    
    const response = await fetch('http://localhost:8080/api/voice/chat', {
      method: 'POST',
      body: formData
    });
    
    const data = await response.json();
    setResponse(data);
    
    // Play AI audio response
    const audio = new Audio(data.audioUrl);
    audio.play();
  };
  
  return (
    <div>
      <button onClick={startRecording} disabled={recording}>
        {recording ? '🎤 Recording...' : '🎤 Start Voice Chat'}
      </button>
      
      {response && (
        <div>
          <p><strong>You said:</strong> {response.userText}</p>
          <p><strong>AI:</strong> {response.aiText}</p>
          <audio controls src={response.audioUrl} />
        </div>
      )}
    </div>
  );
}
```

---

## 🔧 **Configuration**

### application.yml

```yaml
mcp:
  server:
    host: localhost
    port: 3000
    tools:
      - text_to_speech
      - speech_to_text
      
speech:
  temp-directory: /tmp/speech
  default-language: en
  tts-method: google  # google or local
  stt-method: google  # google or whisper
```

---

## 📊 **Tool Parameters Reference**

### text_to_speech
```json
{
  "tool": "text_to_speech",
  "arguments": {
    "text": "Hello, how can I help you today?",
    "output_path": "/tmp/response.mp3",
    "lang": "en",
    "method": "google"
  }
}
```

**Supported Languages:**
- `en` - English
- `es` - Spanish
- `fr` - French
- `de` - German
- `hi` - Hindi
- `ja` - Japanese
- `zh` - Chinese
- `ar` - Arabic

---

### speech_to_text
```json
{
  "tool": "speech_to_text",
  "arguments": {
    "audio_path": "/tmp/user_input.wav",
    "method": "google"
  }
}
```

**Methods:**
- `google` - Fast, free, good accuracy (recommended)
- `whisper` - OpenAI Whisper, highest accuracy (requires model download)

**Supported Formats:** WAV, MP3, FLAC, OGG, M4A

---

## 🎯 **Use Cases**

### 1. Voice-Enabled Chatbot
```
User speaks → Transcribe → AI processes → Generate audio response
```

### 2. Accessibility Features
```
Text responses → Convert to audio for visually impaired users
```

### 3. Multi-Language Support
```
User speaks in Spanish → Transcribe → Translate → Respond in English audio
```

### 4. Voice Commands
```
"Read my emails" → Transcribe → Execute → Speak results
```

---

## 🚀 **Quick Start Example**

### Simple Voice Chat

```java
@GetMapping("/test-speech")
public String testSpeech() {
    // 1. User speaks: "What's the weather?"
    String userAudio = "/path/to/user_audio.wav";
    String userText = speechService.transcribeAudio(userAudio);
    
    // 2. AI responds
    String aiResponse = "The weather is sunny, 25°C";
    
    // 3. Convert to audio
    String audioFile = speechService.generateSpeech(
        aiResponse, 
        "/tmp/response.mp3"
    );
    
    return "Audio saved to: " + audioFile;
}
```

---

## 📝 **Dependencies Installation**

### Python (MCP Server)
```bash
pip install gtts SpeechRecognition pyttsx3 PyAudio
```

### Optional (Higher Accuracy)
```bash
pip install openai-whisper
```

### Spring Boot (Maven)
```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
</dependency>
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-mcp</artifactId>
</dependency>
```

---

## ✅ **Testing**

### Test TTS
```bash
curl -X POST http://localhost:8080/api/voice/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world", "lang": "en"}'
```

### Test STT
```bash
curl -X POST http://localhost:8080/api/voice/stt \
  -F "audio=@recording.wav"
```

---

## 🎊 **Complete Voice Chat Flow**

```
1. User clicks microphone button
2. Browser records audio (5-10 seconds)
3. Upload audio to Spring Boot
4. Spring Boot calls MCP: speech_to_text
5. MCP transcribes: "What's the weather in London?"
6. Spring AI processes request
7. Spring AI response: "The weather in London is 20°C, sunny"
8. Spring Boot calls MCP: text_to_speech
9. MCP generates response.mp3
10. Return audio URL to frontend
11. Browser plays audio response
```

---

## 🎯 **Your MCP Server Now Supports:**

✅ **Text-to-Speech** - Convert AI responses to audio  
✅ **Speech-to-Text** - Transcribe user voice input  
✅ **Multiple Languages** - 12+ languages supported  
✅ **Multiple Methods** - Google TTS/STT, Whisper, local  
✅ **Spring AI Ready** - Easy integration with chatbot  

---

**Ready for full voice interaction in your Spring Boot chatbot!** 🎤🤖

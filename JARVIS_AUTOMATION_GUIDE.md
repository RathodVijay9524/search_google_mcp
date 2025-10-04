# 🤖 JARVIS System Automation - Spring AI Integration Guide

## Overview

Your MCP server now has **JARVIS-style laptop automation** capabilities! Control your Windows laptop through voice/text commands - open apps, play music, control volume, and more!

---

## 🛠️ Available Automation Tools (8 Tools)

### 1. **open_app** - Launch Applications
Open any installed application dynamically

### 2. **play_youtube** - YouTube Control
Search and play YouTube videos

### 3. **play_music** - Music Player
Play music on YouTube or Spotify

### 4. **open_website** - Browser Control
Open any website

### 5. **volume_control** - Audio Control
Adjust system volume

### 6. **open_explorer** - File Navigation
Open File Explorer

### 7. **run_system_command** - Command Execution
Execute system commands

### 8. **system_info** - System Monitoring
Get CPU, RAM, disk usage

---

## 🎬 **JARVIS in Action - Use Cases**

### **Scenario 1: Play Music**
```
User: "Hey JARVIS, play Imagine Dragons Believer"
AI: *Calls MCP play_music tool*
Result: Opens YouTube with the song playing
```

### **Scenario 2: Open Apps**
```
User: "Open Chrome"
AI: *Calls MCP open_app("chrome")*
Result: Google Chrome launches
```

### **Scenario 3: Volume Control**
```
User: "Increase volume"
AI: *Calls MCP volume_control("increase")*
Result: System volume increases by 10%
```

### **Scenario 4: System Check**
```
User: "How much RAM is being used?"
AI: *Calls MCP system_info*
Result: "Memory usage is at 65%"
```

---

## 💻 **Spring Boot Implementation**

### Step 1: Create Automation Service

```java
package com.example.jarvis.service;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.google.gson.*;
import java.util.*;

@Service
public class JarvisAutomationService {
    
    @Autowired
    private McpClient mcpClient;
    
    /**
     * Open any application
     */
    public AppResult openApplication(String appName) {
        Map<String, Object> params = Map.of("app_name", appName);
        
        String result = mcpClient.callTool("open_app", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        AppResult appResult = new AppResult();
        appResult.setStatus(json.get("status").getAsString());
        appResult.setApplication(json.get("application").getAsString());
        appResult.setMessage(json.get("message").getAsString());
        
        return appResult;
    }
    
    /**
     * Play music on YouTube or Spotify
     */
    public MusicResult playMusic(String songName, String service) {
        Map<String, Object> params = Map.of(
            "song_name", songName,
            "service", service
        );
        
        String result = mcpClient.callTool("play_music", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        MusicResult musicResult = new MusicResult();
        musicResult.setStatus(json.get("status").getAsString());
        musicResult.setSong(json.get("song").getAsString());
        musicResult.setService(json.get("service").getAsString());
        
        return musicResult;
    }
    
    /**
     * Play YouTube video
     */
    public YouTubeResult playYouTube(String query) {
        Map<String, Object> params = Map.of("query", query);
        
        String result = mcpClient.callTool("play_youtube", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        YouTubeResult youTubeResult = new YouTubeResult();
        youTubeResult.setQuery(json.get("query").getAsString());
        youTubeResult.setUrl(json.get("url").getAsString());
        
        return youTubeResult;
    }
    
    /**
     * Control system volume
     */
    public VolumeResult controlVolume(String action, Integer level) {
        Map<String, Object> params = new HashMap<>();
        params.put("action", action);
        if (level != null) {
            params.put("level", level);
        }
        
        String result = mcpClient.callTool("volume_control", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        VolumeResult volumeResult = new VolumeResult();
        volumeResult.setAction(json.get("action").getAsString());
        volumeResult.setCurrentVolume(json.get("current_volume").getAsInt());
        
        return volumeResult;
    }
    
    /**
     * Get system information
     */
    public SystemInfo getSystemInfo() {
        String result = mcpClient.callTool("system_info", Map.of());
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        SystemInfo systemInfo = new SystemInfo();
        systemInfo.setSystem(json.get("system").getAsString());
        systemInfo.setCpuUsage(json.get("cpu_usage").getAsString());
        
        JsonObject memory = json.getAsJsonObject("memory");
        systemInfo.setMemoryPercent(memory.get("percent").getAsString());
        
        return systemInfo;
    }
}
```

---

### Step 2: Create JARVIS Controller

```java
package com.example.jarvis.controller;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import com.example.jarvis.service.JarvisAutomationService;

@RestController
@RequestMapping("/api/jarvis")
public class JarvisController {
    
    @Autowired
    private JarvisAutomationService jarvisService;
    
    @Autowired
    private ChatClient chatClient;
    
    /**
     * JARVIS voice/text command endpoint
     */
    @PostMapping("/command")
    public JarvisResponse processCommand(@RequestBody JarvisRequest request) {
        String command = request.getCommand().toLowerCase();
        
        // Play music commands
        if (command.contains("play") && (command.contains("song") || command.contains("music"))) {
            String songName = extractSongName(command);
            MusicResult result = jarvisService.playMusic(songName, "youtube");
            return new JarvisResponse("Playing " + songName, result);
        }
        
        // Open application commands
        else if (command.contains("open")) {
            String appName = extractAppName(command);
            AppResult result = jarvisService.openApplication(appName);
            return new JarvisResponse("Opening " + appName, result);
        }
        
        // Volume control commands
        else if (command.contains("volume")) {
            if (command.contains("increase") || command.contains("up")) {
                VolumeResult result = jarvisService.controlVolume("increase", null);
                return new JarvisResponse("Volume increased", result);
            } else if (command.contains("decrease") || command.contains("down")) {
                VolumeResult result = jarvisService.controlVolume("decrease", null);
            } else if (command.contains("mute")) {
                VolumeResult result = jarvisService.controlVolume("mute", null);
                return new JarvisResponse("Muted", result);
            }
        }
        
        // System info commands
        else if (command.contains("system") || command.contains("usage") || command.contains("ram")) {
            SystemInfo info = jarvisService.getSystemInfo();
            return new JarvisResponse("System info retrieved", info);
        }
        
        // Default: Use AI to understand
        else {
            String aiResponse = chatClient.prompt()
                .user("User command: " + command + ". Determine what JARVIS action to take.")
                .call()
                .content();
            
            return new JarvisResponse(aiResponse, null);
        }
    }
    
    /**
     * Natural language JARVIS with full AI
     */
    @PostMapping("/ai")
    public JarvisResponse aiCommand(@RequestBody JarvisRequest request) {
        // Let AI decide which automation to use
        String aiPrompt = String.format(
            "User said: '%s'. " +
            "Available actions: open_app, play_music, play_youtube, volume_control, system_info. " +
            "Determine the action and parameters needed. Respond in JSON format.",
            request.getCommand()
        );
        
        String aiResponse = chatClient.prompt()
            .user(aiPrompt)
            .call()
            .content();
        
        // Parse AI response and execute
        JsonObject action = JsonParser.parseString(aiResponse).getAsJsonObject();
        String tool = action.get("tool").getAsString();
        
        switch (tool) {
            case "play_music":
                String song = action.get("song").getAsString();
                MusicResult musicResult = jarvisService.playMusic(song, "youtube");
                return new JarvisResponse("Playing " + song, musicResult);
                
            case "open_app":
                String app = action.get("app").getAsString();
                AppResult appResult = jarvisService.openApplication(app);
                return new JarvisResponse("Opening " + app, appResult);
                
            default:
                return new JarvisResponse(aiResponse, null);
        }
    }
    
    private String extractSongName(String command) {
        // Simple extraction logic
        return command.replace("play", "")
                     .replace("song", "")
                     .replace("music", "")
                     .trim();
    }
    
    private String extractAppName(String command) {
        return command.replace("open", "").trim();
    }
}
```

---

### Step 3: Response Models

```java
@Data
public class JarvisResponse {
    private String message;
    private Object result;
    private long timestamp;
    
    public JarvisResponse(String message, Object result) {
        this.message = message;
        this.result = result;
        this.timestamp = System.currentTimeMillis();
    }
}

@Data
public class JarvisRequest {
    private String command;
    private String userId;
}
```

---

## 🎯 **Supported Applications**

### Built-in Windows Apps
- **notepad** - Notepad
- **calculator** - Calculator
- **paint** - Paint
- **cmd** - Command Prompt
- **powershell** - PowerShell
- **explorer** - File Explorer

### Common Installed Apps
- **chrome** - Google Chrome
- **firefox** - Mozilla Firefox
- **edge** - Microsoft Edge
- **vscode** - Visual Studio Code
- **spotify** - Spotify
- **discord** - Discord
- **whatsapp** - WhatsApp Desktop
- **word** - Microsoft Word
- **excel** - Microsoft Excel

---

## 📊 **Tool Parameters Reference**

### open_app
```json
{
  "tool": "open_app",
  "arguments": {
    "app_name": "chrome"
  }
}
```

### play_music
```json
{
  "tool": "play_music",
  "arguments": {
    "song_name": "Imagine Dragons Believer",
    "service": "youtube"
  }
}
```

### play_youtube
```json
{
  "tool": "play_youtube",
  "arguments": {
    "query": "Python tutorial",
    "auto_play": true
  }
}
```

### volume_control
```json
{
  "tool": "volume_control",
  "arguments": {
    "action": "increase"
  }
}
```

**Actions:** `set`, `increase`, `decrease`, `mute`, `unmute`

### system_info
```json
{
  "tool": "system_info",
  "arguments": {}
}
```

---

## 🗣️ **Natural Language Examples**

### Music Commands
```
✅ "Play Bohemian Rhapsody"
✅ "Play Taylor Swift on Spotify"
✅ "Play some rock music"
✅ "Play the Avengers theme"
```

### App Commands
```
✅ "Open Chrome"
✅ "Launch Spotify"
✅ "Open Visual Studio Code"
✅ "Start Calculator"
```

### Volume Commands
```
✅ "Increase volume"
✅ "Turn it down"
✅ "Mute"
✅ "Set volume to 50"
```

### System Commands
```
✅ "How much RAM am I using?"
✅ "Check disk space"
✅ "What's my CPU usage?"
✅ "Show system info"
```

### YouTube Commands
```
✅ "Play Python tutorial on YouTube"
✅ "Show me Spring Boot videos"
✅ "Play workout music"
```

---

## 🎬 **Complete JARVIS Flow**

```java
@Service
public class CompleteJarvisService {
    
    /**
     * Full JARVIS workflow example
     */
    public String processVoiceCommand(String voiceInput) {
        // 1. Convert speech to text (if voice)
        String text = speechToText(voiceInput);
        
        // 2. AI understands intent
        String intent = analyzeIntent(text);
        
        // 3. Execute automation
        switch (intent) {
            case "PLAY_MUSIC":
                String song = extractSong(text);
                playMusic(song, "youtube");
                return "Playing " + song;
                
            case "OPEN_APP":
                String app = extractApp(text);
                openApplication(app);
                return "Opening " + app;
                
            case "VOLUME_CONTROL":
                String action = extractVolumeAction(text);
                controlVolume(action, null);
                return "Volume " + action;
                
            case "SYSTEM_INFO":
                SystemInfo info = getSystemInfo();
                return formatSystemInfo(info);
                
            default:
                return "I didn't understand that command";
        }
    }
}
```

---

## 🚀 **Frontend Integration (React Example)**

```javascript
import React, { useState } from 'react';

function JarvisInterface() {
  const [command, setCommand] = useState('');
  const [response, setResponse] = useState('');
  const [listening, setListening] = useState(false);
  
  // Voice recognition
  const startListening = () => {
    const recognition = new webkitSpeechRecognition();
    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setCommand(transcript);
      sendCommand(transcript);
    };
    recognition.start();
    setListening(true);
  };
  
  // Send command to Spring Boot
  const sendCommand = async (cmd) => {
    const response = await fetch('http://localhost:8080/api/jarvis/command', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ command: cmd })
    });
    
    const data = await response.json();
    setResponse(data.message);
    
    // Speak response
    const speech = new SpeechSynthesisUtterance(data.message);
    window.speechSynthesis.speak(speech);
  };
  
  return (
    <div className="jarvis-interface">
      <h1>🤖 JARVIS Assistant</h1>
      
      <button onClick={startListening} disabled={listening}>
        {listening ? '🎤 Listening...' : '🎤 Talk to JARVIS'}
      </button>
      
      <input 
        type="text"
        value={command}
        onChange={(e) => setCommand(e.target.value)}
        placeholder="Type command or click mic..."
      />
      
      <button onClick={() => sendCommand(command)}>
        Send Command
      </button>
      
      <div className="response">
        <h3>JARVIS:</h3>
        <p>{response}</p>
      </div>
      
      <div className="quick-commands">
        <h3>Quick Commands:</h3>
        <button onClick={() => sendCommand('Play Imagine Dragons')}>
          🎵 Play Music
        </button>
        <button onClick={() => sendCommand('Open Chrome')}>
          🌐 Open Chrome
        </button>
        <button onClick={() => sendCommand('Increase volume')}>
          🔊 Volume Up
        </button>
        <button onClick={() => sendCommand('System info')}>
          💻 System Info
        </button>
      </div>
    </div>
  );
}
```

---

## ⚙️ **Configuration**

### application.yml

```yaml
jarvis:
  automation:
    enabled: true
    safe-mode: true  # Restrict dangerous commands
    allowed-apps:
      - chrome
      - spotify
      - vscode
      - notepad
      - calculator
    
  voice:
    enabled: true
    language: en-US
    
  music:
    default-service: youtube
    auto-play: true
```

---

## 🔒 **Security & Safety**

### Safe Mode Implementation

```java
@Component
public class JarvisSafetyFilter {
    
    @Value("${jarvis.automation.safe-mode}")
    private boolean safeMode;
    
    private List<String> dangerousCommands = List.of(
        "format", "delete", "rm -rf", "shutdown"
    );
    
    public boolean isCommandSafe(String command) {
        if (!safeMode) return true;
        
        for (String dangerous : dangerousCommands) {
            if (command.toLowerCase().contains(dangerous)) {
                return false;
            }
        }
        
        return true;
    }
}
```

---

## 📝 **Testing**

### Test Commands

```bash
# Music
curl -X POST http://localhost:8080/api/jarvis/command \
  -H "Content-Type: application/json" \
  -d '{"command":"Play Imagine Dragons"}'

# App
curl -X POST http://localhost:8080/api/jarvis/command \
  -H "Content-Type: application/json" \
  -d '{"command":"Open Chrome"}'

# Volume
curl -X POST http://localhost:8080/api/jarvis/command \
  -H "Content-Type: application/json" \
  -d '{"command":"Increase volume"}'
```

---

## ✅ **Your JARVIS Capabilities**

✅ **Play Music** - YouTube, Spotify  
✅ **Open Apps** - 15+ common apps  
✅ **Control Volume** - Increase, decrease, mute  
✅ **YouTube** - Search and play videos  
✅ **Websites** - Open any website  
✅ **File Explorer** - Navigate directories  
✅ **System Commands** - Execute commands  
✅ **System Monitoring** - CPU, RAM, Disk  

---

**🤖 You now have a real JARVIS assistant for your laptop!**

**Total Automation Tools: 8** 🎬🎵🔊💻

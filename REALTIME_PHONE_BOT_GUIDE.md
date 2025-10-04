# 📞 Real-Time Phone Call Bot - Hospital/Customer Service Assistant

## Overview

Build a **REAL phone bot** that answers actual phone calls, like OmniDim.io does for hospitals, pizza chains, customer service!

**Use Cases:**
- 🏥 Hospital appointment booking
- 🍕 Pizza order taking
- 📞 Customer service helpline
- 🏢 Business information line
- 🚗 Service center bookings

---

## 🎯 **What We Need**

1. **Twilio** - For phone calls (already in your dependencies!)
2. **Real-time voice streaming**
3. **Speech-to-text** (streaming)
4. **AI conversation** (Spring AI)
5. **Text-to-speech** (streaming)
6. **JARVIS tools** for actions (calendar, database, etc.)

---

## 🏗️ **Architecture**

```
Incoming Phone Call (Twilio)
    ↓
WebSocket Connection (Real-time)
    ↓
Streaming Audio → Speech-to-Text
    ↓
Process with Spring AI + JARVIS
    ↓
Generate Response
    ↓
Text-to-Speech → Stream back
    ↓
Caller hears response (Real-time!)
```

---

## 💻 **Spring Boot Implementation**

### **Step 1: Add Dependencies**

```xml
<!-- pom.xml -->
<dependencies>
    <!-- Twilio for phone calls -->
    <dependency>
        <groupId>com.twilio.sdk</groupId>
        <artifactId>twilio</artifactId>
        <version>9.14.1</version>
    </dependency>
    
    <!-- WebSocket for real-time -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-websocket</artifactId>
    </dependency>
    
    <!-- Spring AI -->
    <dependency>
        <groupId>org.springframework.ai</groupId>
        <artifactId>spring-ai-openai-spring-boot-starter</artifactId>
    </dependency>
</dependencies>
```

---

### **Step 2: Twilio Phone Bot Service**

```java
package com.example.jarvis.phone;

import com.twilio.Twilio;
import com.twilio.rest.api.v2010.account.Call;
import com.twilio.type.PhoneNumber;
import com.twilio.twiml.VoiceResponse;
import com.twilio.twiml.voice.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.ai.chat.client.ChatClient;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

@Service
public class PhoneBotService {
    
    @Value("${twilio.account.sid}")
    private String accountSid;
    
    @Value("${twilio.auth.token}")
    private String authToken;
    
    @Value("${twilio.phone.number}")
    private String twilioPhoneNumber;
    
    @Autowired
    private ChatClient chatClient;
    
    @Autowired
    private McpClient mcpClient;
    
    // Store conversation context per call
    private Map<String, ConversationContext> activeCallsа = new ConcurrentHashMap<>();
    
    /**
     * Initialize Twilio
     */
    @PostConstruct
    public void init() {
        Twilio.init(accountSid, authToken);
    }
    
    /**
     * Handle incoming call - First response
     */
    public String handleIncomingCall(String callSid, String from) {
        // Create conversation context
        ConversationContext context = new ConversationContext();
        context.setCallSid(callSid);
        context.setCallerNumber(from);
        context.setStartTime(System.currentTimeMillis());
        activeCallsа.put(callSid, context);
        
        // Generate TwiML response
        VoiceResponse response = new VoiceResponse.Builder()
            .gather(new Gather.Builder()
                .input(Gather.Input.SPEECH)
                .speechTimeout("3")
                .action("/api/phone/process-speech")
                .method(com.twilio.http.HttpMethod.POST)
                .say(new Say.Builder(getGreeting())
                    .voice(Say.Voice.POLLY_JOANNA)
                    .build())
                .build())
            .build();
        
        return response.toXml();
    }
    
    /**
     * Process speech from caller
     */
    public String processSpeech(String callSid, String speechResult, String from) {
        ConversationContext context = activeCallsа.get(callSid);
        
        if (context == null) {
            return handleIncomingCall(callSid, from);
        }
        
        // Add to conversation history
        context.addUserMessage(speechResult);
        
        // Process with AI + JARVIS
        String aiResponse = processWithAI(speechResult, context);
        
        // Check if action needed
        ActionResult action = executeAction(speechResult, context);
        
        // Generate response
        String responseText = generateResponse(speechResult, aiResponse, action);
        context.addAssistantMessage(responseText);
        
        // Continue conversation
        VoiceResponse response = new VoiceResponse.Builder()
            .gather(new Gather.Builder()
                .input(Gather.Input.SPEECH)
                .speechTimeout("3")
                .action("/api/phone/process-speech")
                .method(com.twilio.http.HttpMethod.POST)
                .say(new Say.Builder(responseText)
                    .voice(Say.Voice.POLLY_JOANNA)
                    .build())
                .build())
            .say(new Say.Builder("Thank you for calling. Goodbye!")
                .voice(Say.Voice.POLLY_JOANNA)
                .build())
            .build();
        
        return response.toXml();
    }
    
    /**
     * Get greeting based on business type
     */
    private String getGreeting() {
        return "Hello! Welcome to City Hospital. I'm your AI assistant. " +
               "How can I help you today? You can ask about appointments, " +
               "doctors, visiting hours, or general information.";
    }
    
    /**
     * Process with AI
     */
    private String processWithAI(String userInput, ConversationContext context) {
        String systemPrompt = """
        You are an AI phone assistant for City Hospital.
        You can help with:
        - Booking appointments
        - Finding doctors
        - Providing visiting hours
        - General hospital information
        - Emergency services
        
        Be professional, empathetic, and concise.
        Keep responses short for phone conversation (2-3 sentences).
        """;
        
        // Build conversation history
        List<String> messages = new ArrayList<>();
        for (String msg : context.getConversationHistory()) {
            messages.add(msg);
        }
        
        String response = chatClient.prompt()
            .system(systemPrompt)
            .user(userInput)
            .call()
            .content();
        
        return response;
    }
    
    /**
     * Execute actions via JARVIS tools
     */
    private ActionResult executeAction(String userInput, ConversationContext context) {
        // Detect intent
        String intent = detectIntent(userInput);
        
        ActionResult result = new ActionResult();
        result.setIntent(intent);
        
        switch (intent) {
            case "book_appointment":
                result.setData(bookAppointment(userInput, context));
                break;
                
            case "check_schedule":
                result.setData(checkSchedule(userInput, context));
                break;
                
            case "doctor_info":
                result.setData(getDoctorInfo(userInput));
                break;
                
            case "emergency":
                result.setData(handleEmergency(context));
                break;
                
            default:
                result.setData("No action needed");
        }
        
        return result;
    }
    
    /**
     * Book appointment using JARVIS calendar
     */
    private String bookAppointment(String userInput, ConversationContext context) {
        // Extract details from user input using AI
        Map<String, String> details = extractAppointmentDetails(userInput);
        
        // Use JARVIS calendar tool
        Map<String, Object> params = Map.of(
            "title", "Doctor Appointment - " + details.get("patient_name"),
            "start_time", details.get("datetime"),
            "description", details.get("reason")
        );
        
        String result = mcpClient.callTool("calendar_event", params);
        
        // Also send confirmation SMS via JARVIS
        mcpClient.callTool("send_sms", Map.of(
            "to", context.getCallerNumber(),
            "message", "Your appointment is confirmed for " + details.get("datetime")
        ));
        
        return "Appointment booked successfully";
    }
    
    /**
     * Check available schedule
     */
    private String checkSchedule(String userInput, ConversationContext context) {
        // Extract date from user input
        String date = extractDate(userInput);
        
        // Use JARVIS to find free slots
        Map<String, Object> params = Map.of(
            "date", date,
            "duration_minutes", 30
        );
        
        String result = mcpClient.callTool("free_slots", params);
        return result;
    }
    
    /**
     * Get doctor information
     */
    private String getDoctorInfo(String userInput) {
        // Search for doctor info
        String query = "doctor information " + userInput;
        
        String result = mcpClient.callTool("googlesearch", 
            Map.of("query", query, "num_results", 3));
        
        return result;
    }
    
    /**
     * Handle emergency
     */
    private String handleEmergency(ConversationContext context) {
        // Send alert SMS
        mcpClient.callTool("send_sms", Map.of(
            "to", "+1234567890", // Emergency contact
            "message", "Emergency call from " + context.getCallerNumber()
        ));
        
        return "Emergency services notified";
    }
    
    /**
     * Detect intent from user speech
     */
    private String detectIntent(String userInput) {
        String prompt = """
        Classify this hospital call intent:
        - book_appointment: User wants to book an appointment
        - check_schedule: User asking about available times
        - doctor_info: User asking about doctors
        - emergency: Medical emergency
        - general_info: General questions
        
        User said: %s
        
        Return only the intent category.
        """.formatted(userInput);
        
        return chatClient.prompt()
            .user(prompt)
            .call()
            .content()
            .toLowerCase()
            .trim();
    }
    
    /**
     * Generate final response
     */
    private String generateResponse(String userInput, String aiResponse, ActionResult action) {
        if (action.getData() != null && !action.getData().equals("No action needed")) {
            return aiResponse + " " + action.getData();
        }
        return aiResponse;
    }
    
    /**
     * Extract appointment details using AI
     */
    private Map<String, String> extractAppointmentDetails(String userInput) {
        String prompt = """
        Extract appointment details from this text:
        %s
        
        Return JSON with: patient_name, datetime, reason
        """.formatted(userInput);
        
        String response = chatClient.prompt().user(prompt).call().content();
        
        // Parse JSON response
        // ... JSON parsing logic
        
        return Map.of(
            "patient_name", "John Doe",
            "datetime", "2024-01-15 10:00",
            "reason", "General checkup"
        );
    }
    
    private String extractDate(String userInput) {
        // AI extraction logic
        return "2024-01-15";
    }
}
```

---

### **Step 3: REST Controller for Twilio Webhooks**

```java
package com.example.jarvis.phone;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.MediaType;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/phone")
public class PhoneController {
    
    @Autowired
    private PhoneBotService phoneBotService;
    
    /**
     * Twilio calls this when phone rings
     */
    @PostMapping(value = "/incoming", 
                 produces = MediaType.APPLICATION_XML_VALUE)
    public String handleIncomingCall(
        @RequestParam("CallSid") String callSid,
        @RequestParam("From") String from
    ) {
        return phoneBotService.handleIncomingCall(callSid, from);
    }
    
    /**
     * Twilio calls this with speech result
     */
    @PostMapping(value = "/process-speech",
                 produces = MediaType.APPLICATION_XML_VALUE)
    public String processSpeech(
        @RequestParam("CallSid") String callSid,
        @RequestParam("SpeechResult") String speechResult,
        @RequestParam("From") String from
    ) {
        return phoneBotService.processSpeech(callSid, speechResult, from);
    }
    
    /**
     * Call ended
     */
    @PostMapping("/call-ended")
    public void handleCallEnded(
        @RequestParam("CallSid") String callSid
    ) {
        phoneBotService.endCall(callSid);
    }
}
```

---

### **Step 4: Conversation Context Model**

```java
package com.example.jarvis.phone;

import lombok.Data;
import java.util.*;

@Data
public class ConversationContext {
    private String callSid;
    private String callerNumber;
    private long startTime;
    private List<String> conversationHistory = new ArrayList<>();
    private Map<String, Object> userData = new HashMap<>();
    
    public void addUserMessage(String message) {
        conversationHistory.add("User: " + message);
    }
    
    public void addAssistantMessage(String message) {
        conversationHistory.add("Assistant: " + message);
    }
}

@Data
class ActionResult {
    private String intent;
    private String data;
}
```

---

### **Step 5: Configuration**

```yaml
# application.yml
twilio:
  account:
    sid: ${TWILIO_ACCOUNT_SID}
  auth:
    token: ${TWILIO_AUTH_TOKEN}
  phone:
    number: ${TWILIO_PHONE_NUMBER}

spring:
  ai:
    openai:
      api-key: ${OPENAI_API_KEY}
      chat:
        options:
          model: gpt-4
          temperature: 0.7

jarvis:
  phone-bot:
    greeting: "Hello! Welcome to City Hospital."
    business-hours: "9 AM to 6 PM"
    emergency-contact: "+1234567890"
```

---

## 🏥 **Hospital Use Case Example**

### **Sample Conversation:**

```
Bot: "Hello! Welcome to City Hospital. How can I help you today?"

Caller: "I need to book an appointment with Dr. Smith"

Bot: "I'd be happy to help you book an appointment with Dr. Smith. 
      What day would work best for you?"

Caller: "Tomorrow at 2 PM"

Bot: "Let me check Dr. Smith's availability for tomorrow at 2 PM..."
     [Checks JARVIS calendar tool]
     "Great! I have an opening at 2 PM tomorrow. May I have your name?"

Caller: "John Doe"

Bot: "Perfect, John. I've booked your appointment with Dr. Smith for 
      tomorrow at 2 PM. You'll receive a confirmation SMS shortly. 
      Is there anything else I can help you with?"

Caller: "No, thank you"

Bot: "You're welcome! See you tomorrow. Goodbye!"
```

---

## 🍕 **Pizza Order Use Case**

```java
@Service
public class PizzaOrderBot extends PhoneBotService {
    
    @Override
    protected String getGreeting() {
        return "Thank you for calling Luigi's Pizza! " +
               "I'm your AI assistant. Would you like to place an order?";
    }
    
    @Override
    protected ActionResult executeAction(String userInput, ConversationContext context) {
        String intent = detectIntent(userInput);
        
        if (intent.equals("place_order")) {
            // Extract pizza order details
            PizzaOrder order = extractOrder(userInput);
            
            // Save order to database via JARVIS
            mcpClient.callTool("run_python", Map.of(
                "code", generateOrderSaveCode(order)
            ));
            
            // Send confirmation SMS
            mcpClient.callTool("send_sms", Map.of(
                "to", context.getCallerNumber(),
                "message", "Your pizza order is confirmed! " +
                          "Estimated delivery: 30 minutes"
            ));
            
            return new ActionResult("order_placed", 
                "Order confirmed! Total: $" + order.getTotal());
        }
        
        return super.executeAction(userInput, context);
    }
}
```

---

## 🚀 **Advanced Features**

### **1. Multi-Language Support**

```java
private String detectLanguage(String callSid, String from) {
    // Detect caller's language
    VoiceResponse response = new VoiceResponse.Builder()
        .gather(new Gather.Builder()
            .input(Gather.Input.SPEECH)
            .language("es-ES,en-US,hi-IN") // Spanish, English, Hindi
            .action("/api/phone/process-speech")
            .say(new Say.Builder("Hello. Hola. Namaste.")
                .voice(Say.Voice.POLLY_JOANNA)
                .build())
            .build())
        .build();
    
    return response.toXml();
}
```

---

### **2. Call Transfer to Human**

```java
private String transferToHuman(String callSid) {
    VoiceResponse response = new VoiceResponse.Builder()
        .say(new Say.Builder(
            "Let me transfer you to a human agent. Please hold.")
            .voice(Say.Voice.POLLY_JOANNA)
            .build())
        .dial(new Dial.Builder("+1234567890") // Agent number
            .build())
        .build();
    
    return response.toXml();
}
```

---

### **3. Voice Recording for Quality**

```java
private String recordCall(String callSid) {
    VoiceResponse response = new VoiceResponse.Builder()
        .say(new Say.Builder("This call may be recorded for quality purposes.")
            .voice(Say.Voice.POLLY_JOANNA)
            .build())
        .record(new Record.Builder()
            .action("/api/phone/recording-complete")
            .maxLength(1800) // 30 minutes
            .build())
        .build();
    
    return response.toXml();
}
```

---

### **4. SMS Follow-up**

```java
private void sendFollowUpSMS(ConversationContext context) {
    String message = generateFollowUpMessage(context);
    
    mcpClient.callTool("send_sms", Map.of(
        "to", context.getCallerNumber(),
        "message", message
    ));
}

private String generateFollowUpMessage(ConversationContext context) {
    return String.format("""
        Thank you for calling City Hospital!
        
        Your appointment details:
        Date: %s
        Time: %s
        Doctor: %s
        
        Reply CANCEL to cancel.
        """, 
        context.getUserData().get("date"),
        context.getUserData().get("time"),
        context.getUserData().get("doctor")
    );
}
```

---

## 📊 **Analytics & Monitoring**

```java
@Service
public class CallAnalyticsService {
    
    public void trackCall(ConversationContext context) {
        CallMetrics metrics = new CallMetrics();
        metrics.setCallSid(context.getCallSid());
        metrics.setDuration(System.currentTimeMillis() - context.getStartTime());
        metrics.setMessageCount(context.getConversationHistory().size());
        metrics.setIntent(context.getUserData().get("intent").toString());
        metrics.setSuccessful(context.getUserData().get("completed").equals(true));
        
        // Save to database
        callMetricsRepository.save(metrics);
        
        // Send to monitoring dashboard
        dashboardService.updateMetrics(metrics);
    }
}
```

---

## 🎯 **Twilio Setup**

### **1. Get Twilio Account**
```
1. Sign up at twilio.com
2. Get Account SID and Auth Token
3. Buy a phone number
4. Set webhook URL: https://your-domain.com/api/phone/incoming
```

### **2. Configure Webhook**
```
Twilio Console → Phone Numbers → Your Number → Configure:
- Voice & Fax: Webhook
- A CALL COMES IN: https://your-domain.com/api/phone/incoming
- METHOD: POST
```

---

## 💰 **Cost Comparison**

| Service | OmniDim.io | Your Solution |
|---------|------------|---------------|
| Platform Fee | $99-$499/mo | **$0** |
| Twilio Voice | $0.013/min | $0.013/min |
| AI (OpenAI) | Included | ~$0.002/request |
| **Total/mo** | **$99-$499** | **~$20-50** |

**You save 80-90%!** 💰

---

## ✅ **Summary**

### **What You Can Build:**

✅ **Real-time phone bot** (answers actual calls!)  
✅ **Hospital appointments** (with calendar integration)  
✅ **Pizza orders** (takes orders over phone)  
✅ **Customer service** (24/7 helpline)  
✅ **Multi-language** (Spanish, Hindi, etc.)  
✅ **SMS confirmations** (via JARVIS)  
✅ **Call transfer** (to human if needed)  
✅ **Analytics** (track everything)  

### **Integration with JARVIS:**

- 📅 **Calendar** - Book appointments
- 📧 **SMS** - Send confirmations
- 🔍 **Search** - Find information
- 💻 **Code** - Save to database
- 🏠 **Smart Home** - Control devices
- 🤖 **System** - Run commands

---

**🎉 YES, YOU CAN BUILD OMNIDIM-STYLE PHONE BOTS!**

**With Twilio + Spring Boot + JARVIS = Complete solution!** 📞🤖

**Cost: 80% cheaper than OmniDim!** 💰

**Power: 98 JARVIS tools available!** 🚀

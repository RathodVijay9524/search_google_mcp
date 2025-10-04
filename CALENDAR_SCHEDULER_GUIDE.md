# 📅⏰ Calendar & Task Scheduler - Complete Integration Guide

## Overview

Your JARVIS MCP server now has **Calendar Integration** and **Task Scheduler** - complete time management and automation capabilities!

---

## 🎯 **What You Can Do Now**

### **Calendar Integration Capabilities** 📅
✅ **Create Events** - Schedule calendar events with time, location, attendees  
✅ **View Schedule** - Check today's events and upcoming meetings  
✅ **Schedule Meetings** - Coordinate meetings with multiple participants  
✅ **Find Free Slots** - Check availability for scheduling  
✅ **Cancel Events** - Remove or reschedule events  
✅ **Next Meeting** - Quick check for upcoming appointment  

### **Task Scheduler Capabilities** ⏰
✅ **Schedule Tasks** - One-time or recurring task automation  
✅ **Recurring Jobs** - Hourly, daily, weekly, monthly schedules  
✅ **Task Management** - List, pause, resume, cancel tasks  
✅ **Reminders** - Set notification reminders  
✅ **Task Monitoring** - View upcoming scheduled tasks  

---

## 📊 **COMPLETE TOOL COUNT: 63 TOOLS**

| Category | Tools | Count |
|----------|-------|-------|
| **🔍 Google Search** | googlesearch, quicksearch, searchdetails | 3 |
| **🌤️ Weather** | weather, quickweather, forecast | 3 |
| **⏰ DateTime** | datetime_now, datetime_simple, convert_timezone, date_diff, add_time | 5 |
| **🌐 Web Fetch** | fetch, fetch_text, fetch_multiple | 3 |
| **🎤 Speech** | text_to_speech, speech_to_text, get_voices | 3 |
| **📧 Communication** | send_email, send_sms, send_whatsapp, send_bulk, get_comm_config | 5 |
| **🤖 System Automation** | open_app, play_youtube, play_music, open_website, volume_control, open_explorer, run_system_command, system_info | 8 |
| **👁️ AI Vision** | screenshot, ocr_screen, analyze_screen, find_text, detect_ui, screen_colors | 6 |
| **🌐 Browser Auto** | start_browser, browse_to, browser_click, browser_fill, browser_extract, browser_links, browser_screenshot, browser_js, browser_info, browser_close | 10 |
| **📅 Calendar** | calendar_event, today_events, upcoming_events, meeting_schedule, free_slots, cancel_calendar_event, next_meeting | 7 ⭐ |
| **⏰ Scheduler** | task_schedule, recurring_task, list_tasks, task_details, task_cancel, task_pause, task_resume, reminder, next_tasks | 9 ⭐ |
| **💚 System** | health | 1 |
| **TOTAL** | | **63 Tools** |

---

## 💻 **Spring Boot Implementation**

### Step 1: Create Calendar Service

```java
package com.example.jarvis.service;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.google.gson.*;
import java.util.*;

@Service
public class CalendarService {
    
    @Autowired
    private McpClient mcpClient;
    
    /**
     * Get today's schedule
     */
    public List<CalendarEvent> getTodaySchedule() {
        String result = mcpClient.callTool("today_events", Map.of());
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        List<CalendarEvent> events = new ArrayList<>();
        JsonArray eventsArray = json.getAsJsonArray("events");
        
        for (JsonElement event : eventsArray) {
            JsonObject obj = event.getAsJsonObject();
            CalendarEvent calEvent = new CalendarEvent();
            calEvent.setTitle(obj.get("title").getAsString());
            calEvent.setStartTime(obj.get("start_time").getAsString());
            calEvent.setLocation(obj.get("location").getAsString());
            events.add(calEvent);
        }
        
        return events;
    }
    
    /**
     * Schedule meeting
     */
    public MeetingResult scheduleMeeting(
        String title,
        List<String> participants,
        int duration,
        String preferredTime
    ) {
        Map<String, Object> params = new HashMap<>();
        params.put("title", title);
        params.put("participants", String.join(",", participants));
        params.put("duration_minutes", duration);
        
        if (preferredTime != null) {
            params.put("preferred_time", preferredTime);
        }
        
        String result = mcpClient.callTool("meeting_schedule", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        MeetingResult meeting = new MeetingResult();
        meeting.setMeetingId(json.get("meeting_id").getAsString());
        meeting.setStartTime(json.get("start_time").getAsString());
        meeting.setMeetingLink(json.get("meeting_link").getAsString());
        
        return meeting;
    }
    
    /**
     * Create calendar event
     */
    public EventResult createEvent(
        String title,
        String startTime,
        String location,
        List<String> attendees
    ) {
        Map<String, Object> params = new HashMap<>();
        params.put("title", title);
        params.put("start_time", startTime);
        params.put("location", location);
        
        if (attendees != null && !attendees.isEmpty()) {
            params.put("attendees", String.join(",", attendees));
        }
        
        String result = mcpClient.callTool("calendar_event", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        EventResult event = new EventResult();
        event.setEventId(json.get("event_id").getAsString());
        event.setTitle(json.get("title").getAsString());
        event.setStartTime(json.get("start_time").getAsString());
        
        return event;
    }
    
    /**
     * Get next meeting
     */
    public NextMeeting getNextMeeting() {
        String result = mcpClient.callTool("next_meeting", Map.of());
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        NextMeeting meeting = new NextMeeting();
        meeting.setTitle(json.get("title").getAsString());
        meeting.setStartTime(json.get("start_time").getAsString());
        meeting.setMinutesUntil(json.get("minutes_until").getAsInt());
        
        return meeting;
    }
}
```

---

### Step 2: Create Task Scheduler Service

```java
package com.example.jarvis.service;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.google.gson.*;
import java.util.*;

@Service
public class TaskSchedulerService {
    
    @Autowired
    private McpClient mcpClient;
    
    /**
     * Schedule one-time task
     */
    public TaskResult scheduleTask(
        String taskName,
        String command,
        String scheduleTime
    ) {
        Map<String, Object> params = Map.of(
            "task_name", taskName,
            "command", command,
            "schedule_time", scheduleTime,
            "task_type", "once"
        );
        
        String result = mcpClient.callTool("task_schedule", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        TaskResult task = new TaskResult();
        task.setTaskId(json.get("task_id").getAsString());
        task.setTaskName(json.get("task_name").getAsString());
        task.setScheduleTime(json.get("schedule_time").getAsString());
        
        return task;
    }
    
    /**
     * Schedule recurring task
     */
    public TaskResult scheduleRecurringTask(
        String taskName,
        String command,
        String interval
    ) {
        Map<String, Object> params = Map.of(
            "task_name", taskName,
            "command", command,
            "interval", interval
        );
        
        String result = mcpClient.callTool("recurring_task", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        TaskResult task = new TaskResult();
        task.setTaskId(json.get("task_id").getAsString());
        task.setTaskName(json.get("task_name").getAsString());
        task.setInterval(json.get("interval").getAsString());
        task.setNextRun(json.get("next_run").getAsString());
        
        return task;
    }
    
    /**
     * Create reminder
     */
    public ReminderResult createReminder(
        String reminderText,
        String remindAt,
        boolean repeat
    ) {
        Map<String, Object> params = Map.of(
            "reminder_text", reminderText,
            "remind_at", remindAt,
            "repeat", repeat
        );
        
        String result = mcpClient.callTool("reminder", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        ReminderResult reminder = new ReminderResult();
        reminder.setTaskId(json.get("task_id").getAsString());
        reminder.setMessage(json.get("message").getAsString());
        
        return reminder;
    }
    
    /**
     * List all tasks
     */
    public List<Task> listTasks(String status) {
        Map<String, Object> params = Map.of("status", status);
        
        String result = mcpClient.callTool("list_tasks", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        List<Task> tasks = new ArrayList<>();
        JsonArray tasksArray = json.getAsJsonArray("tasks");
        
        for (JsonElement taskEl : tasksArray) {
            JsonObject obj = taskEl.getAsJsonObject();
            Task task = new Task();
            task.setTaskId(obj.get("task_id").getAsString());
            task.setTaskName(obj.get("task_name").getAsString());
            task.setStatus(obj.get("status").getAsString());
            task.setNextRun(obj.get("next_run").getAsString());
            tasks.add(task);
        }
        
        return tasks;
    }
    
    /**
     * Cancel task
     */
    public boolean cancelTask(String taskId) {
        Map<String, Object> params = Map.of("task_id", taskId);
        
        String result = mcpClient.callTool("task_cancel", params);
        JsonObject json = JsonParser.parseString(result).getAsJsonObject();
        
        return "success".equals(json.get("status").getAsString());
    }
}
```

---

## 🎬 **Real-World Use Cases**

### **Use Case 1: Morning Briefing**

```java
@Service
public class MorningBriefingService {
    
    @Autowired
    private CalendarService calendarService;
    
    @Autowired
    private TaskSchedulerService taskScheduler;
    
    public MorningBriefing getDailyBriefing() {
        // 1. Get today's calendar
        List<CalendarEvent> events = calendarService.getTodaySchedule();
        
        // 2. Get next meeting
        NextMeeting nextMeeting = calendarService.getNextMeeting();
        
        // 3. Get upcoming tasks
        String tasksResult = mcpClient.callTool("next_tasks", 
            Map.of("count", 5));
        
        return new MorningBriefing(events, nextMeeting, tasks);
    }
}
```

---

### **Use Case 2: Automated Scheduling**

```java
@RestController
@RequestMapping("/api/schedule")
public class ScheduleController {
    
    @Autowired
    private CalendarService calendarService;
    
    @PostMapping("/meeting")
    public ResponseEntity<MeetingResult> scheduleMeeting(
        @RequestBody MeetingRequest request
    ) {
        // Find free slots
        String freeSlots = mcpClient.callTool("free_slots", Map.of(
            "date", request.getDate(),
            "duration_minutes", request.getDuration()
        ));
        
        // Parse and pick first available
        JsonObject slots = JsonParser.parseString(freeSlots).getAsJsonObject();
        JsonArray available = slots.getAsJsonArray("free_slots");
        
        if (available.size() > 0) {
            String preferredTime = available.get(0).getAsJsonObject()
                .get("start_time").getAsString();
            
            // Schedule meeting
            MeetingResult meeting = calendarService.scheduleMeeting(
                request.getTitle(),
                request.getParticipants(),
                request.getDuration(),
                preferredTime
            );
            
            return ResponseEntity.ok(meeting);
        }
        
        return ResponseEntity.badRequest().build();
    }
}
```

---

### **Use Case 3: DevOps Automation**

```java
@Service
public class DevOpsAutomationService {
    
    @Autowired
    private TaskSchedulerService taskScheduler;
    
    @PostConstruct
    public void setupAutomation() {
        // 1. Daily backup at 2 AM
        taskScheduler.scheduleRecurringTask(
            "Daily Database Backup",
            "backup_database.sh",
            "daily"
        );
        
        // 2. Hourly health checks
        taskScheduler.scheduleRecurringTask(
            "System Health Check",
            "check_health.py",
            "hourly"
        );
        
        // 3. Weekly dependency updates
        taskScheduler.scheduleRecurringTask(
            "Dependency Updates",
            "update_dependencies.sh",
            "weekly"
        );
        
        // 4. Monthly security scans
        taskScheduler.scheduleRecurringTask(
            "Security Scan",
            "run_security_scan.sh",
            "monthly"
        );
    }
}
```

---

### **Use Case 4: Meeting Reminders**

```java
@Service
public class MeetingReminderService {
    
    @Autowired
    private CalendarService calendarService;
    
    @Autowired
    private TaskSchedulerService taskScheduler;
    
    @Autowired
    private NotificationService notificationService;
    
    @Scheduled(fixedRate = 300000) // Every 5 minutes
    public void checkUpcomingMeetings() {
        NextMeeting meeting = calendarService.getNextMeeting();
        
        // If meeting is within 10 minutes, send reminder
        if (meeting.getMinutesUntil() <= 10 && meeting.getMinutesUntil() > 5) {
            notificationService.sendAlert(
                "Meeting Reminder",
                "You have '" + meeting.getTitle() + "' in " + 
                meeting.getMinutesUntil() + " minutes"
            );
        }
    }
}
```

---

## 🗣️ **Natural Language JARVIS Commands**

### **Calendar Commands**

```
✅ "JARVIS, what's on my calendar today?"
   → Calls today_events → Shows today's schedule

✅ "Schedule a meeting with the team tomorrow at 2 PM"
   → Calls meeting_schedule → Creates meeting

✅ "When is my next meeting?"
   → Calls next_meeting → Shows upcoming appointment

✅ "Show me my schedule for next week"
   → Calls upcoming_events(7) → Lists week's events

✅ "Find free slots for a 1-hour meeting tomorrow"
   → Calls free_slots → Shows available times

✅ "Create an event: Sprint Planning, tomorrow 2 PM"
   → Calls calendar_event → Adds to calendar
```

### **Scheduler Commands**

```
✅ "JARVIS, schedule a backup for tomorrow at 2 AM"
   → Calls task_schedule → Creates one-time task

✅ "Set up hourly system health checks"
   → Calls recurring_task(interval="hourly") → Creates recurring task

✅ "Remind me to take a break every 2 hours"
   → Calls reminder(repeat=True) → Sets recurring reminder

✅ "Show me all scheduled tasks"
   → Calls list_tasks → Lists all automation

✅ "What tasks are coming up next?"
   → Calls next_tasks → Shows upcoming tasks

✅ "Create a daily report that runs at 5 PM"
   → Calls recurring_task(interval="daily") → Schedules daily job

✅ "Cancel task task_5"
   → Calls task_cancel → Removes task

✅ "Pause task task_3"
   → Calls task_pause → Temporarily stops task
```

---

## 📦 **Installation**

No additional dependencies needed! Calendar and Scheduler use only Python standard library (`datetime`, `json`).

---

## 🎯 **Quick Start Examples**

### **Example 1: Check Today's Schedule**

```java
// Get today's events
String result = mcpClient.callTool("today_events", Map.of());
JsonObject data = JsonParser.parseString(result).getAsJsonObject();
int eventCount = data.get("event_count").getAsInt();
System.out.println("You have " + eventCount + " events today");
```

### **Example 2: Schedule Automated Backup**

```java
// Schedule daily backup at 2 AM
Map<String, Object> params = Map.of(
    "task_name", "Daily Backup",
    "command", "backup_database.sh",
    "interval", "daily"
);
String result = mcpClient.callTool("recurring_task", params);
System.out.println("Backup scheduled!");
```

### **Example 3: Set Meeting Reminder**

```java
// Remind 10 minutes before meeting
String meetingTime = "2024-01-15 14:50"; // 10 min before 3 PM meeting

Map<String, Object> params = Map.of(
    "reminder_text", "Meeting in 10 minutes - Conference Room A",
    "remind_at", meetingTime,
    "repeat", false
);
String result = mcpClient.callTool("reminder", params);
```

---

## ✅ **Your JARVIS Now Has**

### **63 Total Tools Across 11 Categories:**

✅ **Google Search** (3 tools)  
✅ **Weather** (3 tools)  
✅ **DateTime** (5 tools)  
✅ **Web Fetch** (3 tools)  
✅ **Speech** (3 tools)  
✅ **Communication** (5 tools)  
✅ **System Automation** (8 tools)  
✅ **AI Vision** (6 tools)  
✅ **Browser Automation** (10 tools)  
✅ **Calendar Integration** (7 tools) ⭐ NEW  
✅ **Task Scheduler** (9 tools) ⭐ NEW  

---

**🤖 Your JARVIS is now a complete personal assistant!**

**Like Tony Stark's JARVIS:**
- 📅 Manages your calendar
- ⏰ Schedules automated tasks
- 🔔 Reminds you of important events
- 🤝 Coordinates meetings
- 🔄 Runs recurring jobs
- 📊 Monitors your schedule
- ⚡ Automates workflows
- 🎯 Complete time management

**Total: 63 powerful tools for ultimate productivity!** 🚀📅⏰

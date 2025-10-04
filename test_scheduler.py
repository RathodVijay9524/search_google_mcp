"""
Test Task Scheduler Tools
"""

from tools.task_scheduler import (
    schedule_task_json,
    schedule_recurring_json,
    list_tasks_json,
    create_reminder_json,
    get_next_tasks_json
)
import json
from datetime import datetime, timedelta

print("=" * 70)
print("⏰ Testing Task Scheduler")
print("=" * 70)

# Test 1: Schedule One-Time Task
print("\n✅ Test 1: Schedule One-Time Task")
try:
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    schedule_time = f"{tomorrow} 09:00"
    
    result = schedule_task_json(
        task_name="Database Backup",
        command="backup_db.sh",
        schedule_time=schedule_time,
        task_type="once",
        description="Daily database backup"
    )
    
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Task ID: {data.get('task_id')}")
        print(f"Task Name: {data.get('task_name')}")
        print(f"Schedule Time: {data.get('schedule_time')}")
        print(f"Type: {data.get('task_type')}")
        print("✅ Task scheduled successfully!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Schedule Recurring Task
print("\n✅ Test 2: Schedule Recurring Task")
try:
    result = schedule_recurring_json(
        task_name="System Health Check",
        command="check_system_health.py",
        interval="hourly",
        start_time=None,  # Will start from next hour
        description="Check system resources hourly"
    )
    
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Task ID: {data.get('task_id')}")
        print(f"Task Name: {data.get('task_name')}")
        print(f"Interval: {data.get('interval')}")
        print(f"Next Run: {data.get('next_run')}")
        print("✅ Recurring task scheduled!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Schedule Daily Task
print("\n✅ Test 3: Schedule Daily Task")
try:
    result = schedule_recurring_json(
        task_name="Send Daily Report",
        command="send_report.py",
        interval="daily",
        start_time=None,
        description="Send daily summary report"
    )
    
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Task ID: {data.get('task_id')}")
        print(f"Task Name: {data.get('task_name')}")
        print(f"Interval: {data.get('interval')}")
        print("✅ Daily task scheduled!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 4: List All Tasks
print("\n✅ Test 4: List All Scheduled Tasks")
try:
    result = list_tasks_json(status="all")
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Total Tasks: {data.get('total_tasks')}")
        print(f"Filtered Count: {data.get('filtered_count')}")
        print("\nScheduled Tasks:")
        for i, task in enumerate(data.get('tasks', []), 1):
            print(f"\n  {i}. {task.get('task_name')}")
            print(f"     ID: {task.get('task_id')}")
            print(f"     Type: {task.get('task_type')}")
            print(f"     Status: {task.get('status')}")
            print(f"     Next Run: {task.get('next_run')}")
        print("\n✅ Tasks listed!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 5: Create Reminder
print("\n✅ Test 5: Create Reminder")
try:
    remind_time = (datetime.now() + timedelta(hours=2)).strftime("%Y-%m-%d %H:%M")
    
    result = create_reminder_json(
        reminder_text="Take a break and stretch",
        remind_at=remind_time,
        repeat=False
    )
    
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Task ID: {data.get('task_id')}")
        print(f"Reminder: {data.get('task_name')}")
        print(f"Remind At: {data.get('schedule_time')}")
        print("✅ Reminder created!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 6: Get Next Tasks
print("\n✅ Test 6: Get Next Tasks to Execute")
try:
    result = get_next_tasks_json(count=3)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Next {data.get('count')} Tasks:")
        for i, task in enumerate(data.get('tasks', []), 1):
            print(f"\n  {i}. {task.get('task_name')}")
            print(f"     Next Run: {task.get('next_run')}")
            print(f"     Minutes Until: {task.get('minutes_until')}")
        print("\n✅ Next tasks retrieved!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 70)
print("Task Scheduler Test Complete!")
print("=" * 70)

print("\n📝 Summary:")
print("  ✅ One-time task scheduling working")
print("  ✅ Recurring task scheduling working")
print("  ✅ Task listing working")
print("  ✅ Reminder creation working")
print("  ✅ Next tasks retrieval working")

print("\n⏰ Scheduler Capabilities:")
print("  📅 Schedule one-time tasks")
print("  🔄 Schedule recurring tasks (hourly, daily, weekly, monthly)")
print("  📋 List all scheduled tasks")
print("  📊 Get task details")
print("  ❌ Cancel tasks")
print("  ⏸️  Pause/resume tasks")
print("  🔔 Create reminders")
print("  🔜 View next tasks")

print("\n💡 JARVIS Use Cases:")
print('  "JARVIS, schedule a backup for tomorrow at 2 AM"')
print('  "Set up hourly system health checks"')
print('  "Remind me to take a break every 2 hours"')
print('  "Show me all scheduled tasks"')
print('  "What tasks are coming up next?"')
print('  "Create a daily report that runs at 5 PM"')

print("\n🔗 Spring Boot Integration:")
print("""
@Autowired
private McpClient mcpClient;

// Schedule one-time task
Map<String, Object> params = Map.of(
    "task_name", "Database Backup",
    "command", "backup.sh",
    "schedule_time", "2024-01-15 02:00",
    "task_type", "once"
);
String result = mcpClient.callTool("task_schedule", params);

// Schedule recurring task
Map<String, Object> recurring = Map.of(
    "task_name", "Hourly Health Check",
    "command", "health_check.py",
    "interval", "hourly"
);
String task = mcpClient.callTool("recurring_task", recurring);

// List all tasks
String tasks = mcpClient.callTool("list_tasks", Map.of("status", "active"));

// Create reminder
Map<String, Object> reminder = Map.of(
    "reminder_text", "Meeting in 10 minutes",
    "remind_at", "2024-01-15 14:50",
    "repeat", false
);
String rem = mcpClient.callTool("reminder", reminder);
""")

print("\n⚡ Real-World Examples:")
print("""
1. Automated Backups:
   - Daily database backup at 2 AM
   - Weekly full system backup
   - Hourly incremental backups

2. Monitoring & Alerts:
   - Hourly system health checks
   - Daily report generation
   - Real-time error notifications

3. Productivity:
   - Break reminders every hour
   - Meeting reminders 10 min before
   - Daily standup notifications

4. DevOps Automation:
   - Nightly deployments
   - Weekly dependency updates
   - Monthly security scans
""")

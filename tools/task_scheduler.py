"""
Task Scheduler Module
Schedule tasks, recurring jobs, reminders, automation workflows
"""

import json
from typing import Dict, Any, List
from datetime import datetime, timedelta
import os


# In-memory task storage (in production, would use database)
_scheduled_tasks = {}
_task_counter = 0


def schedule_task(
    task_name: str,
    command: str,
    schedule_time: str,
    task_type: str = "once",
    description: str = ""
) -> Dict[str, Any]:
    """
    Schedule a task to run at specific time
    
    Args:
        task_name: Name of the task
        command: Command or action to execute
        schedule_time: When to run (ISO format or "YYYY-MM-DD HH:MM")
        task_type: "once", "daily", "weekly", "hourly"
        description: Task description
    
    Returns:
        Dictionary with task details
    """
    global _task_counter, _scheduled_tasks
    
    try:
        # Parse schedule time
        if 'T' in schedule_time:
            exec_time = datetime.fromisoformat(schedule_time.replace('Z', '+00:00'))
        else:
            exec_time = datetime.strptime(schedule_time, "%Y-%m-%d %H:%M")
        
        _task_counter += 1
        task_id = f"task_{_task_counter}"
        
        task = {
            "task_id": task_id,
            "task_name": task_name,
            "command": command,
            "schedule_time": exec_time.isoformat(),
            "task_type": task_type,
            "description": description,
            "status": "scheduled",
            "created_at": datetime.now().isoformat(),
            "next_run": exec_time.isoformat()
        }
        
        _scheduled_tasks[task_id] = task
        
        return {
            "status": "success",
            "task_id": task_id,
            "task_name": task_name,
            "schedule_time": exec_time.isoformat(),
            "task_type": task_type,
            "message": f"Task '{task_name}' scheduled for {exec_time.strftime('%Y-%m-%d %H:%M')}"
        }
        
    except ValueError as e:
        return {
            "status": "error",
            "error": f"Invalid date format: {str(e)}",
            "message": "Use format: YYYY-MM-DD HH:MM or ISO 8601"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to schedule task: {str(e)}"
        }


def schedule_recurring_task(
    task_name: str,
    command: str,
    interval: str,
    start_time: str = None,
    description: str = ""
) -> Dict[str, Any]:
    """
    Schedule recurring task
    
    Args:
        task_name: Name of the task
        command: Command to execute
        interval: "hourly", "daily", "weekly", "monthly"
        start_time: When to start (optional, defaults to now)
        description: Task description
    
    Returns:
        Dictionary with task details
    """
    global _task_counter, _scheduled_tasks
    
    try:
        # Parse or default start time
        if start_time:
            if 'T' in start_time:
                exec_time = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
            else:
                exec_time = datetime.strptime(start_time, "%Y-%m-%d %H:%M")
        else:
            exec_time = datetime.now() + timedelta(hours=1)
            exec_time = exec_time.replace(minute=0, second=0, microsecond=0)
        
        # Calculate next run based on interval
        interval_map = {
            "hourly": timedelta(hours=1),
            "daily": timedelta(days=1),
            "weekly": timedelta(weeks=1),
            "monthly": timedelta(days=30)  # Approximate
        }
        
        if interval.lower() not in interval_map:
            return {
                "status": "error",
                "error": "Invalid interval",
                "message": "Interval must be: hourly, daily, weekly, or monthly"
            }
        
        _task_counter += 1
        task_id = f"task_{_task_counter}"
        
        task = {
            "task_id": task_id,
            "task_name": task_name,
            "command": command,
            "interval": interval.lower(),
            "task_type": "recurring",
            "description": description,
            "status": "active",
            "created_at": datetime.now().isoformat(),
            "next_run": exec_time.isoformat(),
            "run_count": 0
        }
        
        _scheduled_tasks[task_id] = task
        
        return {
            "status": "success",
            "task_id": task_id,
            "task_name": task_name,
            "interval": interval.lower(),
            "next_run": exec_time.isoformat(),
            "message": f"Recurring task '{task_name}' scheduled ({interval})"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to schedule recurring task: {str(e)}"
        }


def list_scheduled_tasks(status: str = "all") -> Dict[str, Any]:
    """
    List all scheduled tasks
    
    Args:
        status: Filter by status ("all", "active", "scheduled", "paused")
    
    Returns:
        Dictionary with task list
    """
    try:
        tasks = list(_scheduled_tasks.values())
        
        # Filter by status
        if status != "all":
            tasks = [t for t in tasks if t.get("status") == status]
        
        return {
            "status": "success",
            "total_tasks": len(_scheduled_tasks),
            "filtered_count": len(tasks),
            "filter": status,
            "tasks": tasks,
            "message": f"Found {len(tasks)} tasks"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to list tasks: {str(e)}"
        }


def get_task_details(task_id: str) -> Dict[str, Any]:
    """
    Get details of specific task
    
    Args:
        task_id: Task ID to retrieve
    
    Returns:
        Dictionary with task details
    """
    try:
        if task_id not in _scheduled_tasks:
            return {
                "status": "error",
                "error": "Task not found",
                "message": f"Task ID '{task_id}' does not exist"
            }
        
        task = _scheduled_tasks[task_id]
        
        return {
            "status": "success",
            "task": task,
            "message": f"Task '{task['task_name']}' retrieved"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get task details: {str(e)}"
        }


def cancel_task(task_id: str) -> Dict[str, Any]:
    """
    Cancel scheduled task
    
    Args:
        task_id: Task ID to cancel
    
    Returns:
        Dictionary with cancellation status
    """
    try:
        if task_id not in _scheduled_tasks:
            return {
                "status": "error",
                "error": "Task not found",
                "message": f"Task ID '{task_id}' does not exist"
            }
        
        task = _scheduled_tasks[task_id]
        task_name = task['task_name']
        
        del _scheduled_tasks[task_id]
        
        return {
            "status": "success",
            "task_id": task_id,
            "task_name": task_name,
            "cancelled": True,
            "message": f"Task '{task_name}' cancelled successfully"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to cancel task: {str(e)}"
        }


def pause_task(task_id: str) -> Dict[str, Any]:
    """
    Pause task (can be resumed later)
    
    Args:
        task_id: Task ID to pause
    
    Returns:
        Dictionary with pause status
    """
    try:
        if task_id not in _scheduled_tasks:
            return {
                "status": "error",
                "error": "Task not found",
                "message": f"Task ID '{task_id}' does not exist"
            }
        
        task = _scheduled_tasks[task_id]
        task['status'] = 'paused'
        task['paused_at'] = datetime.now().isoformat()
        
        return {
            "status": "success",
            "task_id": task_id,
            "task_name": task['task_name'],
            "paused": True,
            "message": f"Task '{task['task_name']}' paused"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to pause task: {str(e)}"
        }


def resume_task(task_id: str) -> Dict[str, Any]:
    """
    Resume paused task
    
    Args:
        task_id: Task ID to resume
    
    Returns:
        Dictionary with resume status
    """
    try:
        if task_id not in _scheduled_tasks:
            return {
                "status": "error",
                "error": "Task not found",
                "message": f"Task ID '{task_id}' does not exist"
            }
        
        task = _scheduled_tasks[task_id]
        
        if task['status'] != 'paused':
            return {
                "status": "error",
                "error": "Task not paused",
                "message": f"Task '{task['task_name']}' is not paused"
            }
        
        task['status'] = 'active'
        task.pop('paused_at', None)
        
        return {
            "status": "success",
            "task_id": task_id,
            "task_name": task['task_name'],
            "resumed": True,
            "message": f"Task '{task['task_name']}' resumed"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to resume task: {str(e)}"
        }


def create_reminder(
    reminder_text: str,
    remind_at: str,
    repeat: bool = False
) -> Dict[str, Any]:
    """
    Create reminder
    
    Args:
        reminder_text: Reminder message
        remind_at: When to remind (ISO format or "YYYY-MM-DD HH:MM")
        repeat: Whether to repeat daily
    
    Returns:
        Dictionary with reminder details
    """
    try:
        # Parse reminder time
        if 'T' in remind_at:
            remind_time = datetime.fromisoformat(remind_at.replace('Z', '+00:00'))
        else:
            remind_time = datetime.strptime(remind_at, "%Y-%m-%d %H:%M")
        
        task_type = "daily" if repeat else "once"
        
        # Schedule as task
        result = schedule_task(
            task_name=f"Reminder: {reminder_text[:30]}",
            command=f"remind:{reminder_text}",
            schedule_time=remind_time.isoformat(),
            task_type=task_type,
            description=reminder_text
        )
        
        if result.get('status') == 'success':
            result['reminder'] = True
            result['message'] = f"Reminder set for {remind_time.strftime('%Y-%m-%d %H:%M')}"
        
        return result
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to create reminder: {str(e)}"
        }


def get_next_tasks(count: int = 5) -> Dict[str, Any]:
    """
    Get next N tasks to execute
    
    Args:
        count: Number of tasks to return
    
    Returns:
        Dictionary with upcoming tasks
    """
    try:
        now = datetime.now()
        
        # Get all active/scheduled tasks
        active_tasks = [
            t for t in _scheduled_tasks.values()
            if t.get('status') in ['active', 'scheduled']
        ]
        
        # Sort by next_run time
        sorted_tasks = sorted(
            active_tasks,
            key=lambda t: datetime.fromisoformat(t['next_run'])
        )
        
        # Get next N tasks
        next_tasks = sorted_tasks[:count]
        
        # Calculate time until each task
        for task in next_tasks:
            next_run = datetime.fromisoformat(task['next_run'])
            minutes_until = int((next_run - now).total_seconds() / 60)
            task['minutes_until'] = minutes_until
        
        return {
            "status": "success",
            "count": len(next_tasks),
            "tasks": next_tasks,
            "message": f"Next {len(next_tasks)} tasks retrieved"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get next tasks: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def schedule_task_json(
    task_name: str,
    command: str,
    schedule_time: str,
    task_type: str = "once",
    description: str = ""
) -> str:
    """Schedule task - JSON output"""
    result = schedule_task(task_name, command, schedule_time, task_type, description)
    return json.dumps(result, indent=2)


def schedule_recurring_json(
    task_name: str,
    command: str,
    interval: str,
    start_time: str = None,
    description: str = ""
) -> str:
    """Schedule recurring task - JSON output"""
    result = schedule_recurring_task(task_name, command, interval, start_time, description)
    return json.dumps(result, indent=2)


def list_tasks_json(status: str = "all") -> str:
    """List scheduled tasks - JSON output"""
    result = list_scheduled_tasks(status)
    return json.dumps(result, indent=2)


def get_task_json(task_id: str) -> str:
    """Get task details - JSON output"""
    result = get_task_details(task_id)
    return json.dumps(result, indent=2)


def cancel_task_json(task_id: str) -> str:
    """Cancel task - JSON output"""
    result = cancel_task(task_id)
    return json.dumps(result, indent=2)


def pause_task_json(task_id: str) -> str:
    """Pause task - JSON output"""
    result = pause_task(task_id)
    return json.dumps(result, indent=2)


def resume_task_json(task_id: str) -> str:
    """Resume task - JSON output"""
    result = resume_task(task_id)
    return json.dumps(result, indent=2)


def create_reminder_json(reminder_text: str, remind_at: str, repeat: bool = False) -> str:
    """Create reminder - JSON output"""
    result = create_reminder(reminder_text, remind_at, repeat)
    return json.dumps(result, indent=2)


def get_next_tasks_json(count: int = 5) -> str:
    """Get next tasks - JSON output"""
    result = get_next_tasks(count)
    return json.dumps(result, indent=2)

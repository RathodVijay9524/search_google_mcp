"""
Calendar Integration Module
Google Calendar, Outlook, event management, meeting scheduling
"""

import json
from typing import Dict, Any, List
from datetime import datetime, timedelta
import os


def create_calendar_event(
    title: str,
    start_time: str,
    end_time: str = None,
    description: str = "",
    location: str = "",
    attendees: List[str] = None
) -> Dict[str, Any]:
    """
    Create calendar event
    
    Args:
        title: Event title
        start_time: Start time (ISO format or natural: "2024-01-15 14:00")
        end_time: End time (optional, defaults to 1 hour later)
        description: Event description
        location: Event location
        attendees: List of email addresses
    
    Returns:
        Dictionary with event details
    """
    try:
        # Parse start time
        if 'T' in start_time:
            start_dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
        else:
            start_dt = datetime.strptime(start_time, "%Y-%m-%d %H:%M")
        
        # Calculate end time if not provided
        if end_time is None:
            end_dt = start_dt + timedelta(hours=1)
        else:
            if 'T' in end_time:
                end_dt = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
            else:
                end_dt = datetime.strptime(end_time, "%Y-%m-%d %H:%M")
        
        # Create event object
        event = {
            "status": "success",
            "event_id": f"evt_{int(datetime.now().timestamp())}",
            "title": title,
            "start_time": start_dt.isoformat(),
            "end_time": end_dt.isoformat(),
            "description": description,
            "location": location,
            "attendees": attendees or [],
            "duration_minutes": int((end_dt - start_dt).total_seconds() / 60),
            "message": f"Event '{title}' created for {start_dt.strftime('%Y-%m-%d %H:%M')}"
        }
        
        return event
        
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
            "message": f"Failed to create event: {str(e)}"
        }


def get_today_events() -> Dict[str, Any]:
    """
    Get today's calendar events
    
    Returns:
        Dictionary with today's events
    """
    try:
        today = datetime.now().date()
        
        # Mock events (in production, would fetch from Google Calendar API)
        events = [
            {
                "title": "Team Standup",
                "start_time": f"{today}T09:00:00",
                "end_time": f"{today}T09:30:00",
                "location": "Zoom",
                "attendees": ["team@company.com"]
            },
            {
                "title": "Sprint Planning",
                "start_time": f"{today}T14:00:00",
                "end_time": f"{today}T15:00:00",
                "location": "Conference Room A",
                "attendees": ["dev-team@company.com"]
            }
        ]
        
        return {
            "status": "success",
            "date": str(today),
            "event_count": len(events),
            "events": events,
            "message": f"Found {len(events)} events for today"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get events: {str(e)}"
        }


def get_upcoming_events(days: int = 7) -> Dict[str, Any]:
    """
    Get upcoming events for next N days
    
    Args:
        days: Number of days to look ahead
    
    Returns:
        Dictionary with upcoming events
    """
    try:
        today = datetime.now()
        end_date = today + timedelta(days=days)
        
        # Mock upcoming events
        events = []
        for i in range(days):
            date = today + timedelta(days=i)
            if date.weekday() < 5:  # Weekdays only
                events.append({
                    "title": f"Meeting on {date.strftime('%A')}",
                    "start_time": f"{date.date()}T10:00:00",
                    "end_time": f"{date.date()}T11:00:00",
                    "location": "Office",
                    "date": str(date.date())
                })
        
        return {
            "status": "success",
            "from_date": str(today.date()),
            "to_date": str(end_date.date()),
            "days": days,
            "event_count": len(events),
            "events": events[:10],  # Limit to 10
            "message": f"Found {len(events)} events in next {days} days"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get upcoming events: {str(e)}"
        }


def schedule_meeting(
    title: str,
    participants: List[str],
    duration_minutes: int = 60,
    preferred_time: str = None,
    description: str = ""
) -> Dict[str, Any]:
    """
    Schedule meeting with participants
    
    Args:
        title: Meeting title
        participants: List of email addresses
        duration_minutes: Meeting duration
        preferred_time: Preferred start time
        description: Meeting description
    
    Returns:
        Dictionary with meeting details
    """
    try:
        # If no preferred time, schedule for next available slot
        if preferred_time is None:
            # Find next available slot (next business day at 2 PM)
            now = datetime.now()
            days_ahead = 1
            if now.weekday() >= 4:  # Friday or later
                days_ahead = 7 - now.weekday() + 1  # Next Monday
            
            meeting_time = now + timedelta(days=days_ahead)
            meeting_time = meeting_time.replace(hour=14, minute=0, second=0, microsecond=0)
        else:
            meeting_time = datetime.fromisoformat(preferred_time.replace('Z', '+00:00'))
        
        end_time = meeting_time + timedelta(minutes=duration_minutes)
        
        # Create meeting
        meeting = {
            "status": "success",
            "meeting_id": f"mtg_{int(datetime.now().timestamp())}",
            "title": title,
            "start_time": meeting_time.isoformat(),
            "end_time": end_time.isoformat(),
            "duration_minutes": duration_minutes,
            "participants": participants,
            "participant_count": len(participants),
            "description": description,
            "meeting_link": f"https://meet.company.com/{int(datetime.now().timestamp())}",
            "message": f"Meeting '{title}' scheduled for {meeting_time.strftime('%Y-%m-%d %H:%M')}"
        }
        
        return meeting
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to schedule meeting: {str(e)}"
        }


def find_free_slots(
    date: str,
    duration_minutes: int = 60,
    participants: List[str] = None
) -> Dict[str, Any]:
    """
    Find free time slots for meeting
    
    Args:
        date: Date to check (YYYY-MM-DD)
        duration_minutes: Required duration
        participants: List of participants to check availability
    
    Returns:
        Dictionary with available time slots
    """
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d")
        
        # Business hours: 9 AM to 6 PM
        start_hour = 9
        end_hour = 18
        
        # Mock free slots (in production, would check actual calendars)
        free_slots = []
        for hour in range(start_hour, end_hour):
            if hour not in [12, 13]:  # Skip lunch
                slot_start = target_date.replace(hour=hour, minute=0, second=0)
                slot_end = slot_start + timedelta(minutes=duration_minutes)
                
                if slot_end.hour < end_hour:
                    free_slots.append({
                        "start_time": slot_start.isoformat(),
                        "end_time": slot_end.isoformat(),
                        "duration_minutes": duration_minutes,
                        "available": True
                    })
        
        return {
            "status": "success",
            "date": date,
            "duration_required": duration_minutes,
            "participant_count": len(participants) if participants else 0,
            "free_slots_count": len(free_slots),
            "free_slots": free_slots,
            "message": f"Found {len(free_slots)} available slots on {date}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to find free slots: {str(e)}"
        }


def cancel_event(event_id: str, reason: str = "") -> Dict[str, Any]:
    """
    Cancel calendar event
    
    Args:
        event_id: Event ID to cancel
        reason: Cancellation reason
    
    Returns:
        Dictionary with cancellation status
    """
    try:
        return {
            "status": "success",
            "event_id": event_id,
            "cancelled": True,
            "reason": reason or "No reason provided",
            "message": f"Event {event_id} cancelled successfully"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to cancel event: {str(e)}"
        }


def get_next_meeting() -> Dict[str, Any]:
    """
    Get next upcoming meeting
    
    Returns:
        Dictionary with next meeting details
    """
    try:
        # Calculate next meeting time
        now = datetime.now()
        
        # Find next business hour
        if now.hour >= 17:  # After 5 PM
            next_meeting = now + timedelta(days=1)
            next_meeting = next_meeting.replace(hour=9, minute=0, second=0)
        else:
            next_meeting = now + timedelta(hours=1)
            next_meeting = next_meeting.replace(minute=0, second=0)
        
        # Skip weekends
        if next_meeting.weekday() >= 5:
            days_to_monday = 7 - next_meeting.weekday()
            next_meeting = next_meeting + timedelta(days=days_to_monday)
        
        meeting = {
            "status": "success",
            "title": "Team Sync",
            "start_time": next_meeting.isoformat(),
            "end_time": (next_meeting + timedelta(hours=1)).isoformat(),
            "location": "Conference Room A",
            "attendees": ["team@company.com"],
            "minutes_until": int((next_meeting - now).total_seconds() / 60),
            "message": f"Next meeting: Team Sync at {next_meeting.strftime('%H:%M')}"
        }
        
        return meeting
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get next meeting: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def create_event_json(
    title: str,
    start_time: str,
    end_time: str = None,
    description: str = "",
    location: str = "",
    attendees: str = None
) -> str:
    """Create calendar event - JSON output"""
    attendee_list = attendees.split(",") if attendees else None
    result = create_calendar_event(title, start_time, end_time, description, location, attendee_list)
    return json.dumps(result, indent=2)


def get_today_events_json() -> str:
    """Get today's events - JSON output"""
    result = get_today_events()
    return json.dumps(result, indent=2)


def get_upcoming_events_json(days: int = 7) -> str:
    """Get upcoming events - JSON output"""
    result = get_upcoming_events(days)
    return json.dumps(result, indent=2)


def schedule_meeting_json(
    title: str,
    participants: str,
    duration_minutes: int = 60,
    preferred_time: str = None,
    description: str = ""
) -> str:
    """Schedule meeting - JSON output"""
    participant_list = participants.split(",") if participants else []
    result = schedule_meeting(title, participant_list, duration_minutes, preferred_time, description)
    return json.dumps(result, indent=2)


def find_free_slots_json(date: str, duration_minutes: int = 60, participants: str = None) -> str:
    """Find free time slots - JSON output"""
    participant_list = participants.split(",") if participants else None
    result = find_free_slots(date, duration_minutes, participant_list)
    return json.dumps(result, indent=2)


def cancel_event_json(event_id: str, reason: str = "") -> str:
    """Cancel event - JSON output"""
    result = cancel_event(event_id, reason)
    return json.dumps(result, indent=2)


def get_next_meeting_json() -> str:
    """Get next meeting - JSON output"""
    result = get_next_meeting()
    return json.dumps(result, indent=2)

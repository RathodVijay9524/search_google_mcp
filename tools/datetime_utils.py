"""
DateTime Utilities Tool Module
Provides date and time information, conversions, and calculations
"""

import json
from datetime import datetime, timedelta, timezone
from typing import Dict, Any
import time


def get_current_datetime(tz_offset: int = 0, format_type: str = "iso") -> Dict[str, Any]:
    """
    Get current date and time
    
    Args:
        tz_offset: Timezone offset in hours from UTC (e.g., +5.5 for India, -5 for EST)
        format_type: Output format - "iso", "readable", "timestamp", "detailed"
    
    Returns:
        Dictionary with current date/time information
    """
    try:
        # Get current UTC time
        utc_now = datetime.now(timezone.utc)
        
        # Apply timezone offset
        tz = timezone(timedelta(hours=tz_offset))
        local_now = utc_now.astimezone(tz)
        
        result = {
            "status": "success",
            "timezone_offset": tz_offset,
            "utc": {
                "iso": utc_now.isoformat(),
                "timestamp": int(utc_now.timestamp()),
                "readable": utc_now.strftime("%Y-%m-%d %H:%M:%S UTC")
            },
            "local": {
                "iso": local_now.isoformat(),
                "timestamp": int(local_now.timestamp()),
                "readable": local_now.strftime("%Y-%m-%d %H:%M:%S"),
                "date": local_now.strftime("%Y-%m-%d"),
                "time": local_now.strftime("%H:%M:%S"),
                "day_name": local_now.strftime("%A"),
                "month_name": local_now.strftime("%B"),
                "year": local_now.year,
                "month": local_now.month,
                "day": local_now.day,
                "hour": local_now.hour,
                "minute": local_now.minute,
                "second": local_now.second,
                "weekday": local_now.weekday(),  # 0=Monday, 6=Sunday
                "day_of_year": local_now.timetuple().tm_yday
            }
        }
        
        return result
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get current datetime: {str(e)}"
        }


def convert_timezone(datetime_str: str, from_offset: float, to_offset: float) -> Dict[str, Any]:
    """
    Convert datetime from one timezone to another
    
    Args:
        datetime_str: DateTime string in ISO format or "YYYY-MM-DD HH:MM:SS"
        from_offset: Source timezone offset in hours
        to_offset: Target timezone offset in hours
    
    Returns:
        Dictionary with converted datetime
    """
    try:
        # Parse the datetime string
        try:
            dt = datetime.fromisoformat(datetime_str)
        except:
            dt = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M:%S")
        
        # Add source timezone
        from_tz = timezone(timedelta(hours=from_offset))
        dt_with_tz = dt.replace(tzinfo=from_tz)
        
        # Convert to target timezone
        to_tz = timezone(timedelta(hours=to_offset))
        converted_dt = dt_with_tz.astimezone(to_tz)
        
        return {
            "status": "success",
            "original": {
                "datetime": datetime_str,
                "timezone_offset": from_offset,
                "readable": dt.strftime("%Y-%m-%d %H:%M:%S")
            },
            "converted": {
                "iso": converted_dt.isoformat(),
                "readable": converted_dt.strftime("%Y-%m-%d %H:%M:%S"),
                "timezone_offset": to_offset,
                "timestamp": int(converted_dt.timestamp())
            }
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Timezone conversion failed: {str(e)}"
        }


def calculate_date_difference(date1: str, date2: str = None) -> Dict[str, Any]:
    """
    Calculate difference between two dates
    
    Args:
        date1: First date in format "YYYY-MM-DD" or "YYYY-MM-DD HH:MM:SS"
        date2: Second date (optional, defaults to current date)
    
    Returns:
        Dictionary with date difference information
    """
    try:
        # Parse first date
        try:
            dt1 = datetime.fromisoformat(date1)
        except:
            try:
                dt1 = datetime.strptime(date1, "%Y-%m-%d")
            except:
                dt1 = datetime.strptime(date1, "%Y-%m-%d %H:%M:%S")
        
        # Parse second date or use current
        if date2:
            try:
                dt2 = datetime.fromisoformat(date2)
            except:
                try:
                    dt2 = datetime.strptime(date2, "%Y-%m-%d")
                except:
                    dt2 = datetime.strptime(date2, "%Y-%m-%d %H:%M:%S")
        else:
            dt2 = datetime.now()
        
        # Calculate difference
        diff = abs(dt2 - dt1)
        
        total_seconds = int(diff.total_seconds())
        days = diff.days
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        return {
            "status": "success",
            "date1": dt1.strftime("%Y-%m-%d %H:%M:%S"),
            "date2": dt2.strftime("%Y-%m-%d %H:%M:%S"),
            "difference": {
                "total_days": days,
                "total_hours": hours,
                "total_minutes": total_seconds // 60,
                "total_seconds": total_seconds,
                "breakdown": {
                    "days": days,
                    "hours": (total_seconds % 86400) // 3600,
                    "minutes": (total_seconds % 3600) // 60,
                    "seconds": seconds
                },
                "readable": f"{days} days, {(total_seconds % 86400) // 3600} hours, {(total_seconds % 3600) // 60} minutes"
            }
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Date difference calculation failed: {str(e)}"
        }


def add_time_to_date(date_str: str, days: int = 0, hours: int = 0, minutes: int = 0) -> Dict[str, Any]:
    """
    Add or subtract time from a date
    
    Args:
        date_str: Date in format "YYYY-MM-DD" or "YYYY-MM-DD HH:MM:SS"
        days: Number of days to add (negative to subtract)
        hours: Number of hours to add (negative to subtract)
        minutes: Number of minutes to add (negative to subtract)
    
    Returns:
        Dictionary with the new date
    """
    try:
        # Parse the date
        try:
            dt = datetime.fromisoformat(date_str)
        except:
            try:
                dt = datetime.strptime(date_str, "%Y-%m-%d")
            except:
                dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        
        # Add the time delta
        new_dt = dt + timedelta(days=days, hours=hours, minutes=minutes)
        
        return {
            "status": "success",
            "original_date": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "adjustment": {
                "days": days,
                "hours": hours,
                "minutes": minutes
            },
            "new_date": {
                "iso": new_dt.isoformat(),
                "readable": new_dt.strftime("%Y-%m-%d %H:%M:%S"),
                "date": new_dt.strftime("%Y-%m-%d"),
                "time": new_dt.strftime("%H:%M:%S"),
                "day_name": new_dt.strftime("%A"),
                "timestamp": int(new_dt.timestamp())
            }
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Date calculation failed: {str(e)}"
        }


def current_datetime_json(tz_offset: float = 0) -> str:
    """
    Get current datetime in JSON format
    
    Args:
        tz_offset: Timezone offset in hours from UTC
    
    Returns:
        JSON string with current datetime information
    """
    result = get_current_datetime(tz_offset)
    return json.dumps(result, indent=2)


def current_datetime_simple(tz_offset: float = 0) -> str:
    """
    Get current datetime in simple text format
    
    Args:
        tz_offset: Timezone offset in hours from UTC
    
    Returns:
        Simple text format datetime
    """
    result = get_current_datetime(tz_offset)
    
    if result["status"] == "error":
        return f"Error: {result.get('error', 'Unknown error')}"
    
    local = result["local"]
    
    return f"""Current Date & Time (UTC{'+' if tz_offset >= 0 else ''}{tz_offset}):

Date: {local['date']} ({local['day_name']})
Time: {local['time']}
Full: {local['readable']}

Year: {local['year']}
Month: {local['month']} ({local['month_name']})
Day: {local['day']}
Day of Year: {local['day_of_year']}

Timestamp: {local['timestamp']}
ISO Format: {local['iso']}"""


def timezone_convert_json(datetime_str: str, from_offset: float, to_offset: float) -> str:
    """
    Convert timezone in JSON format
    
    Args:
        datetime_str: DateTime string
        from_offset: Source timezone offset
        to_offset: Target timezone offset
    
    Returns:
        JSON string with conversion result
    """
    result = convert_timezone(datetime_str, from_offset, to_offset)
    return json.dumps(result, indent=2)


def date_difference_json(date1: str, date2: str = None) -> str:
    """
    Calculate date difference in JSON format
    
    Args:
        date1: First date
        date2: Second date (optional)
    
    Returns:
        JSON string with difference calculation
    """
    result = calculate_date_difference(date1, date2)
    return json.dumps(result, indent=2)


def add_time_json(date_str: str, days: int = 0, hours: int = 0, minutes: int = 0) -> str:
    """
    Add time to date in JSON format
    
    Args:
        date_str: Original date
        days: Days to add
        hours: Hours to add
        minutes: Minutes to add
    
    Returns:
        JSON string with new date
    """
    result = add_time_to_date(date_str, days, hours, minutes)
    return json.dumps(result, indent=2)

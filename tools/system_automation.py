"""
System Automation Tools Module
JARVIS-style laptop automation - open apps, play music, control system
"""

import json
import os
import subprocess
import platform
import webbrowser
from typing import Dict, Any, List
import urllib.parse


def open_application(app_name: str) -> Dict[str, Any]:
    """
    Open installed application on Windows
    
    Args:
        app_name: Application name or path
    
    Returns:
        Dictionary with execution status
    """
    try:
        system = platform.system()
        
        # Common Windows applications
        windows_apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe",
            "edge": "msedge.exe",
            "explorer": "explorer.exe",
            "cmd": "cmd.exe",
            "powershell": "powershell.exe",
            "vscode": r"C:\Users\{}\AppData\Local\Programs\Microsoft VS Code\Code.exe".format(os.getenv("USERNAME")),
            "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
            "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
            "spotify": r"C:\Users\{}\AppData\Roaming\Spotify\Spotify.exe".format(os.getenv("USERNAME")),
            "discord": r"C:\Users\{}\AppData\Local\Discord\Update.exe".format(os.getenv("USERNAME")),
            "steam": r"C:\Program Files (x86)\Steam\steam.exe",
            "whatsapp": r"C:\Users\{}\AppData\Local\WhatsApp\WhatsApp.exe".format(os.getenv("USERNAME")),
        }
        
        # Get app path
        app_lower = app_name.lower()
        if app_lower in windows_apps:
            app_path = windows_apps[app_lower]
        else:
            app_path = app_name
        
        # Launch application
        if system == "Windows":
            # Try different methods
            try:
                subprocess.Popen(app_path, shell=True)
            except:
                os.startfile(app_path)
        else:
            subprocess.Popen(app_path, shell=True)
        
        return {
            "status": "success",
            "application": app_name,
            "path": app_path,
            "message": f"Opened {app_name} successfully"
        }
        
    except FileNotFoundError:
        return {
            "status": "error",
            "error": "Application not found",
            "message": f"Could not find application: {app_name}",
            "hint": "Check if the application is installed"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to open {app_name}: {str(e)}"
        }


def play_youtube(query: str, auto_play: bool = True) -> Dict[str, Any]:
    """
    Search and play YouTube video
    
    Args:
        query: Search query or video URL
        auto_play: Automatically play video
    
    Returns:
        Dictionary with YouTube status
    """
    try:
        # Check if it's already a URL
        if "youtube.com" in query or "youtu.be" in query:
            video_url = query
        else:
            # Search YouTube
            search_query = urllib.parse.quote(query)
            video_url = f"https://www.youtube.com/results?search_query={search_query}"
        
        # Open in browser
        webbrowser.open(video_url)
        
        return {
            "status": "success",
            "query": query,
            "url": video_url,
            "auto_play": auto_play,
            "message": f"Opening YouTube: {query}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to open YouTube: {str(e)}"
        }


def play_music(song_name: str, service: str = "youtube") -> Dict[str, Any]:
    """
    Play music using specified service
    
    Args:
        song_name: Song name or artist
        service: "youtube", "spotify", or "browser"
    
    Returns:
        Dictionary with playback status
    """
    try:
        service_lower = service.lower()
        
        if service_lower == "youtube":
            # Play on YouTube
            search_query = urllib.parse.quote(f"{song_name} official audio")
            url = f"https://www.youtube.com/results?search_query={search_query}"
            webbrowser.open(url)
            
        elif service_lower == "spotify":
            # Open Spotify and search
            search_query = urllib.parse.quote(song_name)
            url = f"spotify:search:{search_query}"
            webbrowser.open(url)
            
        else:
            # Default browser search
            webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(song_name + ' song')}")
        
        return {
            "status": "success",
            "song": song_name,
            "service": service,
            "message": f"Playing {song_name} on {service}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to play music: {str(e)}"
        }


def open_website(url: str) -> Dict[str, Any]:
    """
    Open website in default browser
    
    Args:
        url: Website URL
    
    Returns:
        Dictionary with status
    """
    try:
        # Add https if not present
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        
        webbrowser.open(url)
        
        return {
            "status": "success",
            "url": url,
            "message": f"Opened {url} in browser"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to open website: {str(e)}"
        }


def control_volume(action: str, level: int = None) -> Dict[str, Any]:
    """
    Control system volume (Windows)
    
    Args:
        action: "set", "increase", "decrease", "mute", "unmute"
        level: Volume level 0-100 (for "set" action)
    
    Returns:
        Dictionary with volume status
    """
    try:
        from ctypes import cast, POINTER
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        
        # Get audio interface
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        
        current_volume = volume.GetMasterVolumeLevelScalar() * 100
        
        if action == "set" and level is not None:
            volume.SetMasterVolumeLevelScalar(level / 100, None)
            new_volume = level
            
        elif action == "increase":
            new_volume = min(current_volume + 10, 100)
            volume.SetMasterVolumeLevelScalar(new_volume / 100, None)
            
        elif action == "decrease":
            new_volume = max(current_volume - 10, 0)
            volume.SetMasterVolumeLevelScalar(new_volume / 100, None)
            
        elif action == "mute":
            volume.SetMute(1, None)
            new_volume = 0
            
        elif action == "unmute":
            volume.SetMute(0, None)
            new_volume = current_volume
            
        else:
            return {
                "status": "error",
                "error": "Invalid action",
                "message": "Action must be: set, increase, decrease, mute, or unmute"
            }
        
        return {
            "status": "success",
            "action": action,
            "previous_volume": int(current_volume),
            "current_volume": int(new_volume),
            "message": f"Volume {action}: {int(new_volume)}%"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pycaw not installed",
            "message": "Install with: pip install pycaw comtypes"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Volume control failed: {str(e)}"
        }


def open_file_explorer(path: str = None) -> Dict[str, Any]:
    """
    Open File Explorer at specified path
    
    Args:
        path: Directory path (optional, defaults to home)
    
    Returns:
        Dictionary with status
    """
    try:
        if path is None:
            path = os.path.expanduser("~")
        
        if platform.system() == "Windows":
            os.startfile(path)
        else:
            subprocess.Popen(["xdg-open", path])
        
        return {
            "status": "success",
            "path": path,
            "message": f"Opened File Explorer at {path}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to open File Explorer: {str(e)}"
        }


def system_command(command: str, description: str = None) -> Dict[str, Any]:
    """
    Execute system command
    
    Args:
        command: Command to execute
        description: Description of what command does
    
    Returns:
        Dictionary with execution result
    """
    try:
        # Execute command
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "status": "success",
            "command": command,
            "description": description or "System command",
            "output": result.stdout[:500],  # Limit output
            "exit_code": result.returncode,
            "message": "Command executed successfully"
        }
        
    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "error": "Command timeout",
            "message": "Command took too long (>30s)"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Command execution failed: {str(e)}"
        }


def get_system_info() -> Dict[str, Any]:
    """
    Get system information
    
    Returns:
        Dictionary with system details
    """
    try:
        import psutil
        
        # Get system info
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return {
            "status": "success",
            "system": platform.system(),
            "platform": platform.platform(),
            "processor": platform.processor(),
            "cpu_usage": f"{cpu_percent}%",
            "memory": {
                "total": f"{memory.total / (1024**3):.2f} GB",
                "available": f"{memory.available / (1024**3):.2f} GB",
                "percent": f"{memory.percent}%"
            },
            "disk": {
                "total": f"{disk.total / (1024**3):.2f} GB",
                "used": f"{disk.used / (1024**3):.2f} GB",
                "free": f"{disk.free / (1024**3):.2f} GB",
                "percent": f"{disk.percent}%"
            }
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "psutil not installed",
            "message": "Install with: pip install psutil"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get system info: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def open_app_json(app_name: str) -> str:
    """Open application - JSON output"""
    result = open_application(app_name)
    return json.dumps(result, indent=2)


def play_youtube_json(query: str, auto_play: bool = True) -> str:
    """Play YouTube - JSON output"""
    result = play_youtube(query, auto_play)
    return json.dumps(result, indent=2)


def play_music_json(song_name: str, service: str = "youtube") -> str:
    """Play music - JSON output"""
    result = play_music(song_name, service)
    return json.dumps(result, indent=2)


def open_website_json(url: str) -> str:
    """Open website - JSON output"""
    result = open_website(url)
    return json.dumps(result, indent=2)


def control_volume_json(action: str, level: int = None) -> str:
    """Control volume - JSON output"""
    result = control_volume(action, level)
    return json.dumps(result, indent=2)


def open_explorer_json(path: str = None) -> str:
    """Open File Explorer - JSON output"""
    result = open_file_explorer(path)
    return json.dumps(result, indent=2)


def system_command_json(command: str, description: str = None) -> str:
    """Execute system command - JSON output"""
    result = system_command(command, description)
    return json.dumps(result, indent=2)


def get_system_info_json() -> str:
    """Get system info - JSON output"""
    result = get_system_info()
    return json.dumps(result, indent=2)

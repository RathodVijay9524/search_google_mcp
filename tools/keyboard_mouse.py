"""
Keyboard & Mouse Automation Module
Automate keyboard input, mouse movements, clicks, shortcuts
"""

import json
from typing import Dict, Any, Tuple
import time


def type_text(text: str, interval: float = 0.05) -> Dict[str, Any]:
    """
    Type text automatically
    
    Args:
        text: Text to type
        interval: Delay between keystrokes (seconds)
    
    Returns:
        Dictionary with typing status
    """
    try:
        import pyautogui
        
        # Type the text with interval
        pyautogui.write(text, interval=interval)
        
        return {
            "status": "success",
            "text": text,
            "character_count": len(text),
            "interval": interval,
            "message": f"Typed {len(text)} characters"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to type text: {str(e)}"
        }


def press_key(key: str, presses: int = 1) -> Dict[str, Any]:
    """
    Press keyboard key(s)
    
    Args:
        key: Key to press (e.g., 'enter', 'tab', 'esc', 'a')
        presses: Number of times to press
    
    Returns:
        Dictionary with key press status
    """
    try:
        import pyautogui
        
        pyautogui.press(key, presses=presses)
        
        return {
            "status": "success",
            "key": key,
            "presses": presses,
            "message": f"Pressed '{key}' {presses} time(s)"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to press key: {str(e)}"
        }


def keyboard_shortcut(keys: str) -> Dict[str, Any]:
    """
    Execute keyboard shortcut
    
    Args:
        keys: Shortcut keys (e.g., 'ctrl+c', 'alt+tab', 'ctrl+shift+t')
    
    Returns:
        Dictionary with shortcut execution status
    """
    try:
        import pyautogui
        
        # Parse keys
        key_list = keys.lower().replace(' ', '').split('+')
        
        # Execute hotkey
        pyautogui.hotkey(*key_list)
        
        return {
            "status": "success",
            "shortcut": keys,
            "keys": key_list,
            "message": f"Executed shortcut: {keys}"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to execute shortcut: {str(e)}"
        }


def mouse_click(x: int = None, y: int = None, button: str = "left", clicks: int = 1) -> Dict[str, Any]:
    """
    Click mouse at position
    
    Args:
        x: X coordinate (None for current position)
        y: Y coordinate (None for current position)
        button: Mouse button ('left', 'right', 'middle')
        clicks: Number of clicks (2 for double-click)
    
    Returns:
        Dictionary with click status
    """
    try:
        import pyautogui
        
        if x is not None and y is not None:
            pyautogui.click(x, y, clicks=clicks, button=button)
        else:
            pyautogui.click(clicks=clicks, button=button)
        
        return {
            "status": "success",
            "position": {"x": x, "y": y} if x and y else "current",
            "button": button,
            "clicks": clicks,
            "message": f"Clicked {button} button {clicks} time(s)"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to click: {str(e)}"
        }


def mouse_move(x: int, y: int, duration: float = 0.5) -> Dict[str, Any]:
    """
    Move mouse to position
    
    Args:
        x: X coordinate
        y: Y coordinate
        duration: Movement duration in seconds
    
    Returns:
        Dictionary with move status
    """
    try:
        import pyautogui
        
        pyautogui.moveTo(x, y, duration=duration)
        
        return {
            "status": "success",
            "position": {"x": x, "y": y},
            "duration": duration,
            "message": f"Moved mouse to ({x}, {y})"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to move mouse: {str(e)}"
        }


def get_mouse_position() -> Dict[str, Any]:
    """
    Get current mouse position
    
    Returns:
        Dictionary with mouse coordinates
    """
    try:
        import pyautogui
        
        x, y = pyautogui.position()
        
        return {
            "status": "success",
            "position": {"x": x, "y": y},
            "message": f"Mouse at ({x}, {y})"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get mouse position: {str(e)}"
        }


def scroll(amount: int, direction: str = "down") -> Dict[str, Any]:
    """
    Scroll mouse wheel
    
    Args:
        amount: Scroll amount (positive number)
        direction: 'up' or 'down'
    
    Returns:
        Dictionary with scroll status
    """
    try:
        import pyautogui
        
        scroll_amount = amount if direction == "up" else -amount
        pyautogui.scroll(scroll_amount)
        
        return {
            "status": "success",
            "amount": amount,
            "direction": direction,
            "message": f"Scrolled {direction} by {amount}"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to scroll: {str(e)}"
        }


def drag_mouse(start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 0.5) -> Dict[str, Any]:
    """
    Drag mouse from start to end position
    
    Args:
        start_x: Start X coordinate
        start_y: Start Y coordinate
        end_x: End X coordinate
        end_y: End Y coordinate
        duration: Drag duration in seconds
    
    Returns:
        Dictionary with drag status
    """
    try:
        import pyautogui
        
        # Move to start position
        pyautogui.moveTo(start_x, start_y, duration=0.1)
        # Drag to end position
        pyautogui.drag(end_x - start_x, end_y - start_y, duration=duration)
        
        return {
            "status": "success",
            "start": {"x": start_x, "y": start_y},
            "end": {"x": end_x, "y": end_y},
            "duration": duration,
            "message": f"Dragged from ({start_x},{start_y}) to ({end_x},{end_y})"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pyautogui not installed",
            "message": "Install with: pip install pyautogui"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to drag: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def type_text_json(text: str, interval: float = 0.05) -> str:
    """Type text - JSON output"""
    result = type_text(text, interval)
    return json.dumps(result, indent=2)


def press_key_json(key: str, presses: int = 1) -> str:
    """Press key - JSON output"""
    result = press_key(key, presses)
    return json.dumps(result, indent=2)


def keyboard_shortcut_json(keys: str) -> str:
    """Keyboard shortcut - JSON output"""
    result = keyboard_shortcut(keys)
    return json.dumps(result, indent=2)


def mouse_click_json(x: int = None, y: int = None, button: str = "left", clicks: int = 1) -> str:
    """Mouse click - JSON output"""
    result = mouse_click(x, y, button, clicks)
    return json.dumps(result, indent=2)


def mouse_move_json(x: int, y: int, duration: float = 0.5) -> str:
    """Mouse move - JSON output"""
    result = mouse_move(x, y, duration)
    return json.dumps(result, indent=2)


def get_mouse_position_json() -> str:
    """Get mouse position - JSON output"""
    result = get_mouse_position()
    return json.dumps(result, indent=2)


def scroll_json(amount: int, direction: str = "down") -> str:
    """Scroll - JSON output"""
    result = scroll(amount, direction)
    return json.dumps(result, indent=2)


def drag_mouse_json(start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 0.5) -> str:
    """Drag mouse - JSON output"""
    result = drag_mouse(start_x, start_y, end_x, end_y, duration)
    return json.dumps(result, indent=2)

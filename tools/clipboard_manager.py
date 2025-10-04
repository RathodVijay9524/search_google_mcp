"""
Clipboard Manager Module
Clipboard operations, history tracking, smart paste
"""

import json
from typing import Dict, Any, List
from datetime import datetime
import pyperclip


# In-memory clipboard history
_clipboard_history = []
_max_history = 50


def get_clipboard() -> Dict[str, Any]:
    """
    Get current clipboard content
    
    Returns:
        Dictionary with clipboard content
    """
    try:
        content = pyperclip.paste()
        
        return {
            "status": "success",
            "content": content,
            "length": len(content),
            "type": "text",
            "message": f"Retrieved {len(content)} characters from clipboard"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get clipboard: {str(e)}"
        }


def set_clipboard(text: str) -> Dict[str, Any]:
    """
    Set clipboard content
    
    Args:
        text: Text to copy to clipboard
    
    Returns:
        Dictionary with set status
    """
    try:
        pyperclip.copy(text)
        
        # Add to history
        _add_to_history(text)
        
        return {
            "status": "success",
            "content": text[:100] + "..." if len(text) > 100 else text,
            "length": len(text),
            "message": f"Copied {len(text)} characters to clipboard"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to set clipboard: {str(e)}"
        }


def _add_to_history(content: str):
    """Add content to clipboard history"""
    global _clipboard_history
    
    # Don't add duplicates of last item
    if _clipboard_history and _clipboard_history[0]["content"] == content:
        return
    
    entry = {
        "content": content,
        "timestamp": datetime.now().isoformat(),
        "length": len(content)
    }
    
    _clipboard_history.insert(0, entry)
    
    # Limit history size
    if len(_clipboard_history) > _max_history:
        _clipboard_history = _clipboard_history[:_max_history]


def clipboard_history(limit: int = 10) -> Dict[str, Any]:
    """
    Get clipboard history
    
    Args:
        limit: Number of items to return
    
    Returns:
        Dictionary with clipboard history
    """
    try:
        history_items = []
        
        for i, item in enumerate(_clipboard_history[:limit]):
            preview = item["content"][:50] + "..." if len(item["content"]) > 50 else item["content"]
            history_items.append({
                "index": i,
                "preview": preview,
                "length": item["length"],
                "timestamp": item["timestamp"]
            })
        
        return {
            "status": "success",
            "total_items": len(_clipboard_history),
            "returned_items": len(history_items),
            "history": history_items,
            "message": f"Retrieved {len(history_items)} clipboard history items"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get clipboard history: {str(e)}"
        }


def paste_from_history(index: int) -> Dict[str, Any]:
    """
    Paste specific item from clipboard history
    
    Args:
        index: Index of item in history (0 = most recent)
    
    Returns:
        Dictionary with paste status
    """
    try:
        if index < 0 or index >= len(_clipboard_history):
            return {
                "status": "error",
                "error": "Invalid index",
                "message": f"Index {index} out of range (0-{len(_clipboard_history)-1})"
            }
        
        content = _clipboard_history[index]["content"]
        pyperclip.copy(content)
        
        return {
            "status": "success",
            "index": index,
            "content": content[:100] + "..." if len(content) > 100 else content,
            "length": len(content),
            "message": f"Pasted item {index} from history"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to paste from history: {str(e)}"
        }


def search_clipboard(query: str, limit: int = 10) -> Dict[str, Any]:
    """
    Search clipboard history
    
    Args:
        query: Search query
        limit: Maximum results to return
    
    Returns:
        Dictionary with search results
    """
    try:
        results = []
        
        for i, item in enumerate(_clipboard_history):
            if query.lower() in item["content"].lower():
                preview = item["content"][:50] + "..." if len(item["content"]) > 50 else item["content"]
                results.append({
                    "index": i,
                    "preview": preview,
                    "length": item["length"],
                    "timestamp": item["timestamp"]
                })
                
                if len(results) >= limit:
                    break
        
        return {
            "status": "success",
            "query": query,
            "results_found": len(results),
            "results": results,
            "message": f"Found {len(results)} matching items"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to search clipboard: {str(e)}"
        }


def clear_clipboard() -> Dict[str, Any]:
    """
    Clear clipboard content
    
    Returns:
        Dictionary with clear status
    """
    try:
        pyperclip.copy("")
        
        return {
            "status": "success",
            "cleared": True,
            "message": "Clipboard cleared"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to clear clipboard: {str(e)}"
        }


def clear_history() -> Dict[str, Any]:
    """
    Clear clipboard history
    
    Returns:
        Dictionary with clear status
    """
    try:
        global _clipboard_history
        items_cleared = len(_clipboard_history)
        _clipboard_history = []
        
        return {
            "status": "success",
            "items_cleared": items_cleared,
            "message": f"Cleared {items_cleared} items from history"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to clear history: {str(e)}"
        }


def get_clipboard_info() -> Dict[str, Any]:
    """
    Get clipboard system information
    
    Returns:
        Dictionary with clipboard info
    """
    try:
        current = pyperclip.paste()
        
        return {
            "status": "success",
            "current_length": len(current),
            "history_count": len(_clipboard_history),
            "max_history": _max_history,
            "current_preview": current[:50] + "..." if len(current) > 50 else current,
            "message": "Clipboard info retrieved"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get clipboard info: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def get_clipboard_json() -> str:
    """Get clipboard - JSON output"""
    result = get_clipboard()
    return json.dumps(result, indent=2)


def set_clipboard_json(text: str) -> str:
    """Set clipboard - JSON output"""
    result = set_clipboard(text)
    return json.dumps(result, indent=2)


def clipboard_history_json(limit: int = 10) -> str:
    """Clipboard history - JSON output"""
    result = clipboard_history(limit)
    return json.dumps(result, indent=2)


def paste_from_history_json(index: int) -> str:
    """Paste from history - JSON output"""
    result = paste_from_history(index)
    return json.dumps(result, indent=2)


def search_clipboard_json(query: str, limit: int = 10) -> str:
    """Search clipboard - JSON output"""
    result = search_clipboard(query, limit)
    return json.dumps(result, indent=2)


def clear_clipboard_json() -> str:
    """Clear clipboard - JSON output"""
    result = clear_clipboard()
    return json.dumps(result, indent=2)


def clear_history_json() -> str:
    """Clear history - JSON output"""
    result = clear_history()
    return json.dumps(result, indent=2)


def get_clipboard_info_json() -> str:
    """Get clipboard info - JSON output"""
    result = get_clipboard_info()
    return json.dumps(result, indent=2)

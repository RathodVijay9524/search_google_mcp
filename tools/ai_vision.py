"""
AI Vision Tools Module
Screenshot capture, OCR, AI analysis, screen understanding
"""

import json
import os
import base64
from typing import Dict, Any
from PIL import ImageGrab, Image
import io


def capture_screenshot(save_path: str = None) -> Dict[str, Any]:
    """
    Capture screenshot of entire screen
    
    Args:
        save_path: Path to save screenshot (optional)
    
    Returns:
        Dictionary with screenshot info
    """
    try:
        # Capture screenshot
        screenshot = ImageGrab.grab()
        
        # Save if path provided
        if save_path:
            screenshot.save(save_path)
            file_size = os.path.getsize(save_path)
        else:
            save_path = "temp_screenshot.png"
            screenshot.save(save_path)
            file_size = os.path.getsize(save_path)
        
        width, height = screenshot.size
        
        return {
            "status": "success",
            "screenshot_path": save_path,
            "width": width,
            "height": height,
            "file_size": file_size,
            "message": f"Screenshot saved to {save_path}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to capture screenshot: {str(e)}"
        }


def ocr_read_text(image_path: str = None) -> Dict[str, Any]:
    """
    Extract text from image using OCR
    
    Args:
        image_path: Path to image file (if None, captures new screenshot)
    
    Returns:
        Dictionary with extracted text
    """
    try:
        import pytesseract
        
        # If no image provided, capture screenshot
        if image_path is None:
            screenshot = ImageGrab.grab()
            image = screenshot
        else:
            image = Image.open(image_path)
        
        # Extract text using Tesseract OCR
        text = pytesseract.image_to_string(image)
        
        # Get detailed data
        data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
        
        # Count words
        words = [word for word in data['text'] if word.strip()]
        
        return {
            "status": "success",
            "text": text,
            "word_count": len(words),
            "confidence": sum(data['conf']) / len(data['conf']) if data['conf'] else 0,
            "image_path": image_path or "screenshot",
            "message": f"Extracted {len(words)} words from image"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pytesseract not installed",
            "message": "Install with: pip install pytesseract and install Tesseract OCR"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"OCR failed: {str(e)}"
        }


def analyze_screenshot_simple(prompt: str = "Describe what you see") -> Dict[str, Any]:
    """
    Capture screenshot and provide simple analysis
    
    Args:
        prompt: What to analyze
    
    Returns:
        Dictionary with analysis (without AI - basic info)
    """
    try:
        # Capture screenshot
        screenshot = ImageGrab.grab()
        width, height = screenshot.size
        
        # Save temporarily
        temp_path = "temp_analysis.png"
        screenshot.save(temp_path)
        
        # Basic analysis
        colors = screenshot.getcolors(maxcolors=1000000)
        dominant_colors = sorted(colors, key=lambda x: x[0], reverse=True)[:5]
        
        # Try OCR for text
        try:
            import pytesseract
            text = pytesseract.image_to_string(screenshot)
            text_preview = text[:200] if text else "No text detected"
        except:
            text_preview = "OCR not available"
        
        return {
            "status": "success",
            "prompt": prompt,
            "screenshot_path": temp_path,
            "dimensions": f"{width}x{height}",
            "text_detected": text_preview,
            "dominant_colors": len(dominant_colors),
            "analysis": f"Screen captured: {width}x{height} pixels. Text detected: {len(text_preview)} characters",
            "message": "Screenshot analyzed (basic mode - no AI)"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Analysis failed: {str(e)}"
        }


def find_text_on_screen(search_text: str) -> Dict[str, Any]:
    """
    Search for specific text on screen using OCR
    
    Args:
        search_text: Text to find
    
    Returns:
        Dictionary with search results and positions
    """
    try:
        import pytesseract
        
        # Capture screenshot
        screenshot = ImageGrab.grab()
        
        # Get detailed OCR data with positions
        data = pytesseract.image_to_data(screenshot, output_type=pytesseract.Output.DICT)
        
        # Search for text
        matches = []
        for i, word in enumerate(data['text']):
            if search_text.lower() in word.lower():
                matches.append({
                    "text": word,
                    "confidence": data['conf'][i],
                    "position": {
                        "x": data['left'][i],
                        "y": data['top'][i],
                        "width": data['width'][i],
                        "height": data['height'][i]
                    }
                })
        
        return {
            "status": "success",
            "search_text": search_text,
            "matches_found": len(matches),
            "matches": matches[:10],  # Limit to 10 results
            "message": f"Found {len(matches)} occurrences of '{search_text}'"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "pytesseract not installed",
            "message": "Install with: pip install pytesseract"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Text search failed: {str(e)}"
        }


def detect_ui_elements() -> Dict[str, Any]:
    """
    Detect UI elements on screen (buttons, text fields, etc.)
    
    Returns:
        Dictionary with detected UI elements
    """
    try:
        import pytesseract
        import cv2
        import numpy as np
        
        # Capture screenshot
        screenshot = ImageGrab.grab()
        screenshot.save("temp_ui.png")
        
        # Convert to OpenCV format
        img = cv2.imread("temp_ui.png")
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Detect edges (potential UI elements)
        edges = cv2.Canny(gray, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter and classify UI elements
        ui_elements = []
        for contour in contours[:50]:  # Limit to 50 elements
            x, y, w, h = cv2.boundingRect(contour)
            
            # Filter by size (likely UI elements)
            if 20 < w < 500 and 20 < h < 200:
                ui_elements.append({
                    "type": "detected_element",
                    "position": {"x": int(x), "y": int(y)},
                    "size": {"width": int(w), "height": int(h)},
                    "area": int(w * h)
                })
        
        return {
            "status": "success",
            "elements_detected": len(ui_elements),
            "elements": ui_elements[:20],  # Return top 20
            "message": f"Detected {len(ui_elements)} potential UI elements"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "opencv not installed",
            "message": "Install with: pip install opencv-python"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"UI detection failed: {str(e)}"
        }


def get_screen_color_info() -> Dict[str, Any]:
    """
    Get dominant colors and color analysis of current screen
    
    Returns:
        Dictionary with color information
    """
    try:
        # Capture screenshot
        screenshot = ImageGrab.grab()
        
        # Resize for faster processing
        small = screenshot.resize((100, 100))
        
        # Get colors
        colors = small.getcolors(maxcolors=10000)
        if colors:
            # Sort by frequency
            sorted_colors = sorted(colors, key=lambda x: x[0], reverse=True)[:10]
            
            dominant_colors = []
            for count, color in sorted_colors:
                if isinstance(color, tuple) and len(color) >= 3:
                    r, g, b = color[:3]
                    dominant_colors.append({
                        "rgb": f"rgb({r},{g},{b})",
                        "hex": f"#{r:02x}{g:02x}{b:02x}",
                        "percentage": round((count / (100 * 100)) * 100, 2)
                    })
        else:
            dominant_colors = []
        
        return {
            "status": "success",
            "dominant_colors": dominant_colors,
            "total_colors_detected": len(colors) if colors else 0,
            "message": "Screen color analysis complete"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Color analysis failed: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def capture_screenshot_json(save_path: str = None) -> str:
    """Capture screenshot - JSON output"""
    result = capture_screenshot(save_path)
    return json.dumps(result, indent=2)


def ocr_read_text_json(image_path: str = None) -> str:
    """OCR text extraction - JSON output"""
    result = ocr_read_text(image_path)
    return json.dumps(result, indent=2)


def analyze_screenshot_json(prompt: str = "Describe what you see") -> str:
    """Analyze screenshot - JSON output"""
    result = analyze_screenshot_simple(prompt)
    return json.dumps(result, indent=2)


def find_text_on_screen_json(search_text: str) -> str:
    """Find text on screen - JSON output"""
    result = find_text_on_screen(search_text)
    return json.dumps(result, indent=2)


def detect_ui_elements_json() -> str:
    """Detect UI elements - JSON output"""
    result = detect_ui_elements()
    return json.dumps(result, indent=2)


def get_screen_colors_json() -> str:
    """Get screen colors - JSON output"""
    result = get_screen_color_info()
    return json.dumps(result, indent=2)

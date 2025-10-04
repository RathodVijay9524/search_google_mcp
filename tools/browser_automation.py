"""
Browser Automation Tools Module
Selenium-based web automation - navigate, click, fill forms, extract data
"""

import json
import time
from typing import Dict, Any, List
import os


# Global browser instance (to reuse across commands)
_browser_instance = None
_browser_type = "chrome"


def init_browser(browser_type: str = "chrome", headless: bool = False) -> Dict[str, Any]:
    """
    Initialize browser for automation
    
    Args:
        browser_type: "chrome", "firefox", or "edge"
        headless: Run browser in background (no window)
    
    Returns:
        Dictionary with initialization status
    """
    global _browser_instance, _browser_type
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options as ChromeOptions
        from selenium.webdriver.firefox.options import Options as FirefoxOptions
        from selenium.webdriver.edge.options import Options as EdgeOptions
        
        # Close existing browser if any
        if _browser_instance:
            try:
                _browser_instance.quit()
            except:
                pass
        
        # Initialize based on browser type
        if browser_type.lower() == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            _browser_instance = webdriver.Chrome(options=options)
            
        elif browser_type.lower() == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            _browser_instance = webdriver.Firefox(options=options)
            
        elif browser_type.lower() == "edge":
            options = EdgeOptions()
            if headless:
                options.add_argument("--headless")
            _browser_instance = webdriver.Edge(options=options)
        
        else:
            return {
                "status": "error",
                "error": "Invalid browser type",
                "message": "Browser must be 'chrome', 'firefox', or 'edge'"
            }
        
        _browser_type = browser_type
        
        return {
            "status": "success",
            "browser": browser_type,
            "headless": headless,
            "message": f"{browser_type.capitalize()} browser initialized"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "selenium not installed",
            "message": "Install with: pip install selenium"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Browser initialization failed: {str(e)}",
            "hint": "Make sure browser driver is installed (chromedriver, geckodriver, etc.)"
        }


def navigate_to_url(url: str, wait_seconds: int = 3) -> Dict[str, Any]:
    """
    Navigate to URL
    
    Args:
        url: Website URL
        wait_seconds: Seconds to wait after loading
    
    Returns:
        Dictionary with navigation status
    """
    global _browser_instance
    
    try:
        # Initialize browser if not already
        if _browser_instance is None:
            init_result = init_browser()
            if init_result["status"] != "success":
                return init_result
        
        # Add https if missing
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        
        # Navigate
        _browser_instance.get(url)
        time.sleep(wait_seconds)
        
        # Get page info
        title = _browser_instance.title
        current_url = _browser_instance.current_url
        
        return {
            "status": "success",
            "url": current_url,
            "title": title,
            "message": f"Navigated to {title}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Navigation failed: {str(e)}"
        }


def click_element(selector: str, selector_type: str = "css") -> Dict[str, Any]:
    """
    Click element on page
    
    Args:
        selector: CSS selector, XPath, or ID
        selector_type: "css", "xpath", "id", "name", "class"
    
    Returns:
        Dictionary with click status
    """
    global _browser_instance
    
    try:
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized. Call init_browser first."}
        
        # Select element based on type
        by_map = {
            "css": By.CSS_SELECTOR,
            "xpath": By.XPATH,
            "id": By.ID,
            "name": By.NAME,
            "class": By.CLASS_NAME
        }
        
        by_type = by_map.get(selector_type.lower(), By.CSS_SELECTOR)
        
        # Wait for element and click
        element = WebDriverWait(_browser_instance, 10).until(
            EC.element_to_be_clickable((by_type, selector))
        )
        element.click()
        
        return {
            "status": "success",
            "selector": selector,
            "selector_type": selector_type,
            "message": f"Clicked element: {selector}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Click failed: {str(e)}"
        }


def fill_input(selector: str, text: str, selector_type: str = "css") -> Dict[str, Any]:
    """
    Fill input field with text
    
    Args:
        selector: Element selector
        text: Text to input
        selector_type: "css", "xpath", "id", "name"
    
    Returns:
        Dictionary with fill status
    """
    global _browser_instance
    
    try:
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized"}
        
        by_map = {
            "css": By.CSS_SELECTOR,
            "xpath": By.XPATH,
            "id": By.ID,
            "name": By.NAME
        }
        
        by_type = by_map.get(selector_type.lower(), By.CSS_SELECTOR)
        
        # Wait for element and fill
        element = WebDriverWait(_browser_instance, 10).until(
            EC.presence_of_element_located((by_type, selector))
        )
        element.clear()
        element.send_keys(text)
        
        return {
            "status": "success",
            "selector": selector,
            "text_length": len(text),
            "message": f"Filled input: {selector}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Fill failed: {str(e)}"
        }


def extract_text(selector: str = "body", selector_type: str = "css") -> Dict[str, Any]:
    """
    Extract text from page element
    
    Args:
        selector: Element selector (default: entire page)
        selector_type: "css", "xpath", "id"
    
    Returns:
        Dictionary with extracted text
    """
    global _browser_instance
    
    try:
        from selenium.webdriver.common.by import By
        
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized"}
        
        by_map = {
            "css": By.CSS_SELECTOR,
            "xpath": By.XPATH,
            "id": By.ID
        }
        
        by_type = by_map.get(selector_type.lower(), By.CSS_SELECTOR)
        
        # Find element and get text
        element = _browser_instance.find_element(by_type, selector)
        text = element.text
        
        return {
            "status": "success",
            "selector": selector,
            "text": text,
            "text_length": len(text),
            "message": f"Extracted {len(text)} characters"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Text extraction failed: {str(e)}"
        }


def extract_links() -> Dict[str, Any]:
    """
    Extract all links from current page
    
    Returns:
        Dictionary with all links
    """
    global _browser_instance
    
    try:
        from selenium.webdriver.common.by import By
        
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized"}
        
        # Find all links
        link_elements = _browser_instance.find_elements(By.TAG_NAME, "a")
        
        links = []
        for link in link_elements[:100]:  # Limit to 100 links
            try:
                href = link.get_attribute("href")
                text = link.text
                if href:
                    links.append({
                        "url": href,
                        "text": text or "No text",
                    })
            except:
                continue
        
        return {
            "status": "success",
            "total_links": len(links),
            "links": links,
            "message": f"Extracted {len(links)} links"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Link extraction failed: {str(e)}"
        }


def screenshot_page(save_path: str = "browser_screenshot.png") -> Dict[str, Any]:
    """
    Take screenshot of current page
    
    Args:
        save_path: Path to save screenshot
    
    Returns:
        Dictionary with screenshot info
    """
    global _browser_instance
    
    try:
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized"}
        
        # Take screenshot
        _browser_instance.save_screenshot(save_path)
        file_size = os.path.getsize(save_path)
        
        return {
            "status": "success",
            "screenshot_path": save_path,
            "file_size": file_size,
            "url": _browser_instance.current_url,
            "message": f"Screenshot saved to {save_path}"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Screenshot failed: {str(e)}"
        }


def execute_javascript(script: str) -> Dict[str, Any]:
    """
    Execute JavaScript code on page
    
    Args:
        script: JavaScript code to execute
    
    Returns:
        Dictionary with execution result
    """
    global _browser_instance
    
    try:
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized"}
        
        # Execute JavaScript
        result = _browser_instance.execute_script(script)
        
        return {
            "status": "success",
            "script": script[:100],
            "result": str(result)[:500] if result else "No return value",
            "message": "JavaScript executed successfully"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"JavaScript execution failed: {str(e)}"
        }


def get_page_info() -> Dict[str, Any]:
    """
    Get current page information
    
    Returns:
        Dictionary with page details
    """
    global _browser_instance
    
    try:
        if _browser_instance is None:
            return {"status": "error", "message": "Browser not initialized"}
        
        return {
            "status": "success",
            "url": _browser_instance.current_url,
            "title": _browser_instance.title,
            "page_source_length": len(_browser_instance.page_source),
            "window_size": _browser_instance.get_window_size(),
            "message": "Page info retrieved"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to get page info: {str(e)}"
        }


def close_browser() -> Dict[str, Any]:
    """
    Close browser and end session
    
    Returns:
        Dictionary with close status
    """
    global _browser_instance
    
    try:
        if _browser_instance:
            _browser_instance.quit()
            _browser_instance = None
            
            return {
                "status": "success",
                "message": "Browser closed"
            }
        else:
            return {
                "status": "success",
                "message": "No browser to close"
            }
            
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to close browser: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def init_browser_json(browser_type: str = "chrome", headless: bool = False) -> str:
    """Initialize browser - JSON output"""
    result = init_browser(browser_type, headless)
    return json.dumps(result, indent=2)


def navigate_to_url_json(url: str, wait_seconds: int = 3) -> str:
    """Navigate to URL - JSON output"""
    result = navigate_to_url(url, wait_seconds)
    return json.dumps(result, indent=2)


def click_element_json(selector: str, selector_type: str = "css") -> str:
    """Click element - JSON output"""
    result = click_element(selector, selector_type)
    return json.dumps(result, indent=2)


def fill_input_json(selector: str, text: str, selector_type: str = "css") -> str:
    """Fill input - JSON output"""
    result = fill_input(selector, text, selector_type)
    return json.dumps(result, indent=2)


def extract_text_json(selector: str = "body", selector_type: str = "css") -> str:
    """Extract text - JSON output"""
    result = extract_text(selector, selector_type)
    return json.dumps(result, indent=2)


def extract_links_json() -> str:
    """Extract links - JSON output"""
    result = extract_links()
    return json.dumps(result, indent=2)


def screenshot_page_json(save_path: str = "browser_screenshot.png") -> str:
    """Screenshot page - JSON output"""
    result = screenshot_page(save_path)
    return json.dumps(result, indent=2)


def execute_javascript_json(script: str) -> str:
    """Execute JavaScript - JSON output"""
    result = execute_javascript(script)
    return json.dumps(result, indent=2)


def get_page_info_json() -> str:
    """Get page info - JSON output"""
    result = get_page_info()
    return json.dumps(result, indent=2)


def close_browser_json() -> str:
    """Close browser - JSON output"""
    result = close_browser()
    return json.dumps(result, indent=2)

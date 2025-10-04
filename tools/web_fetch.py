"""
Web Fetch Tool Module
Fetches and extracts content from web pages (similar to MCP fetch server)
"""

import json
import requests
from typing import Dict, Any
from urllib.parse import urlparse
import re


def fetch_url_content(url: str, timeout: int = 10) -> Dict[str, Any]:
    """
    Fetch content from a URL and extract readable text
    
    Args:
        url: URL to fetch
        timeout: Request timeout in seconds
    
    Returns:
        Dictionary with fetched content and metadata
    """
    try:
        # Validate URL
        parsed = urlparse(url)
        if not parsed.scheme or not parsed.netloc:
            return {
                "status": "error",
                "error": "Invalid URL format",
                "message": "URL must include scheme (http/https) and domain"
            }
        
        # Set headers to mimic browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        }
        
        # Fetch the URL
        response = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
        response.raise_for_status()
        
        # Get content type
        content_type = response.headers.get('Content-Type', '').lower()
        
        # Check if it's HTML
        if 'text/html' in content_type:
            content = extract_text_from_html(response.text)
            content_format = "html"
        elif 'application/json' in content_type:
            content = response.text
            content_format = "json"
        elif 'text/plain' in content_type or 'text/markdown' in content_type:
            content = response.text
            content_format = "text"
        else:
            content = response.text[:5000]  # Limit non-HTML content
            content_format = "other"
        
        # Get final URL after redirects
        final_url = response.url
        
        return {
            "status": "success",
            "url": url,
            "final_url": final_url,
            "content_type": content_type,
            "content_format": content_format,
            "status_code": response.status_code,
            "content": content,
            "content_length": len(content),
            "headers": dict(response.headers),
            "encoding": response.encoding
        }
        
    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "url": url,
            "error": "Request timeout",
            "message": f"Request timed out after {timeout} seconds"
        }
    except requests.exceptions.ConnectionError:
        return {
            "status": "error",
            "url": url,
            "error": "Connection error",
            "message": "Failed to connect to the server"
        }
    except requests.exceptions.HTTPError as e:
        return {
            "status": "error",
            "url": url,
            "error": f"HTTP {e.response.status_code}",
            "message": str(e)
        }
    except Exception as e:
        return {
            "status": "error",
            "url": url,
            "error": str(e),
            "message": f"Failed to fetch URL: {str(e)}"
        }


def extract_text_from_html(html: str) -> str:
    """
    Extract readable text from HTML content
    
    Args:
        html: HTML content string
    
    Returns:
        Extracted plain text
    """
    try:
        # Try to use BeautifulSoup if available, otherwise use regex
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(html, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            return text
            
        except ImportError:
            # Fallback to regex-based extraction
            return extract_text_regex(html)
            
    except Exception as e:
        return f"Error extracting text: {str(e)}"


def extract_text_regex(html: str) -> str:
    """
    Fallback method to extract text using regex (when BeautifulSoup not available)
    
    Args:
        html: HTML content string
    
    Returns:
        Extracted text
    """
    # Remove script and style tags
    text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
    
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', ' ', text)
    
    # Decode HTML entities
    text = text.replace('&nbsp;', ' ')
    text = text.replace('&lt;', '<')
    text = text.replace('&gt;', '>')
    text = text.replace('&amp;', '&')
    text = text.replace('&quot;', '"')
    text = text.replace('&#39;', "'")
    
    # Clean up whitespace
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\n\s*\n', '\n\n', text)
    
    return text.strip()


def fetch_multiple_urls(urls: list, timeout: int = 10) -> Dict[str, Any]:
    """
    Fetch content from multiple URLs
    
    Args:
        urls: List of URLs to fetch
        timeout: Request timeout in seconds
    
    Returns:
        Dictionary with results for all URLs
    """
    results = []
    
    for url in urls[:10]:  # Limit to 10 URLs
        result = fetch_url_content(url, timeout)
        results.append(result)
    
    successful = sum(1 for r in results if r.get("status") == "success")
    failed = len(results) - successful
    
    return {
        "status": "success",
        "total_urls": len(results),
        "successful": successful,
        "failed": failed,
        "results": results
    }


def fetch_url_json(url: str, timeout: int = 10) -> str:
    """
    Fetch URL content in JSON format
    
    Args:
        url: URL to fetch
        timeout: Timeout in seconds
    
    Returns:
        JSON string with fetched content
    """
    result = fetch_url_content(url, timeout)
    return json.dumps(result, indent=2)


def fetch_url_text(url: str, timeout: int = 10) -> str:
    """
    Fetch URL and return only the text content
    
    Args:
        url: URL to fetch
        timeout: Timeout in seconds
    
    Returns:
        Extracted text content or error message
    """
    result = fetch_url_content(url, timeout)
    
    if result["status"] == "error":
        return f"Error fetching {url}: {result.get('error', 'Unknown error')}"
    
    return f"""URL: {result['url']}
Status: {result['status_code']}
Content Type: {result['content_type']}

Content:
{result['content']}

---
Total Length: {result['content_length']} characters
"""


def fetch_multiple_json(urls: list, timeout: int = 10) -> str:
    """
    Fetch multiple URLs in JSON format
    
    Args:
        urls: List of URLs
        timeout: Timeout in seconds
    
    Returns:
        JSON string with all results
    """
    result = fetch_multiple_urls(urls, timeout)
    return json.dumps(result, indent=2)

"""
Multi-Tool MCP Server
Provides Google search, weather information, and date/time utilities
Integrations: SerpAPI (Search), OpenWeatherMap (Weather), Built-in DateTime utilities
"""

import json
from mcp.server.fastmcp import FastMCP
from tools.search import (
    google_search_json,
    google_search_simple,
    google_search_detailed
)
from tools.weather import (
    current_weather_json,
    current_weather_simple,
    weather_forecast_json
)
from tools.datetime_utils import (
    current_datetime_json,
    current_datetime_simple,
    timezone_convert_json,
    date_difference_json,
    add_time_json
)
from tools.web_fetch import (
    fetch_url_json,
    fetch_url_text,
    fetch_multiple_json
)
from tools.speech import (
    text_to_speech_json,
    speech_to_text_json,
    get_available_voices
)
from tools.communication import (
    send_email_json,
    send_sms_json,
    send_whatsapp_json,
    send_bulk_json,
    get_communication_config
)
from tools.system_automation import (
    open_app_json,
    play_youtube_json,
    play_music_json,
    open_website_json,
    control_volume_json,
    open_explorer_json,
    system_command_json,
    get_system_info_json
)
from tools.ai_vision import (
    capture_screenshot_json,
    ocr_read_text_json,
    analyze_screenshot_json,
    find_text_on_screen_json,
    detect_ui_elements_json,
    get_screen_colors_json
)
from tools.browser_automation import (
    init_browser_json,
    navigate_to_url_json,
    click_element_json,
    fill_input_json,
    extract_text_json,
    extract_links_json,
    screenshot_page_json,
    execute_javascript_json,
    get_page_info_json,
    close_browser_json
)
from tools.calendar_integration import (
    create_event_json,
    get_today_events_json,
    get_upcoming_events_json,
    schedule_meeting_json,
    find_free_slots_json,
    cancel_event_json,
    get_next_meeting_json
)
from tools.task_scheduler import (
    schedule_task_json,
    schedule_recurring_json,
    list_tasks_json,
    get_task_json,
    cancel_task_json,
    pause_task_json,
    resume_task_json,
    create_reminder_json,
    get_next_tasks_json
)
from tools.window_management import (
    list_windows_json,
    focus_window_json,
    minimize_window_json,
    maximize_window_json,
    close_window_json,
    arrange_windows_json,
    get_active_window_json
)
from tools.keyboard_mouse import (
    type_text_json,
    press_key_json,
    keyboard_shortcut_json,
    mouse_click_json,
    mouse_move_json,
    get_mouse_position_json,
    scroll_json,
    drag_mouse_json
)
from tools.clipboard_manager import (
    get_clipboard_json,
    set_clipboard_json,
    clipboard_history_json,
    paste_from_history_json,
    search_clipboard_json,
    clear_clipboard_json,
    clear_history_json,
    get_clipboard_info_json
)
from tools.smart_home import (
    control_lights_json,
    control_plug_json,
    control_thermostat_json,
    control_camera_json,
    list_devices_json,
    create_scene_json,
    get_device_status_json
)
from tools.code_executor import (
    execute_python_json,
    execute_javascript_json,
    execute_java_json,
    execute_code_json,
    validate_code_json
)

# Initialize MCP server
mcp = FastMCP("Google_Search_Assistant")


# Google Search Tools
@mcp.tool(description="Search Google and return structured JSON results with titles, links, and snippets")
def googlesearch(query: str, num_results: int = 3) -> str:
    """
    Search Google and return top results in JSON format
    
    Args:
        query: Search query string
        num_results: Number of results to return (default 3, max 10)
    
    Returns:
        JSON string with search results including titles, links, and snippets
    """
    try:
        return google_search_json(query, num_results)
    except Exception as e:
        return f'{{"error": "Google search failed: {str(e)}"}}'


@mcp.tool(description="Quick Google search with simple text format - perfect for fast lookups")
def quicksearch(query: str) -> str:
    """
    Quick Google search with simple text output
    
    Args:
        query: Search query string
    
    Returns:
        Simple text format with top 3 results
    """
    try:
        return google_search_simple(query)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool(description="Detailed Google search with comprehensive metadata and search information")
def searchdetails(query: str, num_results: int = 5) -> str:
    """
    Get detailed Google search results with full metadata
    
    Args:
        query: Search query string
        num_results: Number of results to return (default 5, max 10)
    
    Returns:
        JSON string with detailed search results and metadata
    """
    try:
        return google_search_detailed(query, num_results)
    except Exception as e:
        return f'{{"error": "Detailed search failed: {str(e)}"}}'


# Weather API Tools
@mcp.tool(description="Get current weather for a city with detailed information")
def weather(city: str, units: str = "metric") -> str:
    """
    Get current weather information for a city
    
    Args:
        city: City name (e.g., "London", "New York", "Tokyo")
        units: Temperature units - "metric" (Celsius), "imperial" (Fahrenheit), or "standard" (Kelvin)
    
    Returns:
        JSON string with current weather data including temperature, humidity, wind, etc.
    """
    try:
        return current_weather_json(city, units)
    except Exception as e:
        return f'{{"error": "Weather lookup failed: {str(e)}"}}'


@mcp.tool(description="Get current weather in simple text format - quick weather check")
def quickweather(city: str, units: str = "metric") -> str:
    """
    Get current weather in simple, easy-to-read text format
    
    Args:
        city: City name
        units: Temperature units (metric, imperial, standard)
    
    Returns:
        Simple text format weather report
    """
    try:
        return current_weather_simple(city, units)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool(description="Get weather forecast for upcoming days with detailed predictions")
def forecast(city: str, days: int = 5, units: str = "metric") -> str:
    """
    Get weather forecast for a city
    
    Args:
        city: City name
        days: Number of days to forecast (1-5, default 5)
        units: Temperature units (metric, imperial, standard)
    
    Returns:
        JSON string with weather forecast data
    """
    try:
        return weather_forecast_json(city, days, units)
    except Exception as e:
        return f'{{"error": "Weather forecast failed: {str(e)}"}}'


# DateTime Tools
@mcp.tool(description="Get current date and time with detailed information")
def datetime_now(tz_offset: float = 0) -> str:
    """
    Get current date and time for any timezone
    
    Args:
        tz_offset: Timezone offset in hours from UTC (e.g., 5.5 for India IST, -5 for EST, 0 for UTC)
    
    Returns:
        JSON string with current datetime, including ISO format, timestamp, day/month names, etc.
    """
    try:
        return current_datetime_json(tz_offset)
    except Exception as e:
        return f'{{"error": "DateTime retrieval failed: {str(e)}"}}'


@mcp.tool(description="Get current date and time in simple, readable text format")
def datetime_simple(tz_offset: float = 0) -> str:
    """
    Get current date and time in simple text format
    
    Args:
        tz_offset: Timezone offset in hours from UTC
    
    Returns:
        Simple text format with current date and time
    """
    try:
        return current_datetime_simple(tz_offset)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool(description="Convert datetime between different timezones")
def convert_timezone(datetime_str: str, from_offset: float, to_offset: float) -> str:
    """
    Convert a datetime from one timezone to another
    
    Args:
        datetime_str: DateTime in format "YYYY-MM-DD HH:MM:SS" or ISO format
        from_offset: Source timezone offset in hours (e.g., 5.5 for IST)
        to_offset: Target timezone offset in hours (e.g., -5 for EST)
    
    Returns:
        JSON string with original and converted datetime
    """
    try:
        return timezone_convert_json(datetime_str, from_offset, to_offset)
    except Exception as e:
        return f'{{"error": "Timezone conversion failed: {str(e)}"}}'


@mcp.tool(description="Calculate difference between two dates")
def date_diff(date1: str, date2: str = None) -> str:
    """
    Calculate the difference between two dates
    
    Args:
        date1: First date in format "YYYY-MM-DD" or "YYYY-MM-DD HH:MM:SS"
        date2: Second date (optional, defaults to current date if not provided)
    
    Returns:
        JSON string with difference in days, hours, minutes, and seconds
    """
    try:
        return date_difference_json(date1, date2)
    except Exception as e:
        return f'{{"error": "Date difference calculation failed: {str(e)}"}}'


@mcp.tool(description="Add or subtract time from a date")
def add_time(date_str: str, days: int = 0, hours: int = 0, minutes: int = 0) -> str:
    """
    Add or subtract days, hours, or minutes from a date
    
    Args:
        date_str: Original date in format "YYYY-MM-DD" or "YYYY-MM-DD HH:MM:SS"
        days: Number of days to add (use negative to subtract)
        hours: Number of hours to add (use negative to subtract)
        minutes: Number of minutes to add (use negative to subtract)
    
    Returns:
        JSON string with the new calculated date
    """
    try:
        return add_time_json(date_str, days, hours, minutes)
    except Exception as e:
        return f'{{"error": "Date calculation failed: {str(e)}"}}'


# Web Fetch Tools
@mcp.tool(description="Fetch and extract content from any web URL - read documentation, articles, web pages")
def fetch(url: str, timeout: int = 10) -> str:
    """
    Fetch content from a URL and extract readable text
    
    Args:
        url: URL to fetch (must include http:// or https://)
        timeout: Request timeout in seconds (default 10)
    
    Returns:
        JSON string with extracted content, metadata, and status
    
    Example URLs:
        - Documentation: https://docs.spring.io/spring-ai/reference/index.html
        - GitHub: https://github.com/spring-projects/spring-ai
        - Articles: https://example.com/article
    """
    try:
        return fetch_url_json(url, timeout)
    except Exception as e:
        return f'{{"error": "URL fetch failed: {str(e)}"}}'


@mcp.tool(description="Fetch URL and return only the extracted text content - simple format")
def fetch_text(url: str, timeout: int = 10) -> str:
    """
    Fetch URL and return only the extracted text content
    
    Args:
        url: URL to fetch
        timeout: Request timeout in seconds (default 10)
    
    Returns:
        Plain text content extracted from the page
    """
    try:
        return fetch_url_text(url, timeout)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool(description="Fetch multiple URLs at once - batch fetch for comparing documentation")
def fetch_multiple(urls_json: str, timeout: int = 10) -> str:
    """
    Fetch content from multiple URLs (up to 10)
    
    Args:
        urls_json: JSON array of URLs as string, e.g., '["url1", "url2"]'
        timeout: Request timeout in seconds per URL
    
    Returns:
        JSON string with results for all URLs
    """
    try:
        import json as json_lib
        urls = json_lib.loads(urls_json)
        if not isinstance(urls, list):
            return '{"error": "urls_json must be a JSON array of URLs"}'
        return fetch_multiple_json(urls, timeout)
    except json_lib.JSONDecodeError:
        return '{"error": "Invalid JSON format for urls_json parameter"}'
    except Exception as e:
        return f'{{"error": "Multiple fetch failed: {str(e)}"}}'


# Speech Tools
@mcp.tool(description="Convert text to speech (TTS) - generate audio from text for voice responses")
def text_to_speech(text: str, output_path: str = "output.mp3", lang: str = "en", method: str = "google") -> str:
    """
    Convert text to speech audio file
    
    Args:
        text: Text to convert to speech
        output_path: Path to save audio file (e.g., "response.mp3")
        lang: Language code (en, es, fr, de, hi, etc.)
        method: "google" (recommended) or "local"
    
    Returns:
        JSON string with audio file path and details
    
    Example:
        Convert chatbot response to audio for voice interaction
    """
    try:
        return text_to_speech_json(text, output_path, lang, method)
    except Exception as e:
        return f'{{"error": "Text-to-speech failed: {str(e)}"}}'


@mcp.tool(description="Convert speech to text (STT) - transcribe audio files for voice input")
def speech_to_text(audio_path: str, method: str = "google") -> str:
    """
    Convert speech audio to text (transcription)
    
    Args:
        audio_path: Path to audio file (WAV, MP3, FLAC, etc.)
        method: "google" (fast, free) or "whisper" (more accurate)
    
    Returns:
        JSON string with transcribed text
    
    Example:
        Transcribe user voice input for Spring AI chatbot
    """
    try:
        return speech_to_text_json(audio_path, method)
    except Exception as e:
        return f'{{"error": "Speech-to-text failed: {str(e)}"}}'


@mcp.tool(description="Get available TTS voices and STT languages")
def get_voices() -> str:
    """
    Get list of available text-to-speech voices and speech-to-text options
    
    Returns:
        JSON string with available languages, models, and audio formats
    """
    try:
        return get_available_voices()
    except Exception as e:
        return f'{{"error": "Failed to get voices: {str(e)}"}}'


# Communication Tools
@mcp.tool(description="Send email via Gmail - notifications, alerts, reports")
def send_email(to_email: str, subject: str, body: str, body_type: str = "plain") -> str:
    """
    Send email using Gmail SMTP
    
    Args:
        to_email: Recipient email address
        subject: Email subject line
        body: Email body content
        body_type: "plain" for plain text or "html" for HTML emails
    
    Returns:
        JSON string with send status
    
    Example:
        Send build notification, error alerts, daily reports
    """
    try:
        return send_email_json(to_email, subject, body, body_type)
    except Exception as e:
        return f'{{"error": "Email sending failed: {str(e)}"}}'


@mcp.tool(description="Send SMS via Twilio - text messages to mobile phones")
def send_sms(to_phone: str, message: str) -> str:
    """
    Send SMS text message using Twilio
    
    Args:
        to_phone: Recipient phone number in format +1234567890
        message: SMS message text (max 160 characters recommended)
    
    Returns:
        JSON string with send status and message SID
    
    Example:
        Send alerts, OTPs, notifications to mobile phones
    """
    try:
        return send_sms_json(to_phone, message)
    except Exception as e:
        return f'{{"error": "SMS sending failed: {str(e)}"}}'


@mcp.tool(description="Send WhatsApp message via Twilio - instant messaging")
def send_whatsapp(to_phone: str, message: str) -> str:
    """
    Send WhatsApp message using Twilio WhatsApp API
    
    Args:
        to_phone: Recipient WhatsApp number in format +1234567890
        message: WhatsApp message text
    
    Returns:
        JSON string with send status
    
    Note:
        Recipient must have connected their WhatsApp to Twilio sandbox first
    
    Example:
        Send notifications, updates, alerts via WhatsApp
    """
    try:
        return send_whatsapp_json(to_phone, message)
    except Exception as e:
        return f'{{"error": "WhatsApp sending failed: {str(e)}"}}'


@mcp.tool(description="Send bulk notifications - email/SMS/WhatsApp to multiple recipients")
def send_bulk(recipients_json: str, message: str, method: str = "email") -> str:
    """
    Send bulk notifications to multiple recipients
    
    Args:
        recipients_json: JSON array of recipients e.g. '["user1@example.com", "user2@example.com"]'
        message: Message to send
        method: "email", "sms", or "whatsapp"
    
    Returns:
        JSON string with bulk send results
    
    Example:
        Notify team members, send mass alerts, broadcast updates
    """
    try:
        return send_bulk_json(recipients_json, message, method)
    except Exception as e:
        return f'{{"error": "Bulk send failed: {str(e)}"}}'


@mcp.tool(description="Get communication configuration status - check Gmail, Twilio setup")
def get_comm_config() -> str:
    """
    Get current communication tools configuration status
    
    Returns:
        JSON string with Gmail and Twilio configuration status
    """
    try:
        return get_communication_config()
    except Exception as e:
        return f'{{"error": "Config check failed: {str(e)}"}}'


# System Automation Tools (JARVIS-style)
@mcp.tool(description="Open any installed application - JARVIS-style automation")
def open_app(app_name: str) -> str:
    """
    Open installed applications on your laptop
    
    Args:
        app_name: Application name (chrome, notepad, vscode, spotify, etc.)
    
    Returns:
        JSON string with execution status
    
    Examples:
        - "chrome" - Opens Google Chrome
        - "spotify" - Opens Spotify
        - "vscode" - Opens VS Code
        - "calculator" - Opens Calculator
    """
    try:
        return open_app_json(app_name)
    except Exception as e:
        return f'{{"error": "Failed to open app: {str(e)}"}}'


@mcp.tool(description="Play YouTube videos - search and open in browser")
def play_youtube(query: str, auto_play: bool = True) -> str:
    """
    Search and play YouTube videos
    
    Args:
        query: Search query or video URL
        auto_play: Automatically play video (default True)
    
    Returns:
        JSON string with YouTube status
    
    Examples:
        - "Imagine Dragons Believer" - Plays song
        - "Python tutorial" - Opens search results
    """
    try:
        return play_youtube_json(query, auto_play)
    except Exception as e:
        return f'{{"error": "Failed to play YouTube: {str(e)}"}}'


@mcp.tool(description="Play music on YouTube or Spotify - JARVIS music control")
def play_music(song_name: str, service: str = "youtube") -> str:
    """
    Play music using specified service
    
    Args:
        song_name: Song name or artist
        service: "youtube" or "spotify" (default "youtube")
    
    Returns:
        JSON string with playback status
    
    Examples:
        - "Bohemian Rhapsody" - Plays on YouTube
        - "Taylor Swift Anti-Hero", service="spotify" - Opens in Spotify
    """
    try:
        return play_music_json(song_name, service)
    except Exception as e:
        return f'{{"error": "Failed to play music: {str(e)}"}}'


@mcp.tool(description="Open any website in default browser")
def open_website(url: str) -> str:
    """
    Open website in default browser
    
    Args:
        url: Website URL (with or without https://)
    
    Returns:
        JSON string with status
    
    Examples:
        - "github.com"
        - "https://stackoverflow.com"
    """
    try:
        return open_website_json(url)
    except Exception as e:
        return f'{{"error": "Failed to open website: {str(e)}"}}'


@mcp.tool(description="Control system volume - increase, decrease, mute")
def volume_control(action: str, level: int = None) -> str:
    """
    Control laptop volume (Windows)
    
    Args:
        action: "set", "increase", "decrease", "mute", "unmute"
        level: Volume level 0-100 (required for "set")
    
    Returns:
        JSON string with volume status
    
    Examples:
        - action="increase" - Increases volume by 10%
        - action="set", level=50 - Sets volume to 50%
        - action="mute" - Mutes system
    """
    try:
        return control_volume_json(action, level)
    except Exception as e:
        return f'{{"error": "Volume control failed: {str(e)}"}}'


@mcp.tool(description="Open File Explorer at specified path")
def open_explorer(path: str = None) -> str:
    """
    Open File Explorer at specified directory
    
    Args:
        path: Directory path (optional, defaults to home)
    
    Returns:
        JSON string with status
    
    Examples:
        - path="C:\\Users" - Opens Users folder
        - path=None - Opens home directory
    """
    try:
        return open_explorer_json(path)
    except Exception as e:
        return f'{{"error": "Failed to open explorer: {str(e)}"}}'


@mcp.tool(description="Execute system commands - advanced automation")
def run_system_command(command: str, description: str = None) -> str:
    """
    Execute system command (Windows PowerShell/CMD)
    
    Args:
        command: Command to execute
        description: What the command does
    
    Returns:
        JSON string with execution result
    
    Examples:
        - "ipconfig" - Shows network info
        - "dir" - Lists directory contents
        
    Warning: Use carefully, executes actual system commands
    """
    try:
        return system_command_json(command, description)
    except Exception as e:
        return f'{{"error": "Command execution failed: {str(e)}"}}'


@mcp.tool(description="Get system information - CPU, memory, disk usage")
def system_info() -> str:
    """
    Get laptop system information
    
    Returns:
        JSON string with system details (CPU, RAM, Disk)
    """
    try:
        return get_system_info_json()
    except Exception as e:
        return f'{{"error": "Failed to get system info: {str(e)}"}}'


# AI Vision Tools
@mcp.tool(description="Capture screenshot - take picture of your screen")
def screenshot(save_path: str = None) -> str:
    """
    Capture screenshot of entire screen
    
    Args:
        save_path: Path to save screenshot (optional)
    
    Returns:
        JSON string with screenshot info
    
    Example:
        Capture screen for analysis, documentation, bug reports
    """
    try:
        return capture_screenshot_json(save_path)
    except Exception as e:
        return f'{{"error": "Screenshot failed: {str(e)}"}}'


@mcp.tool(description="Read text from screen using OCR - extract visible text")
def ocr_screen(image_path: str = None) -> str:
    """
    Extract text from screen or image using OCR
    
    Args:
        image_path: Path to image (if None, captures current screen)
    
    Returns:
        JSON string with extracted text
    
    Example:
        Read error messages, extract text from images, document scanning
    """
    try:
        return ocr_read_text_json(image_path)
    except Exception as e:
        return f'{{"error": "OCR failed: {str(e)}"}}'


@mcp.tool(description="Analyze what's on screen - AI vision analysis")
def analyze_screen(prompt: str = "Describe what you see") -> str:
    """
    Analyze current screen content
    
    Args:
        prompt: What to analyze about the screen
    
    Returns:
        JSON string with screen analysis
    
    Example:
        "What's on my screen?", "Is there an error?", "What color is dominant?"
    """
    try:
        return analyze_screenshot_json(prompt)
    except Exception as e:
        return f'{{"error": "Screen analysis failed: {str(e)}"}}'


@mcp.tool(description="Find text on screen - search for specific text")
def find_text(search_text: str) -> str:
    """
    Search for specific text on current screen
    
    Args:
        search_text: Text to search for
    
    Returns:
        JSON string with matches and positions
    
    Example:
        Find "Login" button, locate error messages, find specific words
    """
    try:
        return find_text_on_screen_json(search_text)
    except Exception as e:
        return f'{{"error": "Text search failed: {str(e)}"}}'


@mcp.tool(description="Detect UI elements on screen - find buttons, inputs, etc.")
def detect_ui() -> str:
    """
    Detect UI elements on screen (buttons, text fields, etc.)
    
    Returns:
        JSON string with detected UI elements and positions
    
    Example:
        Find clickable elements, identify UI components
    """
    try:
        return detect_ui_elements_json()
    except Exception as e:
        return f'{{"error": "UI detection failed: {str(e)}"}}'


@mcp.tool(description="Get screen colors - analyze color palette of screen")
def screen_colors() -> str:
    """
    Get dominant colors from current screen
    
    Returns:
        JSON string with color information (RGB, Hex)
    
    Example:
        Analyze color scheme, check design consistency
    """
    try:
        return get_screen_colors_json()
    except Exception as e:
        return f'{{"error": "Color analysis failed: {str(e)}"}}'


# Browser Automation Tools
@mcp.tool(description="Initialize browser - start Chrome/Firefox/Edge for automation")
def start_browser(browser_type: str = "chrome", headless: bool = False) -> str:
    """
    Initialize browser for web automation
    
    Args:
        browser_type: "chrome", "firefox", or "edge"
        headless: Run in background without window (default False)
    
    Returns:
        JSON string with initialization status
    
    Example:
        Start browser for automated testing, web scraping, form filling
    """
    try:
        return init_browser_json(browser_type, headless)
    except Exception as e:
        return f'{{"error": "Browser initialization failed: {str(e)}"}}'


@mcp.tool(description="Navigate to URL - open website in automated browser")
def browse_to(url: str, wait_seconds: int = 3) -> str:
    """
    Navigate to website URL in automated browser
    
    Args:
        url: Website URL to visit
        wait_seconds: Seconds to wait after loading (default 3)
    
    Returns:
        JSON string with navigation status and page info
    
    Example:
        Open any website for automation, testing, data extraction
    """
    try:
        return navigate_to_url_json(url, wait_seconds)
    except Exception as e:
        return f'{{"error": "Navigation failed: {str(e)}"}}'


@mcp.tool(description="Click element - click button, link, or any element")
def browser_click(selector: str, selector_type: str = "css") -> str:
    """
    Click element on web page
    
    Args:
        selector: CSS selector, XPath, or ID to find element
        selector_type: "css", "xpath", "id", "name", "class"
    
    Returns:
        JSON string with click status
    
    Example:
        Click "Login" button, submit form, navigate pages
    """
    try:
        return click_element_json(selector, selector_type)
    except Exception as e:
        return f'{{"error": "Click failed: {str(e)}"}}'


@mcp.tool(description="Fill input field - type text into forms")
def browser_fill(selector: str, text: str, selector_type: str = "css") -> str:
    """
    Fill input field with text
    
    Args:
        selector: Element selector
        text: Text to input
        selector_type: "css", "xpath", "id", "name"
    
    Returns:
        JSON string with fill status
    
    Example:
        Fill login forms, search boxes, input fields
    """
    try:
        return fill_input_json(selector, text, selector_type)
    except Exception as e:
        return f'{{"error": "Fill failed: {str(e)}"}}'


@mcp.tool(description="Extract text from page - scrape text content")
def browser_extract(selector: str = "body", selector_type: str = "css") -> str:
    """
    Extract text from web page element
    
    Args:
        selector: Element selector (default: entire page)
        selector_type: "css", "xpath", "id"
    
    Returns:
        JSON string with extracted text
    
    Example:
        Scrape article content, extract data, read page text
    """
    try:
        return extract_text_json(selector, selector_type)
    except Exception as e:
        return f'{{"error": "Text extraction failed: {str(e)}"}}'


@mcp.tool(description="Extract all links - get all URLs from page")
def browser_links() -> str:
    """
    Extract all links from current page
    
    Returns:
        JSON string with all links and their text
    
    Example:
        Collect all URLs, find navigation links, analyze site structure
    """
    try:
        return extract_links_json()
    except Exception as e:
        return f'{{"error": "Link extraction failed: {str(e)}"}}'


@mcp.tool(description="Screenshot webpage - capture current page")
def browser_screenshot(save_path: str = "browser_screenshot.png") -> str:
    """
    Take screenshot of current web page
    
    Args:
        save_path: Path to save screenshot
    
    Returns:
        JSON string with screenshot info
    
    Example:
        Document website state, visual testing, bug reports
    """
    try:
        return screenshot_page_json(save_path)
    except Exception as e:
        return f'{{"error": "Screenshot failed: {str(e)}"}}'


@mcp.tool(description="Run JavaScript - execute JavaScript code on page")
def browser_js(script: str) -> str:
    """
    Execute JavaScript code on current page
    
    Args:
        script: JavaScript code to run
    
    Returns:
        JSON string with execution result
    
    Example:
        Manipulate page elements, extract data, test functionality
    """
    try:
        return execute_javascript_json(script)
    except Exception as e:
        return f'{{"error": "JavaScript execution failed: {str(e)}"}}'


@mcp.tool(description="Get page info - current URL, title, and details")
def browser_info() -> str:
    """
    Get current page information
    
    Returns:
        JSON string with page URL, title, and metadata
    
    Example:
        Check current page, verify navigation, get page details
    """
    try:
        return get_page_info_json()
    except Exception as e:
        return f'{{"error": "Failed to get page info: {str(e)}"}}'


@mcp.tool(description="Close browser - end automation session")
def browser_close() -> str:
    """
    Close browser and end automation session
    
    Returns:
        JSON string with close status
    
    Example:
        Clean up after automation, close browser window
    """
    try:
        return close_browser_json()
    except Exception as e:
        return f'{{"error": "Failed to close browser: {str(e)}"}}'


# Calendar Integration Tools
@mcp.tool(description="Create calendar event - schedule event with time, location, attendees")
def calendar_event(
    title: str,
    start_time: str,
    end_time: str = None,
    description: str = "",
    location: str = "",
    attendees: str = None
) -> str:
    """
    Create calendar event
    
    Args:
        title: Event title
        start_time: Start time (YYYY-MM-DD HH:MM or ISO)
        end_time: End time (optional, defaults to 1 hour)
        description: Event description
        location: Event location
        attendees: Comma-separated email addresses
    
    Returns:
        JSON string with event details
    
    Example:
        Schedule meetings, create events, set appointments
    """
    try:
        return create_event_json(title, start_time, end_time, description, location, attendees)
    except Exception as e:
        return f'{{"error": "Failed to create event: {str(e)}"}}'


@mcp.tool(description="Get today's events - show today's calendar schedule")
def today_events() -> str:
    """
    Get today's calendar events
    
    Returns:
        JSON string with today's events
    
    Example:
        Check today's schedule, view meetings, see appointments
    """
    try:
        return get_today_events_json()
    except Exception as e:
        return f'{{"error": "Failed to get today events: {str(e)}"}}'


@mcp.tool(description="Get upcoming events - show future events for next N days")
def upcoming_events(days: int = 7) -> str:
    """
    Get upcoming events
    
    Args:
        days: Number of days to look ahead (default 7)
    
    Returns:
        JSON string with upcoming events
    
    Example:
        View next week's schedule, plan ahead, check availability
    """
    try:
        return get_upcoming_events_json(days)
    except Exception as e:
        return f'{{"error": "Failed to get upcoming events: {str(e)}"}}'


@mcp.tool(description="Schedule meeting - create meeting with participants")
def meeting_schedule(
    title: str,
    participants: str,
    duration_minutes: int = 60,
    preferred_time: str = None,
    description: str = ""
) -> str:
    """
    Schedule meeting with participants
    
    Args:
        title: Meeting title
        participants: Comma-separated email addresses
        duration_minutes: Meeting duration (default 60)
        preferred_time: Preferred start time (optional)
        description: Meeting description
    
    Returns:
        JSON string with meeting details
    
    Example:
        Schedule team meetings, client calls, one-on-ones
    """
    try:
        return schedule_meeting_json(title, participants, duration_minutes, preferred_time, description)
    except Exception as e:
        return f'{{"error": "Failed to schedule meeting: {str(e)}"}}'


@mcp.tool(description="Find free time slots - check availability for meetings")
def free_slots(date: str, duration_minutes: int = 60, participants: str = None) -> str:
    """
    Find free time slots for meeting
    
    Args:
        date: Date to check (YYYY-MM-DD)
        duration_minutes: Required duration (default 60)
        participants: Comma-separated emails (optional)
    
    Returns:
        JSON string with available slots
    
    Example:
        Find meeting times, check availability, schedule coordination
    """
    try:
        return find_free_slots_json(date, duration_minutes, participants)
    except Exception as e:
        return f'{{"error": "Failed to find free slots: {str(e)}"}}'


@mcp.tool(description="Cancel calendar event - remove event from calendar")
def cancel_calendar_event(event_id: str, reason: str = "") -> str:
    """
    Cancel calendar event
    
    Args:
        event_id: Event ID to cancel
        reason: Cancellation reason (optional)
    
    Returns:
        JSON string with cancellation status
    
    Example:
        Cancel meetings, remove events, reschedule
    """
    try:
        return cancel_event_json(event_id, reason)
    except Exception as e:
        return f'{{"error": "Failed to cancel event: {str(e)}"}}'


@mcp.tool(description="Get next meeting - show next upcoming meeting")
def next_meeting() -> str:
    """
    Get next upcoming meeting
    
    Returns:
        JSON string with next meeting details
    
    Example:
        Check next appointment, prepare for meeting, time management
    """
    try:
        return get_next_meeting_json()
    except Exception as e:
        return f'{{"error": "Failed to get next meeting: {str(e)}"}}'


# Task Scheduler Tools
@mcp.tool(description="Schedule task - set up one-time or recurring task")
def task_schedule(
    task_name: str,
    command: str,
    schedule_time: str,
    task_type: str = "once",
    description: str = ""
) -> str:
    """
    Schedule a task to run at specific time
    
    Args:
        task_name: Name of the task
        command: Command or action to execute
        schedule_time: When to run (YYYY-MM-DD HH:MM or ISO)
        task_type: "once", "daily", "weekly", "hourly"
        description: Task description
    
    Returns:
        JSON string with task details
    
    Example:
        Schedule backups, automate workflows, set reminders
    """
    try:
        return schedule_task_json(task_name, command, schedule_time, task_type, description)
    except Exception as e:
        return f'{{"error": "Failed to schedule task: {str(e)}"}}'


@mcp.tool(description="Schedule recurring task - set up repeating automation")
def recurring_task(
    task_name: str,
    command: str,
    interval: str,
    start_time: str = None,
    description: str = ""
) -> str:
    """
    Schedule recurring task
    
    Args:
        task_name: Name of the task
        command: Command to execute
        interval: "hourly", "daily", "weekly", "monthly"
        start_time: When to start (optional)
        description: Task description
    
    Returns:
        JSON string with task details
    
    Example:
        Daily backups, hourly checks, weekly reports
    """
    try:
        return schedule_recurring_json(task_name, command, interval, start_time, description)
    except Exception as e:
        return f'{{"error": "Failed to schedule recurring task: {str(e)}"}}'


@mcp.tool(description="List scheduled tasks - show all scheduled tasks")
def list_tasks(status: str = "all") -> str:
    """
    List all scheduled tasks
    
    Args:
        status: Filter by status ("all", "active", "scheduled", "paused")
    
    Returns:
        JSON string with task list
    
    Example:
        View all tasks, check schedules, manage automation
    """
    try:
        return list_tasks_json(status)
    except Exception as e:
        return f'{{"error": "Failed to list tasks: {str(e)}"}}'


@mcp.tool(description="Get task details - show specific task information")
def task_details(task_id: str) -> str:
    """
    Get details of specific task
    
    Args:
        task_id: Task ID to retrieve
    
    Returns:
        JSON string with task details
    
    Example:
        Check task status, view task info, monitor execution
    """
    try:
        return get_task_json(task_id)
    except Exception as e:
        return f'{{"error": "Failed to get task details: {str(e)}"}}'


@mcp.tool(description="Cancel task - remove scheduled task")
def task_cancel(task_id: str) -> str:
    """
    Cancel scheduled task
    
    Args:
        task_id: Task ID to cancel
    
    Returns:
        JSON string with cancellation status
    
    Example:
        Remove task, stop automation, clean up schedules
    """
    try:
        return cancel_task_json(task_id)
    except Exception as e:
        return f'{{"error": "Failed to cancel task: {str(e)}"}}'


@mcp.tool(description="Pause task - temporarily pause task execution")
def task_pause(task_id: str) -> str:
    """
    Pause task
    
    Args:
        task_id: Task ID to pause
    
    Returns:
        JSON string with pause status
    
    Example:
        Temporarily stop task, can resume later
    """
    try:
        return pause_task_json(task_id)
    except Exception as e:
        return f'{{"error": "Failed to pause task: {str(e)}"}}'


@mcp.tool(description="Resume task - resume paused task execution")
def task_resume(task_id: str) -> str:
    """
    Resume paused task
    
    Args:
        task_id: Task ID to resume
    
    Returns:
        JSON string with resume status
    
    Example:
        Continue paused task, restart automation
    """
    try:
        return resume_task_json(task_id)
    except Exception as e:
        return f'{{"error": "Failed to resume task: {str(e)}"}}'


@mcp.tool(description="Create reminder - set reminder notification")
def reminder(reminder_text: str, remind_at: str, repeat: bool = False) -> str:
    """
    Create reminder
    
    Args:
        reminder_text: Reminder message
        remind_at: When to remind (YYYY-MM-DD HH:MM or ISO)
        repeat: Whether to repeat daily
    
    Returns:
        JSON string with reminder details
    
    Example:
        Set reminders, schedule notifications, time management
    """
    try:
        return create_reminder_json(reminder_text, remind_at, repeat)
    except Exception as e:
        return f'{{"error": "Failed to create reminder: {str(e)}"}}'


@mcp.tool(description="Get next tasks - show upcoming scheduled tasks")
def next_tasks(count: int = 5) -> str:
    """
    Get next N tasks to execute
    
    Args:
        count: Number of tasks to return (default 5)
    
    Returns:
        JSON string with upcoming tasks
    
    Example:
        View upcoming tasks, check schedule, plan ahead
    """
    try:
        return get_next_tasks_json(count)
    except Exception as e:
        return f'{{"error": "Failed to get next tasks: {str(e)}"}}'


# Window Management Tools
@mcp.tool(description="List windows - show all open windows")
def windows_list() -> str:
    """
    List all open windows
    
    Returns:
        JSON string with list of windows
    
    Example:
        View all open applications and windows
    """
    try:
        return list_windows_json()
    except Exception as e:
        return f'{{"error": "Failed to list windows: {str(e)}"}}'


@mcp.tool(description="Focus window - bring window to front")
def window_focus(window_title: str) -> str:
    """
    Focus/activate specific window
    
    Args:
        window_title: Title or partial title of window
    
    Returns:
        JSON string with focus status
    
    Example:
        Bring specific application to front
    """
    try:
        return focus_window_json(window_title)
    except Exception as e:
        return f'{{"error": "Failed to focus window: {str(e)}"}}'


@mcp.tool(description="Minimize window - minimize specific window")
def window_minimize(window_title: str) -> str:
    """
    Minimize specific window
    
    Args:
        window_title: Title of window
    
    Returns:
        JSON string with minimize status
    """
    try:
        return minimize_window_json(window_title)
    except Exception as e:
        return f'{{"error": "Failed to minimize window: {str(e)}"}}'


@mcp.tool(description="Maximize window - maximize specific window")
def window_maximize(window_title: str) -> str:
    """
    Maximize specific window
    
    Args:
        window_title: Title of window
    
    Returns:
        JSON string with maximize status
    """
    try:
        return maximize_window_json(window_title)
    except Exception as e:
        return f'{{"error": "Failed to maximize window: {str(e)}"}}'


@mcp.tool(description="Close window - close specific window")
def window_close(window_title: str) -> str:
    """
    Close specific window
    
    Args:
        window_title: Title of window
    
    Returns:
        JSON string with close status
    """
    try:
        return close_window_json(window_title)
    except Exception as e:
        return f'{{"error": "Failed to close window: {str(e)}"}}'


@mcp.tool(description="Arrange windows - arrange windows in layouts")
def windows_arrange(layout: str = "side_by_side") -> str:
    """
    Arrange windows in preset layouts
    
    Args:
        layout: "side_by_side", "cascade", "tile", "minimize_all"
    
    Returns:
        JSON string with arrangement status
    """
    try:
        return arrange_windows_json(layout)
    except Exception as e:
        return f'{{"error": "Failed to arrange windows: {str(e)}"}}'


@mcp.tool(description="Active window - get currently active window")
def window_active() -> str:
    """
    Get currently active/focused window
    
    Returns:
        JSON string with active window info
    """
    try:
        return get_active_window_json()
    except Exception as e:
        return f'{{"error": "Failed to get active window: {str(e)}"}}'


# Keyboard & Mouse Automation Tools
@mcp.tool(description="Type text - automatically type text")
def auto_type(text: str, interval: float = 0.05) -> str:
    """
    Type text automatically
    
    Args:
        text: Text to type
        interval: Delay between keystrokes (seconds)
    
    Returns:
        JSON string with typing status
    """
    try:
        return type_text_json(text, interval)
    except Exception as e:
        return f'{{"error": "Failed to type text: {str(e)}"}}'


@mcp.tool(description="Press key - press keyboard keys")
def key_press(key: str, presses: int = 1) -> str:
    """
    Press keyboard key(s)
    
    Args:
        key: Key to press (e.g., 'enter', 'tab', 'esc')
        presses: Number of times to press
    
    Returns:
        JSON string with key press status
    """
    try:
        return press_key_json(key, presses)
    except Exception as e:
        return f'{{"error": "Failed to press key: {str(e)}"}}'


@mcp.tool(description="Keyboard shortcut - execute keyboard shortcuts")
def shortcut(keys: str) -> str:
    """
    Execute keyboard shortcut
    
    Args:
        keys: Shortcut keys (e.g., 'ctrl+c', 'alt+tab')
    
    Returns:
        JSON string with shortcut execution status
    """
    try:
        return keyboard_shortcut_json(keys)
    except Exception as e:
        return f'{{"error": "Failed to execute shortcut: {str(e)}"}}'


@mcp.tool(description="Mouse click - click mouse button")
def click(x: int = None, y: int = None, button: str = "left", clicks: int = 1) -> str:
    """
    Click mouse at position
    
    Args:
        x: X coordinate (None for current position)
        y: Y coordinate
        button: 'left', 'right', 'middle'
        clicks: Number of clicks (2 for double-click)
    
    Returns:
        JSON string with click status
    """
    try:
        return mouse_click_json(x, y, button, clicks)
    except Exception as e:
        return f'{{"error": "Failed to click: {str(e)}"}}'


@mcp.tool(description="Mouse move - move mouse to position")
def mouse_to(x: int, y: int, duration: float = 0.5) -> str:
    """
    Move mouse to position
    
    Args:
        x: X coordinate
        y: Y coordinate
        duration: Movement duration (seconds)
    
    Returns:
        JSON string with move status
    """
    try:
        return mouse_move_json(x, y, duration)
    except Exception as e:
        return f'{{"error": "Failed to move mouse: {str(e)}"}}'


@mcp.tool(description="Mouse position - get current mouse position")
def mouse_pos() -> str:
    """
    Get current mouse position
    
    Returns:
        JSON string with mouse coordinates
    """
    try:
        return get_mouse_position_json()
    except Exception as e:
        return f'{{"error": "Failed to get mouse position: {str(e)}"}}'


@mcp.tool(description="Scroll - scroll mouse wheel")
def mouse_scroll(amount: int, direction: str = "down") -> str:
    """
    Scroll mouse wheel
    
    Args:
        amount: Scroll amount
        direction: 'up' or 'down'
    
    Returns:
        JSON string with scroll status
    """
    try:
        return scroll_json(amount, direction)
    except Exception as e:
        return f'{{"error": "Failed to scroll: {str(e)}"}}'


@mcp.tool(description="Drag mouse - drag from start to end position")
def mouse_drag(start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 0.5) -> str:
    """
    Drag mouse from start to end
    
    Args:
        start_x: Start X
        start_y: Start Y
        end_x: End X
        end_y: End Y
        duration: Drag duration (seconds)
    
    Returns:
        JSON string with drag status
    """
    try:
        return drag_mouse_json(start_x, start_y, end_x, end_y, duration)
    except Exception as e:
        return f'{{"error": "Failed to drag: {str(e)}"}}'


# Clipboard Manager Tools
@mcp.tool(description="Get clipboard - get current clipboard content")
def clip_get() -> str:
    """
    Get current clipboard content
    
    Returns:
        JSON string with clipboard content
    """
    try:
        return get_clipboard_json()
    except Exception as e:
        return f'{{"error": "Failed to get clipboard: {str(e)}"}}'


@mcp.tool(description="Set clipboard - copy text to clipboard")
def clip_set(text: str) -> str:
    """
    Set clipboard content
    
    Args:
        text: Text to copy
    
    Returns:
        JSON string with set status
    """
    try:
        return set_clipboard_json(text)
    except Exception as e:
        return f'{{"error": "Failed to set clipboard: {str(e)}"}}'


@mcp.tool(description="Clipboard history - view clipboard history")
def clip_history(limit: int = 10) -> str:
    """
    Get clipboard history
    
    Args:
        limit: Number of items to return
    
    Returns:
        JSON string with clipboard history
    """
    try:
        return clipboard_history_json(limit)
    except Exception as e:
        return f'{{"error": "Failed to get clipboard history: {str(e)}"}}'


@mcp.tool(description="Paste from history - paste specific clipboard item")
def clip_paste(index: int) -> str:
    """
    Paste item from clipboard history
    
    Args:
        index: Index in history (0 = most recent)
    
    Returns:
        JSON string with paste status
    """
    try:
        return paste_from_history_json(index)
    except Exception as e:
        return f'{{"error": "Failed to paste from history: {str(e)}"}}'


@mcp.tool(description="Search clipboard - search clipboard history")
def clip_search(query: str, limit: int = 10) -> str:
    """
    Search clipboard history
    
    Args:
        query: Search query
        limit: Maximum results
    
    Returns:
        JSON string with search results
    """
    try:
        return search_clipboard_json(query, limit)
    except Exception as e:
        return f'{{"error": "Failed to search clipboard: {str(e)}"}}'


@mcp.tool(description="Clear clipboard - clear clipboard content")
def clip_clear() -> str:
    """
    Clear clipboard content
    
    Returns:
        JSON string with clear status
    """
    try:
        return clear_clipboard_json()
    except Exception as e:
        return f'{{"error": "Failed to clear clipboard: {str(e)}"}}'


@mcp.tool(description="Clear clipboard history - clear all history")
def clip_clear_history() -> str:
    """
    Clear clipboard history
    
    Returns:
        JSON string with clear status
    """
    try:
        return clear_history_json()
    except Exception as e:
        return f'{{"error": "Failed to clear history: {str(e)}"}}'


@mcp.tool(description="Clipboard info - get clipboard system info")
def clip_info() -> str:
    """
    Get clipboard system information
    
    Returns:
        JSON string with clipboard info
    """
    try:
        return get_clipboard_info_json()
    except Exception as e:
        return f'{{"error": "Failed to get clipboard info: {str(e)}"}}'


# Smart Home Tools
@mcp.tool(description="Control smart lights - turn on/off, dim, change color")
def smart_light(device_name: str, action: str, brightness: int = None, color: str = None) -> str:
    """
    Control smart lights (Philips Hue, LIFX, etc.)
    
    Args:
        device_name: Name of light or room
        action: "on", "off", "toggle", "dim", "brighten"
        brightness: Brightness level 0-100
        color: Color name or hex code
    
    Returns:
        JSON string with control status
    """
    try:
        return control_lights_json(device_name, action, brightness, color)
    except Exception as e:
        return f'{{"error": "Failed to control light: {str(e)}"}}'


@mcp.tool(description="Control smart plug - turn on/off devices")
def smart_plug(device_name: str, action: str) -> str:
    """
    Control smart plugs/switches
    
    Args:
        device_name: Name of plug or device
        action: "on", "off", "toggle"
    
    Returns:
        JSON string with control status
    """
    try:
        return control_plug_json(device_name, action)
    except Exception as e:
        return f'{{"error": "Failed to control plug: {str(e)}"}}'


@mcp.tool(description="Control thermostat - set temperature and mode")
def thermostat(action: str, temperature: float = None, mode: str = None) -> str:
    """
    Control smart thermostat
    
    Args:
        action: "set_temp", "get_temp", "set_mode"
        temperature: Target temperature in Fahrenheit
        mode: "heat", "cool", "auto", "off"
    
    Returns:
        JSON string with thermostat status
    """
    try:
        return control_thermostat_json(action, temperature, mode)
    except Exception as e:
        return f'{{"error": "Failed to control thermostat: {str(e)}"}}'


@mcp.tool(description="Control security camera - view, record, snapshot")
def camera(camera_name: str, action: str) -> str:
    """
    Control security cameras
    
    Args:
        camera_name: Name of camera
        action: "view", "record", "stop", "snapshot"
    
    Returns:
        JSON string with camera status
    """
    try:
        return control_camera_json(camera_name, action)
    except Exception as e:
        return f'{{"error": "Failed to control camera: {str(e)}"}}'


@mcp.tool(description="List smart home devices - show all connected devices")
def smart_devices() -> str:
    """
    List all smart home devices
    
    Returns:
        JSON string with list of devices
    """
    try:
        return list_devices_json()
    except Exception as e:
        return f'{{"error": "Failed to list devices: {str(e)}"}}'


@mcp.tool(description="Create smart home scene - execute multiple actions")
def home_scene(scene_name: str, actions: str) -> str:
    """
    Create/execute smart home scene
    
    Args:
        scene_name: Name of scene
        actions: JSON string of actions
    
    Returns:
        JSON string with scene execution status
    """
    try:
        return create_scene_json(scene_name, actions)
    except Exception as e:
        return f'{{"error": "Failed to execute scene: {str(e)}"}}'


@mcp.tool(description="Get device status - check device state and info")
def device_status(device_name: str) -> str:
    """
    Get status of specific smart home device
    
    Args:
        device_name: Name of device
    
    Returns:
        JSON string with device status
    """
    try:
        return get_device_status_json(device_name)
    except Exception as e:
        return f'{{"error": "Failed to get device status: {str(e)}"}}'


# Code Executor Tools
@mcp.tool(description="Execute Python code - run Python scripts dynamically")
def run_python(code: str, timeout: int = 5) -> str:
    """
    Execute Python code
    
    Args:
        code: Python code to execute
        timeout: Execution timeout in seconds
    
    Returns:
        JSON string with execution result
    """
    try:
        return execute_python_json(code, timeout)
    except Exception as e:
        return f'{{"error": "Failed to execute Python: {str(e)}"}}'


@mcp.tool(description="Execute JavaScript - run JavaScript/Node.js code")
def run_javascript(code: str, timeout: int = 5) -> str:
    """
    Execute JavaScript code using Node.js
    
    Args:
        code: JavaScript code to execute
        timeout: Execution timeout in seconds
    
    Returns:
        JSON string with execution result
    """
    try:
        return execute_javascript_json(code, timeout)
    except Exception as e:
        return f'{{"error": "Failed to execute JavaScript: {str(e)}"}}'


@mcp.tool(description="Execute Java code - compile and run Java")
def run_java(code: str, timeout: int = 10) -> str:
    """
    Execute Java code
    
    Args:
        code: Java code to execute (with main method)
        timeout: Execution timeout in seconds
    
    Returns:
        JSON string with execution result
    """
    try:
        return execute_java_json(code, timeout)
    except Exception as e:
        return f'{{"error": "Failed to execute Java: {str(e)}"}}'


@mcp.tool(description="Execute code - run code in any supported language")
def run_code(code: str, language: str, timeout: int = 5) -> str:
    """
    Execute code in specified language
    
    Args:
        code: Code to execute
        language: "python", "javascript", "java"
        timeout: Execution timeout in seconds
    
    Returns:
        JSON string with execution result
    """
    try:
        return execute_code_json(code, language, timeout)
    except Exception as e:
        return f'{{"error": "Failed to execute code: {str(e)}"}}'


@mcp.tool(description="Validate code syntax - check code without executing")
def validate_syntax(code: str, language: str) -> str:
    """
    Validate code syntax without executing
    
    Args:
        code: Code to validate
        language: Programming language
    
    Returns:
        JSON string with validation result
    """
    try:
        return validate_code_json(code, language)
    except Exception as e:
        return f'{{"error": "Failed to validate code: {str(e)}"}}'


# Health check tool
@mcp.tool(description="Health check - server status and available tools count")
def health() -> str:
    """Health check for Multi-Tool MCP server - returns status and available tools count"""
    return json.dumps({
        "status": "healthy",
        "server": "JARVIS AI Multi-Tool MCP Server (Search, Weather, DateTime, Web, Speech, Communication, Automation, Vision, Browser, Calendar, Scheduler, Windows, Input, Clipboard, SmartHome, CodeExec)",
        "tools_available": 98,
        "capabilities": [
            "google_search", "quick_search", "detailed_search",
            "weather_current", "weather_simple", "weather_forecast",
            "datetime_now", "datetime_simple", "timezone_convert", "date_diff", "add_time",
            "web_fetch", "fetch_text", "fetch_multiple",
            "text_to_speech", "speech_to_text", "get_voices",
            "send_email", "send_sms", "send_whatsapp", "send_bulk", "get_comm_config",
            "open_app", "play_youtube", "play_music", "open_website", "volume_control", 
            "open_explorer", "run_system_command", "system_info",
            "screenshot", "ocr_screen", "analyze_screen", "find_text", "detect_ui", "screen_colors",
            "start_browser", "browse_to", "browser_click", "browser_fill", "browser_extract",
            "browser_links", "browser_screenshot", "browser_js", "browser_info", "browser_close",
            "calendar_event", "today_events", "upcoming_events", "meeting_schedule", "free_slots",
            "cancel_calendar_event", "next_meeting",
            "task_schedule", "recurring_task", "list_tasks", "task_details", "task_cancel",
            "task_pause", "task_resume", "reminder", "next_tasks",
            "windows_list", "window_focus", "window_minimize", "window_maximize", "window_close",
            "windows_arrange", "window_active",
            "auto_type", "key_press", "shortcut", "click", "mouse_to", "mouse_pos",
            "mouse_scroll", "mouse_drag",
            "clip_get", "clip_set", "clip_history", "clip_paste", "clip_search",
            "clip_clear", "clip_clear_history", "clip_info",
            "smart_light", "smart_plug", "thermostat", "camera", "smart_devices",
            "home_scene", "device_status",
            "run_python", "run_javascript", "run_java", "run_code", "validate_syntax",
            "health_check"
        ]
    }, indent=2)

# Run server over STDIO with error handling
if __name__ == "__main__":
    try:
        # Don't print anything to stdout - it interferes with MCP JSON protocol
        mcp.run(transport="stdio")
    except Exception as e:
        # Print errors to stderr, not stdout
        import sys
        print(f"MCP server failed: {str(e)}", file=sys.stderr)
        exit(1)

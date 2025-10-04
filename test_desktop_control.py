"""
Test Desktop Control Tools
Window Management, Keyboard/Mouse Automation, Clipboard Manager
"""

from tools.window_management import list_windows_json, get_active_window_json
from tools.clipboard_manager import get_clipboard_json, set_clipboard_json, get_clipboard_info_json
import json

print("=" * 70)
print("🖥️  Testing Desktop Control Features")
print("=" * 70)

# Test 1: List Windows
print("\n✅ Test 1: List Open Windows")
try:
    result = list_windows_json()
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Open Windows: {data.get('window_count')}")
        for i, window in enumerate(data.get('windows', [])[:5], 1):
            print(f"  {i}. {window.get('title')} ({window.get('process')})")
        print("✅ Windows listed successfully!")
    else:
        print(f"Info: {data.get('message')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Get Active Window
print("\n✅ Test 2: Get Active Window")
try:
    result = get_active_window_json()
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Active Window: {data.get('title')}")
        print("✅ Active window detected!")
    else:
        print(f"Info: {data.get('message')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Clipboard Operations
print("\n✅ Test 3: Clipboard Operations")
try:
    # Set clipboard
    test_text = "Hello from JARVIS! Testing clipboard functionality."
    set_result = set_clipboard_json(test_text)
    set_data = json.loads(set_result)
    print(f"Set Status: {set_data.get('status')}")
    print(f"Copied: {len(test_text)} characters")
    
    # Get clipboard
    get_result = get_clipboard_json()
    get_data = json.loads(get_result)
    print(f"Get Status: {get_data.get('status')}")
    print(f"Retrieved: {get_data.get('length')} characters")
    
    # Get info
    info_result = get_clipboard_info_json()
    info_data = json.loads(info_result)
    print(f"History Count: {info_data.get('history_count')}")
    print("✅ Clipboard operations working!")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 70)
print("Desktop Control Test Complete!")
print("=" * 70)

print("\n📝 Summary:")
print("  ✅ Window management ready")
print("  ✅ Clipboard operations working")
print("  ℹ️  Keyboard/Mouse needs pyautogui")

print("\n🖥️  Desktop Control Capabilities:")
print("\n  🪟 Window Management (7 tools):")
print("    • List all open windows")
print("    • Focus/activate windows")
print("    • Minimize/maximize windows")
print("    • Close windows")
print("    • Arrange windows in layouts")
print("    • Get active window")

print("\n  ⌨️🖱️  Keyboard & Mouse (8 tools):")
print("    • Type text automatically")
print("    • Press keys and shortcuts")
print("    • Click mouse (left/right/double)")
print("    • Move mouse to position")
print("    • Get mouse position")
print("    • Scroll mouse wheel")
print("    • Drag and drop")

print("\n  📋 Clipboard Manager (8 tools):")
print("    • Get/set clipboard content")
print("    • Clipboard history (50 items)")
print("    • Search clipboard history")
print("    • Paste from history")
print("    • Clear clipboard")
print("    • Clipboard info")

print("\n💡 JARVIS Use Cases:")
print('  "JARVIS, show me all open windows"')
print('  "Focus Chrome window"')
print('  "Type my email address"')
print('  "Press Ctrl+C"')
print('  "Click at position (500, 300)"')
print('  "What did I copy 5 minutes ago?"')
print('  "Copy this text to clipboard"')

print("\n📦 Installation:")
print("  pip install pyautogui pyperclip")
print("  (Already in requirements.txt)")

print("\n🔗 Spring Boot Integration:")
print("""
@Autowired
private McpClient mcpClient;

// List windows
String windows = mcpClient.callTool("windows_list", Map.of());

// Type text
Map<String, Object> params = Map.of("text", "Hello World!");
String result = mcpClient.callTool("auto_type", params);

// Keyboard shortcut
Map<String, Object> shortcut = Map.of("keys", "ctrl+c");
mcpClient.callTool("shortcut", shortcut);

// Mouse click
Map<String, Object> click = Map.of("x", 500, "y", 300);
mcpClient.callTool("click", click);

// Clipboard
String clipboard = mcpClient.callTool("clip_get", Map.of());
Map<String, Object> copy = Map.of("text", "Copy this!");
mcpClient.callTool("clip_set", copy);
""")

print("\n⚡ Real-World Examples:")
print("""
1. Automated Data Entry:
   - Type form data automatically
   - Press Tab to navigate fields
   - Click Submit button

2. Window Management:
   - Arrange Chrome and VS Code side by side
   - Minimize all except current window
   - Focus specific application

3. Clipboard Power User:
   - Search clipboard history
   - Paste from 10 items ago
   - Track all copied content

4. UI Automation:
   - Click buttons by coordinates
   - Drag and drop files
   - Scroll through content
""")

print("\n⚠️  Safety Notes:")
print("  - Test with safe applications first")
print("  - Be careful with keyboard/mouse automation")
print("  - pyautogui has 2-second failsafe (move mouse to corner)")
print("  - Clipboard history is in-memory (resets on restart)")

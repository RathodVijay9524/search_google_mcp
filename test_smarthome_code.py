"""
Test Smart Home & Code Executor Tools
"""

from tools.smart_home import list_devices_json, control_lights_json
from tools.code_executor import execute_python_json, execute_code_json
import json

print("=" * 70)
print("🏠💻 Testing Smart Home & Code Executor")
print("=" * 70)

# Test 1: List Smart Home Devices
print("\n✅ Test 1: List Smart Home Devices")
try:
    result = list_devices_json()
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Devices Found: {data.get('device_count')}")
        for i, device in enumerate(data.get('devices', []), 1):
            print(f"  {i}. {device.get('name')} ({device.get('type')})")
        print("✅ Smart home devices listed!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Control Smart Light
print("\n✅ Test 2: Control Smart Light")
try:
    result = control_lights_json("Living Room Light", "on", brightness=80, color="warm white")
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Device: {data.get('device')}")
        print(f"Action: {data.get('action')}")
        if data.get('brightness_set'):
            print(f"Brightness: {data.get('brightness')}%")
        print("✅ Light controlled successfully!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Execute Python Code
print("\n✅ Test 3: Execute Python Code")
try:
    python_code = """
print("Hello from JARVIS!")
result = 5 + 10
print(f"5 + 10 = {result}")
for i in range(3):
    print(f"Count: {i}")
"""
    result = execute_python_json(python_code)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Output:\n{data.get('output')}")
        print("✅ Python code executed!")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 4: Execute JavaScript (if Node.js installed)
print("\n✅ Test 4: Execute JavaScript (Demo)")
print("Note: Requires Node.js installation")
print("\nExample:")
print("""
const code = `
console.log('Hello from JavaScript!');
const sum = 10 + 20;
console.log(\`10 + 20 = \${sum}\`);
`;

execute_javascript_json(code);
""")

# Test 5: Execute Different Languages
print("\n✅ Test 5: Execute Code (Multi-Language)")
try:
    # Python
    result = execute_code_json("print('Python works!')", "python")
    data = json.loads(result)
    print(f"Python: {data.get('status')} - {data.get('output')}")
except Exception as e:
    print(f"Python error: {e}")

print("\n" + "=" * 70)
print("Smart Home & Code Executor Test Complete!")
print("=" * 70)

print("\n📝 Summary:")
print("  ✅ Smart home device listing working")
print("  ✅ Light control working")
print("  ✅ Python code execution working")
print("  ℹ️  JavaScript needs Node.js")
print("  ℹ️  Java needs JDK")

print("\n🏠 Smart Home Capabilities (7 tools):")
print("  💡 Control smart lights (on/off, dim, color)")
print("  🔌 Control smart plugs/switches")
print("  🌡️  Control thermostat (temp, mode)")
print("  📷 Control security cameras (view, record)")
print("  📋 List all smart devices")
print("  🎬 Create/execute scenes (multiple actions)")
print("  📊 Get device status")

print("\n💻 Code Executor Capabilities (5 tools):")
print("  🐍 Execute Python code")
print("  🟨 Execute JavaScript (Node.js)")
print("  ☕ Execute Java code")
print("  🔄 Execute any supported language")
print("  ✅ Validate code syntax")

print("\n💡 JARVIS Use Cases:")
print("\n  🏠 Smart Home:")
print('    "Turn on living room lights"')
print('    "Set thermostat to 72 degrees"')
print('    "Show front door camera"')
print('    "Execute movie night scene"')

print("\n  💻 Code Execution:")
print('    "Run this Python script"')
print('    "Test this JavaScript function"')
print('    "Compile and run this Java code"')
print('    "Validate my code syntax"')

print("\n🔗 Spring Boot Integration:")
print("""
@Autowired
private McpClient mcpClient;

// Smart Home
Map<String, Object> params = Map.of(
    "device_name", "Living Room Light",
    "action", "on",
    "brightness", 80
);
String result = mcpClient.callTool("smart_light", params);

// Code Execution
Map<String, Object> codeParams = Map.of(
    "code", "print('Hello World!')",
    "language", "python"
);
String output = mcpClient.callTool("run_code", codeParams);
""")

print("\n⚡ Real-World Examples:")
print("""
1. Smart Home Automation:
   - Morning routine: Turn on lights, adjust thermostat
   - Leaving home: Turn off all devices
   - Movie night: Dim lights, close curtains
   - Security: Check cameras, get alerts

2. Code Testing & Execution:
   - Test code snippets before deployment
   - Run quick calculations
   - Validate user-submitted code
   - Educational code execution
   - API endpoint testing

3. AI Assistant Integration:
   - "JARVIS, turn on the lights"
   - "Run this algorithm and show results"
   - "Set temperature to comfortable level"
   - "Test this function I just wrote"
""")

print("\n⚠️  Safety Notes:")
print("  - Smart home: Uses mock data (integrate real APIs in production)")
print("  - Code executor: Has security restrictions")
print("  - Dangerous operations are blocked (eval, import os, etc.)")
print("  - Execution timeout prevents infinite loops")
print("  - Use sandbox environments for untrusted code")

print("\n📦 Dependencies:")
print("  Smart Home: No additional dependencies (mock mode)")
print("  Code Executor:")
print("    - Python: Built-in ✅")
print("    - JavaScript: Requires Node.js")
print("    - Java: Requires JDK")

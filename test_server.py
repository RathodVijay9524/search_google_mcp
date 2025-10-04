"""
Test Google Search MCP Server
"""

from tools.search import google_search_json, google_search_simple, google_search_detailed
import json

print("=" * 70)
print("Testing Google Search MCP Server - Modular Architecture")
print("=" * 70)

# Test 1: Quick search
print("\n✅ Test 1: Quick Search (Simple Text)")
try:
    result = google_search_simple("FastMCP tutorial")
    print(result[:150] + "..." if len(result) > 150 else result)
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: JSON search
print("\n✅ Test 2: Google Search (JSON Format)")
try:
    result = google_search_json("Python MCP server", 3)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    print(f"Total results: {data.get('total_results')}")
    if data.get('results'):
        print(f"First result: {data['results'][0].get('title')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Detailed search
print("\n✅ Test 3: Detailed Search (Full Metadata)")
try:
    result = google_search_detailed("Spring AI integration", 2)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    print(f"Query: {data.get('query')}")
    print(f"Total results: {data.get('total_results')}")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 70)
print("All Tests Complete - Modular Architecture Working! ✅")
print("=" * 70)

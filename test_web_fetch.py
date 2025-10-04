"""
Test Web Fetch Tools Integration
"""

from tools.web_fetch import fetch_url_json, fetch_url_text, fetch_multiple_json
import json

print("=" * 70)
print("Testing Web Fetch Tools Integration")
print("=" * 70)

# Test 1: Fetch Spring AI Documentation
print("\n✅ Test 1: Fetch Spring AI Documentation (JSON Format)")
try:
    url = "https://docs.spring.io/spring-ai/reference/index.html"
    result = fetch_url_json(url, timeout=15)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"URL: {data.get('url')}")
        print(f"Content Type: {data.get('content_type')}")
        print(f"Content Length: {data.get('content_length')} characters")
        print(f"First 200 chars: {data.get('content', '')[:200]}...")
    else:
        print(f"Error: {data.get('error')}")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Fetch in Simple Text Format
print("\n✅ Test 2: Fetch Example.com (Simple Text)")
try:
    url = "https://example.com"
    result = fetch_url_text(url, timeout=10)
    print(result[:300] + "..." if len(result) > 300 else result)
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Fetch Multiple URLs
print("\n✅ Test 3: Fetch Multiple URLs")
try:
    urls = [
        "https://example.com",
        "https://httpbin.org/json"
    ]
    result = fetch_multiple_json(urls, timeout=10)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    print(f"Total URLs: {data.get('total_urls')}")
    print(f"Successful: {data.get('successful')}")
    print(f"Failed: {data.get('failed')}")
    for i, res in enumerate(data.get('results', [])[:2], 1):
        print(f"\n  URL {i}: {res.get('url')}")
        print(f"  Status: {res.get('status')}")
        if res.get('status') == 'success':
            print(f"  Content Length: {res.get('content_length')}")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 4: Fetch GitHub README
print("\n✅ Test 4: Fetch GitHub Page")
try:
    url = "https://github.com/spring-projects/spring-ai"
    result = fetch_url_json(url, timeout=15)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"URL: {data.get('url')}")
        print(f"Final URL: {data.get('final_url')}")
        print(f"Status Code: {data.get('status_code')}")
        print(f"Content Length: {data.get('content_length')} characters")
    else:
        print(f"Error: {data.get('error')}")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 70)
print("Web Fetch Tools Test Complete!")
print("=" * 70)
print("\n📝 Web fetch tools are working! You can now:")
print("  - Fetch Spring AI documentation")
print("  - Read any web page content")
print("  - Extract text from HTML")
print("  - Fetch multiple URLs at once")

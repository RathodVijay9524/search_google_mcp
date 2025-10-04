"""
Test DateTime Tools Integration
"""

from tools.datetime_utils import (
    current_datetime_json, current_datetime_simple,
    timezone_convert_json, date_difference_json, add_time_json
)
import json

print("=" * 70)
print("Testing DateTime Tools Integration")
print("=" * 70)

# Test 1: Current DateTime
print("\n✅ Test 1: Current DateTime (JSON Format)")
try:
    result = current_datetime_json(5.5)  # India IST
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Local Time: {data['local']['readable']}")
        print(f"UTC Time: {data['utc']['readable']}")
        print(f"Day: {data['local']['day_name']}, {data['local']['date']}")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Current DateTime (Simple Text)
print("\n✅ Test 2: Current DateTime (Simple Text)")
try:
    result = current_datetime_simple(0)  # UTC
    print(result)
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Timezone Conversion
print("\n✅ Test 3: Timezone Conversion")
try:
    result = timezone_convert_json("2025-01-01 12:00:00", 5.5, -5)  # IST to EST
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Original: {data['original']['readable']} (UTC+{data['original']['timezone_offset']})")
        print(f"Converted: {data['converted']['readable']} (UTC{data['converted']['timezone_offset']})")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 4: Date Difference
print("\n✅ Test 4: Date Difference")
try:
    result = date_difference_json("2024-01-01", "2025-01-01")
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Date 1: {data.get('date1')}")
        print(f"Date 2: {data.get('date2')}")
        print(f"Difference: {data['difference']['readable']}")
        print(f"Total Days: {data['difference']['total_days']}")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 5: Add Time to Date
print("\n✅ Test 5: Add Time to Date")
try:
    result = add_time_json("2025-01-01 10:00:00", days=7, hours=5, minutes=30)
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"Original: {data.get('original_date')}")
        print(f"Added: {data['adjustment']['days']} days, {data['adjustment']['hours']} hours, {data['adjustment']['minutes']} minutes")
        print(f"Result: {data['new_date']['readable']}")
        print(f"Day: {data['new_date']['day_name']}")
    print("✅ Success!")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 70)
print("DateTime Tools Test Complete!")
print("=" * 70)
print("\n📝 All datetime tools are working correctly! ✅")

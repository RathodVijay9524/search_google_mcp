"""
Test Weather API Integration
"""

from tools.weather import current_weather_json, current_weather_simple, weather_forecast_json
import json

print("=" * 70)
print("Testing Weather API Integration")
print("=" * 70)

# Note: You need to set OPENWEATHER_API_KEY environment variable
# Get your free API key at: https://openweathermap.org/api

# Test 1: Current weather (JSON format)
print("\n✅ Test 1: Current Weather (JSON Format)")
try:
    result = current_weather_json("London", "metric")
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"City: {data.get('city')}, {data.get('country')}")
        print(f"Temperature: {data['temperature']['current']}{data['temperature']['unit']}")
        print(f"Weather: {data['weather']['description']}")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 2: Current weather (Simple text format)
print("\n✅ Test 2: Current Weather (Simple Text)")
try:
    result = current_weather_simple("New York", "imperial")
    print(result)
except Exception as e:
    print(f"❌ Failed: {e}")

# Test 3: Weather forecast
print("\n✅ Test 3: Weather Forecast (5 days)")
try:
    result = weather_forecast_json("Tokyo", 3, "metric")
    data = json.loads(result)
    print(f"Status: {data.get('status')}")
    if data.get('status') == 'success':
        print(f"City: {data.get('city')}, {data.get('country')}")
        print(f"Total forecasts: {data.get('total_forecasts')}")
        if data.get('forecasts'):
            print(f"First forecast: {data['forecasts'][0].get('date')} - {data['forecasts'][0].get('temperature')}°C")
    else:
        print(f"Error: {data.get('error')}")
except Exception as e:
    print(f"❌ Failed: {e}")

print("\n" + "=" * 70)
print("Weather API Test Complete!")
print("=" * 70)
print("\n⚠️  Note: To use weather features, set OPENWEATHER_API_KEY environment variable")
print("Get your free API key at: https://openweathermap.org/api")

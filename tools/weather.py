"""
Weather API Tool Module
Provides weather information through OpenWeatherMap API
"""

import json
import os
import requests
from typing import Dict, Any

# OpenWeatherMap API Key (can be set via environment variable)
# Free API key - sign up at https://openweathermap.org/api
WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "your_api_key_here")
WEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_current_weather(city: str, units: str = "metric") -> Dict[str, Any]:
    """
    Get current weather for a city using OpenWeatherMap API
    
    Args:
        city: City name (e.g., "London", "New York")
        units: Temperature units - "metric" (Celsius), "imperial" (Fahrenheit), or "standard" (Kelvin)
    
    Returns:
        Dictionary with weather data
    """
    try:
        url = f"{WEATHER_BASE_URL}/weather"
        params = {
            "q": city,
            "appid": WEATHER_API_KEY,
            "units": units
        }
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 401:
            return {
                "status": "error",
                "error": "Invalid API key. Please set OPENWEATHER_API_KEY environment variable.",
                "message": "Get your free API key at https://openweathermap.org/api"
            }
        
        if response.status_code == 404:
            return {
                "status": "error",
                "error": f"City '{city}' not found",
                "message": "Please check the city name and try again"
            }
        
        response.raise_for_status()
        data = response.json()
        
        # Extract relevant weather information
        weather_info = {
            "status": "success",
            "city": data.get("name", city),
            "country": data.get("sys", {}).get("country", "N/A"),
            "temperature": {
                "current": data.get("main", {}).get("temp"),
                "feels_like": data.get("main", {}).get("feels_like"),
                "min": data.get("main", {}).get("temp_min"),
                "max": data.get("main", {}).get("temp_max"),
                "unit": "°C" if units == "metric" else ("°F" if units == "imperial" else "K")
            },
            "weather": {
                "description": data.get("weather", [{}])[0].get("description", "N/A"),
                "main": data.get("weather", [{}])[0].get("main", "N/A"),
                "icon": data.get("weather", [{}])[0].get("icon", "")
            },
            "humidity": data.get("main", {}).get("humidity"),
            "pressure": data.get("main", {}).get("pressure"),
            "wind": {
                "speed": data.get("wind", {}).get("speed"),
                "direction": data.get("wind", {}).get("deg")
            },
            "clouds": data.get("clouds", {}).get("all"),
            "visibility": data.get("visibility"),
            "timestamp": data.get("dt")
        }
        
        return weather_info
        
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Weather API request failed: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Weather lookup failed: {str(e)}"
        }


def get_weather_forecast(city: str, days: int = 5, units: str = "metric") -> Dict[str, Any]:
    """
    Get weather forecast for a city
    
    Args:
        city: City name
        days: Number of days (1-5, default 5)
        units: Temperature units
    
    Returns:
        Dictionary with forecast data
    """
    try:
        url = f"{WEATHER_BASE_URL}/forecast"
        params = {
            "q": city,
            "appid": WEATHER_API_KEY,
            "units": units,
            "cnt": min(days * 8, 40)  # API returns 3-hour intervals
        }
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 401:
            return {
                "status": "error",
                "error": "Invalid API key",
                "message": "Please set OPENWEATHER_API_KEY environment variable"
            }
        
        response.raise_for_status()
        data = response.json()
        
        # Format forecast data
        forecasts = []
        for item in data.get("list", [])[:days * 8]:
            forecasts.append({
                "timestamp": item.get("dt"),
                "date": item.get("dt_txt"),
                "temperature": item.get("main", {}).get("temp"),
                "feels_like": item.get("main", {}).get("feels_like"),
                "weather": item.get("weather", [{}])[0].get("description"),
                "humidity": item.get("main", {}).get("humidity"),
                "wind_speed": item.get("wind", {}).get("speed")
            })
        
        return {
            "status": "success",
            "city": data.get("city", {}).get("name", city),
            "country": data.get("city", {}).get("country", "N/A"),
            "forecasts": forecasts,
            "total_forecasts": len(forecasts)
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Weather forecast failed: {str(e)}"
        }


def current_weather_json(city: str, units: str = "metric") -> str:
    """
    Get current weather in JSON format
    
    Args:
        city: City name
        units: Temperature units (metric, imperial, standard)
    
    Returns:
        JSON string with current weather data
    """
    result = get_current_weather(city, units)
    return json.dumps(result, indent=2)


def current_weather_simple(city: str, units: str = "metric") -> str:
    """
    Get current weather in simple text format
    
    Args:
        city: City name
        units: Temperature units
    
    Returns:
        Simple text format weather report
    """
    result = get_current_weather(city, units)
    
    if result["status"] == "error":
        return f"Error: {result.get('error', 'Unknown error')}"
    
    temp_unit = result["temperature"]["unit"]
    
    output = [
        f"Weather in {result['city']}, {result['country']}",
        f"",
        f"Temperature: {result['temperature']['current']}{temp_unit}",
        f"Feels like: {result['temperature']['feels_like']}{temp_unit}",
        f"Min/Max: {result['temperature']['min']}{temp_unit} / {result['temperature']['max']}{temp_unit}",
        f"",
        f"Condition: {result['weather']['description'].title()}",
        f"Humidity: {result['humidity']}%",
        f"Wind Speed: {result['wind']['speed']} m/s",
        f"Pressure: {result['pressure']} hPa"
    ]
    
    return "\n".join(output)


def weather_forecast_json(city: str, days: int = 5, units: str = "metric") -> str:
    """
    Get weather forecast in JSON format
    
    Args:
        city: City name
        days: Number of days
        units: Temperature units
    
    Returns:
        JSON string with forecast data
    """
    result = get_weather_forecast(city, days, units)
    return json.dumps(result, indent=2)

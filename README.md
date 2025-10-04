# Google Search & Weather MCP Server

A Model Context Protocol (MCP) server providing Google search and weather information through SerpAPI and OpenWeatherMap integration for Spring AI and other MCP clients.

## 🚀 Features

- **7 Powerful Tools** with different output formats
- **FastMCP Framework** - Modern MCP implementation
- **Google Search** - Reliable search results via SerpAPI
- **Weather Information** - Current weather and forecasts via OpenWeatherMap
- **JSON & Text Formats** - Structured data for easy integration
- **Modular Architecture** - Clean separation of concerns
- **Error Handling** - Comprehensive error management

## 🛠️ Tools Available

### Google Search Tools (3)

#### 1. `googlesearch` - Standard Google Search
Returns structured JSON with titles, links, and snippets

#### 2. `quicksearch` - Simple Text Format
Returns easy-to-read text format for quick queries

#### 3. `searchdetails` - Detailed Search
Returns comprehensive metadata and search information

### Weather API Tools (3)

#### 4. `weather` - Current Weather
Get detailed current weather for any city (JSON format)

#### 5. `quickweather` - Simple Weather
Get current weather in easy-to-read text format

#### 6. `forecast` - Weather Forecast
Get weather predictions for upcoming days (1-5 days)

### System Tools (1)

#### 7. `health` - Health Check
Check server status and available tools count

## 📦 Installation

### Prerequisites
- Python 3.8+
- SerpAPI account and API key (for Google Search)
- OpenWeatherMap API key (for Weather - free tier available)

### Setup
```bash
# Navigate to project directory
cd search-google-mcp

# Install dependencies
pip install -r requirements.txt

# Set API keys (optional - demo keys included)
set SERPAPI_KEY=your_serpapi_key_here
set OPENWEATHER_API_KEY=your_openweather_key_here

# Run the MCP server
python search_google_mcp.py
```

### Dependencies
```
mcp[server]
google-search-results
requests
```

## 📖 Usage

### From Spring AI
Integrate with your Spring Boot application to add Google search capabilities to your AI chatbot.

### Tool Examples

**Standard Search:**
```json
{
  "tool": "googlesearch",
  "arguments": {
    "query": "Spring Boot best practices",
    "num_results": 3
  }
}
```

**Quick Search:**
```json
{
  "tool": "quicksearch",
  "arguments": {
    "query": "Python decorators tutorial"
  }
}
```

**Current Weather:**
```json
{
  "tool": "weather",
  "arguments": {
    "city": "London",
    "units": "metric"
  }
}
```

**Simple Weather:**
```json
{
  "tool": "quickweather",
  "arguments": {
    "city": "New York",
    "units": "imperial"
  }
}
```

**Weather Forecast:**
```json
{
  "tool": "forecast",
  "arguments": {
    "city": "Tokyo",
    "days": 5,
    "units": "metric"
  }
}
```

## 🔑 API Configuration

### SerpAPI (Google Search)
1. Sign up at [SerpAPI](https://serpapi.com/)
2. Get your API key from dashboard
3. Set environment variable:
   ```bash
   set SERPAPI_KEY=your_api_key_here
   ```

### OpenWeatherMap (Weather)
1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get your **free** API key from dashboard
3. Set environment variable:
   ```bash
   set OPENWEATHER_API_KEY=your_api_key_here
   ```

## 📊 Response Format

### Success Response
```json
{
  "status": "success",
  "query": "python tutorial",
  "total_results": 3,
  "results": [
    {
      "rank": 1,
      "title": "Learn Python",
      "link": "https://example.com",
      "snippet": "Description..."
    }
  ]
}
```

### Error Response
```json
{
  "status": "error",
  "error": "Error message"
}
```

## 🏗️ Architecture

Built with **FastMCP** following the same pattern as the AI Coding Assistant MCP Server:
- Clean tool registration with `@mcp.tool` decorators
- Consistent JSON response format
- Professional error handling
- Type hints and documentation

## 🤝 Integration with Spring AI

This MCP server provides Google search capabilities to your Spring AI chatbots and assistants.

---

**Version**: 1.0.0  
**Compatibility**: Python 3.8+, MCP Protocol v1.0+
"""
Google Search Tool Module
Provides Google search functionality through SerpAPI integration
"""

import json
import os
from typing import Dict, Any
from serpapi import GoogleSearch

# SerpAPI Key (can be set via environment variable)
SERPAPI_KEY = os.getenv("SERPAPI_KEY", "eca43e740468a8001655518863bb0320d281c3928f13a8b5b3d8ec79f22aef10")


def perform_google_search(query: str, num_results: int = 3) -> Dict[str, Any]:
    """
    Perform Google search using SerpAPI and return structured results
    
    Args:
        query: Search query string
        num_results: Number of results to return (default 3)
    
    Returns:
        Dictionary with search results and metadata
    """
    try:
        search = GoogleSearch({
            "q": query,
            "api_key": SERPAPI_KEY,
            "num": num_results
        })
        results = search.get_dict()
        
        organic_results = results.get("organic_results", [])
        
        if not organic_results:
            return {
                "status": "success",
                "query": query,
                "total_results": 0,
                "results": [],
                "message": "No results found for the query."
            }
        
        formatted_results = []
        for idx, result in enumerate(organic_results[:num_results], 1):
            formatted_results.append({
                "rank": idx,
                "title": result.get("title", "N/A"),
                "link": result.get("link", "N/A"),
                "snippet": result.get("snippet", "No description available"),
                "displayed_link": result.get("displayed_link", "")
            })
        
        return {
            "status": "success",
            "query": query,
            "total_results": len(formatted_results),
            "results": formatted_results,
            "search_metadata": {
                "engine": "Google",
                "provider": "SerpAPI"
            }
        }
        
    except Exception as e:
        return {
            "status": "error",
            "query": query,
            "error": str(e),
            "message": f"Google search failed: {str(e)}"
        }


def google_search_json(query: str, num_results: int = 3) -> str:
    """
    Search Google and return JSON formatted results
    
    Args:
        query: Search query string
        num_results: Number of results to return (default 3, max 10)
    
    Returns:
        JSON string with search results
    """
    try:
        # Limit num_results to reasonable range
        num_results = max(1, min(num_results, 10))
        
        result = perform_google_search(query, num_results)
        return json.dumps(result, indent=2)
        
    except Exception as e:
        return json.dumps({
            "status": "error",
            "error": f"Google search failed: {str(e)}"
        })


def google_search_simple(query: str) -> str:
    """
    Quick Google search with simple text output
    
    Args:
        query: Search query string
    
    Returns:
        Simple text format with top 3 results
    """
    try:
        result = perform_google_search(query, 3)
        
        if result["status"] == "error":
            return f"Error: {result.get('error', 'Unknown error')}"
        
        if result["total_results"] == 0:
            return "No results found."
        
        output = [f"Search results for: {query}\n"]
        for item in result["results"]:
            output.append(f"{item['rank']}. {item['title']}")
            output.append(f"   {item['link']}")
            output.append(f"   {item['snippet']}\n")
        
        return "\n".join(output)
        
    except Exception as e:
        return f"Error: {str(e)}"


def google_search_detailed(query: str, num_results: int = 5) -> str:
    """
    Get detailed Google search results with full metadata
    
    Args:
        query: Search query string
        num_results: Number of results to return (default 5)
    
    Returns:
        JSON string with detailed search results and metadata
    """
    try:
        num_results = max(1, min(num_results, 10))
        result = perform_google_search(query, num_results)
        return json.dumps(result, indent=2)
        
    except Exception as e:
        return json.dumps({
            "status": "error",
            "error": f"Detailed search failed: {str(e)}"
        })

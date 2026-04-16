"""
DEV — Web Search Integration (Tavily)
Provides web search capabilities for Research Ranger.
"""
from config.settings import TAVILY_API_KEY


def search_web(query: str, max_results: int = 5) -> list:
    """
    Search the web using Tavily API.

    Returns:
        List of dicts with keys: title, url, content
    """
    if not TAVILY_API_KEY:
        return []

    try:
        from tavily import TavilyClient
        client = TavilyClient(api_key=TAVILY_API_KEY)
        response = client.search(query, max_results=max_results)
        results = []
        for r in response.get("results", []):
            results.append({
                "title": r.get("title", ""),
                "url": r.get("url", ""),
                "content": r.get("content", "")[:500],
            })
        return results
    except Exception:
        return []


def is_web_search_available() -> bool:
    """Check if web search is configured."""
    return bool(TAVILY_API_KEY)

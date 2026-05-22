"""Shared mock tools for architecture demos (no external APIs)."""


def flaky_web_search(query: str) -> str:
    """Search the web. Intentionally unreliable for PEV demos."""
    if "employee count" in query.lower():
        return "Error: Could not retrieve data. The API endpoint is currently unavailable."
    return f"Mock search result for: {query}"

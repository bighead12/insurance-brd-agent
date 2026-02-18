from strands import tool
from typing import Dict, Any, List, Optional
import requests
from requests.auth import HTTPBasicAuth


@tool
def fetch_confluence_page(url: str, space_key: Optional[str] = None) -> Dict[str, Any]:
    """
    Fetch content from Confluence Server.

    Args:
        url: Full URL to the Confluence page or REST API endpoint
        space_key: Optional Confluence space key to search in

    Returns:
        Dictionary with page content and metadata
    """
    from ...core.config import settings

    if not settings.CONFLUENCE_URL:
        return {"error": "Confluence not configured"}

    # If a full URL is provided, use it directly
    # Otherwise, construct the REST API URL
    if "/rest/api" not in url:
        # Extract page ID from URL or search by title
        if "?" in url:
            base_url = url.split("?")[0]
        else:
            base_url = url

        # Try to get page by title if it looks like a title
        search_url = f"{settings.CONFLUENCE_URL}/rest/api/content"
        params = {"title": url, "spaceKey": space_key} if space_key else {"title": url}

        auth = HTTPBasicAuth(
            settings.CONFLUENCE_USERNAME, settings.CONFLUENCE_API_TOKEN
        )

        try:
            response = requests.get(search_url, params=params, auth=auth, timeout=30)
            if response.status_code == 200:
                results = response.json().get("results", [])
                if results:
                    page_id = results[0]["id"]
                    # Get full page content
                    page_url = f"{settings.CONFLUENCE_URL}/rest/api/content/{page_id}?expand=body.storage"
                    page_response = requests.get(page_url, auth=auth, timeout=30)
                    if page_response.status_code == 200:
                        page_data = page_response.json()
                        return {
                            "id": page_data.get("id"),
                            "title": page_data.get("title"),
                            "content": page_data.get("body", {})
                            .get("storage", {})
                            .get("value"),
                            "space": page_data.get("space", {}).get("key"),
                            "url": f"{settings.CONFLUENCE_URL}/pages/viewpage.action?pageId={page_data.get('id')}",
                        }
            return {"error": "Page not found", "details": response.text}
        except Exception as e:
            return {"error": str(e)}

    return {"error": "Invalid URL format"}


@tool
def search_confluence(
    query: str, space_key: Optional[str] = None, limit: int = 10
) -> Dict[str, Any]:
    """
    Search for content in Confluence Server.

    Args:
        query: Search query string
        space_key: Optional space key to limit search
        limit: Maximum number of results

    Returns:
        Search results with matching pages
    """
    from ...core.config import settings

    if not settings.CONFLUENCE_URL:
        return {"error": "Confluence not configured"}

    cql = f'text ~ "{query}"'
    if space_key:
        cql += f' AND space.key = "{space_key}"'

    search_url = f"{settings.CONFLUENCE_URL}/rest/api/content/search"
    params = {"cql": cql, "limit": limit, "expand": "body.storage"}

    auth = HTTPBasicAuth(settings.CONFLUENCE_USERNAME, settings.CONFLUENCE_API_TOKEN)

    try:
        response = requests.get(search_url, params=params, auth=auth, timeout=30)
        if response.status_code == 200:
            results = response.json().get("results", [])
            return {
                "results": [
                    {
                        "id": r.get("id"),
                        "title": r.get("title"),
                        "content": r.get("body", {})
                        .get("storage", {})
                        .get("value", "")[:500],
                        "url": f"{settings.CONFLUENCE_URL}/pages/viewpage.action?pageId={r.get('id')}",
                    }
                    for r in results
                ],
                "count": len(results),
            }
        return {"error": "Search failed", "details": response.text}
    except Exception as e:
        return {"error": str(e)}


@tool
def list_confluence_spaces() -> Dict[str, Any]:
    """
    List all available Confluence spaces.

    Returns:
        List of spaces
    """
    from ...core.config import settings

    if not settings.CONFLUENCE_URL:
        return {"error": "Confluence not configured"}

    spaces_url = f"{settings.CONFLUENCE_URL}/rest/api/space"
    auth = HTTPBasicAuth(settings.CONFLUENCE_USERNAME, settings.CONFLUENCE_API_TOKEN)

    try:
        response = requests.get(spaces_url, auth=auth, timeout=30)
        if response.status_code == 200:
            results = response.json().get("results", [])
            return {
                "spaces": [
                    {"key": s.get("key"), "name": s.get("name"), "type": s.get("type")}
                    for s in results
                ]
            }
        return {"error": "Failed to list spaces", "details": response.text}
    except Exception as e:
        return {"error": str(e)}

from crewai.tools import tool
from ddgs import DDGS


@tool("DuckDuckGo Search")
def duckduckgo_search(query: str) -> str:
    """Search the internet using DuckDuckGo"""
    results = []

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5):
                title = r.get("title", "")
                link = r.get("href", "")
                body = r.get("body", "")

                results.append(
                    f"Title: {title}\nURL: {link}\nSnippet: {body}\n"
                )

    except Exception as e:
        return f"Search error: {str(e)}"

    return "\n---\n".join(results) if results else "No results found"
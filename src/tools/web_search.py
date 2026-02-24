import re
from datetime import datetime
from crewai.tools import BaseTool

try:
    from ddgs import DDGS
except ImportError:
    from duckduckgo_search import DDGS

from config.constants import WEB_SEARCH_MAX_RESULTS


# Temporal expression patterns and their resolution
TEMPORAL_PATTERNS = {
    r"\blast year\b": lambda now: str(now.year - 1),
    r"\bthis year\b": lambda now: str(now.year),
    r"\bcurrent year\b": lambda now: str(now.year),
    r"\bpast year\b": lambda now: str(now.year - 1),
    r"\bprevious year\b": lambda now: str(now.year - 1),
    r"\bin (\d{4})\b": lambda now, match: match.group(1),
}


def resolve_temporal_expressions(query: str) -> tuple[str, str]:
    """
    Resolve temporal expressions in the query to actual years.
    
    Returns:
        tuple: (enhanced_query, year_context) where year_context is the resolved year or empty string
    """
    now = datetime.now()
    enhanced_query = query
    year_context = ""
    
    for pattern, resolver in TEMPORAL_PATTERNS.items():
        match = re.search(pattern, query, re.IGNORECASE)
        if match:
            if "last year" in query.lower() or "past year" in query.lower() or "previous year" in query.lower():
                year_context = str(now.year - 1)
            elif "this year" in query.lower() or "current year" in query.lower():
                year_context = str(now.year)
            elif match and len(match.groups()) > 0:
                year_context = match.group(1)
    
    # If we found a temporal expression, enhance the query with the year
    if year_context:
        # Check if year is already in the query
        if year_context not in query:
            enhanced_query = f"{query} {year_context}"
    
    return enhanced_query, year_context


class WebSearchTool(BaseTool):
    name: str = "Web Search Tool"
    description: str = (
        "A tool that can be used to search the internet for information on a given topic. "
        "It returns a list of dictionaries with 'title', 'href', and 'body' keys."
    )
    
    def _run(self, query: str) -> str:
        # Resolve temporal expressions to get more relevant results
        enhanced_query, year_context = resolve_temporal_expressions(query)
        
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(enhanced_query, max_results=WEB_SEARCH_MAX_RESULTS))
        except ConnectionError as e:
            return f"Search failed due to network connection error: {str(e)}. Please check your internet connection."
        except TimeoutError as e:
            return f"Search request timed out: {str(e)}. Please try again."
        except Exception as e:
            return f"Search failed with unexpected error: {type(e).__name__}: {str(e)}"
            
        if not results:
            return f"No results found for query: {enhanced_query}"
        
        # Build the response with query enhancement info
        response_parts = []
        if enhanced_query != query:
            response_parts.append(f"Original query: '{query}'")
            response_parts.append(f"Enhanced query: '{enhanced_query}' (resolved temporal expression)")
            response_parts.append("")
        
        formatted_results = []
        for i, res in enumerate(results, 1):
            formatted_results.append(
                f"Result {i}:\n"
                f"Title: {res.get('title')}\n"
                f"URL: {res.get('href')}\n"
                f"Snippet: {res.get('body')}\n"
            )
        
        response_parts.extend(formatted_results)
        return "\n\n".join(response_parts)

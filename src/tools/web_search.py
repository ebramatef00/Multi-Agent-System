from crewai.tools import BaseTool
try:
    from ddgs import DDGS
except ImportError:
    from duckduckgo_search import DDGS

class WebSearchTool(BaseTool):
    name: str = "Web Search Tool"
    description: str = (
        "A tool that can be used to search the internet for information on a given topic. "
        "It returns a list of dictionaries with 'title', 'href', and 'body' keys."
    )
    
    def _run(self, query: str) -> str:
        """Execute the search query and return results as a formatted string."""
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
            
        if not results:
            return f"No results found for query: {query}"
            
        formatted_results = []
        for i, res in enumerate(results, 1):
            formatted_results.append(
                f"Result {i}:\n"
                f"Title: {res.get('title')}\n"
                f"URL: {res.get('href')}\n"
                f"Snippet: {res.get('body')}\n"
            )
            
        return "\n\n".join(formatted_results)

import requests
from bs4 import BeautifulSoup
from crewai.tools import BaseTool


class WebScraperTool(BaseTool):
    name: str = "Web Scraper Tool"
    description: str = (
        "A tool that can be used to extract text content from a specified webpage URL. "
        "Useful for reading the full article after finding a link via the Web Search Tool."
    )

    def _run(self, url: str) -> str:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/91.0.4472.124 Safari/537.36"
            )
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, "html.parser")

            for script in soup(["script", "style"]):
                script.decompose()

            text = soup.get_text(separator=" ", strip=True)

            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = "\n".join(chunk for chunk in chunks if chunk)

            return text[:5000]

        except requests.RequestException as e:
            return f"Failed to scrape {url}. Error: {str(e)}"

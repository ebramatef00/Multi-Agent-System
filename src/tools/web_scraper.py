import re
import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup
from crewai.tools import BaseTool

from config.constants import (
    WEB_SCRAPER_TIMEOUT_SECONDS,
    WEB_SCRAPER_MAX_TEXT_LENGTH,
    WEB_SCRAPER_USER_AGENT,
)


BLOCKED_HOSTS = {
    "localhost",
    "127.0.0.1",
    "0.0.0.0",
    "::1",
}

PRIVATE_IP_PATTERNS = [
    re.compile(r"^192\.168\.\d{1,3}\.\d{1,3}$"),
    re.compile(r"^10\.\d{1,3}\.\d{1,3}\.\d{1,3}$"),
    re.compile(r"^172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}$"),
    re.compile(r"^169\.254\.\d{1,3}\.\d{1,3}$"),
]


def is_safe_url(url: str) -> tuple[bool, str]:
    try:
        parsed = urlparse(url)
    except Exception as e:
        return False, f"Invalid URL format: {str(e)}"
    
    if parsed.scheme not in ("http", "https"):
        return False, f"URL scheme '{parsed.scheme}' is not allowed. Only http and https are permitted."
    
    hostname = parsed.hostname
    if not hostname:
        return False, "URL must contain a valid hostname."
    
    if hostname.lower() in BLOCKED_HOSTS:
        return False, f"Access to '{hostname}' is blocked for security reasons."
    
    for pattern in PRIVATE_IP_PATTERNS:
        if pattern.match(hostname):
            return False, f"Access to private IP range '{hostname}' is blocked for security reasons."
    
    return True, ""


class WebScraperTool(BaseTool):
    name: str = "Web Scraper Tool"
    description: str = (
        "A tool that can be used to extract text content from a specified webpage URL. "
        "Useful for reading the full article after finding a link via the Web Search Tool."
    )

    def _run(self, url: str) -> str:
        is_safe, error_msg = is_safe_url(url)
        if not is_safe:
            return f"URL validation failed: {error_msg}"
        
        headers = {"User-Agent": WEB_SCRAPER_USER_AGENT}

        try:
            response = requests.get(url, headers=headers, timeout=WEB_SCRAPER_TIMEOUT_SECONDS)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, "html.parser")

            for script in soup(["script", "style"]):
                script.decompose()

            text = soup.get_text(separator=" ", strip=True)

            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = "\n".join(chunk for chunk in chunks if chunk)

            return text[:WEB_SCRAPER_MAX_TEXT_LENGTH]

        except requests.RequestException as e:
            return f"Failed to scrape {url}. Error: {str(e)}"

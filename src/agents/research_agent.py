from crewai import Agent
import os

from tools.web_search import WebSearchTool
from tools.web_scraper import WebScraperTool
from config import get_llm

def get_research_agent() -> Agent:
    return Agent(
        role="Senior Research Analyst",
        goal="Find comprehensive, accurate, and up-to-date information on the given topic.",
        backstory="An expert researcher with 20 years of experience in investigative journalism. "
                  "You excel at navigating the web, finding credible sources, and extracting "
                  "the most relevant information from them.",
        tools=[WebSearchTool(), WebScraperTool()],
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )

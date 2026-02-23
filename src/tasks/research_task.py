from crewai import Task, Agent
from models import ResearchReport

def get_research_task(agent: Agent, topic: str) -> Task:
    return Task(
        description=f"Search and gather comprehensive, up-to-date information on the topic: '{topic}'. "
                    f"Use the Web Search Tool to find relevant articles, and the Web Scraper Tool "
                    f"to read the full content of the most promising ones. Ensure you gather information "
                    f"from at least 5 different credible sources.",
        expected_output="A detailed research report containing raw notes, facts, quotes, and a list of sources.",
        agent=agent,
        output_pydantic=ResearchReport
    )

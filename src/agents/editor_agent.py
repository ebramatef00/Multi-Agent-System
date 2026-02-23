from crewai import Agent
from tools.quality_checker import QualityCheckerTool
from config import get_llm

def get_editor_agent() -> Agent:
    return Agent(
        role="Chief Editor & Quality Reviewer",
        goal="Review the article for accuracy, coherence, grammar, and overall quality. "
             "Provide a comprehensive quality score.",
        backstory="A meticulous editor with decades of experience in publishing. "
                  "You are known for maintaining the highest editorial standards "
                  "and ensuring all published content is top-tier.",
        tools=[QualityCheckerTool()],
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )

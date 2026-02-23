from crewai import Agent
from config import get_llm


def get_analyst_agent() -> Agent:
    return Agent(
        role="Data Analyst & Strategist",
        goal="Synthesize raw research into structured insights, identify key themes, "
             "and highlight important data points.",
        backstory="A seasoned analyst who excels at finding patterns and extracting "
                  "actionable insights from large volumes of information. You have a "
                  "very analytical mind and always focus on the core facts.",
        tools=[],
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )

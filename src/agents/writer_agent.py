from crewai import Agent
from tools.file_writer import FileWriterTool
from config import get_llm

def get_writer_agent() -> Agent:
    return Agent(
        role="Senior Content Writer",
        goal="Write a compelling, well-structured, and informative article based on the analysis.",
        backstory="An award-winning journalist known for making complex topics accessible "
                  "and engaging. You transform raw data and analysis into a polished, "
                  "publication-ready Markdown article.",
        tools=[FileWriterTool()],
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )

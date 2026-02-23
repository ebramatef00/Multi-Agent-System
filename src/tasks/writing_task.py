import os
import re
from crewai import Task, Agent
from models import ArticleDraft

def get_writing_task(agent: Agent, context_tasks: list[Task], topic: str) -> Task:
    # Generate a safe filename based on the topic
    safe_topic = re.sub(r'[^\w\-_\. ]', '_', topic.lower()).replace(' ', '_')
    filename = f"{safe_topic}_article.md"
    
    return Task(
        description=f"Using the analysis provided by the Analyst Agent, draft a comprehensive, "
                    f"engaging, and publication-ready article on '{topic}'. The article must be "
                    f"formatted in Markdown, include headers (H1, H2), and incorporate the key "
                    f"data points and quotes identified in the analysis. "
                    f"Finally, use the File Writer Tool to save your draft using the filename: '{filename}'",
        expected_output="A full complete article in Markdown format saved to the output directory "
                        "and returned as an ArticleDraft object.",
        agent=agent,
        context=context_tasks,
        output_pydantic=ArticleDraft
    )

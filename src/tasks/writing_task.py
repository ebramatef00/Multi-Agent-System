import re
from crewai import Task, Agent


def get_writing_task(agent: Agent, context_tasks: list[Task], topic: str) -> Task:
    safe_topic = re.sub(r"[^\w\-_\. ]", "_", topic.lower()).replace(" ", "_")
    filename = f"{safe_topic}_article.md"

    return Task(
        description=(
            f"Using the analysis provided by the Analyst Agent, write a comprehensive, "
            f"engaging, and publication-ready article on '{topic}'. "
            f"The article must be formatted in Markdown with an H1 title and multiple H2 sections. "
            f"Incorporate the key data points and quotes from the analysis. "
            f"You MUST call the File Writer Tool to save the article using the filename: '{filename}'. "
            f"Do NOT skip saving the file — this is required."
        ),
        expected_output=(
            f"The complete article saved to '{filename}' in the output directory, "
            f"and the full Markdown content returned as a string."
        ),
        agent=agent,
        context=context_tasks,
        output_file=f"output/{filename}",
    )

from crewai import Task, Agent
from models import EditorialReview

def get_review_task(agent: Agent, context_tasks: list[Task]) -> Task:
    return Task(
        description="Review the drafted article produced by the Writer Agent. "
                    "Use the Quality Checker Tool to assess its word count, structure, "
                    "and readability. Provide a comprehensive editorial review, highlighting "
                    "its strengths, identifying areas for improvement, and giving a final "
                    "quality score from 1 to 10.",
        expected_output="A structured editorial review with an overall quality score, "
                        "identified strengths and improvements, and a final verdict.",
        agent=agent,
        context=context_tasks,
        output_pydantic=EditorialReview
    )

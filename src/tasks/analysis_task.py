from crewai import Task, Agent
from models import AnalysisReport

def get_analysis_task(agent: Agent, context_tasks: list[Task]) -> Task:
    return Task(
        description="Review the raw research findings provided by the Research Agent. "
                    "Analyze the information deeply, identify the most important themes, "
                    "extract key statistics or quotes, and determine the strongest narrative "
                    "angle for a comprehensive article.",
        expected_output="A structured analysis document highlighting key themes, data points, "
                        "and a recommended publishing angle.",
        agent=agent,
        context=context_tasks,
        output_pydantic=AnalysisReport
    )

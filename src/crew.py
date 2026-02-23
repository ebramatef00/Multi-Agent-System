from crewai import Crew, Process

from agents import (
    get_research_agent,
    get_analyst_agent,
    get_writer_agent,
    get_editor_agent
)
from tasks import (
    get_research_task,
    get_analysis_task,
    get_writing_task,
    get_review_task
)

class EditorialCrew:
    def __init__(self, topic: str):
        self.topic = topic

    def construct_crew(self) -> Crew:
        # 1. Initialize Agents
        research_agent = get_research_agent()
        analyst_agent = get_analyst_agent()
        writer_agent = get_writer_agent()
        editor_agent = get_editor_agent()

        # 2. Initialize Tasks with context
        research_task = get_research_task(research_agent, self.topic)
        
        # Analysis needs output from Research
        analysis_task = get_analysis_task(analyst_agent, [research_task])
        
        # Writing needs output from Analysis
        writing_task = get_writing_task(writer_agent, [analysis_task], self.topic)
        
        # Review needs output from Writing
        review_task = get_review_task(editor_agent, [writing_task])

        # 3. Assemble and return the Crew
        return Crew(
            agents=[
                research_agent,
                analyst_agent,
                writer_agent,
                editor_agent
            ],
            tasks=[
                research_task,
                analysis_task,
                writing_task,
                review_task
            ],
            process=Process.sequential,  # Execute tasks in order
            verbose=True
        )

    def run(self):
        """Execute the crew's workflow."""
        crew = self.construct_crew()
        print(f"Starting Editorial Crew for topic: '{self.topic}'\n")
        return crew.kickoff()

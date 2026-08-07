from dotenv import load_dotenv

load_dotenv()

from crewai import Agent, Task, Crew,LLM
from crewai.tools import BaseTool
from crewai_tools import (
    # DirectoryReadTool,
    # FileReadTool,
    SerperDevTool,
    WebsiteSearchTool
)

from crewai.project import CrewBase, agent, task, crew



search_tool = SerperDevTool()

@CrewBase
class BlogCrew():

    agents_config="config/agents.yaml"
    tasks_config="config/tasks.yaml"

    @agent
    def research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['research_agent'],
            tools=[search_tool],
            verbose=True
        )
       
    @agent
    def writer_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['writer_agent'],
            tools=[web_rag_tool],
            verbose=True
        )
    
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],
            agent=self.research_agent(),
        )
    
    @task
    def writer_task(self) -> Task:
        return Task(
            config=self.tasks_config['writer_task'],
            agent=self.writer_agent(),
        )
    
    @crew
    def blog_crew(self) -> Crew:
        return Crew(
            agents=[self.research_agent(), self.writer_agent()],
            tasks=[self.research_task(), self.writer_task()],
            
        )


if __name__ == "__main__":
    crew = BlogCrew()
    response = crew.blog_crew().kickoff(inputs={"topic": "The Future of Blockchain with AI"})
    print(response)




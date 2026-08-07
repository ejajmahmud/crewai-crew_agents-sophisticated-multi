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



search_tool = SerperDevTool()
web_rag_tool = WebsiteSearchTool()

llm = LLM(
    model="gemini/gemini-2.0-flash",
    temperature=0.7,
    stream=True
)

research_agent = Agent(
    role="Research Specialist",
    goal="Research interesting facts about the topic : {topic}",
    backstory="You are a highly skilled research assistant that can research the web and provide the factual data",
    llm=llm,
    tools=[search_tool],
    verbose=True
)

writer_agent = Agent(
    role="Creative Writer",
    goal="Write a 250 words blog using the research and it must be start with a hook, introduction para, body para, conclusion para and end with a call to action",
    backstory="You are a highly skilled writer assistant that can write a blog post about the topic",
    llm=llm,
    verbose=True
)


task1 = Task(
    description="Research interesting 4-5 facts about the topic : {topic}",
    expected_output="A bullet point list of 4-5 facts about the topic",
    agent=research_agent
)

task2 = Task(
    description="Write a 250 words blog using the research on {topic} and must be a casual tone",
    expected_output="Blog post",
    agent=writer_agent,
    context=[task1]
)
crew=Crew(
    agents=[research_agent, writer_agent],
    tasks=[task1, task2],
    verbose=True
)

response = crew.kickoff(inputs={"topic": "How Agriculture can be changed by AGI"})

print(response)

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent, Task, Crew,LLM
from crewai.tools import BaseTool





llm = LLM(
    model="gemini/gemini-2.0-flash",
    temperature=0.7,
    stream=True
)

original_email = """
Hi, I am John Doe. I am a software engineer at Google. I am writing to you to ask you to join my team atm as we have openings in AI, NLP, ML, CV, etc.
"""

class ReplaceJargonTools(BaseTool):
    name : str = "Replace Jargon"
    description : str = "Replace jargon with simpler words"

    def _run(self, email: str) -> str:
        replace_jargon = {
            "AI": "Artificial Intelligence",
            "DL": "Deep Learning",
            "NLP": "Natural Language Processing",
            "ML": "Machine Learning",
            "CV": "Computer Vision",

        }

        suggestions=[]
        email_lower=email.lower()

        for key, value in replace_jargon.items():
            if key.lower() in email_lower:
                suggestions.append(f"Replace {key} with {value}")
        
        return "\n".join(suggestions) if suggestions else "No jargon found"



jargon_tool = ReplaceJargonTools()

email_agent = Agent(
    role="Email Agent",
    goal="Improve emails and make them more engaging and persuasive, the tone must be professional as like humans are talking to each other",
    backstory="You are a highly skilled helpful assistant skilled in Email writing that can send emails to the user",
    llm=llm,
    tools=[jargon_tool],
    verbose=True
)




task = Task(
    description=f"Take the raw email and improve it as instructed and expand gen-z terms also and give a final polished version of the email: {original_email}",
    expected_output="Email sent successfully and polished version of the email",
    agent=email_agent
)


crew= Crew(
    agents=[email_agent],
    tasks=[task],
    verbose=True
)

response = crew.kickoff()

print(response)
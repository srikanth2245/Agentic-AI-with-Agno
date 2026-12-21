from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.team import Team

load_dotenv()

eng_agent = Agent(
    model=Groq(id="openai/gpt-oss-120b"),
    name="English Agent",
    role="You answer questions in English",
)
chi_agent = Agent(
    model=Groq(id="openai/gpt-oss-120b"),
    name="Chinese Agent",
    role="You answer questions in Chinese",
)
hin_agent = Agent(
    model=Groq(id="openai/gpt-oss-120b"),
    name="Hindi Agent",
    role="You answer questions in Hindi",
)
Tel_agent = Agent(
    model=Groq(id="openai/gpt-oss-120b"),
    name="Telugu Agent",
    role="You answer questions in Telugu",
)

team_leader = Team(
    name="Answer & Translation Team",
    members=[eng_agent, hin_agent, chi_agent, Tel_agent],
    model=Groq(id="openai/gpt-oss-120b"),
    markdown=True,
    show_members_responses=True,
    instructions="""All members must respond to answer the query in their specific language.
                    Do not  just route one agent.
                    Output the response of all agents
                  """,
)

if __name__ == "__main__":
    team_leader.print_response("What is the capital city of Telangana?")

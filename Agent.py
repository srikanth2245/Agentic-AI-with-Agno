from agno.agent import Agent

from agno.models.groq import Groq

from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.arxiv import ArxivTools

load_dotenv()


def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[DuckDuckGoTools(), ArxivTools()],
        markdown=True,
        instructions="You are a helpful and expert research assistant. Cite the paper URL and distinguish the first preprint from conference publication.",
    )


if __name__ == "__main__":
    agent = build_agent()
    agent.print_response(
        "i need transformers research paper explanation which is Attention all you need and when it is published"
    )

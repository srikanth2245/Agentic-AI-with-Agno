from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools

from agno.tools.yfinance import YFinanceTools

load_dotenv()


def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[DuckDuckGoTools(), YFinanceTools()],
        add_datetime_to_context=True,
        markdown=True,
        description="You are an investment analyst that researches stocks and helps users make informed decisions.",
        instructions=[
            "Use market data tools for prices and analyst data. Include ticker, currency, source and available date. Report unavailable fields instead of guessing. Use tables."
        ],
        debug_mode=False,
    )


if __name__ == "__main__":
    agent = build_agent()
    agent.print_response("Share the MSFT stock price and analyst recommendations")

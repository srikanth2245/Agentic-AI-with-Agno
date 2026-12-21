from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

load_dotenv()


def build_agent():
    db = SqliteDb(db_file="agno.db")
    return Agent(
        db=db,
        model=Groq(id="openai/gpt-oss-120b"),
        markdown=True,
        add_history_to_context=True,
        update_memory_on_run=True,
    )


if __name__ == "__main__":
    agent = build_agent()

    user_id = "demo-student"
    agent.print_response(
        "I prefer short explanations with Python examples.", user_id=user_id
    )
    agent.print_response("What explanation style do I prefer?", user_id=user_id)

    memories = agent.get_user_memories(user_id=user_id)

    print("Memories:")
    pprint(memories)

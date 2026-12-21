"""Offline initialization checks. Run from this directory."""

import os
import tempfile
from pathlib import Path

os.environ["PYTHON_DOTENV_DISABLED"] = "1"
os.environ["GROQ_API_KEY"] = "offline-placeholder"
import Agent, Finance, team, memory, youtube_analyzer

if __name__ == "__main__":
    original = Path.cwd()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            assert len(Agent.build_agent().tools) == 2
            assert len(Finance.build_agent().tools) == 2
            assert len(team.team_leader.members) == 4
            assert memory.build_agent().db is not None
            assert youtube_analyzer.build_youtube_agent().tools
            os.chdir(original)
    finally:
        os.chdir(original)
    print("Agent setup checks passed")
    from streamlit.testing.v1 import AppTest

    ui = AppTest.from_file("Ui.py", default_timeout=30).run()
    assert not ui.exception
    ui.text_input[0].set_value("invalid")
    ui.button[0].click().run()
    assert ui.warning and not ui.exception
    print("UI startup and invalid link checks passed")

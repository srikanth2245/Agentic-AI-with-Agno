# Agno practice lab
Adapted from the student's Apna College exercises. Course reference https://github.com/shradha-khapra/agentic_agno

## Windows PowerShell
Open this extracted directory in VS Code. Use Python 3.12 in a fresh environment.
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe check.py
```
Create a local .env using .env.example as a template. Use a fresh Groq key. Keep keys and databases private.
```powershell
.\.venv\Scripts\python.exe -m streamlit run Ui.py
```
Ui.py calls youtube_analyzer.py. Test a short captioned video. Full captions may exceed Groq limits. This version does not split transcripts.
Run Finance.py, Agent.py, team.py or memory.py individually with the same Python executable. They make live requests and may use API quota. Memory uses a demo user and local SQLite storage. Only use fictional data. The research, finance, translation and memory examples are independent exercises.

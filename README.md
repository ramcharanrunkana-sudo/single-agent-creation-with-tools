# Smart Study & Productivity Assistant

**Week 03 – Single Agent Creation with Tools**

A command-line assistant built with Python, Agno, and Google Gemini. One AI agent chooses which tools to call: a safe calculator, web search, date/time lookup, and SQLite note management.

## Features
- Arithmetic using a restricted AST parser (does not use `eval`).
- Web search through DuckDuckGo.
- Current date/time for IANA timezones.
- Save, search, and list notes in SQLite.
- Conversation history stored by Agno in SQLite.
- Unit tests for calculator and notes tools.

## Project structure
```text
single_agent_creation_with_tools/
├── agent.py
├── main.py
├── config.py
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   ├── datetime_tool.py
│   └── notes.py
├── tests/
│   ├── test_calculator.py
│   └── test_notes.py
├── data/                 # created automatically
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup (Windows / VS Code)
1. Install Python 3.10+ and Git.
2. Open this folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create and activate a virtual environment:
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use Command Prompt and run:
   ```cmd
   .venv\Scripts\activate.bat
   ```
5. Install packages:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
6. Create `.env` from `.env.example`:
   ```powershell
   Copy-Item .env.example .env
   ```
7. Get an API key from [Google AI Studio](https://aistudio.google.com/), open `.env`, and replace `your_google_api_key_here`. Never upload `.env` to GitHub.

## Run
```powershell
python main.py
```
One prompt:
```powershell
python main.py --once "Calculate 18 percent of 2500"
```
Start a fresh conversation:
```powershell
python main.py --new-session
```

## Example prompts
- `Calculate (2500 * 0.18) + 2500`
- `Search the web for recent developments in AI agents`
- `What is the current time in Asia/Kolkata?`
- `Save a note titled Week 3 with content Build a single AI agent using tools in category internship`
- `Search my notes for agent`
- `List my internship notes`

## Run tests
```powershell
python -m pytest -v
```
The tests for the local calculator and notes logic do not need a Gemini API key.

## Architecture
User → CLI → **one Agno Agent** ↔ Gemini. The agent can call calculator, DuckDuckGo search, date/time, or notes tools. Notes and conversation history are persisted in separate SQLite databases.

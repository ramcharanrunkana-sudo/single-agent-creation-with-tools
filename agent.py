"""Creates exactly one Agno agent and registers all tools on it."""
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.db.sqlite import SqliteDb
from config import settings
from tools.calculator import calculate
from tools.datetime_tool import get_current_datetime
from tools.notes import save_note, search_notes, list_notes

AGENT_INSTRUCTIONS = [
    "You are a helpful study and productivity assistant.",
    "Use the calculator for arithmetic rather than guessing.",
    "Use web search when the user asks for current or changing information.",
    "Use the date/time tool when a date, time, or timezone is requested.",
    "Use note tools to save, search, or list the user's notes.",
    "Explain results clearly and mention when a tool cannot complete a request.",
    "You are one agent. Tools are functions, not separate agents.",
]

def build_agent():
    if not settings.google_api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Add your key to the .env file. "
            "See .env.example."
        )
    return Agent(
        name="Smart Productivity Assistant",
        model=Gemini(id=settings.gemini_model, api_key=settings.google_api_key),
        tools=[
            calculate,
            DuckDuckGoTools(),
            get_current_datetime,
            save_note,
            search_notes,
            list_notes,
        ],
        instructions=AGENT_INSTRUCTIONS,
        db=SqliteDb(db_file=settings.agent_db_path),
        add_history_to_context=True,
        num_history_runs=settings.history_runs,
        markdown=True,
    )

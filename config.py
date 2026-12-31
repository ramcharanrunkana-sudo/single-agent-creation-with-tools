"""Centralized environment-based configuration."""
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    google_api_key: str = os.getenv("GOOGLE_API_KEY", "")
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    agent_db_path: str = os.getenv("AGENT_DB_PATH", "data/agent_sessions.db")
    notes_db_path: str = os.getenv("NOTES_DB_PATH", "data/notes.db")
    default_timezone: str = os.getenv("DEFAULT_TIMEZONE", "Asia/Kolkata")
    history_runs: int = int(os.getenv("HISTORY_RUNS", "5"))

settings = Settings()
os.makedirs("data", exist_ok=True)

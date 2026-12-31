"""SQLite-backed personal notes."""
import os
import sqlite3
from config import settings

def _connect():
    folder = os.path.dirname(settings.notes_db_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    connection = sqlite3.connect(settings.notes_db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT 'general',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
    return connection

def save_note(title: str, content: str, category: str = "general") -> str:
    """Save a note with a title, content, and optional category."""
    title, content, category = title.strip(), content.strip(), category.strip() or "general"
    if not title or not content:
        return "Error: title and content cannot be empty."
    if len(title) > 120 or len(content) > 5000 or len(category) > 60:
        return "Error: note fields exceed the allowed length."
    with _connect() as db:
        cursor = db.execute(
            "INSERT INTO notes(title, content, category) VALUES (?, ?, ?)",
            (title, content, category),
        )
        return f"Note saved successfully (ID: {cursor.lastrowid})."

def search_notes(keyword: str) -> str:
    """Search saved notes by a word or phrase in the title, content, or category."""
    keyword = keyword.strip()
    if not keyword:
        return "Please provide a search keyword."
    with _connect() as db:
        rows = db.execute(
            "SELECT id, title, content, category, created_at FROM notes "
            "WHERE title LIKE ? OR content LIKE ? OR category LIKE ? "
            "ORDER BY id DESC LIMIT 20",
            tuple([f"%{keyword}%"] * 3),
        ).fetchall()
    if not rows:
        return "No matching notes found."
    return "\n".join(
        f"ID {r['id']} | {r['title']} [{r['category']}]: {r['content']} (saved {r['created_at']})"
        for r in rows
    )

def list_notes(category: str = "") -> str:
    """List the 20 most recent notes, optionally filtered by category."""
    with _connect() as db:
        if category.strip():
            rows = db.execute(
                "SELECT id, title, content, category, created_at FROM notes "
                "WHERE category = ? ORDER BY id DESC LIMIT 20",
                (category.strip(),),
            ).fetchall()
        else:
            rows = db.execute(
                "SELECT id, title, content, category, created_at FROM notes "
                "ORDER BY id DESC LIMIT 20"
            ).fetchall()
    if not rows:
        return "No notes found."
    return "\n".join(
        f"ID {r['id']} | {r['title']} [{r['category']}]: {r['content']} (saved {r['created_at']})"
        for r in rows
    )

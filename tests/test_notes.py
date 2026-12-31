from tools import notes

def test_save_and_search_note(tmp_path, monkeypatch):
    monkeypatch.setattr(notes.settings, "notes_db_path", str(tmp_path / "notes.db"))
    result = notes.save_note("Week 3", "Build one agent with tools", "internship")
    assert "saved successfully" in result
    assert "Build one agent with tools" in notes.search_notes("agent")

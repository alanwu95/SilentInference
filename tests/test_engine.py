from src.pulse_engine import PulseEngine
from src.journal import MiniJournal


def test_engine_add_pulse():
    engine = PulseEngine()
    result = engine.add_pulse("Prototype sprint", tags=["experiment"])
    assert "title" in result
    assert result["title"] == "Prototype sprint"


def test_journal_entry_links():
    journal = MiniJournal()
    entry = journal.add_entry(pulse_id=1, note="Captured the surprise idea")
    assert entry.note.startswith("Captured")
    assert entry.pulse_id == 1

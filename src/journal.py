"""Builds a lightweight log of the thoughts that accompany every pulse."""
from datetime import datetime
from typing import List


class JournalEntry:
    def __init__(self, pulse_id: int, note: str, tags: List[str] = None):
        self.pulse_id = pulse_id
        self.note = note
        self.tags = tags or []
        self.timestamp = datetime.utcnow().isoformat()

    def summary(self):
        tag_str = ", ".join(self.tags) if self.tags else "uncategorized"
        return f"Entry for pulse {self.pulse_id}: {self.note[:60]}... [{tag_str}]"


class MiniJournal:
    def __init__(self):
        self.entries = []

    def add_entry(self, pulse_id: int, note: str, tags: List[str] = None):
        entry = JournalEntry(pulse_id, note, tags)
        self.entries.append(entry)
        return entry

    def recent_notes(self, limit=5):
        return self.entries[-limit:]

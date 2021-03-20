"""Core engine that sketches in pulses and surfaces the next stop."""
from datetime import datetime


class PulseEngine:
    def __init__(self):
        self.pulses = []

    def add_pulse(self, title: str, tags=None, mood="steady"):
        tags = tags or []
        pulse = {
            "title": title,
            "tags": tags,
            "mood": mood,
            "start": datetime.utcnow().isoformat(),
        }
        self.pulses.append(pulse)
        return pulse

    def latest_summary(self):
        if not self.pulses:
            return "No pulses yet."
        latest = self.pulses[-1]
        return (
            f"{latest['title']} [{', '.join(latest['tags']) or 'no tags'}]"
            f" @ {latest['start']}"
        )

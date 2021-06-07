"""Utilities for describing recurring rituals that accompany pulses."""

def clean_focus_prompt(count: int = 3):
    prompts = [
        "Quiet space, clear mind.",
        "What tiny win could I ship before the timer rings?",
        "Who is this pulse for?",
    ]
    return prompts[count % len(prompts)]


def describe_ritual(ritual_name: str, cadence: str):
    return f"{ritual_name} runs every {cadence}, keeps me honest about the process."

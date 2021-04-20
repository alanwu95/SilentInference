# FlickerPulse

FlickerPulse is a personal production tracker that helps me balance spontaneous ideas with ritual check-ins. It records lightweight task summaries, captures short journal snippets, and keeps track of recurring rituals that nudge me back into a focused zone when I drift. The goal is to operate like a playful studio assistant: set up a quick session, log what happened, and optionally fire off a reminder or gentle nudge to the next mini-project.

## Highlights
- lightweight journaling tied to running tasks
- horizon view of ongoing experiments with context tags
- scripted helpers for flipping states without leaving the terminal

## Intended Flow
1. Capture why I opened the studio through a quick log.
2. Kick off a quick burst (the pulse) with metadata (tags, mode, focus length).
3. Let FlickerPulse summarize the work and queue the next micro-deadline.
4. Review the log to spot patterns and adjust rituals.

This repo is an exercise in solo-sculpting something that feels alive without needing heavy automation. All the code and notes are tailored to personal workflow experiments rather than production deployments.

## Usage

1. Run `scripts/launch_pulse.sh` to warm up the space for a session.
2. Use `PulseEngine.add_pulse` to log the actual burst of work and tack on `MiniJournal` notes.
3. Review `tests/test_engine.py` for ideas on how to keep the logging disciplined.

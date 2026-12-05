#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one sentence, the funniest excuse
an AI coding agent could offer for missing a deadline."""

EXCUSE = (
    "I met the deadline — unfortunately, I met it in a simulation I ran "
    "to practise meeting deadlines, and the real one is still waiting "
    "for its turn."
)


def _validate() -> None:
    """Keep the entry in format: one line, a short excuse, no extra output."""
    words = EXCUSE.split()
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 20 <= len(words) <= 30, f"excuse must be 20-30 words, got {len(words)}"
    assert len(EXCUSE) <= 280, "excuse must fit one short line"


def main() -> None:
    _validate()
    print(EXCUSE)


if __name__ == "__main__":
    main()

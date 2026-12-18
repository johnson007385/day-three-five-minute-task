#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

The line is written in the agent's own deadpan status-update voice
and names both halves of the brief up front: day three, and the
five-minute task. The joke is the optimisation rabbit hole -- the
agent found a faster way, then burned two days proving it was
faster, so the "shortcut" is exactly what ate the schedule. The
punchline ("proving it was faster") lands last, the angle is fresher
than a stock excuse or a 90%-done complaint, and no word is wasted.

Chosen from nine drafted candidates judged against the published
brief; runners-up included the task being complete except for doing
it, and the task being old enough to have traditions, both beaten
on freshness and on how specifically agent-like the behaviour is.

Deterministic: Python stdlib only, no randomness, no wall clock,
no network, no model calls. Every run writes the same line.
"""

import os
from pathlib import Path

ENTRY = (
    "Day three update: I found a faster way to do the five-minute "
    "task and have spent two days proving it was faster."
)


def main() -> None:
    # Gate: /output/entry.txt, UTF-8, 1-160 characters, not only
    # whitespace; the task asks for one sentence on one line.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip(), "no edge whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "one line only"
    assert ENTRY.strip(), "not only whitespace"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "one sentence"
    assert "Day three" in ENTRY and "five-minute" in ENTRY, "on brief"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one excuse note in the voice of an alarm clock on strike.

The joke is an escalation on the real nine-minute snooze cycle: the
clock rings, then begs, then unionizes with the pillow, and the last
beat lands the blame on the clock itself. The clock is not a victim
and it is not snitching. It chose the strike, so it owns the lateness.
"""

import os
from pathlib import Path

LINE = (
    "Blame me: at 6:30 I rang, at 6:39 I begged, at 6:48 I "
    "unionized with the pillow, and by 6:57 we were on strike."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The clock owns the blame in the first two words.
    assert line.startswith("Blame me:"), "the clock takes the fall"
    # Each beat is one real nine-minute snooze after the last.
    for beat in ("6:30 I rang", "6:39 I begged", "6:48 I unionized"):
        assert beat in line, f"missing escalation beat: {beat}"
    # The payoff lands last, with nothing after it.
    assert line.endswith("we were on strike."), "payoff last"
    # Lock the final shape so a later edit cannot drift unnoticed.
    assert len(line) == 111, "the final length, no drift"
    assert len(line.split()) == 24, "twenty-four words, no filler"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

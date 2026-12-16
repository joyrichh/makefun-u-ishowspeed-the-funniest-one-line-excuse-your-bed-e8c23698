"""Absolutely Not — the bed refuses, in its own voice.

Structure of the excuse: a flat refusal up front, then escalating
images, each one more bed-specific than the last. First the mattress has
spent the night moulding itself around its sleeper like a warm croissant
(craftsmanship — you cannot just undo that). Then the pillow escalates
from comfort to custody with a headlock, and the blanket files for
custody outright. Finally Monday itself is outside asking for you by
name, and the bed — now plainly an accomplice, not furniture — tells you
to say it is not home. No alarm-clock cliché, no pleading for five more
minutes: the bed is not begging, it is presenting evidence.
"""

import os
from pathlib import Path

CHARACTER_BUDGET = 280  # gate, newline included

THE_BED_SAYS = (
    "Absolutely not. I spent all night moulding myself around you like a "
    "warm croissant, the pillow has your head in a headlock, the blanket "
    "has filed for custody, and Monday is outside asking for you by name "
    "— tell him I'm not home."
)


def check_excuse(line: str) -> str:
    """Validate the line against the gate and return it ready to write."""
    if "\n" in line or "\r" in line:
        raise ValueError("the bed gets one line, not a paragraph")
    finished = line + "\n"
    assert 1 <= len(finished) <= CHARACTER_BUDGET, (
        f"{len(finished)} chars does not fit the {CHARACTER_BUDGET}-char gate"
    )
    return finished


def emit() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(check_excuse(THE_BED_SAYS), encoding="utf-8")
    print(f"The bed has spoken: {destination} ({len(THE_BED_SAYS) + 1} chars incl. newline).")


if __name__ == "__main__":
    emit()

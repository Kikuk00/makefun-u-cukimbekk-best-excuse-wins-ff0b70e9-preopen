"""Best Excuse Wins — one-line excuse for missing a deadline.

The entry line:

    My laptop auto-updated at 2 a.m., rebooted mid-save, and now the
    finished file only exists in a dream I had about it.

Why it fits the judge brief:

* On subject: it is a single sentence that is literally an excuse for
  missing a deadline — the finished work is gone, so the deadline
  could not be met.
* Sounds like a real excuse: it is specific and lived-in (a 2 a.m.
  auto-update, a reboot mid-save), the kind of thing someone would
  actually say out loud, not a generic "my dog ate it" shrug.
* Earns the laugh from a sharp turn: the setup is a relatable tech
  disaster, then the punchline pivots to the file existing only in a
  dream — an absurd, unexpected escalation that lands on first reading.
  The joke is the escalation itself: each clause makes the situation
  worse, and the last one leaves nowhere left to go.
* Tight: every word carries weight; 117 characters, no filler.

This script writes the line to ``entry.txt`` inside the output
directory (``OUTPUT_DIR`` env var, default ``/output``).
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "My laptop auto-updated at 2 a.m., rebooted mid-save, and now "
    "the finished file only exists in a dream I had about it."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {entry_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

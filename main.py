#!/usr/bin/env python3
# Midnight, and the pillow finally gets to send the text instead of absorbing it.
# Voice check: only memory foam can credibly claim it remembers your nights.
# The list escalates from drool to tears to a very specific private embarrassment.
# Ending on "lost" gives the closing period a deadpan snap.
# Keep it under 140 characters so the joke stays sharp, not padded.
# Deterministic by design: the same line every run, no clock, no randomness.
import os
from pathlib import Path

LINE = (
    "Midnight, from your memory foam: I remember the drool, tears, "
    "and shower arguments you somehow still lost."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

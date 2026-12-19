#!/usr/bin/env python3
"""Entry for make.fun bounty "Wi-Fi Dies, One Sentence: The Funny Backup Plan"
(https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8),
by @piratedyan-02. Deterministic: writes the same bytes on every run.
"""
import os
from pathlib import Path

TEXT = "When the Wi-Fi dies, my backup plan is to stare at the router, unplug it like a defibrillator, and announce to the house that we are now a family from 1997 — board games, eye contact, and all."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

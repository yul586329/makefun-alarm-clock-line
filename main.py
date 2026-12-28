#!/usr/bin/env python3
"""Emit the one line for the make.fun bounty
"One Line You Say to Your Alarm Clock".

The line is a bargain struck at 6:59 a.m. by someone who has made the
same promise every weekday for years: five more minutes, in exchange
for becoming a morning person. It ends by admitting the other party to
the negotiation is a plastic box that has never loved them back.
"""
import os
from pathlib import Path

ENTRY = ("Five more minutes and I swear I'll be a morning person, make "
         "the bed, and stop negotiating with a plastic box that has "
         "never once loved me back.")
LIMIT = 160


def validate(entry):
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty, no surrounding space")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, limit is {LIMIT}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(mark) for mark in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def check_beats(entry):
    # The bargain only lands if all three promises and the punchline
    # survive: the plea, the reform, the bed, the unloving plastic box.
    for beat in ("Five more minutes", "morning person", "make the bed",
                 "plastic box that has never once loved me back"):
        if beat not in entry:
            raise ValueError(f"the bargain lost a beat: {beat!r}")


def main():
    validate(ENTRY)
    check_beats(ENTRY)
    shipped = (Path(__file__).resolve().parent / "entry.txt").read_text(
        encoding="utf-8").strip()
    if shipped != ENTRY:
        raise ValueError("entry.txt and ENTRY disagree")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

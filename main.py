#!/usr/bin/env python3
"""The cat's excuse for knocking it over, in the cat's own voice."""
import os
import pathlib

STATEMENT = (
    "You put it where my tail goes. My tail has filed 11 complaints. "
    "This was complaint 12, delivered at floor level."
)


def deliver():
    assert 1 <= len(STATEMENT) <= 280
    dest = pathlib.Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(STATEMENT + "\n", encoding="utf-8")
    print(STATEMENT)


if __name__ == "__main__":
    deliver()

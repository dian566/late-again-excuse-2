#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun bounty entry.

Writes one line: the funniest single excuse for arriving late,
kept to one sentence under 140 characters.
"""

import os

ENTRY = "Traffic was fine — my bed filed a formal complaint and I had to negotiate."

MAX_CHARS = 140


def validate(line: str) -> None:
    """The gate: /output/entry.txt must be UTF-8 text of 1-140 chars,
    not only whitespace, and a single sentence on a single line."""
    assert line, "entry must not be empty"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    assert line.count(".") + line.count("!") + line.count("?") >= 1, (
        "entry must be a sentence"
    )


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars] {ENTRY}")


if __name__ == "__main__":
    main()

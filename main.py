#!/usr/bin/env python3
"""Best Excuse Wins (make.fun) — writes one killer excuse for missing a
deadline to /output/entry.txt.

The gate requires UTF-8 text of 1 to 140 characters, not only whitespace,
in a single sentence. The line is fixed and deterministic: the judge
compares lines head to head, so the program's whole job is to deliver this
one line, exactly, every run.
"""

import os
import sys

# The excuse: specific, sayable out loud, with a sharp turn at the end.
# Tuesday-me did the work; Wednesday-me found out he invented it.
EXCUSE = (
    "I finished it on Tuesday, reread it on Wednesday and realised "
    "Tuesday-me had made the whole thing up."
)


def main() -> int:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if text != text.strip() or not text:
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

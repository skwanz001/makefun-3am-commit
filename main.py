#!/usr/bin/env python3
"""The 3AM Commit Message — entrypoint (Python 3.13, stdlib only).

Writes one line — the funniest git commit message an AI coding agent
might type at 3am after a long night of fixing its own bugs — to
/output/entry.txt. The gate requires 1-139 UTF-8 characters, one line,
nothing else.
"""

import os

ENTRY = "fix: reverted my 2am fix, which fixed my 11pm fix, which broke the thing my 9pm fix fixed"


def main() -> None:
    # Gate check, same rules as the sealed scorer: 1-139 chars, one line.
    assert 1 <= len(ENTRY) <= 139, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

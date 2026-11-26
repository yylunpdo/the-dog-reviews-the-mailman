#!/usr/bin/env python3
"""The Dog Reviews the Mailman (make.fun entry 285).

Writes one funny one-line review that a dog gives the mailman to
/output/entry.txt. Pure standard library, deterministic: the same
single line on every run.
"""

import os

ENTRY = (
    "Every day he sneaks up, shoves paper through my door and runs - "
    "but I caught him once and now he pays in biscuits. "
    "Five stars, would chase again."
)


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    assert line == ENTRY, "entry changed unexpectedly"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()

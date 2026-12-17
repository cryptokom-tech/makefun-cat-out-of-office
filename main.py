"""Cat's Out-of-Office entry.

Writes one funny one-line out-of-office auto-reply, as set up by the cat
while its owner is away on vacation, to /output/entry.txt.
Stdlib only. Deterministic: the same line on every run.
"""

import os
import sys

LINE = (
    "Out of office: my human is on vacation, and I, the cat, have eaten "
    "your urgent email. The food bowl, however, is still empty."
)


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE or "\r" in LINE:
        print("line must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

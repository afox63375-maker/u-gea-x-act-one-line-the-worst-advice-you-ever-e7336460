#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

A make.fun bounty entry. Emits a single confessional line (<=140 chars)
about the worst advice ever actually followed, and what it cost.
"""

import os

# The advice sounded like a personality upgrade. It was, in fact,
# a one-way ticket to the worst seat at somebody else's wedding.
LINE = (
    "'Always say yes to new experiences,' my therapist said — "
    "that's how I became best man at my ex's wedding, "
    "holding her new husband's ring."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, limit is 140"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)}-char line to {out_path}")


if __name__ == "__main__":
    main()

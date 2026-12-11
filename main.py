#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes exactly one recipe line (137 characters, at most 160) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no
trailing newline, and prints it to stdout.

The line: "Pan-fry potato gnocchi in nutty brown butter until crisp and
golden, whisk white miso into the foam — tastes like a $28 restaurant
plate."

Three ingredients: potato gnocchi, butter, white miso. The one trick:
brown the butter (nutty, foaming) and crisp the gnocchi in it — the
browned butter does the fine-dining work, the miso whisked into the
foam gives it savoury depth. Specific, cookable, no fourth ingredient
hiding in the finish.

Pure Python 3 standard library, no network, fully deterministic.
The program also self-checks the line before writing it: at most
160 characters, one line, and all three ingredients plus the
browned-butter trick present, or it exits non-zero.
"""

import os
import sys

LINE = (
    "Pan-fry potato gnocchi in nutty brown butter until crisp and "
    "golden, whisk white miso into the foam \u2014 tastes like a "
    "$28 restaurant plate."
)

# The task requires exactly three named ingredients and one trick;
# the program refuses to ship a line that drops any of them.
INGREDIENTS = ("gnocchi", "butter", "miso")
TRICK_WORDS = ("brown butter",)


def main() -> int:
    text = LINE
    # Gate (kit RULES.txt): UTF-8 text of 1 to 160 characters, not only
    # whitespace, one line only. Fail loudly instead of shipping a bad
    # entry.
    if not 1 <= len(text) <= 160:
        print(f"entry line fails the gate: {len(text)} chars",
              file=sys.stderr)
        return 1
    if not text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single non-empty line", file=sys.stderr)
        return 1
    lowered = text.lower()
    missing = [i for i in INGREDIENTS if i not in lowered]
    if missing:
        print(f"entry line names no {', '.join(missing)}",
              file=sys.stderr)
        return 1
    if not any(t in lowered for t in TRICK_WORDS):
        print("entry line names no elevating trick", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

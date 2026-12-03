#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun bounty entry.

Writes a single short line: the funniest excuse for being late to work.
The judge reads the line from $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "I was on time until my bed staged a protest, held me hostage, and only released me after I promised it a nap."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

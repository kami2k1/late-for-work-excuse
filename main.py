#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

One line, the funniest excuse for being late to work, written to
/output/entry.txt for the judge.

The joke: the smart lock — the thing meant to keep burglars out — mistakes
its own owner for a burglar and calls the police on him in his own hallway.
Straight-faced, one concrete detail, no setup it cannot pay off.
"""

import os

LINE = "Sorry I'm late, my smart lock mistook me for a burglar and called the police on me in my own hallway."


def main():
    # Second revision: enforce the bounty gate (1-120 chars, one line,
    # plain ASCII so it renders anywhere) before writing the entry.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    assert LINE.isascii(), "line must be ASCII-only"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

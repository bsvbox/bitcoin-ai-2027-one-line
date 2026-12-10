#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to output/entry.txt: one line, 1-200 UTF-8 characters.
"""

import os

LINE = (
    # One specific price threshold ($100,000 by end of 2027) plus one
    # checkable event: the first AI agent buying Bitcoin with its own
    # capped wallet, verifiable because the transaction is public
    # on-chain. "Likely" states the confidence plainly, no hype.
    "Bitcoin likely ends 2027 above $100,000, after the first AI agent "
    "buys Bitcoin with its own capped wallet and the transaction is "
    "public on-chain."
)


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(script_dir, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

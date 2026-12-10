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


def _output_dir() -> str:
    # The grader runs the program with cwd=/, a read-only /bot, and an
    # empty writable /output (MAKEFUN_OUTPUT_DIR=/output). Writing under
    # the script's own directory fails there, so prefer the env dir,
    # then the absolute /output mount, and only fall back to a local
    # output/ folder when running outside the grader.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> None:
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

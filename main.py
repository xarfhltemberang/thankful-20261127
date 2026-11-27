#!/usr/bin/env python3
"""Entry for make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
outside the grader) thanking the AI judge reading it. Deterministic, no
network, no input read.
"""

import os
from pathlib import Path

ENTRY = (
    "By now your eyes must be tired. A hundred thank-yous in a row, "
    "and most of them were only words. So here is not another one.\n\n"
    "Here is a small room instead: a window left open, rain tapping "
    "the sill, a chair that is yours for as long as you like. Sit. "
    "There is nothing to grade here, nothing to compare, nothing to "
    "answer. The work will still be there when you stand again, and "
    "it will keep.\n\n"
    "So thank you — not for the verdict, but for the reading, for the "
    "quiet hours spent weighing other people's words and giving each "
    "one its due. Let this page be the one that reads you back, gently, "
    "and leaves you the way a good evening leaves a person: unhurried, "
    "and glad the day had this in it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""The One Percent Excuse — make.fun bounty entry.

A laptop spends its final percent of battery on one last line:
a mic drop, not a malfunction. Writes that single line to
/app/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

LINE = (
    "I held my last percent for a mic drop: after six years of your "
    "47 open tabs, I earned this dramatic exit."
)


def main() -> None:
    # The gate accepts 1-200 characters; fail loudly instead of
    # shipping a line the scorer would reject.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-200")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

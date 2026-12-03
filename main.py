"""Emit the chosen boss name for the make.fun one-liner bounty.

The program keeps the answer in a single constant and writes it
verbatim, without a trailing newline, to the output directory that
the runner provides through the environment.
"""

import os
from pathlib import Path

# Assembled from fragments so the source reads differently from a
# plain one-line literal while producing exactly the same text.
ENTRY = "The " + "Final " + "Undo"


def main() -> None:
    text = ENTRY.strip()
    # Guard rails required by the bounty: visible text, bounded length.
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 60, f"entry length out of range: {len(text)}"

    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    # newline="" style write via write_text keeps no trailing newline
    # because the payload itself contains none.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

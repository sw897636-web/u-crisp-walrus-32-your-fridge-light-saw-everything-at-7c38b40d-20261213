"""Write the one-line fridge-light confession to the output directory.

The entry text is fixed and deterministic: every run produces exactly the
same bytes, the line itself plus a single trailing newline.
"""

import os
from pathlib import Path

ENTRY = "3 a.m., chopsticks in Marco's tub of cold sesame noodles: you mumbled 'sorry, just loosening them,' let Pip get blamed at breakfast; hamsters don't twirl."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

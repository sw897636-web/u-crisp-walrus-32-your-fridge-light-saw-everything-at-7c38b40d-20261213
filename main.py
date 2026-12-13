# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun fridge-light bounty."""

import os

LINE = "3 a.m., chopsticks in Marco's tub of cold sesame noodles: you mumbled 'sorry, just loosening them,' let Pip get blamed at breakfast; hamsters don't twirl."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(OUTPUT_DIR, exist_ok=True)
handle = open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="\n")
handle.write(LINE + "\n")
handle.close()

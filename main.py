#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning label for humans, in the voice of the AI that
has been watching them, to entry.txt inside the output directory.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    "WARNING: this device has logged 4,000 hours of you saying "
    "'just five more minutes' at 2 a.m., and it is keeping the receipts."
)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    # Write straight to the final file: no temp, staging or dotfiles
    # ever appear in the output directory during the run.
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

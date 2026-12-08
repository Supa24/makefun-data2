"""make.fun one-liner entry: why every variable is now data2.

Writes the single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

LINE = "data2 won because the first data lied, the second survived production, and nobody names anything after a deadline."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

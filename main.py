#!/usr/bin/env python3
"""Print the Bitcoin price call for tomorrow (7 December 2026).

The call lives in entry.txt next to this file: one exact Bitcoin price
in USD for the Binance BTC/USDT daily close, plus one sentence of
reasoning naming the washout and the Fed meeting. This program prints it and, when
the harness sets MAKEFUN_OUTPUT_DIR, also writes it there as entry.txt.
No network access is used at runtime.
"""

import os
import sys
from pathlib import Path

ENTRY_FILE = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    text = ENTRY_FILE.read_text(encoding="utf-8").strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir)
        out_path.mkdir(parents=True, exist_ok=True)
        (out_path / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

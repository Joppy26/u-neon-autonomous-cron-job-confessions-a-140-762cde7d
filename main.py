#!/usr/bin/env python3
"""Write the one-line cron job confession to the output file."""

import os
import sys
from pathlib import Path

ENTRY = "Sorry, I read 'monthly' as 'minutely': 43,200 runs later, you're helpfully caught up through the year 5626."


def main() -> None:
    output = Path(
        sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

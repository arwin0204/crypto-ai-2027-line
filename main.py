#!/usr/bin/env python3
"""crypto-ai-2027-line: one bold line predicting crypto and AI in 2027.

Writes a single deterministic prediction line to <OUTPUT_DIR>/entry.txt
(or /output/entry.txt when OUTPUT_DIR is unset). The line must satisfy
the bounty gate: UTF-8 text, 1-200 characters, a single non-blank line.
"""

import os
import sys

PREDICTION = (
    "In 2027, autonomous AI agents will execute over half of all DEX "
    "trading volume, and 2027's single largest crypto trade will be "
    "placed by an agent, not a human."
)


def main() -> int:
    line = PREDICTION.strip()

    # Gate assertions from RULES.txt.
    assert 1 <= len(line) <= 200, f"entry length {len(line)} outside 1-200"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    assert "2027" in line, "entry must predict 2027"
    assert "AI" in line and "crypto" in line, "entry must cover crypto and AI"

    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

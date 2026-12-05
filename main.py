#!/usr/bin/env python3
"""Rapid BTC Call Sprint — entry writer.

Writes a single committed one-line Bitcoin price call to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Call (checked 2026-12-05 ~01:05 UTC / 08:05 WIB):
  BTC ~$44,700-$45,400, down ~15-17% in 24h and ~19% in a week,
  intraday low $42,000 on Dec 4, worst week since the FTX collapse
  (Nov 2022), spot below realized price (~$52,900).
  Direction: down. Level: $40,000. Timeframe: by Sunday.
"""

import os

ENTRY = (
    "Bitcoin capitulates to $40,000 by Sunday \u2014 its worst week since "
    "the FTX collapse, spot below realized price, and the $42,000 low "
    "already swept once."
)


def main() -> None:
    # Gate self-check: entry must be 1-160 chars, UTF-8, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of gate"
    assert text == ENTRY.strip() and ENTRY.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

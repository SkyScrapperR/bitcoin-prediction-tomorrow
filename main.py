#!/usr/bin/env python3
"""Entry for make.fun: "Bitcoin Prediction Price Tomorrow".

Writes one short Bitcoin price forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The call: Bitcoin closes December 6 (the day after entries
close, December 5) at $56,400. Grounded in the market as it
stood on December 3, 2026: after the December 2 close near
$58,935, Bitcoin flushed to an intraday low of $50,855 on
December 3 on NSA/Cloudflare cryptography headlines, then
bounced back toward $54,500 — a fear-driven flush, not a
structural break, with buyers defending the low and spot
ETFs still taking in $190M on December 2. The forecast is a
partial retrace toward $57,000, capped by $60,000 resistance,
with a clear invalidation: a daily close below $51,000.
"""

import os
import sys

FORECAST = (
    "Bitcoin closes December 6 at $56,400. "
    "The December 3 flush to $50,855 was fear, not structure: "
    "buyers defended the low and spot ETFs still took in $190M "
    "on December 2. "
    "Expect a retrace toward $57,000, capped by $60,000 resistance. "
    "Call is dead if the daily close breaks $51,000."
)


def main() -> int:
    if not (1 <= len(FORECAST) <= 280):
        print(f"forecast length {len(FORECAST)} out of range 1-280",
              file=sys.stderr)
        return 1
    if FORECAST != FORECAST.strip():
        print("forecast has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the forecast, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)
    # Read back and verify: the file must hold exactly the forecast.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != FORECAST:
        print("entry.txt does not match the forecast after writing",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

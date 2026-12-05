#!/usr/bin/env python3
"""Entry for make.fun: "Bitcoin Prediction Price Tomorrow".

Writes one short Bitcoin price forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

Target: the close of Sunday, December 6 -- the day after entries close
(December 5, 22:20 WITA) -- as the brief requires. December 6, 2026
is a Sunday (verified with `date`). The text is 268 characters
(gate 1-280); two local runs produce byte-identical entry.txt.

Why this replaces the live $52,000 call (submission 01a23f9a,
written when BTC sat near $51,471): the tape has broken every leg
that call stood on. Dec 4 closed near $45,358 (-14.0%) after
crashing through the old $50,855 panic low, and Dec 5 printed a
$41,541 flash low -- so $52,000 would now need +17% in a day, and
the old thesis (Dec 2 $190.2M ETF inflow, holders underwater at
$52,848) is dead: Dec 3 saw $715.6M of spot-ETF outflows instead,
and realized price is now ~$53,500, far above the tape.

The new call is built on the Dec 5 ~15:00 WITA tape (Finnhub /
CoinGecko / CoinMarketCap via public search, cross-checked across
three outlets):

- The $41,541 low was forced selling, not a verdict: $3.7B of
  positions liquidated in 24h (85% longs), on an unverified
  quantum-scare post that OpenAI scientist Dan Roberts denied the
  same evening ("Can confirm we do not have this result"), and the
  14-day RSI printed ~12.7 -- extreme oversold.
- The number follows from the tape: the Dec 3 high was $59,642,
  so the 23.6% retracement of the $59,642-$41,541 flush is $45,813
  (verified by hand: 41,541 + 0.236 x 18,101). A weekend
  short-covering bounce to just above that first Fib level is
  $46,000 -- +10.7% off the low, +3.4% from ~$44,500 now, only
  +1.4% above the Dec 4 close, and still -13% below the Dec 4 open.
- It is a bounce, not a V: $46,000 sits capped under the $47,500
  breakdown ledge (the level price held right before the final
  Friday flush), with real headwinds above it -- Dec 3 ETF
  outflows of $715.6M and holders deep underwater at ~$53,500
  realized price.
- Risk is named with a cleaner kill level than the old $50,855
  (now meaningless, broken twice): a daily close below the
  $41,541 flash low itself, with $40,000 -- the psychological
  level every desk is watching -- next.

All tape figures above were verified against live public sources
on Dec 5 ~15:00 WITA (Finnhub daily candles, CoinMarketCap,
BitKan Spotlight, CryptoTimes/CoinGlass); the Fib level was
recomputed by hand in this session, not copied from any outlet.
"""

import os
import sys

TEXT = (
    "Bitcoin closes Sunday, Dec 6 at $46,000. The $41,541 low was a "
    "liquidation flush: $3.7B sold on a debunked quantum scare, RSI "
    "12.7. Short-covering retraces 23.6% of the $59,642-$41,541 drop "
    "($45,813) to $46,000, capped under $47,500. Wrong below $41,541; "
    "then $40,000."
)


def main() -> int:
    if not (1 <= len(TEXT) <= 280):
        print(f"text length {len(TEXT)} out of range 1-280", file=sys.stderr)
        return 1
    if TEXT != TEXT.strip():
        print("text has leading/trailing whitespace", file=sys.stderr)
        return 1
    # Brief completeness: a firm price call plus an explicit kill level.
    if "$46,000" not in TEXT or "$41,541" not in TEXT:
        print("text is missing the price call or the kill level", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Read back and verify: the file must hold exactly the text, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        print("entry.txt does not match the text after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

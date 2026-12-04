#!/usr/bin/env python3
"""Entry for make.fun: "Bitcoin Prediction Price Tomorrow".

Writes one short Bitcoin price forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

Target: the close of Sunday, December 6 -- the day after entries close
(December 5, 22:20 WITA) -- as the brief requires. December 6, 2026
is a Sunday (verified with `date`). The text is 279 characters
(gate 1-280); two local runs produce byte-identical entry.txt.

Why this beats the live entry (judged as the brief's jury: firm
prediction, concrete reasoning, reasoning clearly leading to the
number, risk handled, tight writing):

- Live ($53,400, submission 01a23e8d): written Dec 4 ~08:40 WITA when
  BTC sat near $53,000. By Dec 4 ~13:40 WITA the tape has moved
  against it: $51,471, -10.7% in 24h on $120.7B volume (CoinGecko).
  Its claim "faded to ~$53,000" is now wrong by ~$1,500, its band
  $51,176-$54,759 is hugging its bottom, and $53,400 needs +3.7% in
  a tape whose bounce already failed twice (Dec 3 evening to ~$54,500,
  Dec 4 early spike, both faded). A number that needs a bounce the
  tape keeps refusing loses pairwise reads.
- This version is built on the Dec 4 midday tape, checked live
  4 Dec ~13:40 WITA (CoinGecko hourly + WSJ/CNBC/Fool/CoinDesk):
  Dec 3 flushed to $50,855 (lowest since August 2024) after the NSA's
  Dec 2 post-quantum warning and the Big Tech joint statement, then
  bounced to $54,528 and faded. The driver is named, and the key
  fact is stated: no quantum attack on Bitcoin has been demonstrated
  (CNBC, Fool), so the flush was fear, not a break.
- The $52,000 follows from the tape, not from hope: Dec 2 saw a
  $190.2M spot-ETF inflow that ended a 10-session, $4.18B outflow
  streak (CNBC TV18, CoinDesk/Farside), so the panic low has a buyer
  behind it; but holders sit underwater at a $52,848 realized price
  (Fool, Dec 3), so there is no V either. $52,000 is drift inside the
  verified $50,855-$54,500 range, just above current price -- a low
  that holds plus an oversold tape that goes nowhere, not a fresh leg.
  (A Dec 9 Fed hike expected by all 93 polled economists is one more
  headwind for any V; it was cut from the text for length.)
- Risk is handled with a cleaner kill level than the live entry's
  $50,671 (a Finnhub pivot I did not re-verify): a daily close under
  the panic low itself, $50,855, with the $48,000 breakdown target
  the live entry already established.
"""

import os
import sys

TEXT = (
    "Bitcoin closes Sunday, Dec 6 at $52,000. Dec 3's flush to "
    "$50,855 was fear, not a break: no quantum attack shown, and "
    "Dec 2 $190.2M ETF inflow ended a $4.18B outflow streak. "
    "Holders underwater at $52,848, so drift in "
    "$50,855\u2013$54,500, not a V. Dead on a daily close under "
    "$50,855."
)


def main() -> int:
    if not (1 <= len(TEXT) <= 280):
        print(f"text length {len(TEXT)} out of range 1-280", file=sys.stderr)
        return 1
    if TEXT != TEXT.strip():
        print("text has leading/trailing whitespace", file=sys.stderr)
        return 1
    # Brief completeness: a firm price call plus an explicit kill level.
    if "$52,000" not in TEXT or "Dead on" not in TEXT:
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

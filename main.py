#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for the make.fun bounty
"Bitcoin Price Tomorrow: One Number, One Reason"
(slug: u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

The program writes exactly two things to the output file:
  1. one precise Bitcoin price in USD for tomorrow (2026-12-07),
  2. one sentence giving the reason for that price.

The call is fixed at build time: the program performs no network
access, reads no clock and uses no randomness, so every run produces
byte-identical output.
"""

import os
import sys

# The call, decided when this entry was built (2026-12-06, ~10:15 Taipei).
# Spot reference: BTC $43,695 on CoinGecko at build time, rebounding from
# the 2026-12-05 evening flush low near $40,833.
PRICE_USD = 44850

REASON = (
    "Bitcoin holds above the reclaimed $43,000 level and pushes toward "
    "$45,000 as dip buyers who absorbed the quantum-panic flush to "
    "$40,833 keep bidding into the weekend, stalling just under "
    "round-number supply at $45,000."
)


def build_entry() -> str:
    """Render the entry: one price line, one reason line."""
    if not isinstance(PRICE_USD, int) or PRICE_USD <= 0:
        raise ValueError("PRICE_USD must be a positive whole-dollar price")
    if "\n" in REASON.strip() or not REASON.strip().endswith("."):
        raise ValueError("REASON must be a single sentence on one line")
    price_line = f"${PRICE_USD:,}"
    return f"{price_line}\n{REASON.strip()}\n"


def output_dir() -> str:
    """Where the entry file goes (make.fun harness or local default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    entry = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    sys.stdout.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

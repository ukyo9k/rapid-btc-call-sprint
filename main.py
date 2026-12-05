#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed Bitcoin price call.

The call below was written on 2026-12-05 (07:50 WIB) after checking the live
market: BTC had just bounced to ~$45,000 after printing a $42,000 intraday low
on Binance, down ~15% in 24 hours, with record $715.6M spot-ETF outflows on
Dec 3, $3.62B of leveraged liquidations in 24 hours, and the next large
holder-cost concentration sitting near $40,000 below the $44,000 shelf.

Running this program writes exactly that one line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Deterministic: no clock,
no network, no randomness — two runs produce byte-identical output.
"""

import os
import sys

CALL = (
    "Bitcoin breaks $44,000 and slides to $40,000 by Monday as record ETF "
    "outflows and $3.6B of liquidations keep forced selling alive."
)

# Validate the call once, at import time, so a bad edit fails loudly
# instead of shipping an entry the gate would refuse.
assert 1 <= len(CALL.strip()) <= 160, "call must be 1-160 characters"
assert CALL.strip() == CALL, "call must not carry leading/trailing space"


def main() -> int:
    text = CALL.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write atomically: a temp file in the same directory, then rename,
    # so entry.txt is never observed half-written.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

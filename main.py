#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price call for the Binance BTC/USDT daily close at
00:00 UTC on 7 Dec 2026, plus one sentence of reasoning, to /output/entry.txt.

Call grounded in live tape at build time (5 Dec 2026 ~23:31 WIB, CoinGecko):
BTC $42,275, down 17.2% in 24h after a liquidation flush from ~$51,000.
The call is a relief bounce back to the breakdown level — not a new high,
just the tape retracing to the level it broke through on the way down.
"""

import os

ENTRY = (
    "Bitcoin closes at $44,500. "
    "After the 17% liquidation flush to $42,275, short-covering and dip "
    "buyers reclaim the $44,500 breakdown level that held as support all morning."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

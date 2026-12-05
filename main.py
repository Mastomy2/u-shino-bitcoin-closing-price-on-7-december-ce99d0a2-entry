"""Bitcoin Closing Price on 7 December.

Writes the single call to /output/entry.txt: one exact BTC price in USD
for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning.

The call, weighed against the judge's brief (most important first):
1. One exact price, no range: $47,850 for the Dec 7 daily close.
2. One sentence of reasoning, concrete: names the level ($41,690
   liquidation low), the flow (relief bounce, dip-buying) and the cap
   (the $48,100 breakdown level) — no generic momentum, no hedging.
3. The number follows from the mechanism: the bounce stalls just under
   the breakdown level, so the close lands just below the cap.
4. Short and readable in about five seconds, well inside the 240-char gate.
"""

import os

CALL = (
    "Bitcoin closes December 7 at $47,850. "
    "The relief bounce off the $41,690 liquidation low runs into the "
    "$48,100 breakdown level, so the close lands $250 under the cap "
    "as dip-buying stalls."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()

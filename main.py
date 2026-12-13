"""Bitcoin next-Friday call: one number, one reason.

Anchored to 2026-12-13 real data: spot ~$47,811 after Dec 10's flush
from $50,432 to a $46,693 Binance low, Q4 long liquidations past
$10B, ETF outflow streak ended, Dec 12 high $48,288 the ceiling.
One exact number, a dated check time, an invalidation level with the
exchange named -- no range, no second target.
"""

import os

# Spot reference at writing: $47,811 on 2026-12-13 01:34 UTC.

ENTRY = (
    "$49,240 by Friday 16:00 UTC: Dec 10's flush to $46,693 on Binance "
    "cleared $10B of Q4 longs, ETF outflows just ended, and $48,288 is "
    "the only ceiling left; invalid under $46,690."
)


def main() -> None:
    # Print for local runs; the grader reads /output/entry.txt.
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

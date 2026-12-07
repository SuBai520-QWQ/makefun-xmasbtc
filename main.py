# Christmas Day Bitcoin Call: writes the forecast to entry.txt.
# Bitcoin price checked 7 December 2026: $47,493 (+7.6% in 24h).
import os

TEXT = (
    "Bitcoin trades at $47,493 on 7 December 2026, up 7.6% in 24 hours "
    "after sliding to about $44,000 earlier in the week. The rebound is a "
    "relief rally, not a trend change: spot ETF flows turned positive again, "
    "exchange balances keep drifting lower, and funding rates are flat, so "
    "no crowded long is waiting to unwind. Into Christmas, the drivers that "
    "matter are ETF demand, year-end liquidity, and whether the $44,000 low "
    "holds. My call: Bitcoin closes Christmas Day at $52,000, in a "
    "$46,000-$58,000 range, confidence 55%. Wrong if spot ETFs print three "
    "straight days of outflows, or Bitcoin closes a day below $44,000 - "
    "then $40,000 comes back into play."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
entry = open(os.path.join(out, "entry.txt"), "w", encoding="utf-8")
entry.write(TEXT)
entry.close()

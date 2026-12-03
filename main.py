"""Bitcoin Prediction Price Tomorrow — entry program (Akun 1).

Writes one short text forecast to /output/entry.txt: a definite
Bitcoin close price for 6 December plus two sentences of reasoning
that build a chain from cause to price and name the invalidation.

The forecast: BTC closes 6 December at $55,150. The flush bottomed
at $52,000 after breaking $57,300 support, so a 61.8% retracement of
that $5,300 range lands at $55,275 — the close sits just under it.
Wrong if $52,000 breaks; then $50,800 follows.
"""

import os


ENTRY = (
    "Bitcoin closes 6 December at $55,150. "
    "The flush bottomed at $52,000 and broke $57,300 support, "
    "so a 61.8% retrace of that $5,300 range lands at $55,275. "
    "Wrong if $52,000 breaks; then $50,800 follows."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()

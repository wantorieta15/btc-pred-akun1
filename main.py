# REVISER: structural rewrite of btc-pred-akun1 for u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe — entry output unchanged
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


class FlushRange:
    """The $57,300 -> $52,000 flush range the forecast is built on."""

    def __init__(self, top, bottom):
        self.top = top
        self.bottom = bottom

    @property
    def size(self):
        return self.top - self.bottom

    def retracement(self, ratio):
        return self.bottom + ratio * self.size


class Forecast:
    """One definite close call plus its cause-to-price chain."""

    CLOSE_DATE = "6 December"
    CLOSE_PRICE = 55150
    RETRACE_RATIO = 0.618
    INVALIDATION = 52000
    NEXT_TARGET = 50800

    def __init__(self, price_range):
        self.price_range = price_range

    @property
    def retrace_level(self):
        return int(self.price_range.retracement(self.RETRACE_RATIO))

    def validate(self):
        # The retrace level named in the entry must match the model.
        assert self.retrace_level == 55275, self.retrace_level
        assert self.CLOSE_PRICE < self.retrace_level
        assert self.INVALIDATION == self.price_range.bottom

    def render(self):
        return ENTRY


ENTRY = (
    "Bitcoin closes 6 December at $55,150. "
    "The flush bottomed at $52,000 and broke $57,300 support, "
    "so a 61.8% retrace of that $5,300 range lands at $55,275. "
    "Wrong if $52,000 breaks; then $50,800 follows."
)


class EntryWriter:
    """Writes the rendered forecast to entry.txt with world-readable mode."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def resolve_path(self):
        os.makedirs(self.out_dir, exist_ok=True)
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        path = self.resolve_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
        return path


def build_forecast():
    """Assemble the range model and the validated forecast from it."""
    price_range = FlushRange(top=57300, bottom=52000)
    forecast = Forecast(price_range)
    forecast.validate()
    return forecast


def entry_length(text):
    """Character count of the rendered entry (gate: 1-280 chars)."""
    return len(text)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    forecast = build_forecast()
    text = forecast.render()
    writer = EntryWriter(output_dir())
    path = writer.write(text)
    print("wrote %s (%d chars)" % (path, entry_length(text)))


if __name__ == "__main__":
    main()

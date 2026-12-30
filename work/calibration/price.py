"""Anthropic original 2(a) sensitivity. USD, 30 December 2026. No network."""

from decimal import Decimal as D, ROUND_FLOOR, ROUND_HALF_UP

from work.stats.route_prices import SCENARIOS


# Proposed roles only. No fallback to aliases or to another provider.
MODELS = ("claude-haiku-5-5", "claude-haiku-4-5-20251001", "claude-sonnet-5-6")
RATES = ((D(".10"), D(".50")), (D("1"), D("5")), (D("2"), D("10")))
SIZE = 600
CAP = D("9")
LEGACY = (8500, 8500, 14000)


def quote(input_lengths, output_tokens, *, batch):
    """Three uncached equal-size workloads. Include thinking in output counts.

    Lengths are scenario assumptions per call. The per-call helper permits a
    measured workload to be priced by accumulating its calls separately.
    """
    if len(input_lengths) != len(MODELS):
        raise ValueError("three input lengths required")
    return tuple(SIZE * per_call(m, n, output_tokens, batch=batch)
                 for m, n in zip(MODELS, input_lengths, strict=True))


def per_call(model, read, written, *, batch):
    if type(batch) is not bool or any(type(x) is not int or x < 0 for x in (read, written)):
        raise ValueError("explicit batch setting and nonnegative integer counts required")
    if read > 100_000:
        raise ValueError("out of scope for this short-input price table")
    prompt, completion = RATES[MODELS.index(model)]
    return (prompt * read + completion * written) / (2_000_000 if batch else 1_000_000)


def previous_remainder():
    """Remove the 600 old three-judge calls exactly once, preserving all other assumptions."""
    old = SCENARIOS[3]  # Hosted DeepSeek, batch Luna and batch Mistral
    removed = SIZE * (old.first.per_call(8500, 300) + old.second.per_call(8500, 300)
                      + old.third.per_call(14000, 300))
    return old.costs()["early"] - removed


def equal_input_limit(output_tokens, reserve):
    """Illustrative break-even for identical counts per judge, no cache or fees."""
    baseline = reserve + sum(quote((0, 0, 0), output_tokens, batch=True))
    if reserve < 0 or baseline > CAP:
        raise ValueError("invalid reserve or insufficient for assumed output")
    step = sum(quote((1, 1, 1), 0, batch=True))
    return int(((CAP - baseline) / step).to_integral_value(rounding=ROUND_FLOOR))


def usd(amount):
    return str(amount.quantize(D(".01"), rounding=ROUND_HALF_UP))


if __name__ == "__main__":
    reserve = previous_remainder()
    for lengths in (LEGACY, (8500,) * 3, (2000,) * 3):
        cost = sum(quote(lengths, 300, batch=True))
        print(lengths, "standard", usd(cost * 2), "batch", usd(cost),
              "batch plus historical reserve", usd(cost + reserve))
    print("Illustrative break-even input at 300 output", equal_input_limit(300, reserve))

"""Read-only sensitivity calculations. No network, data, job launch or API calls.

Use the historical volumes in checkpoints_cost.py, preserving their limitations.
No routing or funding decision is made here. Dollar amounts use decimal arithmetic.
"""

from dataclasses import dataclass
from decimal import Decimal as D, ROUND_HALF_UP
from typing import NamedTuple


class Rate(NamedTuple):
    prompt: D
    completion: D

    def per_call(self, read, write):
        return (read * self.prompt + write * self.completion) / 1_000_000


DS = Rate(D(".098"), D(".294"))  # Fixed hosted DeepSeek 1214 assumption
LUNA = Rate(D(".10"), D(".50"))
LUNA_BATCH = Rate(D(".05"), D(".25"))
HISTORICAL = Rate(D(".084"), D(".24"))
MISTRAL = Rate(D(".21"), D(".60"))
MISTRAL_HALF = Rate(D(".105"), D(".30"))
HYDROGEN = Rate(D("1.50"), D("7.50"))
REVIEW = D("2.30")  # Historical placeholder, workload still unresolved
REPLIES = 640 + 150 * 9
OUTPUTS = {
    "Parlant 4": (D("12"), 200),
    "CUGA": (D("5"), 400),
    "fastWorkflow": (D("5"), 250),
    "Eclipse ADL": (D("3"), 200),
    "Dify": (D("2.2"), 200),
}


@dataclass(frozen=True)
class Scenario:
    name: str
    first: Rate
    second: Rate
    third: Rate

    def costs(self):
        one = self.first.per_call(8500, 300)
        pair = one + self.second.per_call(8500, 300)
        tie = self.third.per_call(14000, 300)
        early = 840 * one + 2000 * pair + 900 * tie + REVIEW
        new_mix = 320 * (pair + tie)
        repair = 600 * pair
        # A fresh 2(a) includes Mistral alone on all 600 alongside the panel.
        full_a = repair + 600 * tie
        main = (7 * 640 + 160 + 6 * 50 + 2 * 160) * pair + (1280 + 300) * tie
        # Sensitivity only. Neither this scoring route nor its coverage is settled.
        extra_panel = 7 * 150 * 9 * pair
        return dict(early=early, with_mix=early + new_mix, with_repair=early + repair,
                    with_both=early + new_mix + repair,
                    with_a_repeat=early + full_a, with_mix_a=early + new_mix + full_a,
                    main=main, with_extra_panel=main + extra_panel)


SCENARIOS = (
    Scenario("Old sheet", DS, LUNA, HISTORICAL),
    Scenario("Standard judges", DS, LUNA, MISTRAL),
    Scenario("Mistral half rate", DS, LUNA, MISTRAL_HALF),
    Scenario("Two batch rates", DS, LUNA_BATCH, MISTRAL_HALF),
    Scenario("Direct DeepSeek off-peak", Rate(D(".15"), D(".60")), LUNA, MISTRAL),
    Scenario("Direct DeepSeek peak", Rate(D(".30"), D("1.20")), LUNA, MISTRAL),
)


def two_readers(papers, prompt, output):
    """Sensitivity only. Replace, never add to, the old reading allowance."""
    if min(papers, prompt, output) < 0:
        raise ValueError("invalid review workload")
    scenario = SCENARIOS[3]
    reading = papers * (scenario.first.per_call(prompt, output)
                        + scenario.second.per_call(prompt, output))
    return reading, scenario.costs()["early"] - REVIEW + reading


def gpu_costs(tps=D("525"), hourly=D("2.69")):
    """Historical generation volumes, before service, storage and retry overhead."""
    if tps <= 0 or hourly < 0:
        raise ValueError("invalid rental assumptions")
    plain, second = D("1.6") * 200, D("3.2") * 200
    five = sum(calls * tokens for calls, tokens in OUTPUTS.values())
    early = plain * (120 + 640 + 160) + second * 120 + five * 265 + 400 * 2 * 300
    main = (five + plain + second) * REPLIES + plain * 160 + 6 * 200 * 5 * 250 + 2 * 160 * 4 * 300
    def cost(tokens, hours):
        return hourly * (tokens / tps / 3600 + D(hours))
    return cost(early, "2.3"), cost(main, "3"), cost(320 * plain, ".4")


def explorer(prompt_tokens):
    """One chosen arm only. Call counts and lengths are illustrative Qwen assumptions."""
    if prompt_tokens < 0:
        raise ValueError("invalid prompt length")
    return {name: REPLIES * calls * HYDROGEN.per_call(prompt_tokens, length)
            for name, (calls, length) in OUTPUTS.items()}


def show(amount):
    return str(amount.quantize(D(".01"), rounding=ROUND_HALF_UP))


def main():
    print("USD scenarios only. No approved price, cap change, or service call.")
    for scenario in SCENARIOS:
        print(scenario.name, {key: show(price) for key, price in scenario.costs().items()})
    for prompt in (8500, 15000):
        print("Illustrative two readers, total 1-4 at", prompt, "input tokens",
              [show(v) for v in two_readers(1904, prompt, 300)])
    print("GPU 1-4, 5A and harder mix", [show(v) for v in gpu_costs()])
    for prompt in (0, 1000, 4000):
        print("5B input tokens/call", prompt, {k: show(v) for k, v in explorer(prompt).items()})


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cost calculator for the front-desk agent test. No network, no AI calls.

Run:      python3 first_cost.py                 (all price options, 1 and 3 tries)
Change:   python3 first_cost.py --tries 2 --arms 5 --calls 2.5 --thinking 500
Prices:   official pages opened 27 Dec 2026, see 08-prices-models.md for each URL.
All prices are US dollars per 1 million tokens.
"""
import argparse

# ---------------------------------------------------------------- test design
ARMS = 5                       # 4 frameworks + 1 plain prompt
ANSWERABLE, UNANSWERABLE, TRICK = 400, 150, 100
REPEAT_QUESTIONS, WORDINGS, REPEAT_TRIES = 60, 5, 4

# ---------------------------------------------------------------- tokens
CALL_IN = 6000                 # input tokens per model call (handbook)
CALL_OUT = 200                 # visible output tokens per model call
CALLS_PER_ANSWER = (1.5, 2.5, 5.0)
JUDGE_IN, JUDGE_OUT, JUDGES = 7500, 300, 2

# ---------------------------------------------------------------- caching (ASSUMPTIONS)
AGENT_HIT = 0.90               # share of agent input read from cache (same handbook every call)
JUDGE_HIT = 0.75               # share of judge input read from cache (handbook 6,000 of 7,500, less misses)

# name: (input, output, cached input, cache-write multiplier, cheap-tier multiplier, cheap tier name)
# "cheap tier" = half-price Batch or Flex. An agent makes several calls that wait for each
# other, so Batch does not fit it; Flex (normal call, slower) does. None = no such tier found.
# (DeepInfra advertises Flex at 0.8x, but "availability varies by model"; not confirmed for these.)
AGENT = {
    "Qwen3.8-27B  DeepInfra":        (0.15, 1.875, 0.0375, 1.0, None, ""),
    "Qwen4-35B-A3B  DeepInfra":      (0.06, 0.36, 0.003, 1.0, None, ""),
    "Gemma-4-31B  DeepInfra":        (0.20, 0.40, 0.20, 1.0, None, ""),
    "GPT-6 Luna  (OpenAI small)":    (0.10, 0.50, 0.01, 1.25, 0.5, "flex"),
    "Claude Haiku 5.5  (small)":     (0.10, 0.50, 0.01, 1.25, None, ""),
    "Gemini 3.5 Flash-Lite (small)": (0.30, 2.50, 0.03, 1.0, 0.5, "flex"),
    "GPT-6.1 Terra  (OpenAI mid)":   (1.00, 5.00, 0.05, 1.25, 0.5, "flex"),
    "Gemini Hydrogen  (Google mid)": (1.50, 7.50, 0.075, 1.0, 0.5, "flex"),
    "Claude Sonnet 5.6  (mid)":      (2.00, 10.0, 0.10, 1.25, None, ""),
    "GPT-6.2 Sol  (OpenAI)":         (2.00, 10.0, 0.10, 1.25, None, ""),
    "Gemini Carbon  (Google top)":   (4.00, 20.0, 0.20, 1.0, 0.5, "flex"),
    "Claude Opus 5.6  (top)":        (4.00, 20.0, 0.20, 1.25, None, ""),
    "GPT-6.3 Astra  (OpenAI top)":   (8.00, 40.0, 0.40, 1.25, None, ""),
}
# Judges make one call per answer, so Batch (half price) fits.
JUDGE = {
    "GPT-6 Luna":               (0.10, 0.50, 0.01, 1.25, 0.5),
    "Claude Haiku 5.5":         (0.10, 0.50, 0.01, 1.25, 0.5),
    "DeepSeek-V4.1-Flash-1214": (0.098, 0.294, 0.0029, 1.0, 1.0),
    "Gemini 3.5 Flash-Lite":    (0.30, 2.50, 0.03, 1.0, 0.5),
    "GPT-6.1 Terra":            (1.00, 5.00, 0.05, 1.25, 0.5),
    "Gemini Hydrogen":          (1.50, 7.50, 0.075, 1.0, 0.5),
    "Claude Sonnet 5.6":        (2.00, 10.0, 0.10, 1.25, 0.5),
}
JUDGE_PAIRS = [
    ("GPT-6.1 Terra", "DeepSeek-V4.1-Flash-1214"),      # recommended
    ("Gemini Hydrogen", "DeepSeek-V4.1-Flash-1214"),    # when an OpenAI model is tested
    ("GPT-6 Luna", "DeepSeek-V4.1-Flash-1214"),         # cheapest
    ("GPT-6.1 Terra", "Gemini Hydrogen"),
    ("Claude Sonnet 5.6", "GPT-6.1 Terra"),
]

# ---------------------------------------------------------------- rented GPU
# Output tokens/s measured by Spheron (sells GPU rental), Qwen3.8-27B-FP8 on vLLM, 20-21 Nov 2026,
# 32 requests at once (L40S: 8), short prompts that hit the prefix cache:
# https://www.spheron.network/tools/llm-benchmarks/models/qwen3-8-27b/
# Hourly price: https://www.runpod.io/pricing (Secure Cloud), page dated 15 Dec 2026.
GPU = {
    "RTX PRO 6000 96GB": (2.69, 1050),
    "H100 SXM 80GB":     (4.39, 1831),
    "RTX 6000 Ada 48GB": (1.09, 528),
    "L40S 48GB":         (1.09, 181),
}
GPU_DERATE = 0.5               # ASSUMPTION: we reach half the published speed
# Worst case, no prefix cache: 1,567 output tokens/s with 1,024 in + 512 out = 4,701 tokens/s read+written.
# Same model file, 1x RTX PRO 6000, vLLM 0.34.0, thinking off, 128 requests at once, 23 Nov 2026:
# https://github.com/spheronai/research/blob/main/2026-11-23-qwen38-27b-quantization/REPORT.md
NOCACHE_TOTAL_TPS = 4701
SETUP_HOURS = 3                # ASSUMPTION: start, download, smoke test, per rental
DISK_GB, DISK_PRICE_MONTH = 100, 0.10


def answers(arms, tries, fraction=1.0):
    main = arms * round((ANSWERABLE + UNANSWERABLE + TRICK) * fraction) * tries
    repeat = arms * round(REPEAT_QUESTIONS * fraction) * WORDINGS * REPEAT_TRIES
    return main, repeat


def money(calls, tin, tout, price, hit, tier):
    """Return cost for `calls` calls. hit = cached share of input; tier = price multiplier."""
    pin, pout, pcache, write = price[:4]
    if hit == 0:
        inp = tin * pin
    else:
        inp = tin * (hit * pcache + (1 - hit) * pin * write)
    return calls * (inp + tout * pout) / 1e6 * tier


def report(a, tries):
    main, repeat = answers(a.arms, tries, a.fraction)
    n = main + repeat
    out = CALL_OUT + a.thinking
    print(f"\n{'=' * 100}\n{a.arms} arms, {tries} tries: {main:,} main + {repeat:,} repeat = {n:,} answers"
          f"  |  {CALL_IN:,} in + {out:,} out per call\n{'=' * 100}")
    calls_list = [a.calls] if a.calls else CALLS_PER_ANSWER
    print("AGENT cost, US$   " + " " * 14 + "".join(f"| {c} calls/answer: list, cache, cache+flex " for c in calls_list))
    for name, p in AGENT.items():
        row = f"{name:<32}"
        for c in calls_list:
            k = n * c
            lst = money(k, CALL_IN, out, p, 0, 1)
            cch = money(k, CALL_IN, out, p, AGENT_HIT, 1)
            flx = money(k, CALL_IN, out, p, AGENT_HIT, p[4]) if p[4] else None
            row += f"| {lst:>11.2f} {cch:>9.2f} {(f'{flx:.2f}' if flx is not None else 'n/a'):>9}       "
        print(row)
    print(f"\nJUDGE cost, US$ ({JUDGES} judges x {n:,} answers, {JUDGE_IN:,} in + {JUDGE_OUT + a.judge_thinking} out)"
          "      list     cache   cache+batch")
    for pair in JUDGE_PAIRS:
        t = [0, 0, 0]
        for j in pair:
            p = JUDGE[j]
            jo = JUDGE_OUT + a.judge_thinking
            t[0] += money(n, JUDGE_IN, jo, p, 0, 1)
            t[1] += money(n, JUDGE_IN, jo, p, JUDGE_HIT, 1)
            t[2] += money(n, JUDGE_IN, jo, p, JUDGE_HIT, p[4])
        print(f"  {' + '.join(pair):<62}{t[0]:>9.2f} {t[1]:>9.2f} {t[2]:>11.2f}")
    print("\nRENTED GPU, Qwen3.8-27B-FP8 on vLLM: hours and US$ "
          f"(published speed x {GPU_DERATE}, + {SETUP_HOURS} h set-up)")
    for g, (rate, tps) in GPU.items():
        row = f"  {g:<20}${rate}/h "
        for c in calls_list:
            h = n * c * out / (tps * GPU_DERATE) / 3600 + SETUP_HOURS
            disk = DISK_GB * DISK_PRICE_MONTH / 730 * h
            row += f"| {c} calls: {h:6.1f} h ${h * rate + disk:7.2f} "
        print(row)
    row = "  RTX PRO 6000, worst case: no prefix cache "
    for c in calls_list:
        h = n * c * (CALL_IN + out) / (NOCACHE_TOTAL_TPS * GPU_DERATE) / 3600 + SETUP_HOURS
        row += f"| {h:6.1f} h ${h * GPU['RTX PRO 6000 96GB'][0]:7.2f} "
    print(row)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arms", type=int, default=ARMS)
    ap.add_argument("--tries", type=int, nargs="+", default=[1, 3])
    ap.add_argument("--fraction", type=float, default=1.0, help="share of the questions to use, e.g. 0.1 for a pilot")
    ap.add_argument("--calls", type=float, help="model calls per answer (default: 1.5, 2.5 and 5)")
    ap.add_argument("--thinking", type=int, default=0, help="extra hidden thinking tokens per agent call")
    ap.add_argument("--judge-thinking", type=int, default=0, help="extra hidden thinking tokens per judge call")
    a = ap.parse_args()
    for t in a.tries:
        report(a, t)

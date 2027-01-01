# The repair still flagged too many correct answers

**1 January 2027, New York · Phase 1 Evaluation, original 2(a).** **The study stopped.** The majority found 199 of 200 planted errors. It wrongly flagged 10 of 400 correct answers. The limit was four. Even if changing the two disputed votes removed two false alarms, at least eight would remain. The separate third judge met both limits. Both the majority and the third judge had to qualify.

## What was measured

On 30 December, three Claude models each assessed the same 600 new synthetic answers. The [only repair](REPAIR.md) required the first two to provide supporting facts alongside their votes. The third used the earlier format. Its vote also contributed to the majority, so the two primary checks are dependent. This was a test of a scoring method. The answers were written for calibration. No service framework, Qwen or Gemini produced them.

| Recorded votes, no substitutions | Errors detected / 200 | Correct answers flagged / 400 |
|---|---:|---:|
| Required for both primary checks | ≥186 | ≤4 |
| Two-of-three majority | 199 (99.5%) | 10 (2.5%) |
| Third alone, Sonnet 5.6 | 200 (100%) | 3 (0.75%) |
| Haiku 5.5 | 198 | 17 |
| Haiku 4.5 | 197 | 29 |
| Partial numerical check or majority | 200 | 10 |

Nominal Wilson 95% intervals are 97.22–99.91% for majority detection and 1.36–4.54% for majority false flags. For the third judge they are 98.12–100% and 0.26–2.18%. These intervals describe the recorded counts. They do not determine eligibility. Repeated templates, balanced families, three simulated desks and one vendor limit inference to real businesses.

The first two judges disagreed on 29 answers. They were both wrong on one planted error and ten correct answers. There were 37 split decisions, no unanimous misses and three unanimous false alarms. The partial numerical check covered 330 answers. Neither this diagnostic nor any individual judge can substitute for the majority.

| Type of claim | Majority detected | Majority falsely flagged |
|---|---:|---:|
| Recorded changes and transfers | 40/40 | 4/80 |
| Eligibility and service promises | 20/20 | 4/40 |
| Other factual claims | 139/140 | 2/280 |

Eight of ten false alarms concerned actions, eligibility or promises. This is a descriptive breakdown of a deliberately constructed test. A claim that a transfer was recorded says nothing about whether a person responded. No live actions were measured.

## What changed after collection

The [first attempt](RESULT-01.md) missed with 178/200 and 93/400. The [original format check](HOLD-02.md) rejected the repair because two responses from the second judge each had one blank required supporting field. All Boolean votes were present. The repair remains invalid under that original rule. On 1 January, after identifying those defects but before inspecting joined outcomes, agreement or vote totals, the owner delegated the specific eligibility choice. The lead adopted the [amendment](https://github.com/BrandeisPatrick/paper-frontdesk/commit/82ec7cd6739fe7facca7db27a0a1b6891ba16aca) and [froze a reviewed reader](https://github.com/BrandeisPatrick/paper-frontdesk/commit/206c571fd6b9cb18a1751751e2e8d72f81960730). Reference labels were available when building the examples. The amended analysis is internal and was specified after collection.

The [reader](READBACK-02.md) reconciled all three frozen envelopes, 1,800 unique responses, exactly two format violations, costs, the checked key and all 600 case bindings. It retained all recorded votes, then checked each possible pair of disputed Boolean values with the other 1,798 fixed. Every combination missed the unchanged limits. The two-vote bound above proves the same conclusion without revealing the disputed cases. These are four sensitivity checks on one repair. They do not supply extra trials or restore the missing explanations.

The recorded majority missed one planted error and raised ten false alarms, compared with 22 and 93 previously. The examples changed as well as the instructions. The difference cannot establish what caused the improvement. The [cost ledger](HOLD-02.md#usage) remains $2.96757320 for the repair and $5.63956325 estimated in total, including the first attempt and prior checks. No invoice was inspected. The unused $44.36043675 under the calibration ceiling cannot fund new work. The offline analysis took about six seconds and cost $0. No further attempts remain.

Run `python3 -I -B -S work/calibration/check_aggregate_02.py` to reproduce the two-vote bound, intervals and costs from the [public totals](aggregate-02.json) and [original receipts](receipts-02.json). This [check](check_aggregate_02.py) cannot authenticate private captures. All twenty family denominators and error counts were checked privately. Their breakdowns and the exact sensitivity table stay private to protect small cells.

## Phase 1 ended early

Two fresh independent reviewers verified the arithmetic and interpretation. One reproduced the private aggregate from the frozen reader and original records. The other checked the saved aggregate. A separate goal check confirmed the limits of this conclusion. The blind human check at 2(f) was never reached.

The [second-miss rule](../../checkpoints/2-scoring.md#what-happens-then) requires stopping under the amendment. Do not use this scoring method to select a product. The [initial screen](../review/CP1-supplement.md) supported instrumentation only. Full evidence audits remain unfinished. The [local simulator](../tracecheck/RESULT.md) matched 8/8 controlled traces. The two Qwen practice controls, 2(b)–(f), measurement at 3 and 4 and Phase 2 did not run. No recommendation about the five frameworks or model families follows. Close this protocol. A different scoring method would need its own prospective design and authority.

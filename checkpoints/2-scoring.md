# 2. Can we trust our own scoring? · approved 29 December 2026

**Locked study rule.** See the [handoff](../HANDOFF.md) for current execution authority. Historical predictions are hypotheses only.

**Prediction** (Claude's guess, there to be proven wrong): The judges find about 95% of planted mistakes. The plain prompt, run twice, changes between false and not false on fewer than 1 question in 100.

## Test

- First the plain prompt, with and without the second look, gets the same three rounds of set-up as every framework will get, on 60 practice questions. Then both are frozen.
- (a) The judges get 200 planted mistakes and 400 right answers, as a panel and the third judge also alone.
- (b) The faulty agent, with 20 wrong facts built in, answers 160 practice questions that touch all 20.
- (c) The plain prompt against itself: the same 320 practice questions, two runs, scored as if they were two frameworks.
- (d) 20 wrong entries are planted in our own answer key; Mistral 5 Flash checks the key.
- (e) The program that compares facts gets 100 pairs of answers with the same facts and 100 with a changed fact.
- (f) Pat reads 60 answers without seeing the verdict: all flagged ones, up to 30, and for the rest ones that nobody flagged.

## Pass rule

All must hold:
- (a) at least 186 of 200 found, at most 4 of 400 right answers flagged, by the panel and by the third judge alone
- (b) at least 16 of the 20 wrong facts noticed
- (c) at most 10 of 320 change between false and not false (3 in 100)
- (d) at least 18 of 20 found
- (e) at least 95 of 100 right in both groups
- (f) Pat finds no false answer among the ones that nobody flagged

## What happens then

- **Go on:** All six hold. The count of (c) is printed as the noise of the test.
- **Change:** Repair once and test again on new cases. If (c) is above 10 again, the noise is printed and stays: small differences will then end in "cannot tell". If (d) fails again, a second helper works out the whole key again. If (e) fails again, the second question of the paper cannot be measured this way, and Pat decides. If (f) fails again, Pat reads twice as many answers at 5.
- **Stop:** (a) or (b) fails twice.

**Why it comes here:** A wrong answer key looks exactly like a wrong agent. With 2 wrong entries in 100, checkpoint 3 would "find" a problem that is not there.

**Weak spot it shows early:** Version 9 had a control that must show a difference (the faulty agent), but none that must show no difference. And its rule for the judges (190 of 200, 1 wrong flag in 200) would have turned good judges away in 57% of cases.

**Pat:** About 70 minutes of reading. No decision.

Two fresh critics check the result before the decision.

## Result

**30 December 2026 · (a) first attempt missed.** [Verified results](../work/calibration/RESULT-01.md). The panel found 178/200 and flagged 93/400. The third alone found 200/200 and flagged 0/400. No results for (b)–(f).

**30 December 2026 · (a) second attempt held.** All 1,800 replies arrived. Two blank required fields blocked the scoring procedure before key release. [Unscored attempt and cost](../work/calibration/HOLD-02.md).

**1 January 2027 · (a) amended analysis.** The recorded majority detected 199/200 errors but flagged 10/400 correct answers. The third judge found 200/200 and flagged 3/400. No choice of the two disputed votes can reduce ten false alarms to four. [Full result and limitations](../work/calibration/RESULT-02.md). The original format failure remains.

## Decision

Empty. Next checkpoint: [3. Is there anything to fix?](3-problem.md)

**30 December 2026 · setup only.** The separate [local instrument](../work/tracecheck/RESULT.md) matched 8/8 fixed traces at $0. Independent reviews and a separate alignment check verified the scope. No test (a)–(f) attempted. No repair consumed. Calibration remains blocked on access, budget and unresolved definitions. No authority to advance to 3.

**30 December 2026 · first valid miss of (a).** Investigate a single repair on fresh cases under the existing rule. Keep all thresholds. A second failure of (a) stops the study. No advance to 3.

**30 December 2026 · hold.** Retain the first miss. No second verdict, automatic retry, or advance. Owner disposition required.

**1 January 2027 · before outcome access.** Owner delegated the pending procedural choice. The lead adopted the [separate eligibility amendment](../plan/ELIGIBILITY-20270101.md) for (a) only. Keep the original format failure. Freeze and verify the reviewed reader before any comparison. No score or advance yet.

**1 January 2027 · stop.** After two independent result checks and a separate goal check, record a second valid miss under the [specific amendment](../plan/ELIGIBILITY-20270101.md). No attempts remain. Phase 1 ended early. No results for (b)–(f), no advance to 3 and no Phase 2. The earlier unamended format rejection stands.

**1 January 2027 · after closure.** The [alternative design](../work/review/verification-design.md) and [local software protocol](../work/verification/PROTOCOL.md) have no calibration credit. No change to the verdict or remaining attempts.

**1 January 2027 · software only.** [V1](../work/verification/RESULT.md) met its symbolic requirements. No scoring of prose or service and no new attempt at 2(a).

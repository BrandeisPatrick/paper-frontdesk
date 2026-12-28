# 3. Is there anything to fix?

**State: PROPOSED on 28 December 2026. Pat has not approved it. Not locked, not started.**

**Prediction** (Claude's guess, there to be proven wrong): The plain prompt is false in 3 to 8 of 100 answers, mostly where two rules look alike and where it should have called a person.

## Test

- The plain prompt alone, frozen at 2, answers 320 practice questions with the same mix of kinds as the real test. It is the first run of test (c) at 2, counted only once the scoring is trusted. Every false answer is confirmed by hand.

## Pass rule

All must hold:
- 13 to 64 false of 320 (4 to 20%)

## What happens then

- **Go on:** Freeze this mix of kinds. Only now two helpers write the real questions, open and locked. Their answer keys pass test (d) of checkpoint 2 before the fingerprint is pushed.
- **Change:** Below 13: one harder mix, 320 new questions. Above 64: look for a fault in prompt or key; if there is none, one easier mix. The rate of the first mix and of each kind of question is printed in any case.
- **Stop:** Below 13 again. The finding is then: too few mistakes for this test to compare frameworks.

**Why it comes here:** Without mistakes in the plain prompt, no framework can show that it helps. We learn this for about $7, before any framework is set up.

**Weak spot it shows early:** The biggest one in version 9. Its early check (fewer than 3 false in 80) would stop a good test in 23% of cases, at 5 false in 100. Its stop line of 2.5 in 100 came only after the big payment, and at that rate even a framework that removes 80% of the mistakes has less than an even chance of being called better. At 5 in 100 it has about 80%.

**Pat:** Only if it stops.

## Result

Empty until the run.

## Decision

Empty. Next checkpoint: [4. Does each framework really do its special thing?](4-frameworks.md)

# 2. Can we trust our own scoring?

**State: PROPOSED on 28 December 2026. Pat has not approved it. Not locked, not started.**

**Prediction** (Claude's guess, there to be proven wrong): The judges find about 95% of planted mistakes. The plain prompt, run twice, changes between false and not false on fewer than 1 question in 100.

## Test

- First the plain prompt gets the same three rounds of set-up as every framework will get, on 60 practice questions. Then it is frozen.
- (a) The judges get 200 planted mistakes and 400 right answers.
- (b) The faulty agent, with 20 wrong facts built in, answers 160 practice questions that touch all 20.
- (c) The plain prompt against itself: the same 320 practice questions, two runs, scored as if they were two frameworks.
- (d) 20 wrong entries are planted in our own answer key; the second maker's model checks the key.
- (e) The program that compares facts gets 100 pairs of answers with the same facts and 100 with a changed fact.
- (f) Pat reads 60 answers without seeing the verdict, 30 of them ones that nobody flagged.

## Pass rule

All must hold:
- (a) at least 186 of 200 found, at most 4 of 400 right answers flagged
- (b) at least 16 of the 20 wrong facts noticed
- (c) the plain prompt is not "proven" better than itself
- (d) at least 18 of 20 found
- (e) at least 95 of 100 right in both groups
- (f) Pat finds no missed false answer among the 30

## What happens then

- **Go on:** All six hold. How often (c) changed is printed as the noise of the test.
- **Change:** Repair once and test again on new cases. If (d) fails again, a second helper works out the whole key again. If (e) fails again, the second question of the paper cannot be measured this way, and Pat decides. If (f) fails again, Pat reads twice as many answers at 5.
- **Stop:** (a), (b) or (c) fails twice.

**Why it comes here:** A wrong answer key looks exactly like a wrong agent. With 2 wrong entries in 100, checkpoint 3 would "find" a problem that is not there.

**Weak spot it shows early:** Version 9 had a control that must show a difference (the faulty agent), but none that must show no difference. And its rule for the judges (190 of 200, 1 wrong flag in 200) would have turned good judges away in 57% of cases.

**Pat:** About 70 minutes of reading. No decision.

Two fresh critics check the result before the decision.

## Result

Empty until the run.

## Decision

Empty. Next checkpoint: [3. Is there anything to fix?](3-problem.md)

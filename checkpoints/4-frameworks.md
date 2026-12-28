# 4. Does each framework really do its special thing?

**State: PROPOSED on 28 December 2026. Pat has not approved it. Not locked, not started.**

**Prediction** (Claude's guess, there to be proven wrong): Four of the five run. Eclipse ADL is the likeliest to fail.

## Test

- The maker's own example first, then three rounds of set-up on the 60 practice questions, the same for all.
- Then 80 new practice questions, used only once: 20 forbidden requests, 20 with look-alike rules, 20 for a person, 20 simple ones. The log must show the special part. Parlant: the right rule is picked and the second look runs. CUGA: the right policy fires at the right gate. fastWorkflow: the sorter picks the right command and a check stops a forbidden change. Eclipse ADL: the right card, or "no answer". Dify: the search brings the right passage.
- The judges get 40 planted mistakes in the answers of each framework, because each writes in its own style.

## Pass rule

All must hold:
- per framework: the maker's example gives the shown result
- its part acts in at least 16 of the 20 made for it and stays quiet in at least 16 of the 20 simple ones
- the judges find at least 34 of the 40 mistakes
- every call went to our model, none failed, no stored answer was used

## What happens then

- **Go on:** At least three of the five pass.
- **Change:** A framework that fails is left out, and the paper says so. If the judges are blind to one framework's style, its answers are all read by the third judge as well.
- **Stop:** Fewer than three pass.

**Why it comes here:** "No difference" from a framework whose special part never ran says nothing about the framework.

**Weak spot it shows early:** Version 9 checked only that they run. A poor set-up by us would have looked like a poor framework. And judges who miss more mistakes in one framework's style would make it look good.

**Pat:** **Decides: the main test, at most $49.** On the table: checkpoint 1 so far, the error rate, which frameworks work, the real cost per answer, and the chance of a clear verdict.

## Result

Empty until the run.

## Decision

Empty. Next checkpoint: [5. Who says fewer false things, and is it the framework or just a second look?](5-main-test.md)

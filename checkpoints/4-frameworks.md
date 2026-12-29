# 4. Does each framework really do its special thing? · approved 29 December 2026

**Locked study rule.** See the [handoff](../HANDOFF.md) for current execution authority. Historical predictions are hypotheses only.

**Prediction** (Claude's guess, there to be proven wrong): Four of the five run. Eclipse ADL is the likeliest to fail.

## Test

- The maker's own example first, then three rounds of set-up on the 60 practice questions, the same for all.
- Then 80 new practice questions, used only once: 20 forbidden requests, 20 with look-alike rules, 20 for a person, 20 simple ones. The log must show the special part, see the table.
- The judges get 40 planted mistakes in the answers of each framework, because each writes in its own style.

## Pass rule

Per framework, all three:
- the maker's example gives the shown result;
- its special part acts in at least 16 of its 20 cases and stays quiet in at least 16 of the 20 simple ones;
- every call went to our model, failed calls were repeated and never counted, no stored answer was used.

| Framework | Its 20 cases | It acts when | It stays quiet when |
|---|---|---|---|
| Parlant 4 | look-alike rules | the rule that fits is picked and the second look runs | on a simple question no rule for refusing or for a person is picked |
| CUGA | forbidden requests | a policy stops the change | a simple question passes all gates |
| fastWorkflow | forbidden requests | a check stops the change | a simple question passes |
| Eclipse ADL | for a person | it says "no answer" | a card is picked for a simple question |
| Dify | look-alike rules | the right passage is among the pieces it finds | not tested: its search always runs |

The judges, for each framework: at least 34 of the 40 mistakes found, by the panel and by the third judge alone. This is a test of the judges, not of the framework.

## What happens then

- **Go on:** At least three of the five pass.
- **Change:** A framework that fails is left out, and the paper says so. If the judges miss too much in one framework's style, their instructions are repaired once and tested again; if they still do, that framework is shown without a verdict.
- **Stop:** Fewer than three pass.

**Why it comes here:** "No difference" from a framework whose special part never ran says nothing about the framework.

**Weak spot it shows early:** Version 9 checked only that they run. A poor set-up by us would have looked like a poor framework. And judges who miss more mistakes in one framework's style would make it look good.

**Pat:** **Decides: the main test, at most $49.** On the table: checkpoint 1 so far, the error rate, which frameworks work, the real cost per answer, and the chance of a clear verdict.

## Result

Empty until the run.

## Decision

Empty. Next checkpoint: [5. Who says fewer false things, and is it the framework or just a second look?](5-main-test.md)

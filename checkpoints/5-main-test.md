# 5. Who says fewer false things, and is it the framework or just a second look?

**PROPOSED on 28 December 2026, not approved.** (After Pat's yes this line becomes "Approved by Pat on ...", and all nine pages are locked.)

**Prediction** (Claude's guess, there to be proven wrong): At most two of the five are "better". Those with checks are less often false but pass more to a person without need. The plain prompt with a second look brings at least half of the best framework's gain. Reworded questions get the same facts in 90 to 95% of cases, in frameworks as in the plain prompt.

## Test

- 640 open questions on five desks, all ways, among them the new control: the plain prompt with one second look at its own draft. 150 questions come in five wordings, twice.
- An answer counts as false when the program or two of the three judges say so, here as everywhere. Where two compared ways get different verdicts, the third judge reads both answers too, without knowing who wrote what. If it disagrees with the verdict on more than 15 in 100 of these answers for one way, that way gets "cannot tell". Pat's 100 answers are drawn from these first.
- If two or more ways give the same "wrong" answer, the key is worked out again by someone who does not see which ways.

## Pass rule

The calculation: for each question, the plain prompt's false answer (0 or 1) minus the other way's, over the same 640 questions. Normal range at 95%, two-sided, corrected for six comparisons (five frameworks and the second look, each against the plain prompt). It is the function `low()` in `work/stats/five_power.py`.

| Label | When |
|---|---|
| **Better** | the whole range lies above zero ("proven fewer"), and as measured at most 3 points worse on each of: needless calls for a person or questions back, right and complete answers, needed hand-overs |
| **Fewer false answers, but at a price** | proven fewer, but one of the three is missed; we name it |
| **Not much better** | the same range for "half the plain prompt's false answers minus the other way's" lies wholly below zero |
| **Cannot tell** | everything else |

- **Is it the framework?** Each framework against the second look, same calculation, corrected for five. Only if it is proven less often false has it earned its price. If not: "cannot tell it from a simple second look", with the range and the price of both.
- **Steady:** the same facts in at least 95% of the reworded questions, as measured, with its range and beside the plain prompt.
- **Shown beside the label:** on how many of the five desks the way was less often false. Below four, the label says "not on all desks".

## What happens then

- **Go on:** Any result. Each way gets its label; a null result is a result.
- **Change:** Nothing. "Cannot tell" stays; we never add questions until it looks good.
- **Stop:** The plain prompt runs first, for about $3. If fewer than 16 of its 640 answers are false (2.5 in 100), we stop and Pat decides.

**Why it comes here:** You cannot explain a difference, or build on it, before you know that there is one.

**Weak spot it shows early:** Parlant makes about 12 calls per answer, the plain prompt about 2. Without the second look as a control we could praise a framework for what one more call does.

**Pat:** Reads at most 100 answers without knowing who gave them. No decision, unless it stops.

Two fresh critics check the result before the decision.

## Result

Empty until the run.

## Decision

Empty. Next checkpoint: [6. What causes the mistakes that remain, and could a part stop them?](6-causes.md)

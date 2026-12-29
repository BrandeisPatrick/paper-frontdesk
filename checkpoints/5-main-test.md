# 5. Who says fewer false things, and is it the framework or just a second look? · approved 29 December 2026

**Locked study rule.** See the [handoff](../HANDOFF.md) for current execution authority. Historical predictions are hypotheses only.

**Prediction** (Claude's guess, there to be proven wrong): At most two of the five are "better". Those with checks are less often false but pass more to a person without need. The plain prompt with a second look brings at least half of the best framework's gain. Reworded questions get the same facts in 90 to 95% of cases, in frameworks as in the plain prompt.

## 5A Framework stability

Use the same Qwen across the five frameworks and both controls. Retain the false-answer tests and stopping rules below. Preselect 30 questions per desk. Confirm equivalent wording blind. Each of the 150 questions has five wordings twice with fresh state. The first original is already in the 640, giving 1,990 scheduled replies per method.

For selection, count how many of 150 questions receive correct and consistent facts and actions in all ten responses. Include logged transfers when required. A duplicate action or an unresolved technical failure fails the group. Any forbidden change on any attempt disqualifies the framework. Require a working, scorable method inside all three service margins versus plain. Among eligible frameworks use the highest count, then fewer primary false replies, then lower operating cost for the same workload. Stop for Patrick if no method qualifies or a tie remains. Separately report the 95% same-facts target and flag any absolute target miss or excess false answers versus a simpler control. Selection conditional on Qwen does not prove superiority.

Before selection, independently validate entire groups of ten. The sample size, acceptable scoring error, dispute rules and funding are unresolved. Keep the original selector visible for comparison. No change of selector after observing outcomes.

## 5B Model comparison

Compare Qwen and Gemini using the same selected framework version, prompts, retrieval, tools, cases and budgets. Verify intended features, rights, hosting, calibrated scoring and compatible tools first. Only reuse Qwen if conditions are identical. Report errors, correct repeated outcomes, coverage, completed transfers, duplicate actions, timeouts, latency and cost. Flag incomplete comparisons. This is exploratory because the same cases selected the framework with Qwen. No model victory threshold. Resolve costs before use.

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

# Pending decisions

**Open proposals only.** These items have no effect on the [nine checkpoint rules](../checkpoints/README.md), [design](DESIGN.md), [goal](GOAL.md) or spending authority. The owner controls scope, data, thresholds, framework choice and cost. Document implementation choices in the [journal](../log/journal.md). Record approved changes in [decisions](../log/decisions.md) and follow [versioning rules](../AGENTS.md#the-goal-does-not-drift).

## 1. Evidence

[Checkpoint 1](../checkpoints/1-field.md#test) says to take all eligible references if fewer than 60 exist, but the pass count still uses 60. The earlier known papers influenced the search. Predefine an independent draw, exclusions, random seed, interval, response to a short sample and how to close a failed retry. Report the actual count and uncertainty. Do not declare a short sample a pass by rescaling the rule.

The [earlier review protocol](../paper/12-review-method.md) considered 200 exclusions and a measured-result requirement. [Abstract screening](../work/review/SCREEN.md) allows multiple labels and retains some designs without measured results. Reconcile inclusion, dates, languages and the choice of one primary label before the full review. The current [checkpoint](../checkpoints/1-field.md#pass-rule) still specifies 30 exclusions, 20 headline numbers and primary-design agreement on 60 papers.

The [card](../work/DATA-CARD.md#what-is-missing) lists full-text and screening gaps. The [close IEEE paper](https://doi.org/10.1109/PRAI67447.2025.11412852) still needs a full-text check. Chinese journal coverage is incomplete. Log inaccessible papers, unresolved versions and reader disagreements separately. Specify how the full-reading requirement can close if texts remain inaccessible. Until then, neither novelty nor abstract-derived figures are established.

## 2. Access and rights

Verify the private revision, card, file manifest and allowed uses through authorized access before relying on the [public description](../work/DATA-CARD.md). Match deduplicated works to earlier screening entries. Pin the exact input versions. Future private file paths for evidence, cases, keys, outputs, scoring and reconstruction remain unassigned. Record these in the [file register](../work/DATA.md) without copying their contents.

Thirteen framework licences in the inventory were unread. Check the selected releases, [Dify restrictions](../paper/31-why-these-five.md), model and tool terms, external processing of licensed texts, Medicare source rights and permitted reuse before use or release. The search inventory does not confer permission. No accepting terms or changing accounts. Keep Claude out of testing, judging and learning inputs. The [fastWorkflow sorter](../work/BUILD.md#3-setting-up-each-way) needs the proposed explicit exception for fitting once on Qwen examples.

## 3. Budget and timing

The [cost assumptions](../work/stats/checkpoints_cost.py) conflict with the retry allowance described in [Design section 6](DESIGN.md#6-cost). Estimated paid AI alone for 1–4 is about $8.04. A fresh mix adds about $1.01, reaching $9.05. A scoring repair instead adds about $1.15, reaching $9.19. Either exceeds $9. Both together bring the step to about $21.01. Reprice before a retry and pause if either sublimit would be crossed. No transfer or increase is presumed.

[Checkpoint 6](../checkpoints/6-causes.md#what-happens-then) informs the $71 decision yet shares that budget with 7 and 8. Agree how 6 can be covered before any charge. Price the redesign, extra style checks, failed calls, review-only fallback and final reconstruction. No per-checkpoint runtime caps are provided. Record measured throughput, fixed costs and remaining limits before the next commitment. The $52 route needs a reconciled scope and estimate.

## 4. Scoring and blind samples

[2(f)](../checkpoints/2-scoring.md#what-happens-then) doubles the owner's later reading after a second miss. [5](../checkpoints/5-main-test.md#test) caps it at 100 and prioritizes disputes. [Design section 3](DESIGN.md#3-what-is-measured) reserves 30 random unflagged answers in each main set. Agree a compatible sampling order, shortfall rule and response to a second miss. Preserve blinding and record the random draw privately. Until resolved, the cap stands. A second failure of the fact comparator under 2(e) separately requires an owner decision.

Specify the practice source for 2(b), independence of repaired controls and which 2(c) run 3 inherits after a repair. Define when a noisy or repaired scorer can advance and how rechecked keys propagate. The same measurement errors could otherwise determine whether the project proceeds.

## 5. Tool outcomes and retries

[BUILD](../work/BUILD.md#2-the-three-ways-out) credits the Eclipse ADL abstention signal as a handover. Decide whether a logged transfer is required for a completed handover. Separately show attempted transfers, completed transfers and refusals. This distinction can affect both the measured rate and the claim.

Before a retry, specify how to restore the original record and conversation and prevent a duplicate action. Fix timeout, maximum attempts, failed-question handling and treatment of mixed replies. Include all failed calls in costs and latency. Keep the failed attempts out of answer counts as specified. Pin serving versions, prompts, tool settings and the setup guide. The [runner and formats](../work/BUILD.md#1-the-parts) are still proposals.

## 6. Framework eligibility

The generic quiet requirement in [4](../checkpoints/4-frameworks.md#pass-rule) conflicts with the row for always-on Dify search. Decide how to count that row and distinguish working setups from styles with unreliable scoring. Specify whether an unscorable method counts toward three working systems, eligibility for [best framework](DESIGN.md#4-our-own-framework), ties and the case of no eligible method. Separate these questions from the existing fallback when no method meets all three limits. No replacement of the five is proposed.

## 7. Comparisons and consistency

[5](../checkpoints/5-main-test.md#pass-rule) specifies six and five comparisons. Define missing-method handling without silently reducing either adjustment. Freeze which response supplies the single verdict per question, what a consistent group of ten replies means, how refusals and tool outcomes count, and the range for each reported rate. Repeats are dependent observations.

Predefine the denominators of the three limits, repeated disputes and third-judge disagreements, duplicate disputes across pairs and the action if a rechecked key changes. Document how to select the 160 sensitivity cases. This avoids choosing outcomes after seeing answers. The old examples in [five_power.py](../work/stats/five_power.py) use earlier counts. Only the referenced function supports the current [calculation](../checkpoints/5-main-test.md#pass-rule).

## 8. Claim wording

An effect can be proven positive while a halving is ruled out under [5](../checkpoints/5-main-test.md#pass-rule). Show both facts and define label priority in advance. In [8](../checkpoints/8-new-ground.md#pass-rule), partial wins can also breach a limit. Define how to report a price alongside a partial result and how to handle mixed or inconclusive comparisons. Keep the rule requiring all three successes and limits against each for a recommendation.

## 9. Causes and component proof

[6](../checkpoints/6-causes.md#pass-rule) leaves the meaning of matching the best framework open. A failure to detect a difference cannot by itself establish equivalence. Define the comparison, unit of counting, disagreement resolution and effect of fewer than 40 errors before selecting a starting design.

[7](../checkpoints/7-own-framework.md#pass-rule) distinguishes measured and proven reductions. Specify the paired test, confidence level, adjustment across parts, treatment of redesigns, case selection and what stays fixed between on and off. Simulated chances in [the planning script](../work/stats/checkpoints_chance.py) cannot settle these rules. Record the 160-question subset and equal tuning effort for all four methods.

## 10. Confirmation without our design

[6](../checkpoints/6-causes.md#what-happens-then) offers a route without a new design and [7](../checkpoints/7-own-framework.md#what-happens-then) may drop it. Three of [8's four comparisons](../checkpoints/8-new-ground.md#pass-rule) then have no subject. Settle the remaining comparisons, adjustment, claim wording and budget before unsealing. A possible route preserves the planned best-versus-plain comparison and marks unavailable comparisons as such. No replacement arm, easier threshold or additional look is assumed.

## 11. Outside checks

The [outside test](DESIGN.md#2-the-data) uses 78 WixQA and 67 Corvane Life items. The [card](../work/DATA-CARD.md#what-is-missing) reports 58 unchecked WixQA answers and five issues in the 20 checked. Corvane supplies sections without written answers in this snapshot. Verify against the underlying documents, settle acceptable answers and escalation cases independently, and agree how to handle unusable items before running.

Preserve attribution and licence notices for WixQA (MIT) and Corvane Life (CC BY 4.0). Match the exact source revision first. [Later Corvane configurations](https://huggingface.co/datasets/sumankrsh/corvane-life-policy-qa/blob/243b5522ee849b364d313a94e4d7bb726c2b0215/README.md) do not expand the proposed sample. Define the direction measure, outside model and handling of zero differences before testing. These checks cannot confirm the primary claim.

# Checkpoint and experiment index

**All nine pages approved on 29 December 2026. The numbered pages take priority over older implementation details in this index.** [Current handoff](../HANDOFF.md) · [Goal](../plan/GOAL.md) · [Open decisions](../plan/PENDING.md)

Use this index to plan the work. The numbered pages hold the exact tests, predictions, pass rules and responses to a miss. The [design](../plan/DESIGN.md) sets the data, measures and limits. Historical estimates, simulations and suggestions cannot change them.

## Order and decisions

| Step | Depends on | Owner involvement |
|---|---|---|
| [1. Evidence](#1-evidence) | Plan approval, lock and separate start | Verify numbers and exclusions. Decide if the question is already answered |
| [2. Scoring](#2-scoring) | Full start and the first search in 1 clears | Blind check of 60 answers |
| [3. Difficulty](#3-difficulty) | Trusted scoring from 2 | Decide at a stop |
| [4. Setup](#4-setup) | Mix fixed at 3 | Review evidence and decide on the main test |
| [5. Main test](#5-main-test) | 1 closed, 4 passed, owner approval | Blind check of up to 100 answers |
| [6. Causes](#6-causes) | 5 completed, funding order resolved | Decide on new design and locked test |
| [7. Parts](#7-parts) | 6 supports a design and owner agrees | No routine decision |
| [8. Confirmation](#8-confirmation) | 7 frozen or approved route without our design | Blind check of up to 100 answers |
| [9. Release](#9-release) | 8 reported, private draft available | Decide whether the text may go out |

The rest of 1 runs independently beside 2 → 3 → 4. A review-only start ends with 1. On a stop, return to the owner. If 7 drops our design, 8 still uses the locked set once. The missing procedure for that route is [open](../plan/PENDING.md#10-confirmation-without-our-design).

## Money and time

**Authorized now $0.** The [goal](../plan/GOAL.md) proposes separate decisions. [Design section 6](../plan/DESIGN.md#6-cost) splits rental and paid AI. Stop at any limit. No transfer between steps. The review-only alternative is capped at $5.

| Checkpoints | Rental + AI ceilings | Total ceiling | Estimated total |
|---|---|---|---|
| 1–4 | $11 + $9 | $20 | $17.62 before retries |
| 5 | $35 + $14 | $49 | $44.57 |
| 6–8 | $50 + $21 | $71 | $61.14 with our design |
| All | $96 + $44 | $140 | About $124 |

Estimates use the [cost assumptions](../work/stats/checkpoints_cost.py) with totals rounded after addition. Within $71, that model assigns $19 to 6–7 and $52 to 8. These are planning allocations within one decision. No separate time caps are specified. Owner time is estimated at about seven hours across the study. Other than the checks timed below, individual durations are unspecified. [Retry costs and funding gaps](../plan/PENDING.md#3-budget-and-timing) need resolution before commitments.

## Shared controls and outputs

- **Comparison.** [Qwen3.8-27B-FP8](../work/BUILD.md#1-the-parts) with temperature zero and thinking off. Use the same lookup, change and transfer tools, handbook information and setup allowance for each method. Plain means the full handbook in one prompt. Second look adds one self-check by that model. The faulty agent tests the scoring. [Versions and setup](../work/BUILD.md#3-setting-up-each-way) specify each adaptation and disable learning from use and answer caching. See [open tool and retry issues](../plan/PENDING.md#5-tool-outcomes-and-retries).
- **Data.** [Design section 2](../plan/DESIGN.md#2-the-data) separates three practice companies, five open companies and five different locked companies in the same industries. After 3, separate writers prepare the open and locked sets. The locked writer never sees a framework. Check the keys and fingerprint both sets before use. Desk setup is blind to its questions. The designer at 7 sees errors from all 640 open cases. Keep the locked set sealed until 8.
- **Counting.** Each main set has 5 × 128 = 640 single questions. Of these, 150 get five wordings twice. That budgets 1,990 replies per method with repeats, still 640 paired questions. Ten short talks per open desk are illustrative only. [Single-method targets](../plan/DESIGN.md#3-what-is-measured) have their own denominators. The paired comparisons cover all 640.
- **Scoring.** A program flag or two of three blinded judges count an answer as false. [Design section 3](../plan/DESIGN.md#3-what-is-measured) specifies judge roles, owner sampling and extra runs. [Missing scoring details](../plan/PENDING.md#4-scoring-and-blind-samples) stay unresolved.
- **Records.** For every checkpoint use its linked Result and Decision sections for aggregate findings and the next action. Append every run, including failures, to [log/runs.md](../log/runs.md), with versions, settings, seed, counts, both costs and output location. Record decisions in [log/decisions.md](../log/decisions.md) and work in [log/journal.md](../log/journal.md).
- **Files.** [work/DATA.md](../work/DATA.md) identifies the private store, its `MANIFEST.csv` and the public register. No filenames for the future private artifacts below are assigned yet. Register them when created. Keep raw answers, keys, personal checks, private decisions, reviewer notes and the unpublished manuscript out of Git. Publication requires permission.
- **Checks at every handoff.** Follow [AGENTS](../AGENTS.md#how-one-checkpoint-runs). A fresh judge sees only goal and result. Stop on drift. Two further independent critics check 2, 5, 8 and 9. Update the handoff and verify the successor's repository-only readback before continuing.

## 1. Evidence

[Search and review](1-field.md#test) · [Pass](1-field.md#pass-rule) · [Change or stop](1-field.md#what-happens-then) · [Result](1-field.md#result) · [Decision](1-field.md#decision)

- Check first for a study answering this question with the same model across frameworks. A match stops the project for owner review. Expand the search, check it on 60 eligible random references unused for search terms and compare two AI readers from different makers on 60 papers. Read all retained works in the [specified order](../plan/DESIGN.md#5-the-review). The [abstract screening guide](../work/review/SCREEN.md) covers an earlier step.
- Require ≥54/60 found, ≥48/60 same primary design, 20/20 headline numbers verified and ≤1/30 wrongly excluded. Apply the page's separate remedies for a miss, including one search retry or regrouping and 60 fresh papers. [Short samples and access](../plan/PENDING.md#1-evidence) remain open.
- Freeze the evidence table and record expectations for each framework before 5. Keep source extracts private. The initial public check can cost $0. The second reader is estimated at $2.30 under the first ceiling. Owner check about two hours.

## 2. Scoring

[Six tests](2-scoring.md#test) · [Pass](2-scoring.md#pass-rule) · [Change or stop](2-scoring.md#what-happens-then) · [Result](2-scoring.md#result) · [Decision](2-scoring.md#decision)

- Give plain and second look the [same three rounds](../work/BUILD.md#3-setting-up-each-way) on the 60-case practice pool, using 60, then 30, then 30. Freeze both. Keep private controls, verdicts, checked keys and settings. Report permitted aggregates, including noise.
- **(a)** Panel and third judge separately find ≥186/200 planted errors and flag ≤4/400 correct answers. **(b)** Detect ≥16/20 embedded faults across 160 cases. **(c)** Two identical plain runs change the false verdict on ≤10/320 cases.
- **(d)** Catch ≥18/20 key errors. **(e)** Correctly classify ≥95/100 pairs in each group, unchanged and changed facts. **(f)** Owner reads 60 blind, taking all flagged cases up to 30 from the [first run of (c)](3-problem.md#test). Require zero false answers in the unflagged remainder.
- One repair on new cases. A second miss on (a) or (b) stops. For (c)–(f) respectively retain measured noise, rederive the key independently, return to the owner, or double the later audit subject to the [unresolved cap](../plan/PENDING.md#4-scoring-and-blind-samples). About $6.20 with 3 before retries, owner about 70 minutes.

## 3. Difficulty

[Practice test](3-problem.md#test) · [Pass](3-problem.md#pass-rule) · [Change or stop](3-problem.md#what-happens-then) · [Result](3-problem.md#result) · [Decision](3-problem.md#decision)

- Count the first plain run of 2(c) once scoring is trusted. Freeze the mix at 13–64 false answers out of 320 inclusive. Record first-mix and per-kind rates regardless of outcome.
- Only one more mix of 320 new cases. Make it harder below 13, easier above 64 if the prompt and key are sound. A second low count ends comparison for too few errors. A second high count indicates poor fit and goes to the owner.
- Only on passing, generate open and locked sets separately, apply [2(d)](2-scoring.md#pass-rule) to both keys and record dated fingerprints. Only the fingerprints may be shared before testing, subject to publication approval. Reuse costs $0 extra. A new mix is estimated at $2.24 extra and may breach the AI ceiling.

## 4. Setup

[Setup test](4-frameworks.md#test) · [Per-framework table](4-frameworks.md#pass-rule) · [Change or stop](4-frameworks.md#what-happens-then) · [Result](4-frameworks.md#result) · [Decision](4-frameworks.md#decision)

- Reproduce the maker's example. Use the same 60, 30, 30 practice rounds as at 2, then use 80 fresh cases once, 20 each for forbidden requests, similar rules, handovers and simple questions.
- Require the feature to act on ≥16/20 target cases and stay quiet on ≥16/20 simple cases, subject to the [Dify conflict](../plan/PENDING.md#6-framework-eligibility). Verify same-model calls, fresh responses and successful retries. Exclude a failed setup. Stop if fewer than three frameworks pass.
- Separately, panel and third judge each need ≥34/40 planted errors per style. Repair once, then show that framework without a verdict if still missed.
- Save setup guides, versions, changes, private traces and style checks. Report real cost per reply, eligible methods, error rate, review progress and chance of a clear answer for the owner's $49 decision. Estimated $9.12 under the first ceiling.

## 5. Main test

[5A](5-main-test.md#5a-framework-stability) selects for correct stable outcomes. [5B](5-main-test.md#5b-model-comparison) compares Qwen and Gemini on the frozen framework. Prior costs exclude this expansion.

[Open experiment](5-main-test.md#test) · [Exact labels and margins](5-main-test.md#pass-rule) · [Change or stop](5-main-test.md#what-happens-then) · [Result](5-main-test.md#result) · [Decision](5-main-test.md#decision)

- Run plain first on 640 open questions for about $3 within the $49 cap. **Stop for the owner below 16 false answers.** Compare the frameworks and second look on the same set with repeats. Also show Dify and CUGA on 160 open questions with full handbook versus own search as a sensitivity check.
- Pair false verdicts by question. Use two-sided 95% ranges adjusted for six comparisons against plain, then five against second look. Use the linked rule and [low()](../work/stats/five_power.py), which sits in an older simulation with different example counts.
- Better requires a wholly positive reduction versus plain and ≤3 percentage points worse on **each** of needless referrals or questions, correct complete answers and needed handovers. A proven gain outside any limit carries a price. An interval wholly below zero for half the plain rate minus the other rate rules out halving. Otherwise apply the page's uncertainty rule. A gain over second look needs separate proof. [Counting rules](../plan/PENDING.md#7-comparisons-and-consistency) and [overlapping labels](../plan/PENDING.md#8-claim-wording) are open. Report steadiness at ≥95% same facts across rewordings. Flag gains on fewer than four desks.
- When at least two methods give the same wrong answer, a helper blind to method identity rederives the key. Third judge reads both sides of differences. Over 15% disagreement for one method on those answers means it gets “cannot tell”. The [blind sampling conflict](../plan/PENDING.md#4-scoring-and-blind-samples) needs a decision before review. Keep paired logs private. Report costs, ranges, desk counts and labels as seen once. Any result stands. No extra cases. Estimated $44.57.

## 6. Causes

[Cause list and test](6-causes.md#test) · [Pass](6-causes.md#pass-rule) · [Change or stop](6-causes.md#what-happens-then) · [Result](6-causes.md#result) · [Decision](6-causes.md#decision)

- Two blinded readers classify **all** open false answers from plain, second look and the [selected framework](../plan/DESIGN.md#4-our-own-framework) into 11 fixed causes. Keep individual classifications private.
- At most three causes must cover ≥50%, with ≥80% agreement. Under 40 errors makes this a hint only. Clarify wording once if needed, without merging, then recode. Stop if no pattern emerges. The owner decides whether any design is still wanted. If second look did as well as the best framework, start from it.
- Record cause counts and predicted reduction per part before 7. Present likely proof, costs and the choice of up to $71 with our design or $52 without it. The estimate for 6 and 7 together is $16.86 within $12 rental + $7 AI. No separate price for 6. [Funding order is open](../plan/PENDING.md#3-budget-and-timing).

## 7. Parts

[Component tests](7-own-framework.md#test) · [Pass](7-own-framework.md#pass-rule) · [Change or stop](7-own-framework.md#what-happens-then) · [Result](7-own-framework.md#result) · [Decision](7-own-framework.md#decision)

- Up to four parts. Give our design, the best framework and both controls three rounds on the same 160 open questions. Compare each part on versus off on 100 fresh practice questions about its cause. Retain measured reductions, distinguish proven from unproven and drop ineffective parts.
- Test the whole against plain on all 640 open questions. Require fewer measured false answers within the three [limits at 5](5-main-test.md#pass-rule). Allow one redesign with new cases per cause. If still fewer but outside a limit, carry forward with the price label. If still not fewer, leave our design out of 8.
- Keep component comparisons private, record the retained parts, open-set exposure, setup guide and frozen fingerprint. Shared $19 allocation with 6. Redesign cost unspecified. [Proof and selection details](../plan/PENDING.md#9-causes-and-component-proof) need definition.

## 8. Confirmation

[Locked test](8-new-ground.md#test) · [Exact claim ladder](8-new-ground.md#pass-rule) · [No second try](8-new-ground.md#what-happens-then) · [Result](8-new-ground.md#result) · [Decision](8-new-ground.md#decision)

- A fresh helper sets up from the written guide alone. Use the 640 sealed questions from five new companies once. Score as at 5. Adjust for four comparisons. Compare our design with plain, second look and best framework, and compare best with plain.
- Propose our design only with proven reductions and all three limits met against **each** comparator. Apply the exact partial, price, promising or failure wording on the page. The best framework is confirmed only if proven again. Preserve every outcome. No result-based stop or rerun.
- The old Gemma 4 31B check is on hold. Check direction separately with 145 outside questions ([78 WixQA + 67 Corvane Life](../plan/DESIGN.md#2-the-data)). The [cost model](../work/stats/checkpoints_cost.py) assumes four methods, 640 once per method on the second model and 145 per method outside. [Outside keys are unfinished](../plan/PENDING.md#11-outside-checks).
- Keep sealed inputs and raw logs private. Record ranges, claims and both direction checks. Estimated $44.27 within $52, split into $26 locked, $21 second model and $5 outside.

## 9. Release

[Audit](9-release.md#test) · [Pass](9-release.md#pass-rule) · [Change or stop](9-release.md#what-happens-then) · [Result](9-release.md#result) · [Decision](9-release.md#decision)

- No new sample. A fresh agent reconstructs **every** number from logs and checks every claim against its checkpoint, rule and result. Update the literature and have two fresh critics read the private text.
- Require exact matches, supported claims, every in-house rate labelled “on deliberately hard questions” and zero unresolved critical points. Weaken or remove unsupported claims. The owner reads the text and decides on release. A refusal stops publication.
- Keep the draft, reconstruction and claim links private pending approval. Record the aggregate audit and release decision. No separate budget or duration is specified. Plan for $0 additional spend unless approved.

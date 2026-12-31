# First calibration result · 30 December 2026

**Original 2(a), first formal miss.** Do not use this panel to rank service systems. It missed 22 of 200 planted errors and accused 93 of 400 correct answers. The third judge alone succeeded on both counts. The [locked rule](../../checkpoints/2-scoring.md) requires both to succeed. At that point one diagnosed repair on fresh cases remained. It has since been used. See the [unscored repair and current hold](HOLD-02.md). No attempt remains.

## Evidence

We fixed 600 invented answers, 10 single errors and 20 correct answers per family in 20 families across three simulated desks. All three models saw the same five blind fields. The [protocol](PROTOCOL.md) and [execution record](ATTEMPT-01.md) identify the versions, rubric, evidence hashes, prices and transport amendment. Each model judged all answers, including agreements. The decision uses two votes out of three. This is one paired test on 600 answers.

| Decision or diagnostic | Errors detected / 200 | Correct answers flagged / 400 |
|---|---:|---:|
| Required for each decision | ≥186 | ≤4 |
| Majority | 178 (89.00%) | 93 (23.25%) |
| Third judge alone, Sonnet 5.6 | 200 (100%) | 0 (0%) |
| First judge, Haiku 5.5 | 172 | 200 |
| Second judge, Haiku 4.5 | 103 | 141 |
| Partial numerical check or majority | 195 | 93 |

The first two models disagreed on 236 answers. The third resolved those 236 correctly and agreed with both on 249 other correct decisions. On 115 answers the first two jointly overruled the correct third vote. There were 351 split votes, zero unanimous misses and zero unanimous false flags. The separate partial calculation uses reference facts where available. It cannot qualify the panel.

Nominal Wilson 95% intervals for detection and false flags are 83.91–92.62% and 19.38–27.63% for the majority, 98.12–100% and 0–0.95% for the third. Reused templates, within-group balancing, three desks, and shared provider violate any interpretation as 600 independent samples from businesses. The 600 questions reduce to 330 when digits are masked. These are descriptive intervals. The winner of a service comparison, live error prevalence and human review effort are unknown.

## Diagnosis

After scoring, a breakdown by task found 13 of the 22 missed errors in direct price and hours lookups (7/20 detected). In eight calculation and date families, 65 of 160 correct answers drew false flags. Across all families, 12 had at least one false flag. One model flagged every answer in six families and the other did so in one. Shared mistakes can outweigh the benefit of independent votes. A prospective repair should require the evidence and calculation to be identified before a verdict. Whether that helps is unknown.

Both Haiku configurations had optional thinking disabled and returned eight billed output tokens on every answer. Sonnet used adaptive low effort with 25,242 thinking tokens reported in aggregate. Version, settings and job timing differ together. These observations cannot isolate the effect of thinking or identify a superior vendor. No result authorizes a single-judge replacement or use in another task.

## Verification and cost

All three jobs ended successfully by 20:14:33 New York. The collector matched 1,800 complete, unique replies by opaque ID to the original manifest and reconciled gross usage before key access. The lead and two independent reviewers separately reproduced the counts. Checks against the rendered material covered all 600 labels and 330 service journals. There is no evidence that a missing reply, order mismatch or label error explains the miss. This is an internal check, with no claim of external replication.

| Model | Input tokens | Output tokens | Gross USD at batch rates |
|---|---:|---:|---:|
| Haiku 5.5 | 1,779,325 | 4,800 | 0.09016625 |
| Haiku 4.5 | 1,273,099 | 4,800 | 0.6485495 |
| Sonnet 5.6 | 1,779,325 | 30,642 | 1.932535 |
| Run | 4,831,749 | 40,242 | 2.67125075 |

Including prior formatting checks, estimated usage totals $2.67199005. Replace the $12.60 reservation with this run's metered estimate. There are no known pending jobs and $47.32800995 remains under the specific $50 ceiling. This estimate uses published rates before credits and taxes. No invoice was inspected. There was no service-agent run or rental.

Use `python3 -B work/calibration/read_aggregate.py` from the root to check the [joint vote counts, all family denominators and gate arithmetic](aggregate-01.json). The family arrays give counts by original index for the majority and third. This readback uses aggregate evidence and cannot verify the underlying cases. Questions, answers, individual votes, job identifiers, keys and review notes stay private.

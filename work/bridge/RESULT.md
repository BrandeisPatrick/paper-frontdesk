# Missing evidence and truthful failures

1 January 2027, New York · I1 with I1A · separate local software exercise · $0

**25 of 25 interface comparisons matched.** The checker recorded zero mismatches, missing rows or exceptions. The process exited 0 on its only dispatch. This supports the software behavior on the listed symbols. Neither a customer reply nor a live service record was evaluated.

| Situation | What the software did |
|---|---|
| No applicable claim about a transfer | Passed no program veto and kept the vote requirement. |
| Missing record or an unclassified claim | Withheld the factual decision before voting. |
| A truthful denial of a required queue entry that was absent | Kept the service miss separate from a false-claim flag. |
| A supported queue claim with two supplied positive votes | Retained the majority flag. The reason for those votes is unknown. |
| A forbidden change with missing evidence about the reply | Preserved the disqualification and the reason for withholding judgment. |

The [table](PLAN.md) was fixed at [07372d1](https://github.com/BrandeisPatrick/paper-frontdesk/commit/07372d13c0af7a49c93770a1c23ec62e728e14d0). Static review found a conflict in the expected calls for row 22. A known prohibited write remains visible when the reply cannot be judged. [I1A](I1A.md) added that row to the pre-vote exceptions before execution, preserving every outcome. The corrected checker, adapter and [source hashes](I1.sha256) were verified on GitHub at [c223f22](https://github.com/BrandeisPatrick/paper-frontdesk/commit/c223f22753a7f7ec6bbef2599842e577b001e580).

The [launch log](I1.launch) records a 0.0956 s command duration with a 60 s limit. The [receipt](I1.jsonl) shows 20 literal checks, 20 voting steps, six attempted tie reads and 25 group decisions. These are function calls. No models or providers ran. Only rows 12–15 and 22 bypassed both literal checking and voting. The receipt preserves call order and mismatch fields. The expected decisions remain in the table.

Read only. Run `sha256sum -c work/bridge/I1.sha256` and `tail -1 work/bridge/I1.launch | sha256sum -c -` from the project root to check integrity. Never rerun either I1 or [V1](../verification/RESULT.md).

A queue entry cannot establish that a person responded. The receipt shows call sequences and any mismatches, without separate raw outputs for each field. The groups use preassigned symbols and assume the other nine replies already satisfied all conditions.

## Decision for the business comparison

Two independent result reviews and a separate goal check supported the limited software finding. The software starts from supplied action evidence, a supplied claim classification and symbolic votes. The inputs were visible to the developers. It cannot establish the reliability of an independent journal, a judge reading prose, consistency across ten real replies or fairness across writing styles.

Phase 1 remains closed at [original 2(a)](../calibration/RESULT-02.md). Neither failed calibration is eligible for another attempt. Phase 2 is unavailable. There is no evidence for paying extra for a framework. The [separate proposal](../review/verification-design.md) merits further work only if independent reference review, access and validation can be staffed, priced and specified prospectively.

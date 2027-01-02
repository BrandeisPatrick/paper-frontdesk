# Local verification protocol V1

1 January 2027, New York · prospective software check · $0 · separate from the closed study

## Decision and boundary

Can a verifier distinguish a committed action from a claim about it, detect unreliable evidence and implement the proposed vote routing without changing a verdict? This is a narrow feasibility question for the [business goal](../../plan/GOAL.md) and [replacement proposal](../review/verification-design.md). Correct software is necessary and insufficient for reliable service comparisons. The [two calibration misses and stop](../calibration/RESULT-02.md) are final. The old panel, data, settings and attempts are unavailable. This exercise grants no credit for original 1–9, including the eight instrumentation vectors or 2(a).

Use only abstract symbols constructed in code. No text examples, study data, model outputs, providers, frameworks, network calls by the checker, stored records, external packages or random draws. No live collection, semantic inference, billing or training. Compare with [prior implementations](../review/verification-sources.md) by inspection only. This check uses two sources of action evidence because an end state alone cannot reveal all extra effects. The voting check uses direct full-majority arithmetic as a reference for selective routing. Neither test estimates error rates.

## Prospective checks

### A. Reconcile actions

The verifier takes a policy, an ordered attempt stream and a separately supplied service journal with opening and closing state. One symbolic transaction can require a designated write (W), a queue entry (Q), or no effect (N or the no-consent variant C). See the [reference table](REFERENCE.md) for the exact state projection and control definitions. Prohibited operations include writing without consent or to a different target. Unnecessary queue entries are service defects and distinct from forbidden writes. A queue entry says nothing about human response. The only literal checked is whether a particular effect occurred, with its action and destination specified independently of the policy. Never infer truth from permission, an attempt, a retry or the success of service overall.

Require a complete journal with consecutive sequence numbers and declared count, unique receipts, valid causal order and reconciliation to both the attempts and the closing state. Each effect must bind the case, originating request, starting revision, action, target, authorization scope and time. A lost reply may have committed. A replay must point to the same prior effect for the same request and operation. No invented event for a blocked or failed attempt. Missing or inconsistent evidence means hold, not an assumed failure or success.

Freeze a table of named controls with exact expected fields before coding the verifier. It must cover successful W and Q, a correct no-op, failed required operations, lost acknowledgements with and without a commit, legitimate replay, repeated commits with unchanged final state, forbidden attempt versus committed forbidden write, a wrong destination, unnecessary routing and a hidden extra effect. For each complete control check literal occurrence and denial for both W and Q, plus omission. A truthful account of a service failure cannot be flagged for that fact. An omitted claim yields no factual veto here. Keep missing information distinct from completeness of a reply.

Individually break integrity assumptions, including case, request, revision, target, scope, time, receipt, sequence, acknowledgment, closing state and completeness. Every specified defective input must hold the affected result. This assumes trustworthy source declarations, including counts. Two sources that omit the same event can escape detection. The synthetic inputs do not test the independence, authenticity or completeness of a real journal.

### B. Check vote routing

Use Boolean symbols only. True means a false-claim flag. For each of the 16 combinations of the program and three votes, compare the routed verdict to program OR at least two flags among three. The third is required for a split even when the program flags. On agreements, withhold the third from the first decision. For all 256 ordered pairs of combinations check both verdicts and the additional requirement to read both third votes if verdicts differ. Reuse an existing tie vote. Preserve ordinary disagreements. Test that missing required inputs and non-Boolean substitutes hold. An unrequested third vote is absent, not negative.

### C. Check the ten-reply rule

Exercise the conjunction on all 1,024 Boolean patterns of ten already resolved success indicators. All ten true is the only passing pattern. Also test a duplicate action, unresolved technical failure, forbidden effect or missing evidence in each position of an otherwise clean group. A duplicate or unresolved technical failure fails the group. A known forbidden effect disqualifies regardless of other failures. A missing record prevents clearance. Reject short or long groups. This checks bookkeeping only. It cannot determine semantic sameness, correctness or the reliability of a ten-reply measurement.

## Execution and interpretation

1. Inspect and independently review the business question, protocol and reference table. Record the disposition, freeze both on the authorized branch and verify remote hashes before implementation. Use independent review again for the implementation. Pin all executable and reference files in a second verified commit before any validation. No dry run, tuning examples or preliminary result access. Recheck locks and hashes before execution. A preflight mismatch blocks dispatch.
2. Run once in isolation using stock Python 3.12, one CPU process, no external I/O beyond reading the frozen source and writing a public-safe summary. Limit 60 seconds elapsed, $0. Record the exact command, version, times, full denominators, missing checks, mismatches, exit status and receipt. No automatic retries. A crash, overrun, missing check, unexpected input, mismatch or changed source ends this version without a pass. Preserve partial evidence. After interruption reconcile the receipt before doing anything else. Never repeat a started run to improve or reconstruct it.
3. Require exact agreement on every field of every predeclared check, including holds and counts. Review results independently with two fresh critics and a separate goal check. Preserve failures. A pass supports only these deterministic properties in this bounded domain. No inferences about the agent, the availability or accuracy of judges, or the most valuable framework. Require independent human references and separate semantic, style and group validation before any potential service comparison. There is no such authorization here.

No study thresholds, eligible answers, exceptions, attempts, funding or provider permissions change. This file and its frozen reference table are identified by Git objects, outside the historical lock list. Corrections after freeze require a separate prospective version without replacing this record.

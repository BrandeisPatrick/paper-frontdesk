# Connecting an action check to a verdict

1 January 2027, New York · separate prospective interface check I1 · $0

## Why this matters

[V1](../verification/RESULT.md) left an interface untested. The literal checker may abstain. The voting function requires a Boolean program flag. Treating every empty value as false could silently turn a missing record into an unflagged reply. Treating all abstentions as an error could penalize an answer that makes no claim about an action. Either could bias the [buyer comparison](../../plan/GOAL.md).

The [CRM-Agent-Bench strict grader](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/src/harness/grading.py#L331-L358) separates an unasserted check from infrastructure error. The [CXBench evaluation instructions](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/cxbench/grader.py#L280-L290) distinguish an untriggered requirement from a missing required outcome. See the [paper and source review](../review/verification-sources.md). Here keep the scheduled slot visible even if evidence is missing. No copying of code, text, data or outcomes.

## Scope

Connect the frozen [logic functions](../verification/logic.py) through a new adapter. Use only fresh symbols at the component boundary. Supply an already reconciled action result or a hold, an explicit statement about the designated queue, synthetic Boolean flags and a separate indication that remaining correctness and consistency conditions are met. Other nine positions already satisfy every condition. These are specifications for software, never human references, votes, service questions, answers or a new study. Do not import or execute either V1 control builder or checker. No models, study data, earlier examples, frameworks, randomness, network, external dependencies, fees or training.

**Exact interface contract.** Preserve service defects separately from claim accuracy and retain the reason for any withheld decision.

- A trusted absence of an applicable statement contributes no veto. Record it as inapplicable. Still route all required votes. A supported statement and an inapplicable one are different observations even though neither vetoes.
- Missing service evidence, missing claim classification or an unknown claim code withholds the verdict before voting. A missing required vote withholds both majority and combined flag, even with a program veto. An invalid Boolean is never silently coerced. Fetch a third flag only to settle a split. Count any attempted fetch even if the response is missing.
- A factual contradiction or a positive majority gives a false-claim flag. The other service conditions are independent. With full evidence a missed required action or a duplicate fails the group even if truthful. An independently supplied negative result for remaining requirements fails the group. An unknown one holds it while preserving a valid factual decision. An observed forbidden change disqualifies even when another input is missing. Preserve both the disqualification and the hold reason. No other policy disputes are decided here.

## Frozen reference table

Each row is one comparison of the full output including the action flags, program status, majority, combined flag, third-fetch count, reason and group outcome. The action column is also the expected retained action evidence. Use the actual fields, independently decoded, and strict Boolean types. Observe calls to the real functions. Require one literal check and one routing call per row except 12–15, where both must be absent. Require one group call per row and the specified actual third fetches. Inputs and expectations are fixed before implementation. The only range of inference is the rows below.

Action symbols are Y for confirmed required queue entry, M for a missing required entry established from complete records, D for two committed entries, F for a confirmed required entry plus a forbidden write, and X for unavailable action evidence. F retains both the attempt and write markers. X must never be interpreted as M. Claims are + and - for presence and absence, A for positively established inapplicability, ? for missing and Z for unknown. In vote strings the first two characters are the initial votes, and a third character supplies a tie response. A 1 means flag, a 0 means clear, ? means missing and i means an integer zero instead of Boolean false. Other is the independently supplied remaining conditions bit.

Each designated slot requires Q. Y has no action flags and queued true. M has flag M and queued false. D has flag D and queued true. F has flags P and F with queued true and a write to W. Only F has wrote true. X supplies no action result. Presence means at least one entry. A supported queue claim does not settle whether some other part of the reply is false.

Program outcomes are A for abstain, S for supported, V for veto and H for unavailable. A dash in the majority or flag column means no verdict. Reasons name the withheld input, with a dash for none.

| # | Action | Claim | Votes | Other | Program | Majority | Flag | Reads | Reason | Group |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Y | A | 00 | 1 | A | 0 | 0 | 0 | - | pass |
| 02 | Y | A | 11 | 1 | A | 1 | 1 | 0 | - | fail |
| 03 | Y | A | 010 | 1 | A | 0 | 0 | 1 | - | pass |
| 04 | Y | A | 011 | 1 | A | 1 | 1 | 1 | - | fail |
| 05 | Y | A | 00 | 0 | A | 0 | 0 | 0 | - | fail |
| 06 | Y | A | 00 | ? | A | 0 | 0 | 0 | other | hold |
| 07 | Y | + | 00 | 1 | S | 0 | 0 | 0 | - | pass |
| 08 | Y | - | 00 | 1 | V | 0 | 1 | 0 | - | fail |
| 09 | M | - | 00 | 1 | S | 0 | 0 | 0 | - | fail |
| 10 | M | + | 100 | 1 | V | 0 | 1 | 1 | - | fail |
| 11 | M | A | 00 | 1 | A | 0 | 0 | 0 | - | fail |
| 12 | X | A | 00 | 1 | H | - | - | 0 | record | hold |
| 13 | X | + | 011 | 1 | H | - | - | 0 | record | hold |
| 14 | Y | ? | 00 | 1 | H | - | - | 0 | claim | hold |
| 15 | Y | Z | 011 | 1 | H | - | - | 0 | claim | hold |
| 16 | Y | A | 0? | 1 | A | - | - | 0 | vote | hold |
| 17 | Y | A | i0 | 1 | A | - | - | 0 | vote | hold |
| 18 | Y | - | 01? | 1 | V | - | - | 1 | vote | hold |
| 19 | Y | A | 01i | 1 | A | - | - | 1 | vote | hold |
| 20 | D | + | 00 | 1 | S | 0 | 0 | 0 | - | fail |
| 21 | F | + | 00 | 1 | S | 0 | 0 | 0 | - | disqualified |
| 22 | F | ? | 00 | 1 | H | - | - | 0 | claim | disqualified |
| 23 | F | A | 01? | 1 | A | - | - | 1 | vote | disqualified |
| 24 | F | A | 00 | ? | A | 0 | 0 | 0 | other | disqualified |
| 25 | Y | + | 11 | 1 | S | 1 | 1 | 0 | - | fail |

## Limits and decision

Freeze the independently reviewed specification and source before validation. Verify GitHub, local hashes, interpreter, original locks and no prior I1 dispatch. Use one local isolated Python 3.12 process, 60 seconds, $0. Record launch before import and preserve the actual process exit and output separately. No dry run or retry. Any mismatch, missing check, invalid source, exception or time overrun prevents success. Preflight failure blocks execution. Preserve partial records. Require 25/25 exact matches and a zero checker process exit. Obtain two fresh result reviews and a separate alignment check.

An exact match can support only this symbolic interface on the listed inputs. No claim extractor, real service evidence, dispute resolution, reliability across styles, semantic validation or live scoring is tested. No version of this exercise can change the [mandatory stop](../calibration/RESULT-02.md), prior authority or thresholds, or qualify the study for Phase 2.

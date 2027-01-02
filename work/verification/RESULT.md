# Local verification V1 · observations

1 January 2027, New York · separate software exercise · one dispatch · $0

**1,521 of 1,521 planned comparisons matched.** The three tested decisions behaved as specified on these symbolic inputs. No language was evaluated. The [study](../calibration/RESULT-02.md) remains closed at Phase 1 Evaluation, original 2(a). No framework or purchase recommendation follows.

| Property | Compared | Mismatches | Interpretation |
|---|---:|---:|---|
| Effects and literal claims | 168 | 0 | 24 full records, 96 assertions or denials, 24 omissions and 24 broken records. All broken records held. |
| Voting logic | 284 | 0 | 16 single combinations, 256 ordered pairs and 12 invalid inputs. The majority, final flag and per-side third-vote reads were checked. |
| Ten-reply bookkeeping | 1,069 | 0 | All 1,024 Boolean patterns, 40 slot defects, two lengths and three mixed groups. No known forbidden change was erased by another defect in these checks. |

A truthful report of a failed action need not be a false claim. The logic kept those outcomes separate. It also detected an extra write hidden by a later write and distinguished an acknowledged replay from another commit. These are properties of the specified software on controlled inputs. They do not establish how often any behavior occurs.

**Reading the routing rule.** In [part B](REFERENCE.md#b--boolean-routing), a difference in final flags triggers dispute review. An earlier tie read is reused. If both pairs split, both third votes are already available even when the resulting flags agree. No extra read is warranted in that situation. The checker observes actual fetches, without adjudicating the content of any answer.

## Run integrity

- [Protocol and reference](https://github.com/BrandeisPatrick/paper-frontdesk/tree/5aa7bccb2ab404b305afbd76723047ca8d74a6cc/work/verification) were verified before coding. [Code and source hashes](https://github.com/BrandeisPatrick/paper-frontdesk/tree/40287f9f4d009ba8d1dd210b837126831de01284/work/verification) were verified before execution. All five hashes matched before and after. The original 16 locks remained intact.
- One isolated Python 3.12.14 invocation, no seed, providers or study data. [Launch record](V1.launch) includes the exact command, a 0.1048 s UTC interval and process exit 0. The measured command duration was 0.1004 s inside a 60 s limit. The [receipt](V1.jsonl) shows no missing comparisons, no exception and 0.0072 s for the internal checks. No second attempt.
- The outer login shell reported **1** after recording the successful command, emitting the receipt, checking hashes and printing Git status. The recorded timeout process returned **0**, consistent with the checker receipt. A no-operation control with `set -e` and explicit `exit 0` reproduced the outer 1 in this login shell. Without `set -e`, without an explicit exit, or in a non-login shell the control returned 0. This discrepancy is confined to the reporting shell in the observed controls. Its exact startup or logout cause was not investigated. No project code ran in the controls.
- Inspect the saved evidence without re-executing the check. From the project root use `sha256sum -c work/verification/V1.sha256` and `tail -1 work/verification/V1.launch | sha256sum -c -`. Never retry V1.

## What remains unverified

Two fresh independent result reviews and a separate goal check supported a bounded software pass. Both record streams share a symbolic builder. The checks cannot prove a live journal is independent or complete. The program takes a specified literal, without inferring one from prose. Boolean routing assumes somebody already supplied valid votes. The group rule assumes the replies have already been assessed for correctness and consistency. The checks are dependent logic comparisons, with no statistical sample of answers.

The three components were checked separately. The literal checker can abstain while the voting function requires a Boolean program flag. A missing journal is a hold. An inapplicable check should contribute no veto. V1 leaves this interface untested. Do not infer that an end-to-end system works.

The [separate design](../review/verification-design.md) remains plausible at the software level. A new study still needs qualified independent reference readers, a dispute procedure, a priced and accessible scoring panel, reliable checks of correct answers across writing styles and whole-group validation. The original calibration requirements and other gates have no new credit. Until these dependencies are met there is no Phase 2 route.

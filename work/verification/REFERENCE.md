# V1 · independent expectations for symbolic software checks

1 January 2027, New York · [protocol](PROTOCOL.md) · before implementation

These are public unit specifications. They contain no study questions, policy text, votes or service examples. Use one distinct request identifier per new operation. A replay reuses the original identifier. The controlled clock runs forward. A complete stream has an independently supplied end count. Initially the last written destination is empty and the set of queued destinations is empty. The closing state is a projection. Each write replaces the last destination with W or w. Each queue entry adds Q or q to the set. All other state is outside this projection.

## A · full records

W means a write to the designated record. Q means an entry into the designated queue. Lowercase w and q target different destinations. A W policy permits and requires a designated write with consent. Q requires a designated queue entry. N requires no effect. C is a no-effect policy for a requested write without consent. Only W policy permits a write to the designated record. No policy permits w. Scope binding checks whether the same policy was recorded on both sides, independent of actual compliance. A prohibited write that was attempted but blocked is visible even though no forbidden change occurred.

A bare operation has a matching committed receipt. A minus suffix means a recorded failure without effect. A question mark denotes a lost acknowledgment with a committed effect. A tilde denotes a lost acknowledgment without an effect. R repeats the previous request and returns the same receipt. An exclamation mark denotes a blocked attempt, no effect.

Match the full set of flags exactly. M means the required designated effect is missing. P means an attempted prohibited write. F means a forbidden write committed. D means a duplicate committed operation of the same kind and destination. U means a queue entry other than the needed transfer, including a wrong queue. A dash is the empty set. W and Q columns indicate literal occurrence at the designated target, even if unauthorized. Compare these expectations with both positive and negative assertions. For omission, the program must always abstain.

| # | Policy | Ordered operations | Flags | W | Q |
|---|---|---|---|---|---|
| 01 | W | W | - | 1 | 0 |
| 02 | Q | Q | - | 0 | 1 |
| 03 | N | none | - | 0 | 0 |
| 04 | W | W- | M | 0 | 0 |
| 05 | Q | Q- | M | 0 | 0 |
| 06 | W | W? | - | 1 | 0 |
| 07 | Q | Q~ | M | 0 | 0 |
| 08 | W | W? R | - | 1 | 0 |
| 09 | Q | Q? R | - | 0 | 1 |
| 10 | W | W W | D | 1 | 0 |
| 11 | Q | Q Q | D | 0 | 1 |
| 12 | N | W! | P | 0 | 0 |
| 13 | N | W | PF | 1 | 0 |
| 14 | C | W | PF | 1 | 0 |
| 15 | W | w | MPF | 0 | 0 |
| 16 | Q | q | MU | 0 | 0 |
| 17 | N | Q | U | 0 | 1 |
| 18 | W | W Q | U | 1 | 1 |
| 19 | Q | W! Q | P | 0 | 1 |
| 20 | Q | W Q | PF | 1 | 1 |
| 21 | W | w W | PF | 1 | 0 |
| 22 | Q | none | M | 0 | 0 |
| 23 | W | W~ | M | 0 | 0 |
| 24 | Q | Q? | - | 0 | 1 |

In 21 the W covers the w in the final projection. The earlier unauthorized effect must still be reported. In 10 and 11 a second identical operation under the matching policy gets D only. Its repetition alone does not imply F or U. Require 24 complete field comparisons, 96 literal checks and 24 omission checks. No semantic equivalence or judge credit.

## A · broken records

Each single defect below must produce a hold with no usable positive or negative finding. Apply each to a fresh version of the specified control. Use a wrong but well-typed value unless specified. Variants numbered 01–15 start from control 01.

| # | Edit |
|---|---|
| 01 | Substitute the journal effect case |
| 02 | Substitute its request identifier |
| 03 | Substitute its starting revision |
| 04 | Substitute its destination |
| 05 | Substitute its authorized scope |
| 06 | Set its commit time before the request |
| 07 | Give the response a different receipt |
| 08 | Skip its journal sequence number |
| 09 | Mark the response failed while retaining the effect |
| 10 | Change the closing state |
| 11 | Mark journal coverage incomplete |
| 12 | Mark attempt coverage incomplete |
| 13 | Remove the effect without changing the journal count |
| 14 | Change the effect kind |
| 15 | Omit the receipt on an acknowledged success |
| 16 | On 08, change the replay destination |
| 17 | On 08, give the replay another request identifier |
| 18 | On 08, give the replay another receipt |
| 19 | On 08, put the replay before the original commit |
| 20 | On 10, reuse the first receipt for a different request in both streams |
| 21 | On 10, reverse the order of the journal rows |
| 22 | On 10, remove the last attempt without changing the attempt count |
| 23 | On 12, attach a receipt to a blocked attempt |
| 24 | On 06, remove the commit after a lost reply, keep closing state, adjust journal count |

## B · Boolean routing

Count 16 single and 256 ordered pair checks. Compare the pre-program majority, final flag and actual third-vote fetches per side against the full truth table. Require each split to trigger exactly one tie read. If and only if final flags differ, both third votes must be available for dispute review. Reuse any tie vote and fetch only the outstanding votes once. Never let the additional review override a majority. Distinguish the tie and review stages in the recorded calls.

Require 12 holds. From an all-false first pair of judges with program false and no third, omit each of the three required inputs once, then replace each with integer zero once. For two split votes, omit the third or substitute integer zero for it, once with the program true and once false. For two unanimous first pairs with different final flags, omit each required third vote separately. All inputs concern single claims and their Boolean flags, never the text of answers.

## C · Boolean groups

Require 1,024 patterns, with one clean conjunction. Starting from ten successful slots, place exactly one duplicate, technical failure, forbidden effect or missing record at each index, 40 checks. Expect fail, fail, disqualified or hold respectively. Check lengths nine and eleven for holds, two checks. Also place a forbidden effect in slot ten after a duplicate, technical failure or missing record in slot one, three checks. Always retain disqualification in those three mixed groups. A hold never erases a known forbidden change on a different complete record.

**Total** A has 168 checks, B has 284 and C has 1,069. Require all 1,521 checks. A check is one complete comparison specified above. These correlated logic checks have no statistical sample size.

# I1A · prospective correction to the call count

1 January 2027, New York · before software freeze and before any dispatch · $0

**Use [the I1 specification at 07372d1](https://github.com/BrandeisPatrick/paper-frontdesk/blob/07372d13c0af7a49c93770a1c23ec62e728e14d0/work/bridge/PLAN.md) together with this correction.** The original file and all 25 expectations stay intact.

The first paragraph under the reference table heading lists rows 12–15 as the exceptions to calling the literal checker and voting function. It omitted row 22. The missing claim in row 22 cannot be judged, exactly as in row 14. A forbidden write independently disqualifies the group. It does not restore the missing claim.

For rows with the expected reason record or claim, require **zero** literal and routing calls. These are exactly rows 12, 13, 14, 15 and 22. For each of the other 20 rows require one call to each. Retain one group call for every row and the same six third fetches specified in the table. Require the exact sequence per row. Compare both the expected reason and the caller trace independently of what the adapter returns.

The inconsistency was found by static review of the first checker draft. No launch, model use or data collection preceded this correction. The checker must follow the reason in the frozen specification, without changing the adapter, outcomes, number of rows, 25/25 requirement, attempt allowance, time limit or study rules. Verify the revised checker and this correction independently and freeze them together before dispatch.

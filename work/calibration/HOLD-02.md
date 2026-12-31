# Calibration repair held before scoring · 30 December 2026, New York

**The second attempt is unscored.** The service returned all 1,800 requested replies with a Boolean vote. Our [predeclared requirement](REPAIR.md) also required nonblank supporting fields from the first two models. Two Haiku 4.5 replies each lacked one of those values. The collector stopped before the scoring key was released. No result, exclusion, replacement, vote correction or further attempt.

The [first formal miss](RESULT-01.md) remains the only scored run. The second run has a format failure. It neither qualifies the panel nor constitutes a measured second miss under the [original limits](../../checkpoints/2-scoring.md). No further run is available. Hold all progression. The owner was alerted and asked whether to authorize a separate, descriptive readback of all existing votes with the format defect disclosed. This would need a new decision before key access and could not retroactively pass the original test.

## What happened

- All three jobs ended by 20:39:39. From first creation to last completion was about 150 seconds. We matched each to a different set of 600 frozen requests, with 1,800 unique message IDs and 1,800 Boolean values present. No canceled, expired or failed provider calls.
- The provider schema specifies required strings. It allows empty strings and whitespace. The [local check](basis.py) applies the stricter published rule. One response has an empty evidence field and a different response has only whitespace in the supported result field. The other 1,798 meet the format checks. A response can meet a format check and still be factually wrong.
- During collection the first envelope validated, the second was quarantined intact and the third was separately retrieved for preservation. The trusted meter and scoring markers were never created. A [read-only audit](audit_usage.py) checked structure, IDs and costs, with no key access, agreement count, vote estimate or score. Its first local cost calculation rejected a job total passed to the per-request tariff. Applying the tariff to each request reproduced the complete ledger. No live retry.

Two independent reviews reproduced all three transport records, 1,800 bindings, validation failures and charges without consulting outcomes or keys. A separate alignment check confirmed the hold. The read-only audit now verifies every logged request route and response digest, including the quarantined body. The entire audit reproduced with unchanged figures.

## Usage

| Role | Input tokens | Output tokens | Gross USD estimate |
|---|---:|---:|---:|
| Haiku 5.5 | 1,982,294 | 79,578 | 0.11900920 |
| Haiku 4.5 | 1,420,975 | 75,391 | 0.89896500 |
| Sonnet 5.6 | 1,782,494 | 33,421 | 1.94959900 |
| Repair | 5,185,763 | 188,390 | 2.96757320 |

[Aggregate receipts](receipts-02.json). The complete usage estimate replaces the $12.60 hold in the cost ledger. No known jobs pending. Including the first run and earlier format checks, total estimated use is $5.63956325 with $44.36043675 remaining under $50. These figures use provider-reported token counts and the [recorded batch rates](ATTEMPT-02.md), before credits or taxes. No invoice readback. No authority for new spending.

## Private recovery

Use only the original Frontdesk execution directory and the approved checkout on the import path. The pre-run [input archive](ATTEMPT-02.md#commitments) and the separate local `r02-hold/private.tar.gz` preserve the frozen setup and the terminal captures, including the quarantined response. The latter archive has SHA-256 `fc0edb5d74a03bc7c3a123e7729526ddaf5b9f186793950d92bd2fdb1d8088a4`, verified against its 7,301-member index with digest `0bc29b1d968d2a33ae83cdd40067519309d5c56f23d5677af42cf5bbb43c4efc`. Local only. The archived transport data can reproduce the usage audit. Keep keys and service records isolated.

For structural readback only, `python3 -B -m work.calibration.audit_usage original-2a-attempt-2`. Do not post, re-arm, reload the answer key or run an analysis. Check the raw envelope hashes in order.

| Role | SHA-256 of original returned bytes |
|---|---|
| Haiku 5.5 | `f17f013333ee376ca3cc9dcb7a73098fb23f473266eb30a4cc023dcc9aadd682` |
| Haiku 4.5 | `4fa12f498bf079e939bc7d0cf9f3691d81b1834aa441883351e4401a45eb160e` |
| Sonnet 5.6 | `7e596321e491e8940167552b5ab7ea60e43fd75b3e6fc2482aa4dda1e58347bc` |

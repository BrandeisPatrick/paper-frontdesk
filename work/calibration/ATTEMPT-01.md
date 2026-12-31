# Original 2(a) · first formal attempt · 30 December 2026

**Closed.** [First result](RESULT-01.md) · [Current hold](HOLD-02.md). All delivery instructions below describe a past run. Never repeat them.

The [order approval](../../plan/ORDER-20261230.md) and procedure were committed as `5c4ba44cc6dff89971d85fb2ee339e0d095f29a8` before input counting. Use only [draft 4](PREPARATION.md) with [these settings](PROTOCOL.md). Two independent reviews reproduced the 600 labels, 330 action histories, 60 disjoint practice questions, duties of the three judges and request fingerprint. No backend, role or sample change. This check can qualify only these exact Claude judges on the calibration task. No customer, research manuscript, personal information or private label was provided to the service.

## Pricing and reservation before submission

On 30 December at 20:04–20:05 New York, the [official count endpoint](https://platform.claude.com/docs/en/build-with-claude/token-counting) returned 1,800 successful, matched counts. This service is free. The count payload omits the output limit. All other model parameters and five synthetic fields are identical to the batch.

| Model | Calls | Input tokens | Range per request | Batch prices in USD per million input / output |
|---|---:|---:|---:|---:|
| Haiku 5.5 | 600 | 1,779,325 | 2,752–3,222 | 0.05 / 0.25 |
| Haiku 4.5 | 600 | 1,273,099 | 1,960–2,321 | 0.50 / 2.50 |
| Sonnet 5.6 | 600 | 1,779,325 | 2,752–3,222 | 1 / 5 |

The [published rates](https://platform.claude.com/docs/en/about-claude/pricing) and [batch discount](https://platform.claude.com/docs/en/build-with-claude/batch-processing) were rechecked. The provider makes batch results available for 29 days. No cache discount assumed. No US-only inference, additional billable tools or known extra fees. Vendor counts are estimates. With all 512 output tokens consumed on every request, cost at measured input is $4.88564075. Allowing a further 1,024 input tokens for each request gives $5.83796075. The separate byte estimate is $11.06592505.

At 20:05 New York a $12.60 reservation was recorded locally, with $0.0007393 previously estimated and no other outstanding project charges. This leaves $37.3992607 uncommitted under the $50 cap while held. These numbers describe a gross usage limit and local reservation. They do not establish a vendor invoice.

- Measured counts SHA-256 `062d021aaae1b263083bcea6f751a6dc4b5fcf305bc7c406317a4635e2ef799e`.
- Reservation SHA-256 `77de78e8d4875af7b4649811be55931b9d2fa78995c8b7b163d1847aa44bee55`.
- Use the same private Frontdesk root as [the frozen fourth candidate](../DATA.md). Check `original-2a-attempt-1/` before any action. Do not select a new root, relabel or repeat the submission. A sending marker supersedes any earlier report in this file. Reconcile acceptance and all usage from the original job only.
- The owner requested a manuscript update once results are solid or checkpoint 2 finishes. Keep the Frontdesk draft private pending release, with the same stable project layout as the shared manuscript repository. No user quotes, examples, raw evidence, private review notes or secrets in Git.

## Rejection before admission · 20:06–20:08 New York

The sole 15,121,727-byte request returned HTTP 401. No acceptance record, job ID or provider request reference. The original sending mark, request and error event are retained. Its bytes will never be posted again. [HTTP 401](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2) means the request was not applied. The [provider documentation](https://platform.claude.com/docs/en/api/errors) distinguishes authentication rejection from an error on an admitted job.

Several authenticated job-list checks using the same account binding found no corresponding job. Two complete listings 132 and 156 seconds later had provider times after the request, zero matches, no unresolved sizes in the submission window and no more pages. The free count endpoint reproduced the failure with a neutral, padded 15,121,727-byte request. At 512, 980,000 and 5,400,000 bytes it returned 200 with the same count. The evidence implicates message size but does not identify the component responsible. No accepted processing or usage liability for this rejection. An invoice was not accessed.

The lead alerted the owner and obtained two independent implementation reviews. Based on the explicit rejection and complete listing reconciliation, the lead classified this as a transport rejection before admission. No failed provider job, model response, scientific miss or repair. Preserve the numbered attempt and the one existing reservation. Any contrary evidence, uncertain admission or failed processing blocks subsequent dispatch for owner disposition.

### Prospective transport amendment

Under the [implementation authority](../../AGENTS.md) only, replace the single delivery envelope with three stable per-model projections. This changes the number of envelopes and their physical delivery times. Keep the exact case, question, reference, role, parameters, custom ID, per-judge ordering, adjudication and prices. The same 1,800 rows must reconstruct the first request byte for byte when sorted by custom ID. No rerandomization or additional evidence. This is a lead implementation decision, separate from the owner's order change.

| In fixed order | Requests | Bytes | Body SHA-256 |
|---|---:|---:|---|
| Haiku 5.5 | 600 | 5,035,585 | `61cad48e44ec42e27077b3ad1711adb2b5bcc5477c792501ffbfbd2ae27ca710` |
| Haiku 4.5 | 600 | 5,040,985 | `0635ed6fe0494cdf41c79da86e921e8a628196f5382be966f8ca2e4f1bbce851` |
| Sonnet 5.6 | 600 | 5,045,185 | `c54c3da9b4a50d92fdcb8b3461aa32f3f8c67a9a746c486518e7840734080a8a` |

Bind each envelope to its own one-use marker inside the same private attempt directory. Reconcile the original listing once more before delivery. Stop on any ambiguity. Require three distinct provider jobs, three complete 600-item captures, and the full original manifest, unique replies and gross ledger across all jobs before loading the key. No partial analysis, no repeated POST, no replacement cases and no new reservation. Record the coupling of judge and queue time as a limitation.

### Delivery checks · 20:11 New York

The [three-envelope collector](delivery.py) has no command-line launch. It shares the existing request, measured ledger, key, family and reservation hashes. The model-specific projections reassembled to the original 15,121,727 bytes. The prior rejection event digest was verified privately. [Seven new tests](test_delivery.py) exercise duplicate replies across jobs, changed reservations, wrong statuses, interrupted transfers, alternate jobs, swapped bodies, partial results and delayed key access. All 45 combined software tests passed. No synthetic software output counts as a result.

## Three confirmed jobs

After the [delivery commitment](https://github.com/BrandeisPatrick/paper-frontdesk/commit/2990335c4ee12e0db99994becb5562a2bed78949), the complete listing still showed no original 1,800-item job. The projection plan was attached to the same reservation. The three disjoint jobs were each acknowledged exactly once, starting at 20:12:14, 20:12:20 and 20:12:25 New York. The provider returned three distinct identifiers, each with 600 processing. Keep the identifiers in private storage. No further creation requests.

Only within the private Frontdesk execution root `authorized-2a-20261230/`, use the approved checkout on the Python import path, no bytecode and restrictive permissions. Inspect markers in `original-2a-attempt-1/envelope-{0,1,2}`. Use `python3 -B same_attempt.py poll` to read the existing jobs. The capture step requires all three successful terminal states. Do not analyze a partial or unreconciled capture. Use the existing collector, original reservation and latest private evidence. Never create replacement jobs. The admission-time recovery copy is historical and does not authorize repeating later actions.

The private local admission snapshot `admitted-save/private.tar.gz` has SHA-256 `703606b3be99106cfe144b6702c260b1ea8637ff5cbb327850bef86d21b3bbd4`. The 7,927-file index SHA-256 is `448b7297517ead154462bbd8b9755b7aa1fece1b2d84ad34ab907b23ee1290f7`. All members were checked. No remote copy or final outcome implied.

## Closed · 20:14–20:20 New York

All 1,800 results were successful and reconciled. [First formal miss and actual metering](RESULT-01.md). No more requests for this run. The read-only cross-check is `python3 -B independent01.py` from the private execution directory with the approved checkout on the Python path. Preserve the completed archive in `completed-save-01/private.tar.gz` with SHA-256 `e4ba7e0085077a4206b0408bc7b11aa95a0d075b13e2b09e08623421b1f5ba4c` and 7,972-member index SHA-256 `68560fdcd1e851a685b4e897cf307f564f41c4778d86a340f5d7a940b374be18`. Verified locally. Neither this archive nor individual evidence was uploaded.

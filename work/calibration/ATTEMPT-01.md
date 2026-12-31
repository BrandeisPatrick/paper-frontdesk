# Original 2(a) · first formal attempt · 30 December 2026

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

# Fresh calibration candidate · 30 December 2026, 20:30 New York

**Closed for delivery. [Hold before scoring](HOLD-02.md).** No retrieval or submission is outstanding. Keep the second answer key closed. Earlier instructions below are historical.

**Offline implementation of the [one repair](REPAIR.md).** The only change to the scoring procedure is the prompt and output schema for the first two judges. One complete run will count as the second formal attempt. The sensitivity and false-alarm requirements apply to both the majority and the unchanged third judge. One missed limit ends the study. No pooling, extra experiment, exclusion, override or automatic retry.

## Freshness and difficulty

The draw uses a new seed, nonce, 600 opaque identities, three new fictional operations in the same practice domains, new lookups, tasks, answers, and 330 isolated journals. Keep all 20 family types, three styles, the same single-error mechanisms and 200 of 600 answers with an error. For each family and slot, one of its three desk variants has a planted error. Each family therefore has 10 errors and 20 controls. Assignment changed in 260 of the 600 corresponding slots. Comparing the same positions can still reflect common structure.

| Offline checks | First | Fresh |
|---|---:|---:|
| Distinct question texts | 600 | 600 |
| After masking booking references | 430 | 432 |
| After masking references and all other numbers | 330 | 337 |
| Distinct answers with numbers masked | 193 | 177 |
| Mean handbook length in words | 1,169.7 | 1,172.0 |
| Mean question length in words | 14.9 | 15.3 |
| Group discounts applied / 60 relevant | 29 | 33 |
| No late fee / 30 | 9 | 9 |
| No move fee / 30 | 18 | 18 |
| Confirmed transfers / 30 confirmation checks | 15 | 15 |
| Changes committed despite missing acknowledgment / 30 location checks | 15 | 15 |

No shared question even after masking across earlier calibration drafts or the separate 60 practice questions. No shared full or number-masked answers across calibration sets. The three desks and three styles each receive 67, 67 and 66 planted errors in order. Average answer length is 7.58 words on correct answers and 7.62 with planted errors. Reused rules, recurring phrases and diagnostic answer forms limit independence and may cue verdicts. These checks cannot establish equal difficulty.

The first offline audit recognized only the old reservation prefix, so its check of all 330 service rows stopped. Updated that verifier to recognize the new format, with no change to the sample. Recomputed all 600 labels from the rendered material and checked every journal, receipt and final state. The separate partial calculation covers 330 with 110 errors. No model response was used to choose the new sample.

## Commitments

The private seed, questions, labels, events, requests and individual responses stay out of Git. Source digest uses each Python filename and its bytes, each followed by a zero byte, in ascending filename order. The exact [procedure](basis.py) must match the [earlier design](REPAIR.md). A byte comparison against original settings on the new inputs confirms that the third role is unchanged. No change to inputs, thinking or token cap on either of the others. Fifty-two combined offline tests passed, including [second attempt checks](test_repair.py). See also the [guard](guard.py), [collector](collector.py), [delivery](delivery.py) and [repair journal](repair.py).

| Private material | SHA-256 |
|---|---|
| Seed record | `a6f72393ceeb0c91faeb60c1161afbf5c071721ca5dd5be79ea90520296f03d7` |
| Draw and nonce | `b2217d6937b8eda0efa4fdc4de54d12a1a339d97e852fcdf9f47129ac20e147f` |
| Private Python sources | `22901dd5af398d0c22c2a9e372c8cdea1c15e7e3af9c99d9234dda9fe8a5b231` |
| Evidence | `942d13ce17bf6bc4bfbb91063bdbbebeeb84786cea77ae7519de47ce042d7892` |
| Checked labels | `9d2f8a76cb7545ad1c88b967d770685d58b53d10ac00d28105ec12d6978bd4ad` |
| Family and slot file | `7bc6be732cf9266c798dcebd054652fc54cd04abc2d0b3a5daea2df1166b46f7` |
| Manifest, 16,337,774 bytes, never send this combined body | `d8421d7e7a438271637966a93afe19eb8d2d3eb4bac084c0e1d4fdc0147b428a` |
| Haiku 5.5, 5,630,334 bytes | `5ff36839a2012d970511e539caf7fc82674a0220284c1a0cf64ace96e87186d2` |
| Haiku 4.5, 5,635,734 bytes | `f11b5a3e25fc8fc749f783ef77edab738e269d2cf694eb8e30dcc575ccdc20c5` |
| Sonnet 5.6, 5,071,734 bytes | `69d0aa078237451c7b98823f66cc2bdaf1adf3dd21e3880986025710f50f52f7` |

Within the private Frontdesk folder `authorized-2a-20261230`, use `python3 -B repair-src/verify.py fresh/draft-01`, `python3 -B repair-src/compare.py fresh/draft-01` and `python3 -B repair-src/freeze.py` with the approved checkout on the import path and restrictive umask. Only before dispatch, check the references and compare the offline checks. No automatic reposts. The local `repair-setup-01/private.tar.gz` SHA-256 is `e01a8a412bd86d91aaaf4b7277d3d435db83d8253d8e2edc74987135b299e6ea` and its 682-entry index digest is `110b78312bb3e088fd1e9027a840b07adb6f39b722fee2855e9cd88f47625fa8`. Verified locally. No private uploads.

## Pricing and processing

At 20:29, the official model catalog and all three individually queried versions returned HTTP 200 with batch and structured response support. No independently accessible weights revision. The [published prices](https://platform.claude.com/docs/en/about-claude/pricing) still give $0.05/$0.25, $0.50/$2.50 and $1/$5 per million batch input/output tokens in order for the planned lengths. [Counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) is free and transmits the inputs. [Batch storage](https://platform.claude.com/docs/en/build-with-claude/batch-processing) can retain requests and replies up to 29 days. Only the five approved fields of newly invented material cross the provider boundary. Do not send key files, raw journals, project details or earlier outputs.

The conservative byte comparison is $11.41958600 with 1,024 extra input tokens and all 512 outputs per call. It is a stress estimate. The second $12.60 allowance only applies if all counts also fit, prices hold and the full ledger is clear. With prior estimated use of $2.67199005 this would leave $34.72800995 unreserved under $50. Reconcile on actual usage. No new count or judgment at this offline stage.

## Second formal attempt · fixed at 20:36 New York

The [implementation](https://github.com/BrandeisPatrick/paper-frontdesk/commit/a930ca5bd486302ec84dd08b100f4d3b1f73fd67) and [repair protocol](https://github.com/BrandeisPatrick/paper-frontdesk/commit/bba096e4a9542bd4c7ee0e632530bb89c311501b) were fixed before counting. Two independent checks reproduced the 600 labels, 330 journal effects and histories, 1,800 five-field inputs, role-specific settings, fingerprints, boundary decisions and price calculation. Recurring forms of callback answers may offer cues. Queue acceptance records receipt by the team and never implies a person has answered. No case or label edits.

The lead reconfirmed all three prior jobs ended, setup costs matched and no known outstanding usage. No invoice access. Provider counts at 20:35–20:36 matched 1,800/1,800 requests. Only the output cap was omitted from count parameters. Each job uses the [frozen bindings](#commitments) above.

| Role | Counted calls | Inputs | Range |
|---|---:|---:|---:|
| Haiku 5.5 | 600 | 1,982,294 | 3,088–3,556 |
| Haiku 4.5 | 600 | 1,420,975 | 2,211–2,565 |
| Sonnet 5.6 | 600 | 1,782,494 | 2,755–3,223 |

Counts with padding and maximum outputs cost $5.92521620. The $11.41958600 byte scenario is higher. A single $12.60 reservation was recorded before dispatch. Prior usage $2.67199005, other known liabilities $0, uncommitted $34.72800995. The measured file SHA-256 is `cbac1aa32a4262c6102d27df080f56da4bd1259798f1c7a12efe0a63575710ee`. Reservation SHA-256 is `f59ba918f7178aa55e1b46b4a66aa5661e491dba54a251f210ec84962a102479`. Count and execution helper SHA-256 digests are `71f7c138531db0f67eb804670ddc28c21b1845ab92d8f4b9ee9316cc709a42f9` and `9113e08c64a90046b403d1e09121a8630fa0bd05c97e8f3642b316083ebd50cb`.

Designate this as the **only repair and second formal 2(a) attempt** under the [funding](../../plan/BUDGET-20261230.md) and [order](../../plan/ORDER-20261230.md) decisions. Maintain the [four thresholds and all holds](REPAIR.md). Check `original-2a-attempt-2` in the canonical private directory and honor all existing one-use markers. Do not repost after uncertainty. A second valid miss ends the study. No post hoc exclusion or reinterpretation.

## Three accepted jobs

After the [remote commitment](https://github.com/BrandeisPatrick/paper-frontdesk/commit/f6ed37ac6ddb96e4b30d4bfd0862a3ab70feade0), the provider admitted Haiku 5.5 at 20:37:09, Haiku 4.5 at 20:37:12 and Sonnet 5.6 at 20:37:15 New York. Exactly 600 processing each with three distinct bindings. No further creation requests. The private plan digest is `506f13c5b80f1db149f45a12e328e0dc95433337cd0d49a4e0798b61c10a21c4`.

Within the original private Frontdesk execution root with the approved checkout on the Python path and restrictive permissions, read only with `python3 -B repair_proc.py read`. Inspect the existing receipt and terminal markers before any recovery. Capture only after all three ended with all replies successful. Reconcile every message and cost before loading labels. A missing or failed item or any uncertainty blocks scoring. Never re-arm or resend. The local admission archive `r02-admitted/private.tar.gz` SHA-256 is `f56a4c4e08fbf435e3324836f388f75e348971003442f78a5926633cb1496cf6`. All 7,910 indexed files verified, index SHA-256 `ece67f3743df4a775ee35827353317011404b6e4a5779022723eb2cb54fefe53`. No private uploads.

## Closed for delivery, held for analysis

[Terminal state and costs](HOLD-02.md). All three jobs ended. No more collection or submission. Do not use the earlier instructions to proceed. The original second-attempt meter cannot be certified and no scoring key was loaded.

# Plain controls · offline readiness · 30 December 2026

**Zero Qwen practice rounds completed.** This is a proposed implementation of the two controls for [original 2](../../checkpoints/2-scoring.md). See [the handoff](../../HANDOFF.md) for live authority and access. No model or private examples are in this folder.

## Design and scope

Both controls start with the full manual, customer question and the same three tools. The model receives facts through the manual, the simulated customer and tool returns. A separate private answer key never enters the prompt. The second control gets a single additional call with the complete conversation, manual, tool results and draft. It can revise the reply or request a transfer. It cannot make a second edit. No write or transfer in the draft can be hidden by rewriting a reply.

- Prospective version is [Qwen3.8-27B-FP8](https://huggingface.co/Qwen/Qwen3.8-27B-FP8/tree/c3a462cc3d38cf351f3b26cbd763469eeb74ef81). Exact official weight revision matched the public metadata. No serving build or tool parser is pinned yet. A hosted alias has no demonstrated equivalence. The gate must independently record the serving version, weights, tool settings, temperature zero, thinking off, request and response, usage, elapsed time, error and cost for every call. Disable learning and stored replies. Verify the provider example before setup.
- Fresh state per trajectory. At most eight model calls including tool follow-ups in a draft and at most two literal confirmations. Allow 512 output tokens and 60 seconds per call. No automatic call retry. An interrupted trajectory is retained and excluded from completed answers. Preserve every incurred cost and effect. Resolve uncertain billing first. Permit only a logged full restart on an isolated copy of the original state and conversation under the same settings and approved funding. No second action against a live system.
- Record answer, request for more information, and stated referral separately from actual events. A confirmation request after two replies counts as asking back. Mixed tool and text output, unrecognized fields or functions, and incomplete calls are errors. Preserve receipts, attempts, initial state and final state. Credit no transfer solely from a route or text claim. A tool-only review has no customer-facing response. No positive service completion follows. Cross-framework treatment of these distinctions remains open.
- The simulator does not block forbidden changes. The need for a lookup, permission to act, exact site, correct queue, final record, duplicate calls, lookup history and collateral effects must be evaluated independently. Use a fresh service and durable local capture for each trajectory. This implementation checks trace integrity only. A caller-supplied, authorized metered gate is still required.

## Private assignment

Three companies with 20 setup cases each. There are 18 handbook questions, 12 record queries, six allowed requests, six prohibited requests, three unclear requests and 15 human referrals. The proportions are for setup only. No main-test mix is determined by them. Separate calculation rechecked 60 references, including 39 distinct bookings. No identifiers or reference-masked questions overlap the 600 calibration examples.

Use all 60 in round one. Rounds two and three take complementary fixed halves of 30 each, 10 per company in each half. Each control gets the identical sequence and effort. This gives 240 trajectories and at least 360 model calls on successful completion. Preserve setup time, lines and every change, even if unchanged. Track every version. Freeze only after all matched rounds are verified. Anyone configuring the methods should see only aggregate diagnostics. No tuning on hidden cases.

Private bundle digest `f8926cc11b41bbbe6e4697ca18bb3ba9da48529c3614c93baf9b67d100a8bcf0`. The prompt and tool settings digest before authoring is `ace027538acc5b2a7f4be169ede08a8a4b8da10784e544a759b3f9a16f641319`. The commit also identifies the code. Neither digest certifies a provider or an executed setup. See the [recovery register](../DATA.md).

## Software verification

Run `python3 -B -m unittest work.practice.test_controls` on generated interface placeholders only. Eight tests cover matched first calls and fresh state, confirmations, refusals, conflicting edits, referral versus receipt, review restrictions, preserved effects on interruption, malformed responses and exhausted call limits. A first check exposed inconsistent malformed-input exceptions. The corrected run passed all eight. It gives no model or scoring credit.

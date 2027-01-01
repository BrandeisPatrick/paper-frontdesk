# Anthropic calibration readiness

1 January 2027 · [Amended result](RESULT-02.md) · [Eligibility amendment](../../plan/ELIGIBILITY-20270101.md) · [Offline procedure and tests](READBACK-02.md). The notes below record the earlier hold.

30 December 2026 · [Owner direction](../../plan/CALIBRATION-20261230.md) · [Original 2](../../checkpoints/2-scoring.md) · [Updated budget](../../plan/BUDGET-20261230.md)

[First formal result](RESULT-01.md) · [Execution and recovery](ATTEMPT-01.md). The first panel missed both targets. The [second attempt](HOLD-02.md) has two format violations and no score. The earlier readiness notes below describe setup.

## Live interface checks · 30 December, 19:04–19:06 New York

Three [token counts](https://platform.claude.com/docs/en/build-with-claude/token-counting) followed by three [Messages](https://platform.claude.com/docs/en/api/messages/create) calls returned the expected boolean on an isolated formatting instruction. No study example or source document was used. All three model names matched. The API reported batch and structured output support. Batch delivery and accuracy remain untested.

| Exact identifier | Input | Output | Gross USD at standard rates |
|---|---:|---:|---:|
| claude-haiku-5-5 | 213 | 8 | 0.0000253 |
| claude-haiku-4-5-20251001 | 158 | 8 | 0.000198 |
| claude-sonnet-5-6 | 213 | 9 | 0.000516 |
| **Total** | **584** | **25** | **0.0007393** |

Gross metered estimate before possible credits or taxes, no invoice access. Allow up to 512 output tokens. Disable thinking on Haiku. Sonnet uses adaptive thinking and low effort. Use the same strict Boolean [schema and input fingerprint](anthropic.py) for all. Never infer agreement from this formatting exercise.

The [Hugging Face catalog](https://router.huggingface.co/v1/models) listed Qwen3.8-27B with tools and FP8 via DeepInfra at $0.15/$1.875 per million input/output. Its first isolated tool request returned [HTTP 402](https://huggingface.co/docs/inference-providers/pricing). No response tokens or free route. This catalog also does not establish the backend weight revision. [RunPod v2](https://docs.runpod.io/api-reference-v2/overview) returned HTTP 200 for pod listing and 403 for GPU catalog read. The older management host failed at the network proxy. [Hosting Qwen](https://www.runpod.io/blog/qwen3-8-27b-runpod-serverless) would require deploying a GPU worker. Local resources include 16 GiB RAM and no GPU. No rental or credit purchase made. Keep the two controls and matched three practice rounds. Seek an explicit decision before any reordering.

## Initial checks before the funding decision

**Anthropic authentication verified on 30 December 2026.** The cloud HTTP secret `ANT_KEY` authenticated to the [model listing](https://platform.claude.com/docs/en/api/models/list). All three proposed identifiers below were listed, and the individual metadata requests returned HTTP 200 with the exact IDs. No inference, billing or batch capability was tested. No cases were sent.

The earlier unauthenticated listing returned HTTP 401. The three existing credentials passed read-only GitHub, Hugging Face and RunPod checks on their respective services. Neither the [Hugging Face public catalog](https://router.huggingface.co/v1/models) nor [RunPod's model list](https://docs.runpod.io/model-apis/reference) established access to Claude. [GitHub Models](https://docs.github.com/en/github-models) is retired. Project access cannot establish model access.

## What the local code checks

The [candidate adapter](anthropic.py) prepares separate in-memory batch rows for each judge. It cannot make a network call. IDs bind the run, prompt, case and requested model. Start with random opaque case IDs and a private random run nonce. The model-visible fields are the question, handbook, record, reliable tool evidence and proposed answer. Keep gold labels, program flags, framework identity, peer votes and evaluator information out of those fields. A separate human or authorized data review must check blinding within the text.

For **original 2(a)**, each of three models must return one usable, blind result for every one of the same 600 items. Join by ID. Reject incomplete, duplicate, wrong-version, refused or malformed results. Compute two-of-three and the third alone separately. Both must independently detect at least 186 of 200 planted errors and flag no more than 4 of 400 correct answers. Show unanimous errors, disagreement and the operational program-or-majority result separately. A program catch cannot rescue either numeric check. Report first-pair disagreements separately from all split votes. When the first two judges disagree on every item, the majority follows the third on every item. Even then the two numeric limits can be met without independent corroboration. Do not use any aggregate as a pass for all of 2.

The request bodies and response reader follow the [Messages format](https://platform.claude.com/docs/en/api/messages/create) and [batch format](https://platform.claude.com/docs/en/build-with-claude/batch-processing). A strict local parser requires a single boolean judgment. No API compatibility claim follows from testing against artificial records. The helper assumes an authorized collector verifies request and response provenance, bills, and frozen inputs. It cannot prove a vendor processed the intended evidence. The separate [collector](collector.py) has been exercised only with a simulated transport. The interface checks above used isolated calls. No fixture file or answer key is included.

## Cost before choosing a configuration

The owner chose the provider for calibration. The following model versions, order and use of batches remain **proposals**. Recheck availability before any approved run, particularly for [legacy Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview). No automatic fallback. Prices are USD for original 2(a) only.

| Candidate role and [API model](https://platform.claude.com/docs/en/models/overview) | Per million input / output | Assumed tokens per case | Standard, 600 | Batch, 600 |
|---|---:|---:|---:|---:|
| First, `claude-haiku-5-5` | $0.10 / $0.50 | 8,500 / 300 | $0.60 | $0.30 |
| Second, `claude-haiku-4-5-20251001` | $1 / $5 | 8,500 / 300 | $6.00 | $3.00 |
| Third and solo, `claude-sonnet-5-6` | $2 / $10 | 14,000 / 300 | $18.60 | $9.30 |
| **Total** | | 1,800 requests | **$25.20** | **$12.60** |

[Anthropic prices](https://platform.claude.com/docs/en/about-claude/pricing) and the [previous volume assumptions](../stats/ROUTES-20261230.md) give these estimates. All three must see the same relevant evidence. Historical token lengths are for cost sensitivity, without prescribing different evidence. At equal 8,500 inputs and 300 outputs per judge, batch cost is still $9.30. The original AI limit was $9 for 1–4 together. See the [dated exception](../../plan/BUDGET-20261230.md). Keep rental funds separate.

For scale, replacing just the old 2(a) line in the earlier two-batch estimate leaves $5.531488 of other assumed work. At 300 output tokens including thinking, the illustrative break-even is 2,229 input tokens per judge per item. Equal 2,000-token inputs would give about $3.26 for 2(a) and $8.79 in combination. Repeating the entire 2(a) test once on fresh items would bring that illustration to $12.04. The estimates omit unresolved reading costs and other retries. They do not establish affordability or imply the old judges can be used without their own calibration. Never cut relevant evidence or sample size to meet this illustration. [Cache hits in batches](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) are uncertain and no savings are assumed. Batch processing may store data for up to 29 days.

## Historical preparation checklist · superseded by the [current hold](HOLD-02.md)

1. Use the existing `ANT_KEY` binding only with `api.anthropic.com`. The verified configuration requires no rename. Keep keys out of files, logs and chat.
2. Resolve which judge configuration the calibration will qualify. Three models from one developer may share mistakes. Their result cannot validate another panel. Keep the separate maker requirement for the literature review. Original 2(d) specifies Mistral for checking the key. Do not silently substitute a model. No change to Qwen, Gemini or subsequent study judgments.
3. Preserve the three rounds on 60 practice items and freeze both controls. Establish the authorized private cases, reference quality, blinding, exact settings and response handling. Fix formal attempt status before scoring. The [first attempt](RESULT-01.md) was scored. The sole repair was used and is blocked before scoring. Do not send any additional requests. Checks (b)–(f) have no results.
4. Verify permitted processing, retention, actual token counts including thinking, retries, later scoring and full remaining commitments. Even [free token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) would transmit data. Seek funding only against a complete estimate. Keep the existing holds in force.

## Reproduce offline

```sh
python3 -B -m work.calibration.price
python3 -B -m unittest work.calibration.test_anthropic work.calibration.test_guard work.calibration.test_capture work.practice.test_controls work.calibration.test_collector
```

Thirty-eight software tests passed on generated counters and interface placeholders. These include an all-disagreement case, capture corruption, interrupted local records and unacknowledged action handling. They cover the numeric boundaries, keyed joins, response validation, separate program flags, price arithmetic and incomplete or over-budget submissions. The [cost guard](guard.py) and [private journal](capture.py) are offline. Read [the proposed procedure](PROTOCOL.md) before use. The complete simulated sequence covers 1,800 counts, one submission, status and result binding. Recovery checks cover a timeout after sending, rejection of duplicate attempts, short reads, interrupted local writes and same-job retrieval. These tests make no live requests and earn no calibration credit.

# 08 Prices and choice of models

Checked 27 Dec 2026, about 19:00 New York time. All US dollars. All prices are vendors' own list prices, read on their pages today. No model was called, nothing was rented.
Calculator: `work/stats/first_cost.py` (no network; `python3 work/stats/first_cost.py --help`).

## 1. What should change the plan

1. **"Temperature 0" is no longer available on the current closed models.** Repeated answers from them cannot be forced to be equal with that setting.
   - Google: Gemini 3.5 Flash and later, all Gemini 4 models "silently ignore" temperature, top_p, top_k, with no warning ([text generation guide](https://ai.google.dev/gemini-api/docs/text-generation.md.txt)).
   - Anthropic: the page for Haiku 5.5 says to omit them ([Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview)); in the newest API version sending them gives an error on every model ([versioning](https://platform.claude.com/docs/en/api/versioning)). I found no seed in the Messages reference.
   - OpenAI GPT-6: remove temperature unless reasoning effort is `none` ([GPT-6 guide](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md)). `seed` exists in Chat Completions only, "best effort", "not guaranteed" ([reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create.md)).
   - So the clean test of question 2 needs an open-weight model we serve ourselves. For business readers this is itself a finding.
2. **Serving it ourselves is still not repeatable by default.** vLLM "does not guarantee the reproducibility of the results by default". In server mode the only fix is "batch invariance" (beta), and only on the same hardware and version ([vLLM docs](https://docs.vllm.ai/en/latest/usage/reproducibility.html), [batch invariance](https://docs.vllm.ai/en/latest/features/batch_invariance.html)). Its tested list has Qwen3.5-4B, Qwen3.6-35B-A3B-FP8 and gpt-oss-20b, **not** Qwen3.8-27B or Gemma 4. Plan a short smoke test of it.
3. **The rented GPU is cheap; judges and the closed model are the larger risk to the budget.** See section 6.
4. **Thinking must be switched off or fixed.** 200 output tokens per call is only true with thinking off. Hidden thinking is billed as output. With 1,000 thinking tokens per call the hosted Qwen cost rises from $15 to $59 (1 try, 2.5 calls). GPT-6.2 Sol, Claude Opus 5.6 and Sonnet 5.6 cannot switch it off.
5. **Dates to watch.** GPT-4o, GPT-4o mini, GPT-4.1 and GPT-4.1 mini shut down on **14 Jan 2027** ([deprecations](https://developers.openai.com/api/docs/deprecations)): do not use them, and check that no framework falls back to one by default. Gemini 3.6 and 3.8 Flash **double in price on 1 Jan 2027**. Gemini 4 starts charging for cache writes on 12 Jan 2027 ([pricing](https://ai.google.dev/gemini-api/docs/pricing)).

## 2. API prices per 1 million tokens

Sources: [OpenAI](https://developers.openai.com/api/docs/pricing), [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), [Google](https://ai.google.dev/gemini-api/docs/pricing). Batch = 50% off at all three; answers come later, so it fits judges (one call each), not agents (calls wait for each other).
OpenAI and Google also sell "Flex": the batch price on a normal, slower call. That does fit agents. OpenAI has Flex for Luna and 6.1 Terra, not for 6.2 Sol or 6.3 Astra. Anthropic's page shows no such tier.

| Maker, tier | Model ID | Input | Output | Cached input | Batch in / out | Temperature | Seed | Fixed version |
|---|---|---|---|---|---|---|---|---|
| OpenAI small | `gpt-6-luna` | 0.10 | 0.50 | 0.01 | 0.05 / 0.25 | only with effort `none` (to test) | best effort, Chat API | ID is its own snapshot, no date |
| OpenAI mid | `gpt-6.1-terra` | 1.00 | 5.00 | 0.05 | 0.50 / 2.50 | same | same | same |
| OpenAI | `gpt-6.2-sol` | 2.00 | 10.00 | 0.10 | 1.00 / 5.00 | no (thinking always on) | same | no snapshot list seen |
| OpenAI top | `gpt-6.3-astra` | 8.00 | 40.00 | 0.40 | 4.00 / 20.00 | no | same | not checked |
| OpenAI older | `gpt-5.4-mini-2026-03-17` | 0.75 | 4.50 | 0.075 | 0.375 / 2.25 | only without thinking (docs, not tested) | same | **dated** |
| Anthropic small | `claude-haiku-5-5` (prompt up to 100k) | 0.10 | 0.50 | 0.01 | 0.05 / 0.25 | no | none found | "pinned snapshot" |
| Anthropic mid | `claude-sonnet-5-6` | 2.00 | 10.00 | 0.10 | 1.00 / 5.00 | no | none found | pinned |
| Anthropic top (main) | `claude-opus-5-6` | 4.00 | 20.00 | 0.20 | 2.00 / 10.00 | no | none found | pinned |
| Anthropic highest | `claude-fable-5-2` | 8.00 | 40.00 | 0.20 | 4.00 / 20.00 | no | none found | pinned |
| Google small | `gemini-3.5-flash-lite` | 0.30 | 2.50 | 0.03 + storage | 0.15 / 1.25 | ignored | field exists, effect unknown | "stable", "usually" unchanged |
| Google Flash | `gemini-3.8-flash` | 0.75, then **1.50 from 1 Jan** | 3.75, then **7.50** | 0.075, then 0.15 | 0.375 / 1.875, then double | ignored | same | same |
| Google mid | `gemini-4-hydrogen` and `gemini-helium` | 1.50 | 7.50 | 0.075 | 0.75 / 3.75 | ignored | same | same |
| Google | `gemini-4-neon` | 3.00 | 15.00 | 0.15 | 1.50 / 7.50 | ignored | same | same |
| Google top | `gemini-4-carbon` | 4.00 | 20.00 | 0.20 | 2.00 / 10.00 | ignored | same | same |

Cache writes: Anthropic (5 minutes) and OpenAI (GPT-5.6 and later) charge 1.25 x the input price. Google charges this on Gemini 4 from 12 Jan 2027.
In the pages I read, only Anthropic promises in writing that the model behind an ID stays the same ([model IDs](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)). OpenAI says snapshots "let you lock in" a version. Google says stable models "usually don't change".

## 3. Hosted open-weight models, per 1 million tokens

DeepInfra accepts temperature and tools for all of these; some other hosts lack tools or seed. The weights are public, but the host chooses the compression (FP8, FP4) and may change it, so name the host and never let a router pick.
Sources: [DeepInfra](https://deepinfra.com/pricing), [Fireworks](https://fireworks.ai/pricing), [Together](https://www.together.ai/pricing), [Hugging Face router list](https://router.huggingface.co/v1/models), [OpenRouter list](https://openrouter.ai/api/v1/models).

| Model | DeepInfra in / cached / out | Range over hosts, in / out | Seed at DeepInfra |
|---|---|---|---|
| Qwen3.8-27B | 0.15 / 0.0375 / 1.875 (FP8) | 0.035-0.99 / 1.05-3.20 (OpenRouter, 21 hosts); Fireworks 0.35 / 1.50 | yes |
| Qwen4-35B-A3B | 0.06 / 0.003 / 0.36 (**FP4**) | 0.02-0.12 / 0.14-0.72 | yes |
| Gemma 4 31B | 0.20 / none / 0.40 (FP8) | 0.069-0.38 / 0.10-1.15 (Hugging Face) | yes |
| Muse Glimmer 1.5 30B | 0.30 / 0.04 / 1.20 (**FP4**) | 0.29-0.30 / 1.20 (Hugging Face, 4 hosts) | yes |
| gpt-oss-20b | 0.03 / 0.015 / 0.14 | 0.017-0.20 / 0.085-0.36 | yes |
| DeepSeek-V4.1-Flash-1214 | 0.098 / 0.0029 / 0.294 (FP8) | 0.02-0.90 / 0.10-3.65; Together 0.24 / 0.96 | yes |

Fees: Hugging Face adds no markup; a PRO account includes $2 of credit a month ([page](https://huggingface.co/docs/inference-providers/pricing)). OpenRouter adds 5.5% (at least $0.80) when credit is bought by card ([FAQ](https://openrouter.ai/docs/faq)).

## 4. Runpod, one GPU, per hour

Source: [runpod.io/pricing](https://www.runpod.io/pricing) (page says "Updated December 15, 2026"). The GPU pages label these prices "Secure Cloud".

| Memory | GPU | Secure, $/hour |
|---|---|---|
| 24 GB | RTX A5000 / RTX 3090 / L4 / RTX 4090 | 0.27 / 0.50 / 0.69 / 0.89 |
| 32 GB | RTX 5090 | 1.39 |
| 48 GB | A40 / RTX A6000 / L40 | 0.59 / 0.69 / 0.82 |
| 48 GB | **RTX 6000 Ada** / L40S / half RTX PRO 6000 | **1.09** / 1.09 / 1.39 |
| 80 GB | A100 PCIe / A100 SXM / H100 PCIe / H100 SXM | 2.09 / 2.19 / 2.89 / 4.39 |
| 96 GB | **RTX PRO 6000** (H100 NVL has 94 GB: 3.19) | **2.69** |

- **Community Cloud: no official price found.** The public pages show Secure only, and Runpod "is no longer accepting new hosts" there ([docs](https://docs.runpod.io/references/gpu-types)). Third-party pages name about half the Secure price. Do not plan with it. Live prices need the login.
- Storage: container or volume disk $0.10 per GB and month while running, volume $0.20 when stopped, network volume $0.09 ([docs](https://docs.runpod.io/pods/pricing)). 100 GB for one day is about $0.33.
- Billing is by the second. At a zero balance pods stop, and a pod without a network volume is deleted with its data. The account must hold at least one hour of credit. The default limit is $80 per hour, so it does not protect a small budget.
- API: `rest.runpod.io/v1/gpus` gives error 502 and the GraphQL list gives 401 (login needed) from this machine. I created nothing.

## 5. Which models

Model cards and file sizes read on Hugging Face today. Downloads are the last 30 days, a weak sign of use; I found no solid count of business use. Benchmark scores on cards are the makers' own.

| Model | Maker | Released | Licence | Files | Context | vLLM | Downloads | Note |
|---|---|---|---|---|---|---|---|---|
| **[Qwen3.8-27B-FP8](https://huggingface.co/Qwen/Qwen3.8-27B-FP8)** | Alibaba | Aug 2026 | Apache 2.0 | 30.9 GB | 262k | [recipe](https://recipes.vllm.ai/Qwen/Qwen3.8-27B), tool parser, thinking can be off | 2.7M (+3.1M full size) | speed measured on 6 GPU types; 21 hosts |
| [Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) | Alibaba | 3 Dec 2026 | Apache 2.0 | 60.2 GB, 39.7 GB on the GPU | 1M | [recipe](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B) needs a special or nightly image; lists 80 GB cards and up | 0.5M | 3 weeks old; too tight for 48 GB |
| **[Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it)** | Google | about Apr 2026 | Apache 2.0 | 62.5 GB; [FP8](https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-block) 33.3 GB; Google's own 4-bit 23.3 GB | 256k | [recipe](https://recipes.vllm.ai/Google/gemma-4-31B-it) | 4.3M | card: tau2 76.9% (average of 3) |
| [Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) | Meta | Dec 2026 | Apache 2.0 + usage policy | 59.6 GB; 4-bit 16.0 GB | 1M | card: temporary guide "until native support lands"; a recipe exists | 0.1M | strong card scores; too new |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | OpenAI | Aug 2025 | Apache 2.0 | 27.5 GB in the repository; card: runs "within 16GB" | 131k | yes; batch invariance tested | 4.7M | 16 months old |
| [Granite 4.2 30B](https://huggingface.co/ibm-granite/granite-4.2-30b) | IBM | 25 Aug 2026 | Apache 2.0 | 58.6 GB; FP8 30.1 GB | 128k | yes, own parser | 0.03M | card asks for temperature 1.0 always |

**First model: Qwen3.8-27B-FP8**, fixed at commit `c3a462cc3d38`, thinking off, on one 48 GB card. Reasons: free licence, wide use, tool calling in vLLM, public speed tests of this exact file, and the same weights for sale at 21 hosts for a cheap cross-check. Weak points: Alibaba's advice for thinking-off is temperature 0.7, so temperature 0 is our choice and must be stated; a 24 GB card is too small.
**Second model, other maker: Gemma 4 31B** (Google), FP8 made by Red Hat, commit `5f5219032b1e`. It fits 48 GB on paper; the only speed test found used an RTX PRO 6000, so budget for that.
**Closed model: `gpt-6-luna`** at effort `none`, on Flex. It is OpenAI's own named replacement for GPT-4o mini and 4.1 mini, costs little, and thinking can be off. Limits: tools in Chat Completions work only at effort `none` ([page](https://developers.openai.com/api/docs/models/gpt-6-luna)). OpenAI's guide implies temperature is allowed there; OpenRouter lists it as not supported. One test call will settle it; the fallback is `gpt-5.4-mini-2026-03-17`, dated but 7.5 to 9 times the price.
Claude Haiku 5.5 costs the same, but Claude runs this project, so it is the weaker choice.

**Judges.** Keep one judge the same in every stage and swap the other, so no maker judges its own model and Claude judges nothing.

| Tested model | Judge 1 (always) | Judge 2 |
|---|---|---|
| Qwen3.8-27B, Gemma 4 31B | DeepSeek-V4.1-Flash-1214 | `gpt-6.1-terra` |
| `gpt-6-luna` | DeepSeek-V4.1-Flash-1214 | `gemini-4-hydrogen` |

DeepSeek-V4.1-Flash-1214 is dated, has an MIT licence and open weights ([card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)) and accepts temperature and seed, so the judging can be rerun. Whether either judge is accurate enough is **not known**: check both against Pat's own ratings on a sample. Let both judges score about 100 shared answers when Judge 2 changes. Fixed facts (price, hours) should be checked by code first, which needs no judge.

## 6. Cost

Assumptions, all changeable: 5 arms; 650 main questions; repeat test 60 x 5 x 4; 6,000 input + 200 output tokens per call; 2 judges at 7,500 + 300. **Ours, not measured:** 90% of agent input and 75% of judge input read from cache; thinking off; no second AI playing the customer.

Answers: 1 try = 3,250 + 6,000 = **9,250**. 3 tries = 9,750 + 6,000 = **15,750**.

Agent cost, one model, all 5 arms. Cells show 1.5 / 2.5 / 5 calls per answer:

| Option | 1 try, list price | 1 try, cache | 1 try, cache + Flex | 3 tries, list price | 3 tries, cache |
|---|---|---|---|---|---|
| Qwen3.8-27B, DeepInfra | 18 / 29 / 59 | 9 / 15 / 31 | not confirmed | 30 / 50 / 100 | 16 / 26 / 53 |
| Gemma 4 31B, DeepInfra | 18 / 30 / 59 | no cache price | not confirmed | 30 / 50 / 101 | no cache price |
| GPT-6 Luna | 10 / 16 / 32 | 3 / 5 / 11 | 2 / 3 / 5 | 17 / 28 / 55 | 5 / 9 / 18 |
| Claude Haiku 5.5 | 10 / 16 / 32 | 3 / 5 / 11 | none | 17 / 28 / 55 | 5 / 9 / 18 |
| Gemini 3.5 Flash-Lite | 32 / 53 / 106 | 12 / 19 / 39 | 6 / 10 / 19 | 54 / 91 / 181 | 20 / 33 / 66 |
| GPT-6.1 Terra | 97 / 162 / 324 | 28 / 47 / 93 | 14 / 23 / 47 | 165 / 276 / 551 | 48 / 80 / 159 |
| Gemini 4 Hydrogen | 146 / 243 / 486 | 39 / 65 / 130 | 19 / 32 / 65 | 248 / 413 / 827 | 66 / 110 / 221 |
| Claude Sonnet 5.6, GPT-6.2 Sol | 194 / 324 / 648 | 56 / 93 / 187 | none | 331 / 551 / 1,103 | 95 / 159 / 318 |

The script also prints the top models. Sonnet 5.6, Opus 5.6, GPT-6.2 Sol and GPT-6.3 Astra always think, so their real cost is higher.

Rented GPU, Qwen3.8-27B-FP8, with 3 hours of set-up:

| GPU | Published speed, output tokens/s | 1 try, hours | 1 try, $ | 3 tries, $ |
|---|---|---|---|---|
| **RTX 6000 Ada 48 GB** | 528 | 5.9 / 7.9 / 12.7 | **7 / 9 / 14** | 9 / 12 / 22 |
| RTX PRO 6000 96 GB | 1,050 | 4.5 / 5.4 / 7.9 | 12 / 15 / 21 | 15 / 19 / 31 |
| H100 SXM 80 GB | 1,831 | 3.8 / 4.4 / 5.8 | 17 / 19 / 26 | 20 / 24 / 34 |
| L40S 48 GB | 181 (only 8 at once) | 11.5 / 17.2 / 31.4 | 13 / 19 / 35 | 19 / 30 / 57 |
| Worst case: RTX PRO 6000, no cache | 4,701 read + written | 13 / 20 / 37 | 35 / 54 / 99 | 55 / 86 / 163 |

Gemma 4 31B in FP8 reached 380 (average) to 548 (best) output tokens/s on one RTX PRO 6000 at 12-24 requests at once, vLLM 0.20 ([HexGrid](https://huggingface.co/blog/hexgridcloud/gemma-4-31b-vllm-on-rtx-6000-pro), 29 Jun 2026; also sells GPU hosting). That is slower than Qwen: 1 try at 2.5 calls takes about 6-10 hours, $17-26.
Speeds in the table: [Spheron](https://www.spheron.network/tools/llm-benchmarks/models/qwen3-8-27b/), 20-21 Nov 2026, 32 requests at once, short identical prompts. Worst case: [Spheron report](https://github.com/spheronai/research/blob/main/2026-11-23-qwen38-27b-quantization/REPORT.md), 23 Nov 2026, the same file and commit, 128 at once, no cache. **Spheron rents out GPUs**; raw data is public. We count on half of each speed. No speed was found for our 6,000-token prompts, nor for an A40 or A6000. Batch invariance also slows the server; by how much was not checked.

Judges, two per answer:

| Pair | 1 try: list / cache / cache + batch | 3 tries |
|---|---|---|
| **GPT-6.1 Terra + DeepSeek** | 91 / 41 / **22** | 155 / 70 / 37 |
| Gemini 4 Hydrogen + DeepSeek | 132 / 53 / 28 | 226 / 91 / 48 |
| GPT-6 Luna + DeepSeek (cheapest) | 16 / 7 / 5 | 27 / 11 / 8 |
| GPT-6.1 Terra + Gemini 4 Hydrogen | 208 / 89 / 44 | 354 / 151 / 76 |

DeepInfra's batch discount for DeepSeek is not confirmed, so none is counted.

**Suggested limits (2.5 calls, rounded up):**

| Stage | Runpod | Paid API |
|---|---|---|
| Pilot: 10% of the questions, 1 try, 5 arms, Qwen (925 answers) | $4 expected, **$10 limit** | $2-9 judges, **$10 limit** |
| Main: Qwen, 3 tries | $12 expected, **$40 limit** | $37-155 judges, **$100 limit** |
| Second model Gemma, 1 try | $17-26 on an RTX PRO 6000, **$35 limit** | $22-91 judges, **$60 limit** |
| Closed model Luna, 1 try | none | $3-16 agent + $28-132 judges, **$80 limit** |

Runpod share for all of it: **$85**. Paid API: up to $250, of which the first $10 decides whether to go on. The API limits sit below the list-price ceiling on purpose: stop if caching or batch does not work. The main lever is code checks before judges, then the repeat test (6,000 of 9,250 answers at 1 try), which can be compared by code when the fact is fixed.

## 7. Keys needed, names only

Pilot: `RUNPOD_API_KEY`, `HF_TOKEN` (downloads faster; model files are open), `OPENAI_API_KEY` (judge, later Luna), `DEEPINFRA_API_KEY` (DeepSeek judge; `HF_TOKEN` with paid credit could replace it).
Later: `GEMINI_API_KEY` (judge for the Luna stage). Not needed: `ANTHROPIC_API_KEY`.

## 8. Read and not read

- Read: the pricing pages of OpenAI, Anthropic, Google (text models), Runpod; model cards of Qwen4 and Muse Glimmer in most parts; the Spheron report from "Speed" to "Caveats".
- Searched for key lines only: other model cards, provider price pages, API references, vLLM recipes.
- Not checked: live Runpod stock and Community prices; rate limits of a new account; whether temperature works on Luna; whether Flex or batch exists for the open models at DeepInfra; licence of Nemotron 3.5 Lightning (NVIDIA, OpenMDW 1.1), left out for that reason; taxes.

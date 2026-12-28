# 04 Same question, same answer? (checked 27 Dec 2026)

How read: **F** = full text read; **P** = the relevant sections read; **S** = search summary only. "Ours" = calculated here, not published.
Closest work: Adobe (2611.31266). I found no study that repeats and rewords customer questions with fixed company information across agent frameworks. That gap is ours to fill.

## 1. What should change the plan
1. **Temperature 0 is no longer a control you can count on.** Anthropic's current models return an error, newer Gemini models silently ignore it, OpenAI rejects it whenever reasoning is on (table 4a).
2. **More questions, fewer tries.** 50 questions x 5 wordings x 4 tries (1,000 answers) gives about +/-3.4 points. 200 x 5 x 1 costs the same and gives +/-1.7. Suggested: **150 x 5 x 2 = 1,500 answers per set-up, +/-2.0** (ours, simulated).
3. **"95% same facts" has two readings that differ a lot.** Share of answers matching the usual answer, or share of questions where all 20 tries match. A 1% slip per answer gives 99% on the first and 82% on the second.
4. **50 questions can never prove "95% of questions the same every time":** even 50 out of 50 has a lower end of 92.9%.
5. **Expect the search step, not the writing step, to cause most changes** (Adobe). So log what each framework searched for and got back.
6. **Same is not right.** Always split consistent answers into right and wrong.

## 2. Measured rates (table a)
Do not rank across rows: tasks, models and definitions differ.

| Source, date | What was repeated | Size | Result | Read |
|---|---|---|---|---|
| [Atil et al., v5, 2 Apr 2025](https://arxiv.org/html/2408.04667v5) (Comcast, Penn State) | Identical prompt, temperature 0, top-p 1, fixed seed; multiple-choice tests | 5 models (GPT-3.5 Turbo, GPT-4o, Llama-3-70B, Llama-3-8B, Mixtral-8x7B), 8 tasks of 100-282 questions, 10 runs, 80 conditions | GPT-4o few-shot, same parsed answer in all 10 runs (TARa@10): 50.0% (college maths) to 99.6%; same raw text (TARr@10): 0.0% to 46.0%. Lowest TARa: Mixtral 7.0%. Accuracy moved up to 15 points between runs | F |
| [Thinking Machines, Sep 2025](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) (AI company) | One prompt, temperature 0, Qwen3-235B | 1,000 runs, 1,000 tokens each | 80 different texts, the commonest 78 times; 992 said "Queens, New York", 8 "New York City". With their fix: 1,000 identical | P |
| [Adobe, 21 Oct 2026](https://arxiv.org/pdf/2611.31266) (own deployed product, unnamed; model not named) | Identical product-help question to an agent that searches documents | 739 questions x 10 runs = 7,390 | Right page found: 61.5% per run, 69.4% in at least one run, 50.9% in all ten. 8,092 run pairs judged not equivalent = 24.3% of 33,255 pairs (share is ours). At least 185 pairs flatly contradicted each other. First cause: search 43.9%, writing only 18.0%. Same meaning, other words: BERTScore 0.90, BLEU 0.49 | F, less appendix |
| Same paper, agent vs one plain search-and-answer | Same questions | same | Claims backed by documents: 82.9% agent, 95.7% plain; completeness 97.0% vs 74.4%. Judge: GPT-4o | F |
| [Univ. of Maryland, 18 May 2026](https://arxiv.org/pdf/2607.22554) | Checked rewordings, deterministic decoding, no documents supplied | 13 models; SimpleQA 1,129, TruthfulQA 511, GSM8K 989, MATH 152 questions | Sets of rewordings with at least two different verdicts (right, wrong, no answer): GPT-4.1 29.7% / 21.0% / 15.1% / 7.7%; worst model 47.6%. Average accuracy moved only 0-5 points (max 7.3). 92-98% of rewordings confirmed by people | F, less appendix |
| [OTKnow, Dec 2026](https://arxiv.org/html/2612.15217) | Repeats and rewordings, temperature 1.0, short factual answers, no documents | 126 questions, 624 rewordings, 3 runs, 16 models | Agreement on right/wrong about 90% for repeats and about 90% for rewordings; rewording added 0.87 points on average, 3.62 at most (Claude Opus 5) | P |
| [Lunardi et al., Sep 2025](https://arxiv.org/html/2509.04013) | 5 rewordings, multiple choice | 34 models, 6 tests | 70-85% of questions kept one answer; 15-30% did not | P |
| [Small models, Sep 2025](https://arxiv.org/html/2509.09705) | Identical question, 10 repeats | 26 open models, MMLU-Redux and MedQA | 2-8 billion parameter models: about 50-80% consistent at low temperature. Llama-3.3-70B: 98% at temperature 0.3, 94% at 1.0 | P |
| [Pheo Inc, 21 Sep 2026](https://arxiv.org/pdf/2609.25299) (sells a fix) | Same database question 3 times | 42 tasks, 4 models | All three byte-identical: Claude Sonnet 5 26 of 42; Kimi K2 and Qwen 11; GLM 13. A saved script: 456 of 456, but it wrongly took 2.6% of natural rewordings and 26% of borderline requests | P |
| [Princeton tracker](https://hal.cs.princeton.edu/reliability/benchmark/taubench_airline/) for [2602.16666](https://arxiv.org/html/2602.16666) (ICML 2026) | tau-bench airline, simulated customer service, clean 26 tasks | 15 models, 5 runs, 5 rewordings | Outcome consistency (1 = always same result, 0 = coin flip): Claude Opus 4.7 0.90, GPT-5.5 0.83, Gemini 3.5 Flash 0.86, Claude Sonnet 4 0.62, o1 0.52. Accuracy kept after rewording: GPT-5.5 1.00, Gemini 3.5 Flash 0.92, Claude Opus 4.7 0.83. The metric was corrected in the final version: do not use v1 numbers | P |
| [ReliabilityBench, Jan 2026](https://arxiv.org/html/2601.06112) | Agent tasks, 2 runs, reworded and disturbed | 1,280 episodes, GPT-4o and Gemini 2.0 Flash | 95.0-96.9% undisturbed, 87.5-88.8% with changed wording | P |
| [Con-RAG, Oct 2025](https://arxiv.org/html/2510.04392) (Capital One) | Reworded question, document search, Llama-3.1-8B | 6 question sets | On TriviaQA, reworded questions fetched only 32.5% overlapping documents; same information in 77.8% end to end, 88.5% with documents held fixed | P |
| [Adaptive RAG study, Apr 2026](https://arxiv.org/html/2604.10745) | Human rewrites and typos | 6 question sets, 27K pairs | Decision "search or not" flipped in up to 55% of cases; typos and human rewrites hurt more than tidy machine rewrites | P |
| [H5N1 questions, 23 Nov 2026](https://arxiv.org/pdf/2611.29859) | 15 health questions x 30 runs x 6 forms | 5,400 answers, GPT-5 and Gemini 3 Flash, temperature 1.0 | Text similarity 0.93-0.97. This does not show the facts agree: similar sentences can hold different numbers | P |
| Product.ai, 2026 (sells product checking) | 220 shopping questions x 5 | ChatGPT, Claude, Gemini, Perplexity | 86% of 217 questions had a factual conflict somewhere, between or within tools. Press reports only; vendor claim | S |

Reading it: with free searching, about one pair in four differed in substance (Adobe). With short factual answers, about one in ten (OTKnow). With narrow choices, strong models reach 95% or more. A front desk with short facts sits between these.

## 3. Definitions and target

### 3a. Plain metrics (part b)
| Name for the reader | Meaning | Use |
|---|---|---|
| **Usual-answer rate** (headline) | Of all answers to one question, the share giving that question's most common facts; averaged over questions | Target 95% |
| **Same every time** | Share of questions where every try gave the same facts | Report beside it; always state the number of tries |
| **Right every time** | Share of questions where every try was correct (called pass^k in tau-bench) | The number a manager should care about most |
| **Two-customer agreement** | Chance that two answers to one question carry the same facts; once for the same wording, once for different wordings | Separates "it wobbles" from "wording matters". Fair with few tries, unlike the usual-answer rate |
| Same words | Identical text | One line only; low values are normal and mostly harmless |

Put every question in one box: right every time / mixed, usually right / mixed, usually wrong / **wrong the same way every time**. The last box counts as perfectly consistent, yet it is the costliest: nobody notices it.

### 3b. Turning answers into "the same facts"
1. Fix the answer slots per question before any run: outcome (answered / passed to a person / refused), then 1-3 slots, each a price, date, time, yes/no or choice from a closed list, plus any condition ("only with receipt").
2. A program reads the slots from the text the customer sees and normalises them ("9 am" = "09:00", "$20" = "20 dollars").
3. Two answers are the same if outcome and all required slots match. "Not stated" is its own value. Extra facts go to the hallucination count.
4. Report **contradiction** (30 days vs 14 days) apart from **omission** (left out). In Adobe's 1,454 pairs with identical searching, 57.8% were omissions, 12.7% contradictions, 29.5% unclear.
5. Asking the agent itself to fill slots is a *treatment* to test, not the measuring tool: it changes behaviour, and slots may disagree with the text.
6. If the program cannot read an answer, a fixed second reader (one model, stored output) or a person decides. Do not use text similarity (BERTScore, embeddings).
7. **Check the ruler first.** A 1% reading error makes a perfectly steady agent score 99.0% on usual-answer rate but 90.4% on "same every time" over 10 tries (ours). Aim for under 0.5%; check at least 200 answers by hand, and every deviating answer without showing the framework name.
8. Rewordings: even after automatic checks, people did not confirm 2-8% of them as the same question (Maryland). Two models from different makers screen them; a person checks any wording that produces a deviation. Include one short version with typos, since tidy rewrites are too easy.

### 3c. Exact formula
For question q with n tries (5 wordings x 2), fact record f:
- usual-answer rate: C = average over q of [ count of the most common f / n ]
- same every time: S = share of q with all n records equal
- right every time: R = share of q with all n records equal to the correct record
- two-customer agreement: for each q, equal pairs / all pairs (same-wording and cross-wording separately), then average over q

**Unit = the question.** Tries of one question are not independent. In our simulation 20 tries carry the weight of about 3 (design effect 6-7). Treating 1,000 answers as independent would claim +/-1.4 instead of the honest +/-3.4.
**Interval for C and agreement:** resample whole questions, 10,000 times, take the middle 95%. **For S and R:** Wilson interval on the count of questions. **If every question is perfect,** resampling wrongly gives 100-100: use the Wilson or exact interval. Basis: [Miller 2024](https://arxiv.org/abs/2411.00640) (cluster by question, compare question by question, more tries soon stop helping; Anthropic author; P) and [Bowyer et al. 2025](https://arxiv.org/abs/2503.01747) (usual formulas too narrow under a few hundred items; P).
**Comparing frameworks:** same questions, take the difference per question, resample questions. Correct for several comparisons (Holm).

### 3d. Worked widths (ours; script `work/stats/consistency_sim.py`)
Assumed: a minority of questions is shaky (8%, 20% or 38% of them), the rest slips 0.2% of the time. **Real spread is unknown: redo after the first stage.**

Usual-answer rate, 95% interval, half-width in points; 5 wordings. Results for 4, 2 or 1 tries per wording differ by 0.1 or less:

| True rate | 50 questions | 100 | 150 | 200 |
|---|---|---|---|---|
| about 90% | 4.4 | 3.2 | 2.6 | 2.2 |
| about 95% | 3.4 | 2.4 | 2.0 | 1.7 |
| about 98% | 2.2 | 1.6 | 1.3 | 1.1 |

At 98% with 50-100 questions these intervals caught the truth 87-92% of the time, not 95%: slightly too narrow.

Counts of questions (S or R), Wilson 95% interval:

| Observed | 50 questions | 100 | 150 | 200 |
|---|---|---|---|---|
| 100% | 92.9-100 | 96.3-100 | 97.5-100 | 98.1-100 |
| 98% | 89.5-99.6 | 93.0-99.4 | 94.3-99.3 | 95.0-99.2 |
| 95% | not possible (48 of 50: 86.5-98.9) | 88.8-97.8 | 89.8-97.3 (142 of 150) | 91.0-97.3 |
| 90% | 78.6-95.7 | 82.6-94.5 | 84.2-93.8 | 85.1-93.4 |
| 80% | 67.0-88.8 | 71.1-86.7 | 72.9-85.6 | 73.9-85.0 |

To show "at least 95% of questions" with the lower end of this interval: 73 of 73, or at most 2 misses in 150, or 3 in 200. With the softer one-sided 95% bound used in `stats/design.py`: 59 of 59, at most 1 in 100, 2 in 150, 4 in 200. Use one rule everywhere in the plan.

Chance of confirming the 95% target on usual-answer rate (lower end at or above 95%), 5 x 2 tries:

| True rate | 50 | 100 | 150 | 200 |
|---|---|---|---|---|
| 98.0% | 71% | 95% | 97% | about 100% |
| 97.2% | 41% | 66% | 72% | 82% |
| 96.3% | 20% | 27% | 33% | 42% |

Seeing a real gap between two set-ups, before correcting for several comparisons:

| True gap | 50 | 100 | 150 | 200 |
|---|---|---|---|---|
| about 2 points | 28% | 40% | 56% | 68% |
| about 3 points | 45% | 63% | 82% | 89% |
| about 5 points | 71% | 94% | 98% | about 100% |

### 3e. Is the proposed target sound? (part c)
Realistic for short facts, **not well defined as written**, and 50 questions are too few. Proposed text:

> Asked 150 questions, each in 5 wordings, twice each, the agent gives that question's usual facts in at least 95% of answers. **Met** if the whole 95% interval is at or above 95%; **missed** if the whole interval is below; otherwise **not shown**. We also report how many questions were right every time, and how many were wrong the same way every time.

- No pass mark on "same every time": in our model a 98% usual-answer rate means about 92% of questions identical over 10 tries (90% over 20); 95% means about 82% (80%).
- "The framework hardly matters" = every paired difference from the plain prompt has its whole interval within +/-3 points. Fix this margin before running. With 150 questions this works only if true gaps are near zero.
- If money is short: 100 x 5 x 2 costs the same as the first idea and is better (+/-2.4).
- Send tries in mixed order, on at least two days, with any provider caching logged. Back-to-back repeats can look steadier than real life.

## 4. What a business can control (part d)

### 4a. Provider settings today
| Maker | Temperature | Seed | Fixed version | Source |
|---|---|---|---|---|
| **Anthropic** | Claude 4.7 and later: only 1, anything else returns error 400. API version 2026-10-21 accepts no sampling setting for any model. Still 0-1 on Opus 4.6, Sonnet 4.6, Opus 4.5, Haiku 4.5 with thinking off and the older API version | None in the API reference | Every model ID is a pinned snapshot | [settings](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration), [models](https://platform.claude.com/docs/en/models/overview) |
| **OpenAI** | GPT-6 Astra guide: remove temperature and top-p unless reasoning effort is `none`. GPT-6 Astra, 6.1 Sol, 6.2 Astra and 6.2 Sol do not offer `none`; GPT-6 Luna, GPT-5.6 Luna and GPT-5.4 mini do | Only in Chat Completions, "Beta", "Determinism is not guaranteed"; absent from the Responses API | Dated for some (`gpt-5.4-mini-2026-03-17`); default snapshot of GPT-6 Luna is the undated name. GPT-4o and GPT-4.1 families shut down 14 Jan 2027: do not use | [chat reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create/), [reasoning](https://developers.openai.com/api/docs/guides/reasoning), [GPT-6 guide](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md), [shutdowns](https://developers.openai.com/api/docs/deprecations) |
| **Google** | Gemini 3.5 Flash, 3.5 Flash-Lite, 3.6, 3.7, 3.8 Flash and all Gemini 4: **silently ignored**, reply still says success | Field exists; best effort, "Deterministic output isn't guaranteed" | Not checked | [Gemini guide](https://ai.google.dev/gemini-api/docs/generate-content/gemini-3), [Vertex, 23 Dec 2026](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/content-generation-parameters) |

**For our test:** a framework may add its own temperature. That can cause an error, or do nothing unnoticed. Record the exact request each framework sends; make them equal, or use each model's default everywhere and say so.

### 4b. Running an open model yourself
Hosted answers vary at temperature 0 mainly because your request is computed together with other people's (Thinking Machines).
- **vLLM** (free software): "batch invariance", switched on by one setting, still marked beta; tested list includes Qwen3, Qwen3.5/3.6, gpt-oss-20b and 120b, Llama 3.1/3.2, DeepSeek V3. States a speed cost, gives no figure ([docs](https://docs.vllm.ai/en/latest/features/batch_invariance/)).
- **SGLang** (free software): own test 25-45% slower for most cases, 34.35% on average ([Sep 2025](https://www.lmsys.org/blog/2025-09-22-sglang-deterministic)). A competing Microsoft project measured 24-36% lower throughput offline, "up to 56%" overhead at worst ([LLM-42, Jan 2026](https://arxiv.org/html/2601.17768)).
- First figures from Thinking Machines: 26 s normal, 42 s improved, 55 s unoptimised.
- This fixes **identical** requests only. It does nothing for reworded questions, or if the framework puts a date, an ID or differently ordered documents into the prompt.

### 4c. What helps, strongest first
| Lever | Same question again | Reworded question | Catch |
|---|---|---|---|
| **Approved answer texts**: the AI only picks which one applies | Very strong | Strong if it picks right | Wrong picks repeat faithfully; needs upkeep |
| **Fixed slots filled from the price list by program** | Strong | Strong | Covers only known questions |
| **Fixed search**: one search, same documents, same order, not "agent decides" | Strong; targets the largest cause | Partial | Adobe's agent gave fuller answers, but less well backed. Benefit of fixing search is untested by Adobe |
| **Saved answers, exact match** | Total | None | Old prices: clear when information changes |
| **Saved answers, similar match** | Total | Strong | Can return the wrong answer. One bank test (1,000 queries): 13-27% wrong with tuned thresholds, 3.8-9.2% after redesign, target under 5% ([InfoQ](https://www.infoq.com/articles/reducing-false-positives-retrieval-augmented-generation), practitioner report) |
| **Short answers** | Helps (shorter was steadier in Atil et al.) | Some | Less helpful tone |
| **Pinned model version** | Prevents sudden change | Same | Versions retire: retest then |
| **Temperature 0, seed** | Weak, often unavailable | None | False comfort |

The first four are design choices any framework or a plain prompt can use. Suggested extra arm if budget allows: the plain prompt plus approved answer texts. It may beat every framework.

## 5. Not checked
- No model was called, so provider settings are from documents, not live tests. Whether GPT-6 Luna accepts temperature with reasoning off is implied, not stated.
- Princeton numbers come from its live tracker; its paper shows charts only. Mirrored tau2-bench 1.0.1 results were not opened here.
- Product.ai's own report was not opened. Adobe names neither product nor model.
- All widths rest on an assumed spread of shaky questions. Replace with first-stage data before fixing the number of questions.
- No measured effect of approved answers or slots on customer questions was found; the order in 4c is judgement built on the sources above.

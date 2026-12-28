# 01 - tau-bench and its successors

Checked 27 Dec 2026. Source code read at commit 9daa383 (18 Dec 2026) of https://github.com/sierra-research/tau2-bench .
**Who sells what:** Sierra (maker of tau-bench) sells customer-service agents. Amadeus sells travel software. BMW sells cars. IBM sells AI tools. Cleanlab, Distyl, Avartha, phonic and most voice entrants sell what they test. No model, paid API or benchmark was run for this note.

## 1. What should change the plan

1. **Same model, different frameworks has been done on tau tasks, twice, with opposite messages.** Neither scores invented facts per answer or repeated answers.
   - A2E (Shanghai AI Lab, 7 Aug 2026, v4 7 Sep 2026): nine frameworks including LangGraph, CrewAI, Google ADK, OpenAI Agents SDK. Large gaps (section 6).
   - General Agent Evaluation / Exgentic (26 Feb 2026, v3 6 Dec 2026): architecture explains 0.5% of the variance on the three closed models, the model 27.8%.
   - So "the framework hardly matters" is a real open question, not a safe guess.
2. **Invented statements on tau-bench were already measured, by model** (Amadeus, 3 Mar 2026). **Repeats and rewordings too, by model** (Princeton, v3 2 Jun 2026). Both use one scaffold. We must cite them and cannot claim to be first on either measure alone.
3. **Count every failed or empty run.** tau-bench drops runs it labels infrastructure errors. J-tau (14 Oct 2026) shows this lifts one model by up to 64.6 points. A2E also scores only "TRAJ-OK" runs. In our test, framework crashes, empty replies and bad tool calls must count as failures and be shown separately.
4. **One try hides unreliability.** tau-Elicitation: three runs scored 74.5, 75.5 and 77.0%, but only 103 of 200 tasks (51.5%) passed all three.
5. **tau's own score does not punish a false sentence to the customer** unless it breaks the final database state. We need our own per-statement check.
6. **The Rho-Bank documents (698, made-up bank) are in an MIT repository** and can serve as an openly licensed second company. Filter them first (section 5).

## 2. Version history

| Version | Date | What changed | Scoring |
|---|---|---|---|
| tau-bench (paper [2406.12045](https://arxiv.org/abs/2406.12045)) | 17 Jun 2024 | Retail 115 tasks, airline 50. Introduces pass^k | pass^k, at least 3 tries |
| tau2 0.1.0 / 0.1.1 ([2506.07982](https://arxiv.org/abs/2506.07982)) | 12 Jun 2025 | Adds telecom; the user also has tools | pass^1 to pass^4 |
| 0.2.0 | 6 Oct 2025 | Web leaderboard | same |
| 1.0.0 ("tau3-bench") | 18 Mar 2026 | Voice; banking_knowledge (97 tasks, 698 documents); fixes to 27 airline, 26 retail, 20+ banking tasks | text pass^1 to pass^4; voice one try |
| 1.0.1 | changelog 15 Jul 2026, tag 22 Jul 2026 | Banking grading repaired. GPT-5.5 xhigh 37.37 to 46.39, same model | same |
| 2.0.0 | 19 Oct 2026 | Six languages; new `intake` domain (200 tasks); banking by voice; fixed benchmark packages | one try |
| unreleased | to 18 Dec 2026 | Changes on main after 2.0.0 | - |

pass^k = share of tasks where all k tries succeed. pass^4 is close to Pat's second question but measures "task done each time", not "same facts said each time".

**Why 1.x and 2.0 must not be compared** (README and CHANGELOG say so themselves):
- 50 of 114 English retail and 50 of 114 telecom tasks were replaced under the same IDs. Airline is unchanged.
- Agent prompt, simulated-customer prompt and simulated-customer model changed (text board gpt-5.2, 2.0 gpt-5.5).
- Checks on what was said moved from text matching to an AI judge (gpt-5.5 low); the other judge changed from gpt-4.1 to gpt-5.4-mini-2026-03-17.
- 1.x text publishes up to four tries; 2.0 publishes one. "No flag combination reproduces 1.0.1 inputs exactly."
- Also inside 1.x: banking scores before 1.0.1 are not comparable with later ones.
- 2.0 has a "crossed Pass3" for `intake`: passed under three *different* sound conditions. The docs say it is not pass^3 and must not be pooled with it.

## 3. Sizes, modes, simulated customer

| Domain | Tasks | Mode |
|---|---|---|
| airline | 50 | text, voice |
| retail | 114 (115 in 2024) | text, voice |
| telecom | 114 base (2,285 full) | text, voice |
| banking_knowledge | 97; 698 documents, 194,562 tokens; average 18.6 needed documents and 9.52 tool calls per task | text, voice |
| intake | 200 | 2.0 packages |

2.0 packages: text-v1 900 calls (6 languages x 3 domains x 50), voice-v2 900, voice-v2-banking 582, voice-v2-entity 1,200, voice-v1 278 (English).

Simulated customer: gpt-4-0613 (2024), gpt-4.1 (tau2), gpt-5.2 low (1.x text board), gpt-5.5 (2.0).
Simulated-customer mistakes (authors' own checks): telecom 16% of conversations (6% critical), retail 40% (12% critical) in the tau2 paper; 4 of 194 critical in the tau-knowledge paper.

**Task errors**
- Princeton: 24 of the 50 original airline tasks contain errors; it uses the clean 26.
- SABER / tau-Bench Verified (Amazon, [2512.07850](https://arxiv.org/abs/2512.07850), 26 Nov 2025) re-audited airline and retail.
- J-tau ([2610.19638](https://arxiv.org/abs/2610.19638)): about 10% of airline and retail tasks invalid.
- Open issues by title only: #952 (four retail tasks cannot succeed, 25 Dec 2026), #937 (task_074 gold credit), #936 (policy never says when identity check has failed).

## 4. Published results

### 4a. Text, version 1.0.1, four tries, simulated customer gpt-5.2, submitted by Sierra
Source: `web/leaderboard/public/submissions/*/submission.json`. Values pass^1 / pass^4 in %. Dollars = agent cost per conversation.

| Model | Date 2026 | Airline | Retail | Telecom | Banking |
|---|---|---|---|---|---|
| GPT-5.2 high | 26 Feb | 83.0 / 72.0, $0.114 | 81.6 / 51.8, $0.072 | 89.7 / 71.9, $0.093 | 32.2 / 18.6 |
| GPT-5.2 no reasoning | 26 Feb | 52.5 / 22.0, $0.054 | 75.0 / 45.6, $0.048 | 57.2 / 30.7, $0.049 | 12.6 / 4.1, $0.243 |
| Claude Opus 4.5 high | 26 Feb | 84.0 / 70.0, $0.399 | 79.6 / 51.8, $0.387 | 92.3 / 78.1, $0.720 | 24.7 / 11.3 |
| Claude Sonnet 4.5 | 26 Feb | 72.0 / 48.0, $0.296 | 72.4 / 39.5, $0.255 | 84.9 / 64.0, $0.488 | 25.3 / 10.3, $4.048 |
| GLM-5 | 2 Mar | 82.5 / 70.0 | 73.7 / 43.9 | 86.8 / 62.3 | 9.8 / 3.1 |
| Qwen3.5-397B | 2 Mar | 81.5 / 68.0 | 84.4 / 59.6 | 97.8 / 92.1 | 9.8 / 5.2 |
| Gemini 3 Flash high | 2 Mar | 82.5 / 68.0 | 76.8 / 51.8 | 91.2 / 70.2 | 27.3 / 7.2 |
| Gemini 3 Pro high | 2 Mar | 80.5 / 66.0 | 75.9 / 47.4 | 91.0 / 74.6 | 18.0 / 4.1 |

Full pass^1/2/3/4 example: GPT-5.2 high retail 81.6 / 69.6 / 59.9 / 51.8.

Banking only (97 tasks), pass^1/2/3/4:

| Model | Date 2026 | Score |
|---|---|---|
| Qwen 3.8 Max (best standard entry) | 4 Aug | 55.2 / 45.2 / 39.7 / 35.1 |
| Claude Opus 5 | 4 Aug | 48.7 / 39.2 / 34.5 / 32.0 |
| Grok 4.5 | 4 Aug | 47.9 / 39.5 / 35.3 / 32.0 |
| GPT-5.6-sol | 4 Aug | 46.9 / 37.3 / 32.0 / 27.8 |
| GPT-5.5 xhigh | 5 May | 44.6 / 37.6 / 33.2 / 29.9 |
| Claude Opus 4.7 | 5 May | 40.2 / 31.1 / 27.1 / 24.7 |
| GPT-5.4 xhigh ($1.842) | 25 Mar | 39.4 / 29.6 / 24.5 / 21.6 |
| Kimi K3 | 4 Aug | 37.1 / 25.3 / 20.1 / 17.5 |

Custom systems (makers' own): Principled Machines Cortex 0.1, banking 73.2 on one try (71 of 97), $0.596, 20 Oct 2026, checked by Sierra 3 Nov; Distyl ButtonAgent (GPT-5.4 high), 31.2 / 13.4 for pass^1 / pass^4, 25 Mar, run on a pre-1.0.1 build, so not comparable.

### 4b. Older board (0.1.3), pass^1 / pass^4
| Model (date) | Airline | Retail | Telecom |
|---|---|---|---|
| Claude 3.7 Sonnet (Sierra, 9 Jun 2025) | 64.2 / 52.1 | 72.1 / 59.7 | 49.0 / 37.2 |
| GPT-5 (2 Oct 2025) | 62.5 / 48.0 | 81.6 / 58.8 | 95.8 / 85.1 |

Several makers (Anthropic, Google, DeepSeek, Moonshot, NVIDIA) reported pass^1 only.

### 4c. Voice, version 2.0, one try, all six languages (900 calls)
**No 2.0 text result is published yet.** Speech agents only:

| System (submitter, 2026) | Overall | Banking (582) | Intake one try -> crossed Pass3 (1,200) |
|---|---|---|---|
| gpt-live-1.2 (OpenAI, 13 Dec) | 88.3 | - | 79.8 -> 60.8 |
| Gemini Live 1 (Google, 16 Dec) | 88.0 | 40.7 | 75.1 -> 50.2 |
| Ava Zero (Avartha, 19 Nov) | 87.3 | - | - |
| phonic-1.1 (phonic, 23 Nov) | 87.3 | - | - |
| gpt-live-1 (Sierra, 20 Oct) | 79.9 | 33.2 | 60.3 -> 34.0 |
| Grok voice think fast 2.0 (Sierra, 20 Oct) | 71.4 | 11.0 | 44.2 -> 24.0 |
| Gemini 3.8 live (Sierra, 7 Oct) | 68.5 | 33.8 | 43.8 -> 19.5 |

Voice against text (tau-Voice, [2603.13686](https://arxiv.org/abs/2603.13686), 14 Mar 2026, 278 tasks, one try): text GPT-5 85%, voice 31-51% in clean sound, 26-38% in realistic sound. Older models than the table above.

## 5. Licence and reuse

- Repository: MIT, "Copyright (c) 2025 Sierra Research". I found no separate data licence in `data/`, so I read tasks and documents as MIT. That is my reading, not Sierra's statement.
- Leaderboard conversation logs are on a separate server and their licence is unclear. [Issue #612](https://github.com/sierra-research/tau2-bench/issues/612) (13 Oct 2026) asks; no maintainer has answered. **Do not reuse the logs.**
- Papers: mostly CC BY 4.0; tau2 CC BY-SA 4.0; SABER CC BY-NC-SA 4.0.

**Rho-Bank documents for our test**
- Good: a made-up bank with fees, rates and limits that have one right answer; median about 150 words per document; the policy already tells the agent not to invent and to offer a transfer.
- Unanswerable questions come naturally: 40 documents contain the literal text "[value not available]". They may also be defects, so check each by hand.
- Remove or mark: 47 documents titled "Internal"; any contradictions (one pair was fixed in 1.0.1).
- Risk: public since March 2026, so models may have seen it. Our own made-up company stays the main test; use Rho-Bank as a second check.
- Text was partly written by GPT, Claude and Gemini models. Fine for testing; not for training.

## 6. Same model, different frameworks

No tau leaderboard entry does this. "Standard" means tau's own simple agent; all else is "custom". I found no LangGraph, CrewAI, ADK or Agents SDK entry. Any framework can be plugged in (`src/tau2/agent/README.md`).

### A2E, [2608.07346](https://arxiv.org/abs/2608.07346), code MIT, https://github.com/datamllab/A2E
Table 2, retail tools, one try, % of tasks. "tau3" here is not the official tau3 test: the code marks its grader `"official": False` and it runs text only.

| Framework | GPT-5.6-sol: tau / tau2 / "tau3" | GLM-5.3: tau / tau2 / "tau3" |
|---|---|---|
| LangGraph | 60.78 / 63.73 / 61.39 | 52.17 / 57.89 / 47.37 |
| CrewAI | 35.29 / 37.86 / 38.61 | 15.65 / 23.68 / 20.18 |
| Google ADK | 76.79 / 73.47 / 79.25 | 63.48 / 62.28 / 63.16 |
| OpenAI Agents SDK | 80.56 / 81.94 / 84.00 | 45.22 / 43.86 / 43.86 |
| Claude SDK | 84.72 / 81.08 / 83.78 | 58.26 / 59.65 / 57.89 |
| AutoGen | 77.94 / 73.53 / 76.47 | 42.61 / 46.49 / 45.61 |
| Smolagents | 77.91 / 81.11 / 82.22 | 62.61 / 58.77 / 50.88 |
| Agno | 76.39 / 82.67 / 80.00 | 45.22 / 43.86 / 42.98 |
| LlamaIndex | 55.88 / 65.69 / 62.50 | 42.61 / 42.98 / 46.49 |

Read with care:
- Only "TRAJ-OK" runs count, and the paper points to Appendix A for sample counts that are not there. My arithmetic: the GPT-5.6-sol percentages cannot all come from one task count up to 115 (for example 61/72 for Claude SDK, 62/102 or 31/51 for LangGraph). So frameworks were probably scored on different numbers of tasks. The GLM-5.3 columns fit full sets of 115, 114 and 114 tasks, so they are the safer comparison.
- No error ranges and no repeats in the table. Authors say it is "not intended as a leaderboard".
- The order changes with the model. A gap may come from the adapter, not the framework.
- It has a hallucination checker in its code; I saw no hallucination rate by framework for the tau tasks.

### Exgentic, [2602.22953](https://arxiv.org/abs/2602.22953), IBM; code Apache 2.0, results CDLA-Permissive-2.0
Five architectures x five models; 100 tasks per domain, 50 for airline; one run per cell; 95% range about 7 to 13 points either way; about $20,000 in total. Success, airline / retail / telecom:

| Model | OpenAI Agents SDK 0.7.0 (solo, MCP) | Smolagents 1.24.0 | ReAct (plain tool loop) | Claude Code 2.1.7 |
|---|---|---|---|---|
| Claude Opus 4.5 | .74 / .85 / .84 | .72 / .78 / .58 | .66 / .78 / .76 | .66 / .83 / .76 |
| Gemini 3 Pro | .62 / .73 / .79 | .68 / .75 / .88 | .70 / .82 / .73 | .70 / .71 / .71 |
| GPT-5.2 | .50 / .53 / .53 | .60 / .68 / .71 | .54 / .73 / .53 | .48 / .64 / .55 |
| DeepSeek-V3.2 | .20 / .19 / .18 | .60 / .77 / .84 | .56 / .82 / .71 | .28 / .65 / .61 |
| Kimi-K2.5 | .00 / .01 / .00 | .56 / .72 / .71 | .62 / .65 / .83 | .12 / .03 / .00 |

- Zeros for Kimi are a connection failure at the first turn, not bad answers. Check each framework-model pair before scoring.
- "Unsupported Fabrication" is 167 of 2,868 failed runs (5.8%), more common than average in retail (+4.7 points). This is a share of failures found by an AI judge (gpt-5.5), not a rate per answer.
- Leaves out LangGraph, CrewAI and ADK. Authors: variability across reruns "is not measured here".

**ττ-bench** ([2609.04611](https://arxiv.org/abs/2609.04611), Sierra, 4 Sep 2026) tests AI coders that build service agents: best 23.9% against 82.2% for experts; 92% of builds were one simple tool loop.

## 7. Does any version measure our two questions?

| Our question | In tau itself | Closest outside work |
|---|---|---|
| Invented facts | Not scored in general. The paper names 2 of 97 banking tasks as checks for missing information. The `--hallucination-retries` option checks the simulated *customer*. `tau2 review` can tag agent hallucination but does not score it | Amadeus; CAR-bench |
| Hand-over to a person | Expected in 13 of 97 banking, 4 of 114 retail, 1 of 50 airline tasks. Too few for a rate | none found on tau |
| Same answer on repeats | pass^k: task success only | Princeton: 5 repeats at temperature 0 |
| Same answer in other words | Not tested | Princeton: 5 rewordings by GPT-4o, scored on task success |

What the score checks (counted in task files): airline has 50 tasks scored on database plus communication, but only 6 list something to communicate; banking has 0 communication checks; intake is database only. Sierra's own `docs/evaluation.md` says that on airline task 1 an agent that "does nothing but politely refuse" gets full reward.

**Amadeus, "Beyond Task Completion"**, [2603.03116](https://arxiv.org/abs/2603.03116). Three models, retail and airline, four tries, GPT-5 as judge (also a tested model).
- 27-78% of runs counted as success broke a rule, misreported data or skipped a step.
- Pass^4 before and after removing those: retail GPT-5 0.58 to 0.24, Kimi-K2 0.31 to 0.04, Mistral 0.46 to 0.03; airline 0.44 to 0.18, 0.28 to 0.06, 0.18 to 0.02.
- Data faithfulness: GPT-5 0.97-0.99, Kimi 0.91, Mistral 0.59 retail and 0.45 airline.
- Judge agreed with people in 89.3% of 150 samples. Its error types (data invented, policy invented, "done" but not done) are worth reusing.

**Princeton, "Towards a Science of AI Agent Reliability"**, [2602.16666](https://arxiv.org/abs/2602.16666). 15 models, 26 clean airline tasks. Outcome consistency about 0.52-0.90 and robustness to rewording about 0.79-1.00 (read from figure text, so approximate). Names other scaffolds as untested: our opening.

**CAR-bench** (BMW, [2601.22027](https://arxiv.org/abs/2601.22027), 29 Jan 2026). In-car assistant built from tau-bench; 90 tasks where a tool or fact is missing. One try / three of three: GPT-5 .74 / .60, GPT-5.2 .74 / .57, Claude Opus 4.5 .63 / .52, GPT-4.1 .39 / .31.

**tau-Elicitation** ([2609.13602](https://arxiv.org/abs/2609.13602), 11 Sep 2026). 86 of 200 tasks changed outcome between three ordinary runs (voice). The matched text agent passed all 200.

**Cleanlab** (vendor claim, 3 Dec 2025): trust scores with hand-over cut tau2 failures "up to 50%".

**Left open for us, as far as I found:** with one model, across LangGraph, OpenAI Agents SDK, Google ADK, CrewAI and a plain prompt: false statements per answer on answerable, unanswerable and trick questions; same facts across repeats and fixed rewordings; correct hand-over at a useful sample size; cost per question.

## 8. Cost

| Source | Cost |
|---|---|
| tau-bench 2024 | $0.38 agent + $0.23 customer per retail task (gpt-4o / gpt-4) |
| tau2 paper 2025 | $0.086 + $0.059 per task (gpt-4.1); about $40 for all domains, one try |
| 1.x board 2026 | $0.05-0.72 per normal conversation; banking up to $4.05 |
| tau-knowledge paper, 4 Mar 2026, per banking task | Right documents already in the prompt against searching for them: GPT-5.2 high $0.24 / $1.00-2.15; Gemini 3 Flash $0.08 / $0.29-0.38; Claude Opus 4.5 $1.05 / $3.42-4.36 |
| Exgentic 2026 | $0.1-8.5 per task, averaged over all its tests |

Single questions should cost less than these multi-step conversations; that is my expectation, not a measurement. Our own cost must come from the cheap first stage.

## 9. What I read and what I could not

- **Read nearly in full:** tau-bench, tau-knowledge ([2603.04370](https://arxiv.org/abs/2603.04370)), tau-Elicitation, tau-Multilingual ([2609.35820](https://arxiv.org/abs/2609.35820)); main text of Amadeus and Princeton; README, versioning and evaluation docs, most of the CHANGELOG.
- **In part:** tau2 (to results), tau-Voice, SABER, CAR-bench, ττ-bench, Exgentic, A2E (abstract, results, setup, some code), J-tau (abstract, scoring section).
- **Not opened:** issue texts #952, #937, #936 and GitHub release pages (access refused; dates come from tags and CHANGELOG); Mercor's banking leaderboard (blocked).
- **Not verified:** any published score. I ran nothing. Leaderboard numbers are copied from the files as submitted.

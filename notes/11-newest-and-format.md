# 11 Newest work (Aug-Dec 2026) and the form of the report
Checked 27 Dec 2026 (New York). Reading only: no model was run, no downloaded code was run.
How read: **F** = full text; **P** = the parts that matter; **A** = abstract or search result only. "Mine" = my own calculation or judgement, not published.
See also 03 (hallucination), 04 (same answer), 08 (prices).

## 0. Has someone already published our comparison?
**In part, yes, several times in 2026.** At least five projects gave one agent the same job in several frameworks; three of them used customer-support or order-support tasks.
**I found none that measures (1) false statements to a customer and (2) the same answer after rewording, across frameworks.** That gap is still open. It is narrower than the brief suggests, and small public projects appear monthly (three of those below are from 28 Nov - 21 Dec 2026).

What they say together:
1. **On easy jobs all frameworks pass, so nothing can be told apart** (BenchClaw 80/80 each; OpenMoney 100% pass; AIMultiple 13 failed runs in 6,500).
2. **Where a gap appears, the wording a framework adds to the prompt explains most of it, not its machinery** (agentstress).
3. **The wrong number is easy to produce:** two of the published tables look like broken runs, not framework effects (Arena, Schema-Validated).

## 1. The nearest seven, opened

### 1.1 agentstress, "The Prompt Is the Framework" (P: README and all four result files; not the paper draft or raw data)
https://github.com/Arthgitt/agentstress, commit 240e27e, 26 Nov 2026, MIT. One author, preprint, no sign of outside review. No vendor link seen.
LangGraph 1.2.11, CrewAI 1.15.17, OpenAI Agents SDK 0.22.2. Runs from Sep 2026: 2,880 in total. Project cost about $16.70, mostly the judge.

| Failure rate, 60 scenarios | Qwen2.5 7B (4 tries) | gpt-5.4-mini (2 tries) |
|---|---|---|
| LangGraph | 14.6% | 8.3% |
| OpenAI Agents SDK | 24.2% | 19.2% |
| CrewAI | 47.1% | 25.0% |
| LangGraph with CrewAI's prompt | 45.4% | 21.7% |
| OpenAI Agents SDK with CrewAI's prompt | 43.3% | 24.2% |
| CrewAI with neutral wording | 29.2% | 21.7% |

- On gpt-5.4-mini the surviving gap is **failing to ask when information is missing**: LangGraph 22.5%, OpenAI 42.5%, CrewAI 62.5% (20 scenarios x 2). CrewAI against LangGraph over all 60: worse on 13, better on 1, corrected p = 0.011; with stricter judging 11 / 2, p = 0.13.
- **No framework was more often correct**: 67.4%, 63.8%, 62.0% on 69 scenarios with a known answer (7B model).
- Four tries of one scenario agreed 81% of the time; treating tries as independent "inflates significance roughly fourfold".
- Did badly: starting prompts were not equal (LangGraph got none, OpenAI one sentence, CrewAI a role and goal the author partly wrote himself). 40 of 98 scenarios gave the same result everywhere. No plain-code arm, no Google ADK, no rewording, no false-fact count. Judge is Claude Opus 5; on GPT answers it matched blind human labels only 87.5% of the time (21 of 24 runs, interval 69-96%).

### 1.2 OpenMoney Agent Lab (P: README, method page)
https://github.com/allthingsN/openmoney-agent-lab, commit 7da6e18, 6 Nov 2026, Apache-2.0. Run by openmoney.ai, which offers shopping and price offers to AI agents; not a framework maker, but the bill task is close to its product.
**All four of our frameworks plus a no-framework arm**, ten in all, on Claude Opus 5.5 and Haiku 5.5; 2 tasks (a bill to check, an IT incident) x 3 tries. All passed. Cost per bill run on Opus: LangGraph $0.741, OpenAI $0.733, ADK $0.851, CrewAI $0.677, plain SDK $0.766, Claude Agent SDK $0.303 (it alone re-uses stored prompt text by default).
- Good: every call goes through one measuring proxy; all requests and answers stored; exact scoring without a judge.
- Did badly: 2 tasks x 3 tries (3 of 3 only shows "above 44%", mine); all at the ceiling; no intervals; not customer support.

### 1.3 Arena (P: README, scorer, scenarios, results; paper PDF blocked)
Milev and Kanagala, Navan (a travel company), ACM CAIS demo track, May 2026, DOI 10.1145/3786335.3813233. https://github.com/rmilev/arena-acm-cais-2026-demo, commit a79f9ed, 13 Mar 2026. No licence file.
**Customer support, six frameworks** (Claude Agent SDK, LangChain, LangGraph, Strands, CrewAI, ADK), Claude Sonnet 4.5, temperature 0. README claims 3 scenarios x 3 tries = 54 runs and no gain in correctness from frameworks.
- **The committed results do not hold 54 runs.** results.json (13 Mar 2026) has one scenario and **one run per framework**. The code fills the two missing tries with 0.0, so all six show [0.77, 0, 0] and a consistency of 0.00. The paper's own numbers may rest on other runs; I could not check.
- Did badly: the scorer looks at tool names and keywords, not at whether statements are true; no intervals; versions not fixed; no plain arm, no OpenAI SDK, no rewording.

### 1.4 AIMultiple, 13 frameworks (P: most of the page)
https://aimultiple.com/agentic-frameworks, run 27 Oct 2026, page updated Nov 2026. Analyst firm; sells benchmarking to vendors, states that no subscriber is mentioned here.
5 data-analysis tasks x 100 tries x 13 = 6,500 runs, Claude Haiku 5.5. Cost per 1,000 runs: ADK $1.48, LangGraph $1.50, OpenAI $1.66, CrewAI $1.74 (range $1.41-1.88 for 12 of 13; smolagents $4.52). 98-99% of the time is waiting for the model.
- Good: proxy that equalises settings (it removed a temperature one framework added silently); shuffled order; one process per run.
- **Results age fast:** in Feb 2026 CrewAI took about twice as long (52.7 s against 27.5-29.6 s); by Oct 2026 the gap was gone.
- Did badly for us: no intervals, no text answers, no rewording, not support.

### 1.5 BenchClaw (P: harness README, one result folder)
Review site; https://github.com/benchclawio/harness, Apache-2.0, 20 Dec 2026. OpenAI Agents SDK 0.21.1 against LangGraph 1.2.11, 17 Aug 2026, gpt-4o: 80/80 each (95% interval 95.4-100%), OpenAI about 15% slower, whole run $0.40.
- **Best model for our evidence folder:** raw answers, exact locks, checksums, offline recalculation, plain limits.
- Warns that the OpenAI SDK sends prompts and tool data to OpenAI's tracing by default. Switch it off.
- Did badly: four easy tasks, no customer text, no rewording.

### 1.6 Schema-Validated LLM Workflows, arXiv 2611.27106, 20 Nov 2026 (F, without appendix)
PydanticAI, LangGraph, DSPy, CrewAI, Agno, plain SDK; gpt-4o-mini; 300 cases x 3 tries x 6 = 5,400; five business tasks including policy questions and support routing. Quality: LangGraph 0.940, PydanticAI 0.935, DSPy 0.911, plain SDK 0.367, Agno 0.365, CrewAI 0.308.
- Good: plan fixed before the run; paired, grouped intervals; correction for many comparisons; a margin set in advance for "the same" (0.05).
- **Do not quote the plain-SDK score as a finding.** Its valid-output rate is 33.3% on 3 of 5 tasks, exactly 1 try in 3, while the paper's own small check gives plain SDK 100% valid and 0.926. That looks like failed calls counted as wrong answers (mine; raw results are not published).

### 1.7 CareCall-Bench, arXiv 2612.16375, 10 Dec 2026 (F)
Surgy Health (health-tech). Hospital **front-desk** calls; compares 5 **models**, not frameworks. 240 tasks: Claude Sonnet 4.6 89% [85-92], DeepSeek V3.2 87% [82-91]. DeepSeek: 88% per try, but **64% [53-73] pass all four tries** (80 tasks). Over a phone line 90 -> 60.
- Good template: made-up hospital, intervals everywhere, paired tests, judges from three makers, hard budget stop, about $140 in all. Weak point: judges not checked against people.

### Same agent, many frameworks, but no real measurement
| Project | Date | What it holds |
|---|---|---|
| [SaketOdin/agent-frameworks-benchmark](https://github.com/SaketOdin/agent-frameworks-benchmark), MIT | 21 Dec 2026 | One support agent six ways (plain, LangGraph, LangChain, CrewAI, ADK, Microsoft), 9 cases with refund limits and human approval. **"Live results: none yet."** Code worth reading: lists which model settings each framework can send |
| [Ralpberry-Labs/langchain-alternatives](https://github.com/Ralpberry-Labs/langchain-alternatives), MIT | 1 Dec 2026 | One order-support agent in 15 frameworks; one question; compares code length |
| [arslanramay/ai-agent-frameworks-compared](https://github.com/arslanramay/ai-agent-frameworks-compared), MIT | 29 Nov 2026 | All four of ours plus plain; **fake model only**. LangGraph needed 17 model calls against 12, because of an extra call for structured output |

## 2. Other relevant work
Do not rank across rows. "Near" = closeness to our project, 1-5 (mine).

| Work, date | Result in one line | Size | Near | Read |
|---|---|---|---|---|
| [Fabrication After Tool Failure](https://arxiv.org/abs/2609.14758), 13 Sep 2026 | When a lookup fails, the model hid it in 14.10% of answers; one added status line cut this to 0.87%. None of nine frameworks' prompts says what to do | 688 in-scope items, gemini-2.5-flash | 5 | F |
| [In-Context Prompting vs LangGraph](https://arxiv.org/abs/2604.27891), Apr 2026 | One plain prompt beat LangGraph; failures 0.5-11.5% against 9-24%; plain cost 1.3-1.4x more | 3 domains x 200 x 2, Claude Sonnet 4.5; GPT-4.1 as second judge | 5 | P |
| [JourneyBench](https://arxiv.org/abs/2601.00596), Jan 2026 | **The opposite:** step-by-step control beat one prompt when a tool fails (0.857 against 0.511) or data is missing (0.530 against 0.309); no gap otherwise (0.873, 0.871). GPT-4o | 703 conversations, 3 domains | 4 | P |
| [AURA](https://arxiv.org/abs/2612.30753), 18 Dec 2026 | Four designs inside LangGraph: 39.1-54.0% pass both tries; the authors' own 69.0%. Authors include Qiscus, which sells support software | 87 scenarios x 2 | 4 | F |
| [ADK Arena](https://arxiv.org/abs/2606.05548), Jun 2026 | 51 frameworks; on tau2-bench the median solved 64%, best 80%; who writes the code matters more than who runs it | 50 tasks per benchmark, GPT-5.4 Nano | 4 | P |
| [Science of Agent Reliability](https://arxiv.org/abs/2602.16666), Feb 2026 | Reliability rose little in 24 months; rewording the prompt is a key weak point | 15 models, 5 runs, 5 rewordings | 4 | P |
| [Claim-Level Rewards](https://arxiv.org/abs/2611.34341), 25 Nov 2026 | 8.6% of answers flagged as unsupported; about a quarter of claims by **human** staff were unsupported too | 500 real chats; live test about 17,500 per arm | 4 | P |
| [CXBench](https://arxiv.org/abs/2610.25954), 19 Oct 2026 | 69.3% right outcome, only 13.8% right outcome and right process | 7 models x 120 = 840 | 3 | P |
| [BankGateBench](https://arxiv.org/abs/2612.04538), 2 Dec 2026 | Hand-over to a person: one model misses 26.7% of required ones, another sends 25.5% needlessly | 558 scenarios x 3 | 4 | P |
| [CCVABench](https://arxiv.org/abs/2612.15236), 9 Dec 2026 | Telecom contact center: 92.6% on one procedure, 76.6% across two (GLM-5.2) | see paper | 3 | P |
| [Context2Agent Bench](https://arxiv.org/abs/2611.40555), 30 Nov 2026 | Changing policies: plain file search beat a retrieval index; policy gaps cause severe failures in all models | 668 tickets, 15,571 conversations | 4 | P |
| [Workflow executors in support](https://arxiv.org/abs/2610.14346), 9 Oct 2026 | Five AI judges agreed only moderately (kappa 0.524) | 17 models | 3 | P |
| [Evaluators Disagree](https://arxiv.org/abs/2611.14581), 10 Nov 2026 | A judge repeats itself 98.1% of the time but matches the test's own scoring 56.2% | 2,160 tau2-bench episodes | 3 | P |
| [Prompt Lottery in AI judges](https://arxiv.org/abs/2610.38076), 27 Oct 2026 | Rewording the judge's instructions can reverse rankings | see paper | 3 | A |
| [Consistency Is Not Correctness](https://arxiv.org/abs/2612.11105), 7 Dec 2026 | Models can be fully consistent and wrong | 10,843 groups, 8 models | 3 | A |
| [Same Patient, Different Order](https://arxiv.org/abs/2609.13582), 11 Sep 2026 | Same score, different action, on repeated runs | 1,000 runs, 2 small models | 3 | A |
| [Preregistered hand-offs](https://arxiv.org/abs/2612.04274), 2 Dec 2026 | No design effect survived; two early "effects" came from the test tool itself | 8,000+ workflows, 9 models | 3 | A |
| [AgentFaultBench](https://arxiv.org/abs/2611.20711), 16 Nov 2026 | LangGraph and CrewAI with injected tool errors; recovery advice moved results by -8.33 to +1.06 points | 1,944 planned runs | 3 | A |
| [CRM-Agent-Bench](https://arxiv.org/abs/2610.32004), 23 Oct 2026 | Business tasks scored on action, order, reply and state | 555 tasks, 9 domains | 3 | A |
| [Cekura Bench](https://arxiv.org/abs/2612.12131), 7 Dec 2026 (Cekura sells voice testing: UNVERIFIED) | Clinic scheduling by voice; all three calls must pass | 82 scenarios | 2 | A |

**Vendor claims, not findings.** Intercom: Fin invents facts in about 0.01% of answers (no method shown). Fini: "99% accuracy", ranks itself first. Zowie: "98% accuracy", ranks itself first, yet says no hallucination rate can be compared across vendors. My AskAI (22 Dec 2026): 195 published resolution rates from 38 vendors run from 15% to 98.3%. I found no independent test of these products side by side.

## 3. What this changes in our plan
1. **Reword the claim of novelty:** "first we found to measure false statements and rewording across frameworks for a front desk", never "first framework comparison". Cite section 1.
2. **Separate the framework from its prompt.** Run each framework (a) with our identical instructions and (b) print word for word what it adds. If money allows, add one swap arm: the plain agent given CrewAI's added text. Without this, "CrewAI is worse" may only mean "this text is worse".
3. **Main hypothesis worth testing:** frameworks differ little on easy questions, and more when **information is missing or a lookup fails**. Three independent sources point there (agentstress, Fabrication, JourneyBench). Give these cases their own group, at least 50 each.
4. **Pilot for difficulty.** Drop questions every arm gets right before the real run, on pilot data only, never after seeing results.
5. **Count crashes and time-outs apart from wrong answers**, show both, and never fill a missing try with zero.
6. **A plain-prompt arm is needed and may win or lose.** The two direct studies disagree.
7. **Report missed and needless hand-overs side by side.**
8. **"Hardly matters" needs a margin set in advance**, for example within 3 points; no significant difference is not proof.

### What our sample sizes can show (mine; exact and Wilson 95% intervals, simulation for power)
| Rough target | What it can show | Better |
|---|---|---|
| At most 2% invented, 200 questions | 4 of 200 = 2.0% [0.8-5.0]. One-sided proof of "2% or less" needs 0 errors in 149, 1 in 236, 2 in 313 or 3 in 386 | 400 questions, or call 2% a goal |
| At least 95% handed over, 50 questions | 48 of 50 = 96% [86.5-98.9]; even 50 of 50 only [92.9-100] | 153 questions, at most 3 missed |
| 50 questions x 5 wordings x 4 tries | 1,000 answers but **50 independent questions**; interval about +/-3.5 to 5 points if answers to one question move together (correlation 0.3-0.7) | More questions, fewer tries (04 suggests 150 x 5 x 2) |
| Framework gaps, 200 paired questions, 2% against 6% | Found 58% of the time; 34% after correcting for four comparisons. 2% against 8%: 86% and 68% | Say plainly: only gaps of about 8 points or more are likely to show; 400 questions reach about 6 |

Power assumes half of the errors of the better arm are shared by the other arm.

## 4. How strong reports are built
| Report | Length and order | Worth copying |
|---|---|---|
| [Stanford AI Index 2026](https://doi.org/10.48550/arXiv.2606.15708), Apr 2026 | 425 pages; top takeaways first, 9 chapters, appendix | "How to cite", public data behind every chart, partners named up front, says which AI tools helped to write it |
| DORA 2025 (Google Cloud; no 2026 edition found) | 142 pages; summary on p. 3, method on p. 113 | Every chart repeats what its error bar means (89% interval); survey dates and numbers |
| [METR time horizons](https://metr.org/time-horizons/), page of Sep 2026 | One web page | States where its own test stops working ("Measurements above 16 hrs are unreliable"); list of common misreadings; people read flagged runs |
| [HAL, Princeton](https://hal.cs.princeton.edu/) | Dashboard | Cost beside accuracy; full records released |
| [Artificial Analysis](https://artificialanalysis.ai/methodology) | Method pages | Table of questions and repeats per test; version number; "not directly comparable with v1"; names its judge; one test headlines "right on all 5 tries" |
| NIST AI 800-2, draft, Jan 2026 (39 pages; no final found) and [800-3](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-3.pdf), Feb 2026 (64 pages) | Guidance | Checklist below |

Consumer Reports: its method pages were behind a membership wall or missing. Only a search extract: it buys all tested products at full retail and takes no samples. A good rule for us too: **pay for all API use, take no credits from a vendor in the test.**

### Statistics rules, with source
1. Fix the analysis before the run (NIST 800-2).
2. Average the tries within a question first, then across questions. Error = spread of those averages / square root of the number of questions (NIST 800-3).
3. Group related questions: errors can be more than 3 times larger than the simple formula; state the number of groups ([Miller, Anthropic](https://arxiv.org/abs/2411.00640)).
4. Compare frameworks question by question, giving difference, interval and correlation (Miller). For yes/no results: exact McNemar test, Holm correction (as CareCall-Bench did).
5. Work out beforehand which gap the test can find (Miller). In Miller's worked example, going from 1 try to 2 cuts the variance by a third, to 4 by half, and never by more than two thirds.
6. Do not lower the temperature to get smaller error bars (Miller). Temperature 0 "does not ensure full determinism" (NIST 800-3).
7. Say whether an interval covers "these questions" or "questions like these" (NIST 800-3). We want the second.
8. Name what the interval leaves out: one model, made-up company, judge errors, our own adapters (NIST 800-2).
9. Release answers per question, costs, exact versions and prompts (NIST 800-2).

## 5. Proposed form of our report
**About 14 pages plus an online appendix.** A manager reads page 1; a technical buyer reads pages 1-9.

| Page | Section | Content |
|---|---|---|
| 1 | Decision page | Table: desk -> what to choose -> errors per 100 answers with range -> cost per 1,000 questions -> when a person must take over. "Tested on (date), valid until (date)" |
| 2 | What we tested and did not; who sells what | Versions, one model, made-up company. Conflicts: written with Claude; whether Claude was tested or judged; second judge's maker |
| 3-4 | How we tested | One worked example from question to score; the three kinds of question; what each framework adds to the prompt |
| 5-6 | Invented facts | **Own table 1**: rate, range, errors / questions, crashes apart; one chart with a zero line for the plain agent |
| 7 | Same answer again | **Own table 2**: same wording, new wording, right every time |
| 8 | Hand-over to a person | **Own table 3**: missed and needless |
| 9 | Cost and speed | **Own table 4**: with price date |
| 10 | What goes wrong | Five real answers with the mistake marked |
| 11 | What others found | **Published table**: source, maker, what it sells, version, date, size, result, "measures something else than ours because..." |
| 12 | Limits and wrong conclusions to avoid | Question-and-answer list, METR style |
| 13 | Does the framework matter at all? | Margin set in advance; result |
| 14 | Rerun guide, versions, changes | One command, cost, change log |
| Online | Appendix | Statistics, prompts, frozen plan, all answers |

**Keeping the two kinds of number apart:** own tables are headed "Measured by us, (date)"; published ones "Reported by others, not comparable with ours", on a separate page, sorted by date and never by score. No sentence may subtract one from the other. Write rates as "2 in 100 (range 1 to 5)". No single overall score.

## 6. Cheap rerun
- **Fix everything:** one environment and hashed lock file per framework (their dependencies clash: CrewAI needs `anthropic` 0.73, others 2.x, per SaketOdin); exact model name, host and date; checksum of the question file.
- **One logging proxy** for every call: same settings for all, stores each request and answer, counts the money. Tracing and usage reports off.
- **One command:** `make rerun BUDGET=10`. Steps: free offline test with a fake model -> 5 questions per arm -> full set. Stops before the budget is passed; can resume; saves after each answer.
- **Scoring apart from asking:** answers in JSONL, judge verdicts stored, so tables and charts can be rebuilt with no API and no cost.
- **Quarterly small rerun:** a fixed 50 questions, old and new version in the same week, compared pair by pair. It finds only large changes; a full rerun follows a major version or a clear shift. Never compare timings across dates.
- **Label:** version number, "valid until" 6 months after the test (mine; AIMultiple's speed gap vanished in 8), change log.
- **Cost yardsticks, as published:** BenchClaw $0.40 (160 runs), agentstress about $16.70 (2,880 runs, about 70% of them on a free local model), CareCall-Bench about $140.

## 7. What I could not check
- Arena's paper (blocked by ACM), so whether its 54 runs exist elsewhere. Raw data of Schema-Validated: not published.
- agentstress: numbers copied from its result files; I checked that the averages add up, but did not recompute from raw data or read the paper draft.
- No separate sweep of paid databases, LinkedIn, YouTube or non-English sources. One arXiv search ("customer service" with "benchmark") failed with a server error; I covered it with other searches and Hugging Face's paper search.
- Whether a final NIST AI 800-2 exists: NIST's page still lists only the draft.
- Vendor claims come from the vendors' own pages.

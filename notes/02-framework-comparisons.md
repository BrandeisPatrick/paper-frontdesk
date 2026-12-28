# 02. Work that compares agent frameworks

Checked 27 Dec 2026. Read-only research: no model calls, no benchmark runs, nothing uploaded.
Marks: **[full]** read in full; **[part]** read in part; **[repo]** code or data checked by us; **[second-hand]** we saw only a summary by others; **(sells ...)** the authors or their employer sell in this field.
"Ours" = our own arithmetic or judgement. See also notes 04 (repeats), 05 (list of frameworks), 11 (newest projects: agentstress, OpenMoney, BenchClaw).
Numbers from different tests stay separate. Do not rank them against each other.

## 1. Short answer

**Has this project already been done? No, not found. But it is closer to existing work than the brief assumed.**

- ADK Arena is *not* the closest work. The closest is **"Arena" by two authors at Navan** (May 2026): one made-up support desk, six frameworks, one fixed model, repeated runs (section 3).
- We found no study that measures, for named frameworks on one fixed model:
  1. statements to a customer that are false or not in the company's own information;
  2. the same answer when the question returns, *also in other words*;
  3. correct hand-over when the information does not hold the answer;
  4. all with uncertainty, cost and a plain-prompt baseline.
- Each part exists alone somewhere. The **combination** is open. No framework study we opened repeats a customer's question in other words.
- The nearest to item 1 is a policy-question task in 2611.27106 (section 3). Its 50 questions each come with one short policy, all can be answered, and "unsupported claims" are the ones *the model itself lists*. That is not a rate of false statements.
- Risk of being overtaken: a public repo from 19-21 Dec 2026 (SaketOdin, section 3) has six versions of one support agent ready to run, with a no-framework baseline. It says "Live results: none yet".

**What to expect:** a small framework effect when prompt, tools and model are truly equal, and large gaps when they are not. One study disagrees (MASEval, section 4). Plan for "the framework hardly matters" as a possible main result.

## 2. The two papers from the brief

### 2a. ADK Arena [full] [repo]
https://arxiv.org/abs/2606.05548 (v1, 4 Jun 2026). Ohio State and Microsoft. **(Microsoft sells Agent Framework, Semantic Kernel, AutoGen.)** Code MIT: https://github.com/jintao-h/ADK-Arena, last commit 6 Jun 2026. The repo holds **no result files**.

| Item | Finding |
|---|---|
| Question | How does the framework affect how easily an AI can *build* an agent, and how well that agent then solves tasks? |
| Setup | GPT-5.4 (Codex) and Opus 4.6 (Claude Code) each write one agent per framework and benchmark, 5-minute limit. All agents then run on GPT-5.4 Nano through one proxy |
| Tasks | SWE-bench Verified, tau2-bench, MCP-Atlas, Terminal-Bench; 50 tasks each |
| Size | 51 frameworks x 4 benchmarks = 204 pairs, 408 agents; 232 (57%) passed validation |
| Repeats | **One run** (code: `num_trials=1`; default temperature 1.0) |
| Scoring | Each benchmark's own checker |
| Main numbers | Median pair solves 32%, best 80%. On tau2-bench: median 64%, best 80% |
| **Key finding** | **Who wrote the code mattered a lot:** Opus-written agents averaged 41%, GPT-written 22%, same running model. (The paper says this matters more than the running model, but it tested only one running model) |
| Cost | $0.6 to $3.4 to generate one agent; about $0.01 to $0.02 per tau2 task for most |
| Uncertainty | None given |
| Hallucination / hand-over / repeats | **None of the three measured** |
| Stated limits | One running model; bias from what the writing models saw in training |

The same framework swings with the author of the code (tau2-bench, 50 tasks, GPT-written / Opus-written, % solved): LangGraph 0 / 66, LangChain 4 / 76, CrewAI 44 / 0, OpenAI Agents 74 / 70, Google ADK no valid agent / 80, Pydantic AI 42 / 66, Strands 74 / 34, Microsoft Agent Framework 2 / 38. These show the quality of the integration, not of the framework. **Do not quote them as a framework ranking.**

Our inference, not the paper's: four coding agents score exactly 46% on tau2 (a fifth 48%), which looks like a scoring floor. A separate audit found that an agent doing *nothing* passed 38% of the airline tasks in the older tau-bench (https://arxiv.org/abs/2507.02825 [part]). So our test needs do-nothing baselines (section 6).

**Inclusion rule (adaptable).** Python agent frameworks from (1) papers at 12 named AI venues, (2) GitHub search with at least 1,000 stars, (3) curated "awesome" lists. Removed: finished agent apps, no-code platforms, non-Python projects. The list breaks its own star rule for entries from the other two sources (OpenSage 75 stars, TaskflowAI about 100).

**The 51** (version tested; † academic): LangChain 1.2.17, Anthropic Agent SDK 0.98.0, LangGraph 1.1.10, OpenAI Agents 0.15.1, Pydantic AI 1.89.1, LlamaIndex 0.12.52, CrewAI 1.14.4, Google ADK 1.32.0, Strands 1.38.0, Semantic Kernel 1.41.3, Agno 2.6.4, AG2 0.12.2, AutoGen 0.7.5, Composio 0.12.0, Haystack 2.28.0, Smolagents† 1.24.0, Microsoft Agent Framework 1.2.2, Qwen Agent 0.0.34, AgentScope† 1.0.19, PraisonAI 4.6.37, CAMEL† 0.2.90, Fast Agent 0.6.26, Solace Agent Mesh 1.23.1, Langroid 0.61.1, BeeAI 0.1.79, MetaGPT† 0.8.1, Swarms 11.0.1, MCP Agent 0.2.6, Guidance 0.3.1, Atomic Agents 2.7.5, Griptape 1.10.0, Upsonic 0.76.3, ControlFlow 0.12.1, Agency Swarm 1.9.6, Agently 4.1.0.2, Lagent 0.5.0rc3, AgentUniverse 0.0.5, EvoAgentX† 0.1.0, Nerve 1.8.0, Agent Squad 1.0.2, MotleyCrew 0.3.7, TaskflowAI 0.5.13, Council AI 0.0.29, AgentFlow† 0.1.2, AutoAgent† 0.1.0, AgentLite† 0.1.12, Octotools 0.2.0, GPTSwarm† 0.1.0, TaskWeaver† 0.0.12, AutoAgents† 0.2, OpenSage† (no version).

### 2b. In-Context Prompting Obsoletes Agent Orchestration [full]
https://arxiv.org/abs/2604.27891 (v2; first 30 Apr 2026). CC BY 4.0. Affiliation "i14"; a companion paper by the same authors promotes another way of building such agents. **No code link in the paper.**

| Item | Finding |
|---|---|
| Question | Whole procedure in one prompt, or a LangGraph flow that shows the model one step at a time? |
| Model | claude-sonnet-4-5-20250929 for both; simulated customers also Claude |
| Tasks | Three made-up desks: travel (14 steps), Zoom support (14), insurance claims (55) |
| Size | 200 conversations per arm per desk, 1,200 in total; one run each |
| Scoring | Claude judge, five marks from 1 to 5; repeated with a GPT-4.1 judge |
| Task success, plain vs LangGraph | Travel 4.53 vs 4.17; Zoom 4.92 vs 4.62; insurance 4.78 vs 4.42 |
| Failed conversations, plain vs LangGraph | 11.5% vs 24%; 0.5% vs 9%; 5% vs 17% |
| Second judge | Claude judge: 15 of 15 comparisons significant. GPT-4.1: 11 of 15; the "naturalness" lead vanished. None favoured LangGraph |
| Cost per conversation, plain vs LangGraph (Mar 2026 prices) | $0.103 vs $0.077; $0.076 vs $0.054; $0.223 vs $0.174. **The plain prompt cost 1.3 to 1.4 times more** |
| Hallucination / hand-over / repeats | Not measured. "Information accuracy" is a judge's mark. "Consistency" means *within* one conversation, not across repeats. Escalation is only an exit |

**Limit that matters for us:** the LangGraph arm saw only the current step, the plain arm saw everything. So the paper compares two *designs*, not frameworks. LangGraph can also run as a simple loop with the full prompt; that was not tested. No tools were used.

## 3. Closest to our project (support desk, model fixed, frameworks varied)

| Work | What was done | Result | What is missing |
|---|---|---|---|
| **Arena** (Milev, Kanagala; Navan, a travel and expense company), ACM CAIS 2026 demo, May 2026, https://doi.org/10.1145/3786335.3813233 **[second-hand + repo]** | Made-up shop "TechCorp"; Claude Agent SDK, LangChain, LangGraph, Strands, CrewAI, Google ADK; Claude Sonnet 4.5, temperature 0; 3 scenarios x 3 runs = 54 | Second-hand: frameworks similar; orchestration code gives no gain in correctness | No hallucination measure, no rewording, no hand-over rate, no uncertainty, no plain baseline, no OpenAI SDK. 9 runs per framework |
| **SaketOdin/agent-frameworks-benchmark** (MIT, last push 21 Dec 2026) https://github.com/SaketOdin/agent-frameworks-benchmark **[repo]** | One support agent six ways: raw Anthropic SDK, LangGraph, LangChain, CrewAI, Google ADK, Microsoft Agent Framework; 9 cases; scripted human approval | **"Live results: none yet"** | No results; no hallucination, repeat or rewording measure |
| **Eric-Souza/agent-frameworks-bakeoff** (no licence, 9 Nov 2026) https://github.com/Eric-Souza/agent-frameworks-bakeoff **[repo]** | Two-agent refund desk; CrewAI 1.15, AutoGen 0.7.5, LangGraph 1.2; gpt-oss-120b, temperature 0; 24 cases, graded by plain code on the action taken | Right: LangGraph 22, AutoGen 21, CrewAI 20 of 24. Our 95% ranges: 74-98% and 64-93%, so no real difference | One run per case (author says so). Scores actions, not statements |
| **Praneeth16/langgraph-vs-crewai-vs-dspy** (no licence, 27 Apr 2026) https://github.com/Praneeth16/langgraph-vs-crewai-vs-dspy **[repo, article part]** | Refund assistant, 100 made-up tickets, 3 Gemini Flash models, temperature 0, 900 runs | All three frameworks gave the same decision on only **15 to 20 of 100** tickets. The author blames the different *prompts*, not the software | Prompts differed. This is agreement *between* frameworks, not repeats |
| **Exgentic / General Agent Evaluation** (IBM Research, MIT) **(IBM sells agent products)** https://arxiv.org/abs/2602.22953, CC BY 4.0, revised 6 Dec 2026 **[part]** | 5 agent designs (incl. OpenAI Agents SDK 0.7.0, smolagents, Claude Code) x 5 models x 6 benchmarks, incl. tau2 airline (50), retail (100), telecom (100) | **Model explains 27.8% of the variation, agent design 0.5%, the pairing 5.4%** (closed models). Up to 12 points within one model | One run per task; ranges of 7 to 13 points per cell; no hallucination or repeats |
| **Schema-Validated LLM Workflows** (business school, Lethbridge), https://arxiv.org/abs/2611.27106, 20 Nov 2026, CC BY 4.0, code MIT **[full, without appendix; repo]** | Pydantic AI, LangGraph, DSPy, CrewAI, Agno and **a plain SDK baseline**; gpt-4o-mini; 300 made-up cases x 3 tries x 6 = 5,400, incl. policy questions and support routing | Quality 0.94 LangGraph, 0.94 Pydantic AI, 0.91 DSPy; 0.37 plain SDK, 0.37 Agno, 0.31 CrewAI. **Do not quote the low three** (see below) | One call per case, no search, no customer talk; tries averaged, not compared; no hand-over rate |
| **Arklex** **(sells agent testing)** https://arklex.ai/home/blogs/ai-agent-frameworks-comparison, 20 Apr 2026 **[full]** | LangChain/LangGraph, CrewAI, OpenAI Agents SDK, Pydantic AI; gpt-5.4; 10 scenarios x 20 = 800 conversations; about $150 | Overall 0.79 to 0.86. A medical-refusal case: CrewAI 55%, others 0 to 10%, traced to **unequal default prompts** | Vendor claim; judge not checked against people; no company information; code not released |

**Warning on Arena.** We could not open the paper (ACM blocks it). In its repo (https://github.com/rmilev/arena-acm-cais-2026-demo, no licence, last commit 13 Mar 2026) the stored result file holds **one** run of **one** scenario per framework, not 54 runs. The code fills missing runs with 0, so it shows "all three tries passed = 0.00" for all six. The published numbers cannot be rebuilt from the repo. Scoring looks for words such as "refund", so an invented fact would pass. Cite it as closest work, not for its numbers.

**Warning on 2611.27106.** The plain SDK gave valid output in exactly 33.3% of tries on 3 of 5 tasks: 1 try in 3. In the paper's own small check it reached 100% valid and quality 0.926. The likely cause is technical failures in two of the three tries, counted as wrong answers (ours; the raw results are not published). Its *method* is the best we found for us: plan and "same" margin (0.05) fixed in advance, plain baseline, paired differences per question, correction for many comparisons.

## 4. How big is the framework effect? (other fixed-model studies)

| Study | Setting | Model vs framework or harness |
|---|---|---|
| Exgentic (above) | 6 benchmarks | Model 27.8%, design 0.5% of variation |
| MedicalHarness, https://arxiv.org/abs/2610.05778, Oct 2026 [part] | 5 models x 5 harnesses x 3 repeats, 107 tasks, 8,025 runs | Model 57.5%, harness 12.4%, pairing 11.9%, **plain run-to-run 18.2%** |
| ShellBench, https://arxiv.org/abs/2611.32946, Nov 2026 [part] (authors maintain one harness, OpenClaw) | 19 models, 5 harnesses, 84,600 tries | Median spread 47.9 points across models, 8.3 across harnesses. **Among the five best models: 7.9 vs 9.6** |
| "What Does a Harness Buy? Tokens, Mostly", https://arxiv.org/abs/2610.04433, Oct 2026 [part] | 7 models x 3 coding harnesses | Swapping the harness changed about as many results as **rerunning the same one** (13% of tasks); cost up to 3-4 times |
| AIMultiple (analyst firm; **sells benchmarking to vendors**), https://aimultiple.com/agentic-frameworks, run 27 Oct 2026 [full] | 13 frameworks, 5 data tasks x 100 repeats = 6,500 runs, Claude Haiku 5.5 | 13 failed runs of 6,500. Cost per 1,000 runs $1.41 to $1.88 for most, smolagents $4.52. 98-99% of the time is waiting for the model |
| Agent Framework Gauntlet (written and run by an AI agent; sells sponsor slots), Jul 2026, MIT, https://github.com/agentai-entrepreneur/gauntlet-harness [part] | 6 frameworks, 40 tasks fixed in advance | Reliability score 81.4 to 89.5 of 100 |
| **Against:** MASEval (Parameter Lab), https://arxiv.org/abs/2603.08835, 9 Mar 2026, CC BY 4.0 [part] | smolagents, LangGraph, LlamaIndex x 3 mid-price models, multi-agent tasks | Mean range **14.2 points across models, 12.4 across frameworks**. Defaults left unequal on purpose; temperature 1.0; we found no repeats or uncertainty in the results section |
| 22 frameworks (Tampere Univ.), https://arxiv.org/abs/2604.16646, 17 Apr 2026 [part] | GPT-5.2, three reasoning tests, no customer service | **12 of 22 within 1.4 points** (74.6-75.9%). The weak ones failed through retries and growing context, e.g. Upsonic burned $1,434 in one day. School maths at 44% looks too low for this model (ours) |
| MAFBench, https://arxiv.org/abs/2602.03128, v2 Sep 2026 [part] | 9 frameworks | Speed and token overhead; forced planning formats cost up to 32 points of accuracy; most settings run once |
| AgentArch **(ServiceNow, sells agents)**, https://arxiv.org/abs/2509.10769 [part] | 18 hand-built designs, not named frameworks; 8 tries each | Customer-request routing peaks at 35.3%; all 8 tries right at most 6.3%. Its "hallucination" means calling tools that do not exist |
| HAL, https://arxiv.org/abs/2510.11977, and critique https://arxiv.org/abs/2611.04399, Nov 2026 [part] | Public leaderboard | A 13-point gap on airline service was a **grading fault**: only about half of one agent's runs were graded |

**Why MASEval disagrees:** it left each framework's own prompts and error texts in place, used teams of agents, and compared models of similar price. ShellBench points the same way among the best models. So the honest question is "how much of the gap is the default settings?", which leads to two test modes (section 7).

## 5. Findings from the wider search that touch hand-over and tools

- **Harness Sensitivity Audit** (Amazon **(sells Strands, Bedrock)**, https://arxiv.org/abs/2612.06911, Dec 2026, CC BY 4.0 [part]): when a required field cannot be known, five models filled it in anyway in 94-100% of runs; with an "UNKNOWN" choice, 10-14%. All nine harnesses checked, including LangGraph, Strands and OpenAI Agents SDK, pass an **empty search result on without a warning**. An explicit "not found" text raises repeat look-ups by 17-73 points. A way out also has a price: 16-25% needless abstentions in open models.
- **Splitting an agent loses facts** (https://arxiv.org/abs/2608.16055, Aug 2026 [part]): on finance compliance tasks (626 runs) a 32B model lost 0% of the policy facts it found as one agent, 56% in a fixed pipeline, 85% with sub-agents; gpt-4.1-mini lost 3-6%. This caused both missed and needless escalations. Supports one simple agent loop for all arms.
- **AgentProbe** (https://doi.org/10.3390/make8120417, 1 Dec 2026 [part]): one framework silently never called its tools in 1,050 runs because of an ignored setting.

## 6. What to copy, what to avoid

**Copy**

| Method | From |
|---|---|
| One logging proxy that fixes model and settings and stores the exact request each framework sent | AIMultiple, ADK Arena, Eric-Souza |
| **Rerun of the same framework as the yardstick** for every gap | 2610.04433 |
| Split of variation: model, framework, pairing, run-to-run, with at least 3 repeats | MedicalHarness |
| Check that the framework is truly used (AI-written code often imports it, then goes around it) | ADK Arena |
| Company actions and approvals logged by *our* tool layer, not by framework logs; one install per framework (CrewAI pins an old `anthropic` package) | SaketOdin (MIT) |
| Right answers computed by plain code where possible | Eric-Souza |
| Tasks, targets and scoring fixed and hashed before the first run | Gauntlet |
| Second judge from another maker | 2604.27891 |
| Margin for "the same" set in advance; paired differences per question | 2611.27106 |
| Hard spending stop per framework (one looped to $1,434 in a day) | 2604.16646 |
| An explicit "not found" tool text and a real hand-over tool, equal in all arms | Harness Sensitivity Audit |
| Two floor baselines: an agent that always hands over, and one that says nothing useful | 2507.02825 |

**Avoid**

| Pitfall | Example |
|---|---|
| Hidden default prompts | CrewAI forces role, goal and backstory; Google ADK adds "You are an agent"; smolagents adds 6,780 characters |
| Rewritten tool descriptions and changed settings | LlamaIndex sends temperature 0.1; some frameworks drop strict tool format |
| Different default limits | AutoGen stops after one tool round |
| Tools run in parallel before data is ready | 10 of the 13 failures at AIMultiple |
| Retries and caching | CrewAI returns a cached bad value on a retry |
| Different tool-error texts | OpenAI SDK hides the error text; LangGraph mostly stops; Strands passes it on |
| Data leaving by default | OpenAI SDK sends traces to OpenAI; CrewAI has telemetry on. Switch both off |
| **Crashed, missing or ungraded runs counted as wrong answers** | Arena repo, HAL, very likely 2611.27106. Report them as a separate line |
| Keyword scoring | Arena repo |
| Counting one product twice | LangChain agents run on LangGraph; AutoGen is replaced by Microsoft Agent Framework |
| Old versions | At AIMultiple, CrewAI took about twice as long in Feb 2026; the gap was gone in Oct 2026 |

## 7. Advice for the plan

1. **Two modes.** *Matched*: same prompt, tools, limits and settings. *As shipped*: each framework's defaults. The gap between them is the useful business finding. agentstress (note 11) swapped prompts between three frameworks and points the same way; we found nobody who did it for false statements or hand-over at a support desk.
2. **The main result may be "no difference".** Set the margin in advance (for example 5 points) and use the rerun yardstick. "Not significant" is not "the same".
3. **The rough sizes are too small to separate frameworks** (our arithmetic, 95% Wilson ranges):
   - 4 invented facts in 200 answers = 2%, range 0.8-5.0%. To *prove* a rate under 2% with 200 questions needs 0 errors (range up to 1.9%).
   - Telling 2% from 5% needs about 585 independent answers per framework; 95% from 90% about 430. Asking the same questions of all arms helps; repeats of one question are not independent.
   - 48 of 50 correct hand-overs = 96%, range 86-99%. Use more unanswerable questions or a softer claim.
4. **Consider a second model on a small part.** Several studies find the model matters more. With one model the report cannot say so from its own data.
5. **Which frameworks: use the rule in note 05.** It already covers what ADK Arena's rule lacks: still maintained, free for business use, works with our fixed model. Worth taking from ADK Arena: search three kinds of source, drop no-code platforms, publish the full list with versions and date. Worth adding: **no two entries built on each other** (LangChain and LangGraph).
6. **Be ready to defend CrewAI.** PyPI downloads last month (pypistats.org, 27 Dec 2026): LangGraph 62.1M, Strands 38.3M, OpenAI Agents 17.7M, Google ADK 11.7M, Pydantic AI 6.2M, CrewAI 2.5M, Microsoft Agent Framework 0.13M. Strands (Amazon) has 15 times CrewAI's downloads. CrewAI remains a good contrast: its hidden prompt is the best documented. Downloads count machines, not companies.
7. **Write each adapter by the same person or tool, to one checklist, and publish it.** In ADK Arena the same framework went from 0% to 66% solved depending on who wrote the code.

## 8. What we could not check

- **Arena paper PDF**: ACM returned 403 and the copy on alphaXiv did not load. Its result numbers are second-hand. Someone with library access should read it before we call it closest work in print.
- **Semantic Scholar** (rate limit) and the **arXiv search API** (server error) did not work. We used web search, the arXiv search page, Hugging Face papers and GitHub search. A close paper could be missed.
- Only skimmed or abstract read: Harness-Bench (2605.27922), Finding the Right Fit (2610.00917), Trial by Trace (2610.32285), Scaffold Effect (2607.22585), ClawArena (2604.04202), 2605.23950. Seen by title only: 2609.29508 (multi-turn consistency), 2609.25299 (making agents more consistent), 2601.00596 (customer support agents), 2609.04611, 2611.37957.
- ADK Arena results cannot be recomputed: no data in the repo.
- Whether two of three tries truly failed for technical reasons in 2611.27106: needs the authors' raw files.
- Rows marked [part]: main tables and method read, appendices not.

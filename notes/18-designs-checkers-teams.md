# 18 Designs: checkers before sending (F), teams of agents (E), one agent with everything (A)

Checked 27 Dec 2026 (New York time). No AI model was called. Percentages marked "(mine)" are my own arithmetic from published counts. Reading level: [full], [part] = main sections and tables, [abstract]. "Sells it" = the authors earn money with the design. IF = invented facts measured, SA = same answer again or reworded, HO = hand-over to a person.

## 1. The short answer

1. **Two different designs share the name "checker".** One checks *actions* (a booking, a refund). The other checks the *text* sent to the customer. Nearly all careful studies check actions. Our desks only talk, look things up and hand over, so they need the second kind. PolicyGuard says it itself: "read-only calls and verbal commitments" are not checked.
2. **Checkers block many good answers, and most reports leave this number out.** Where I could count, text checkers flagged 8% to 39% of good answers. One vendor study is lower (about 1.6%). See section 2.
3. **When mistakes are rare, most alarms are false.** If 2% of answers are wrong, a checker that flags 8.4% of good answers and catches 75% of bad ones gives 5 to 6 false alarms for each real catch (mine). At 10% wrong answers it is about 1 to 1.
4. **A separate checker beats self-checking.** Asking the same agent to check itself gave little or nothing in four studies (section 6).
5. **One agent is the right default for one customer conversation.** The best study (Penn, Oct 2026, planned in public beforehand) found the team worse in 12 of 13 comparisons, by 28 points on average, at 1.4 to 3.1 times the cost.
6. **The gap we can fill:** I found no study that reports, for customer-service *text*, all of these together: invented facts with and without the checker, good answers blocked, needless hand-overs, and the same answer after rewording.

## 2. What each checker costs: good answers blocked, calls, delay

| Checker | Good items wrongly blocked | Bad items caught | Extra calls, time, money |
|---|---|---|---|
| **Text checkers** | | | |
| Simple GPT-4-turbo judge prompt, RAGTruth question answering (740 good, 160 bad answers; rates from Table 2 of [2502.17125](https://arxiv.org/abs/2502.17125), counts from the public data) | **39%** (292 of 740, mine) | 90.6% | 1 call per answer; time not looked up |
| LettuceDetect-large (small trained model), same answers | **8.4%** (62 of 740, mine) | 75.0% | 30 to 60 texts per second on one graphics card |
| T-Tech judge (GPT-5.5), 1,025 real support answers | **34%** of answers staff called fine (107 of 318, rebuilt by me). Audit: 40 of the 107 were real errors that staff had missed | 74% | not given |
| Insurance underwriting critic, 500 cases (not customer service) | 12% (range 9 to 15); the paper does not say "12% of what" | 87% | flags 45% of all cases |
| Microsoft detect-and-rewrite (summaries, vendor, [2407.15441](https://arxiv.org/abs/2407.15441)) | about 1.6% (10 of about 615, mine), yet 10 of 25 alarms were false | not given | 1.2 to 1.3 s small models, 7.9 s GPT-4 |
| HaluGate (project blog) | about one third of alarms false for its middle step alone | not given | 76 to 162 ms |
| DoorDash, LivePerson, GOV.UK Chat, Sierra, Gladly, Richpanel | **not published** | not published or partial | DoorDash calls delay a notable drawback; GOV.UK Chat averages 10.7 s per answer in total |
| **Action checkers** (tau2 airline, 50 tasks x 4) | *Blocks on tasks where an action was needed. Not all are wrong; the authors decline to say how many are* | | |
| PolicyGuard, GPT-5.4 / Sonnet 4.6 / Gemini 2.5 Pro | 41% / 36% / 55% (95 of 233, 93 of 255, 164 of 296, mine) | all refusal tasks right in 4 of 4 tries | +1.3 to 1.6 checks and +13 / 19 / 45 s per task; cost +21% / 7% / 7% |
| ToolGuard (rules as code), same runs | 74% / 79% / 74% (mine) | | no model call, but +4 to 6 turns per action task |
| Four-gate suite (rules as code), gpt-4o-mini | **20%** (63 of 320, mine). By rule: 0 of 161 up to **40 of 42** | | no model call |
| NOD Director | 34% (shop) and 24% (airline) of its full stops hit tasks the plain agent solved at least half the time | invented tool content 2.4 to 0.6% | checks a minority of turns; its state-keeper runs every turn |
| DynaGuard-8B (small guard model) | not counted, but task success fell by up to 32 points | | 1 small call per check |

**Two warnings about these numbers.** (a) A "false alarm" must be read by a person. In a test with planted errors, none of 25 reviewed "false alarms" was truly false; 22 pointed to another real error ([2607.10626](https://arxiv.org/abs/2607.10626), Jul 2026, GPT-5.4, Grok 4.3, Gemini 3.5 Flash, 300 records [part]). (b) RAGTruth answers come from older models, and the GPT-4-turbo judge is old. Newer judges rank answers better, but I found no clean false-alarm rate for them.

## 3. F2: checkers on the text (closest to our desks)

| Design, owner, date | How it works | Tested on, against what | Result | IF / SA / HO | Code; what is open |
|---|---|---|---|---|---|
| **DoorDash courier support** (F+B). DoorDash on its own bot, 17 Sep 2024. [ZenML summary](https://www.zenml.io/llmops-database/rag-based-dasher-support-automation-with-llm-guardrails-and-quality-monitoring) [summary only; [original](https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/) would not open] | A cheap text-similarity test against the help articles runs first. Only if it raises a flag does a model check grounding, fit and policy; a failed answer is retried or goes to a person. | Own live traffic; no sample or method given | Claims -90% invented facts, -99% severe rule breaches | claimed / no / used, not measured | Closed. No wrongly-blocked rate. A first, heavier checker was dropped as too slow and costly |
| **GOV.UK Chat** (F+B). UK government, not sold. [Decision record Jul 2024](https://docs.publishing.service.gov.uk/repos/govuk-chat/adr/0003-output-guardrails.html), [blog Mar 2026](https://insidegovuk.blog.gov.uk/2026/03/16/5-things-we-learned-testing-gov-uk-chat-an-ai-assistant-for-government) [record full, blog part] | After the answer is written, one more model call tests it against a list of rules. One combined call was chosen over one call per rule because of speed and cost. | Pilots: over 10,000 users, 26,000 questions | Accuracy 76% to 90% over all changes, not due to the checker alone | accuracy yes / "reliability" named, no number / no | The record names wrongly blocked answers as the key risk; no rate published. Showing text while it is written would need a redesign of the checker |
| **RAGHalu** (F). LivePerson and others, sells it, EMNLP 2024 industry. [Paper](https://aclanthology.org/2024.emnlp-industry.2) [part] | Small model 1 asks "is this a claim that can be checked?". Small model 2 asks "is it supported?". | Service talks of four brands, incl. a bank and a credit union; against a GPT-3.5 prompt | F1 (balance of misses and false alarms) 0.93 against 0.75; full chain 0.85 against 0.60 | yes / no / no | Code not seen. No blocked rate or delay |
| **T-Tech self-critique** (F, self-check). Own agent, [2611.34341](https://arxiv.org/abs/2611.34341), 25 Nov 2026 [part] | The agent drafts, checks its own draft and rewrites it, in one design. | 500 held-out chats, judge GPT-5.5; against the same agent without it | Flagged answers 17.5 to 15.8%; right intent 86.0 to 82.9%. Extra training did better: 8.6% | yes / no / share answered 71.7 to 70.9% | Closed. Self-check is weak |
| **LinkedIn support** (B+F mix). Own system, [2608.10224](https://arxiv.org/abs/2608.10224), 10 Aug 2026 [part] | Look-up, planning, answer rules and checks in one system, with a route to the right team. | 100 replayed chats, GPT-4o-mini, judge GPT-4.1 | Unsupported claims below 0.1%, against 5.3% plain look-up, 4.8% and 6.2% agents | yes / no / routing accuracy 38.2 to 68.8% live | Closed. Many changes at once, so the checker's share is unknown |
| **Cleanlab trust score** (F+I). Sells it, [blog](https://cleanlab.ai/blog/tau-bench/) 3 Dec 2025 [part] | A small model scores every message. A low score sends the case to a person. | tau2-bench, GPT-5 | "Up to 50%" fewer failures among cases *not* handed over | no / no / yes, only in charts | Vendor claim. The share handed over must be read next to it |
| **LettuceDetect** (F part). KR Labs, [2502.17125](https://arxiv.org/abs/2502.17125), Feb 2025 [part] | A small trained model marks unsupported words by comparing answer and source. | RAGTruth, 2,700 answers | See section 2 | yes / no / no | Open, MIT (checked). Not tested on service talks |
| **HaluGate** (F). vLLM Semantic Router team, [blog](https://vllm.ai/blog/2025-12-14-halugate) 14 Dec 2025 [part] | A quick test decides if the question needs facts. Only then do two more small models check the answer. | Own tests | First step 96.4% right in about 12 ms; middle step F1 59% | yes / no / no | Open project, licence not checked. Self-reported |
| **HALO** (F). FlowX.AI, sells it, [2607.17883](https://arxiv.org/abs/2607.17883), Jul 2026 [part] | Program checks compare names and numbers with the source; weak answers are held back. | RAGTruth 2,700 | Holding back the weakest half raises clean answers from 65.1 to 76.0%; plain word matching gives 75.0%. Works on record fields (F1 0.776), poorly on free question answering (0.338) | yes / no / holding back | "Zero hallucination" is only the title. Useful: program checks fit fields, not prose |
| **Underwriting critic** (F). [2602.13213](https://arxiv.org/abs/2602.13213), 2026 [part] | A second agent attacks the first agent's conclusion before a person decides. | 500 expert-checked insurance cases, Claude Sonnet 4.5; against the same agent without critic | Invented facts 11.3 to 3.8%; accuracy 92 to 96% | yes / no / person decides | Not a front desk. Clearest report of gain and false alarms together |

## 4. F1: checkers on actions (overlaps with family J)

| Design, owner, date | How it works | Tested on, against what | Result | IF / SA / HO | Code; what is open |
|---|---|---|---|---|---|
| **PolicyGuard**. KAIST and DeepAuto.ai, [2606.29225](https://arxiv.org/abs/2606.29225) v2, 9 Nov 2026 [part] | Before each data-changing action a second model reads the whole talk and a checklist. It passes the action, or blocks it and says what is missing. | tau2 airline 50 x 4, plus shop and telecom (114 each); against plain agent and ToolGuard | Right in 4 of 4 tries: GPT-5.4 46 to 58%, Sonnet 4.6 72 to 78, Gemini 2.5 Pro 48 to 60. Shop and telecom only about +1. The gain sits in refusals (13 won, 0 lost); on tasks that need an action 7 won, 5 lost (p = 0.56) | no / 4-of-4 only / no | "Will release" code. It rejected "Yes, I confirm ... Please go ahead" because it was not a plain "yes" |
| **NOD** (E+F). [2605.12240](https://arxiv.org/abs/2605.12240) v1, 12 May 2026 [part] | Navigator keeps a written state of the case, Operator talks, Director reviews only critical actions. | tau2 shop and airline, 3 tries, six small models | Shop: Qwen3-30B 45.3 to 64.3, GPT-OSS-20B 38.0 to 61.7. With GPT-5.1 in all roles: 60.8 to 69.3 shop, 52.0 to 54.0 airline. Self-reflection: 40.7 to 36.1 (Qwen3-14B, shop) | tool content 2.4 to 0.6% shop, 0.8 to 0.2% airline / no / no | No code link seen. A stricter Director made actions cleaner and success lower |
| **ToolGuard** (J). IBM Research, [2507.16459](https://arxiv.org/abs/2507.16459), Jul 2025 [part] | A model turns the written policy into program rules once. The rules then guard each tool. | Independent rerun in the PolicyGuard paper | GPT-5.4 46 to 52, Sonnet 4.6 **72 to 58**, Gemini 48 to 44 | no / 4-of-4 / no | Steadier but not better: Sonnet 1-try success fell 81.5 to 58.5 |
| **Four-gate suite** (J). [2607.07405](https://arxiv.org/abs/2607.07405) v2, 11 Jul 2026 [part] | Four hand-made program rules stop an action until its condition is met. | tau2 airline, 50 tasks x 5 and more | gpt-4o-mini 29.6 to 42.0% (p = 0.0012), repeated 30.8 to 43.1; gpt-5.2 61.2 to 71.6. Shop with tools that already guard themselves: 62.5 to 57.8 | no / no / no | One bad rule can be wrong 95% of the time: count alarms per rule |
| **Symbolic guardrails** (J). CMU, [2604.15579](https://arxiv.org/abs/2604.15579) v2, Jul 2026 [part] | Rules that can be stated exactly are enforced by program. | tau2 airline 50; CAR-bench | Rule breaches 52 to 0% (GPT-4o), 20 to 0% (GPT-5); success change not clear (p = 0.18 and 1.0) | no / no / no | Open, Apache 2.0 (checked) |
| **SteerGen** (J). U Illinois, [2612.39241](https://arxiv.org/abs/2612.39241), 23 Dec 2026 [part] | Program rules, and a blocked agent gets advice on what to do next. | tau2 airline, telecom; newest models | GPT-5.6 Sol telecom 63.2 to 83.3; GPT-6 Sol airline 76 to 82, telecom 94.7 to 94.7. Advice beat a bare "no" in 26 of 30 pairs (+4.8 points) | no / no / no | Repository named, licence not found |
| **DynaGuard-8B**. U Maryland and Capital One, [2509.02563](https://arxiv.org/abs/2509.02563) v3, Oct 2025 [part] | A small model reads the rules and judges each turn. | Rerun by SteerGen's authors | Telecom: GPT-6 Sol **94.7 to 62.3**, GPT-5.6 Sol 63.2 to 43.0. It helped a weak model (Qwen3-8B airline 32 to 50) | no / no / no | Open, MIT (checked) |
| **LeanGuard**. Case Western, UT Austin, [2611.02332](https://arxiv.org/abs/2611.02332), 2 Nov 2026 [part] | A formal rule check before each action. | tau2, 278 tasks, Qwen 0.8B to 27B | Flagged talks 9.7 to 5.6%, success 72.7 to 68.9% (p = 0.007) | no / no / no | Safety paid for with success |
| **Verifier Tax**. [2603.19328](https://arxiv.org/abs/2603.19328), 18 Mar 2026 [part] | Planner plus verifier. | tau-bench, two small models | Stops up to 94% of bad actions; success flat (22.7 to 23.3; 28.7 to 25.3) | no / no / no | 1.6 to 2.2 times the calls, 2.0 to 2.8 times the text volume |
| **SABER**. Amazon, [2512.07850](https://arxiv.org/abs/2512.07850), Dec 2025 [part] | Before a data change the rules are repeated to the agent and the user confirms. | tau-bench, 3 tries | GPT-5 airline 45.3 to 62.6, shop 77.1 to 76.5; Claude Sonnet 4 51.3 to 56.0, 73.3 to 78.3 | no / no / no | Gain depends on the desk |
| **tool-mentor**. "pickle", [entry on the tau2 list](https://github.com/pickle-com/tau2-bench/tree/tool-mentor-v1.0), 7 Jul 2026 [entry only] | A second model reviews data changes **and hand-overs** of a voice agent. | tau2, 1 try | Shop 76.3, airline 70.0, telecom 78.1 | no / no / checks it, no separate number | Open, MIT (checked). Not comparable with the plain entry (62.3, 66.0, 73.7): other simulated customer and sound settings |

## 5. E: several agents against one (A)

| Study, owner, date | Set-up | Tested on | Result | IF / SA / HO | Code; what is open |
|---|---|---|---|---|---|
| **"Does multi-agent collaboration pay when agents serve users?"** U Penn, [2610.27655](https://arxiv.org/abs/2610.27655), 20 Oct 2026, plan registered beforehand [part] **Best evidence** | Leader + database agent + policy adviser, against one agent with the same model | tau2 airline, shop, telecom; 50 tasks x 3; six models; about 7,950 talks | **Team worse in 12 of 13 cells, one tie; mean -28 points** (95% range -44 to -12). Example gemini-3-flash shop 80.0 to 25.3. Wrong data changes not reduced. Cost 1.4 to 3.1 times | forbidden offers 6.5% one agent, 5.1% team, level once omissions count / no / no | Open, MIT (checked). The gap is partly a budget effect: without a limit the team draws level at 5.5 times the text volume. The leader could not see the tool descriptions |
| **Architecture trade-offs**. Amazon, [2611.12953](https://arxiv.org/abs/2611.12953), 7 Nov 2026 [part] | One agent, skill files, two leader-and-helper builds, swarms | 13 company procedures, 2,124 tasks per design, Claude Opus 4.8 | Mean: one agent 67.4; weak leader build 58.2; good leader build **75.6** (only clear gain, p = 0.007; 4.7 times text, 3.1 times time). Customer service: one agent 88, leader builds 74 and 90, swarms 94 (3.9 times slower) | no / no / one swarm handed over 55 of 200 cases needlessly in one procedure | "Implementation quality outweighs" the choice. Helpers that see only a slice fail |
| **LangChain**. Sells it, [blog](https://blog.langchain.com/benchmarking-multi-agent-architectures/), 10 Jun 2025 [full] | One agent, supervisor, swarm | tau-bench shop, first 100 tasks, gpt-4o, with unrelated extra desks added | One agent slightly better with one extra desk, falls sharply from two. Swarm a little above supervisor. Supervisor loses by retelling; repairing that gave nearly +50% | no / no / no | Exact values only in charts. No task needed two specialists |
| **MARCO** (E+F). Amazon, [2410.21784](https://arxiv.org/abs/2410.21784), 29 Oct 2024 [part] | Intent sorter, then task agents with written steps and program checks | 221 and 350 talks, Claude 3 Sonnet, 5 runs | With checks: team 94.5 and 92.7, one agent 82.7 and 88.4. **Without checks the team is worse**: 66.3 and 60.9 against 70.6 and 80.1 | format and tool errors, not text / 5 runs / no | Checks bring +28 and +32 points for about +1.2 to 1.5 s. The checks, not the team, carry the result |
| **AWS Bedrock teams**. Sells it, [2412.05449](https://arxiv.org/abs/2412.05449), 6 Dec 2024 [part] | Supervisor or router with specialists | Hand-made travel, mortgage, software cases | Team 90% with Sonnet 3.5; one agent 60 and 80%. Router right 90 to 92% | no / no / no | Router adds 600 to 800 ms; mortgage answer 24.4 s for the team, 9.1 s for one |
| **DARD**. [2411.00427](https://arxiv.org/abs/2411.00427), Nov 2024 [part] | One specialist per topic | MultiWOZ | Weak model: 44.5 to 70.7. Stronger Mistral-7B: 63.6 to 61.2 | no / no / no | Specialists help weak models only |
| **Qiscus**. Sells it, [company blog](https://qiscus.com/en/blog/single-agent-vs-multi-agent-ai/) 24 Aug 2026 [blog only] | Team decides when to hand over | 100 real talks, three expert labels | Hand-over decision F1: teams 0.63 and 0.62, one agent 0.54 and 0.33. Best ranking score: one GPT-4.1 agent, 0.70 | no / no / **yes** | Only team study here that measures hand-over. All scores are low |
| **Hand-off formats**. [2612.04274](https://arxiv.org/abs/2612.04274), 2 Dec 2026 [abstract, intro] | How agents pass work on | Over 8,000 runs, nine models | No format helped. One agent reading everything was cheapest and never beaten on both quality and cost | no / no / no | Not customer talk |
| **Router at scale**. Superhuman (own product), [2606.17519](https://arxiv.org/abs/2606.17519), 16 Jun 2026 [part] | Pick one of 10 to 110 agents | 1,435 real requests | Finding the right one falls 16 to 23 points as the list grows; a search-made short list wins back 10 to 11 | no / no / no | Router error is an error source of its own. Five desks are far below this size |
| **Nubank** (A). Own bank, [2606.08867](https://arxiv.org/abs/2606.08867), KDD 2026 [part] | **Separate single agents** per product, with required compliance checks | Live tests, five agents | Card delivery +37 points satisfaction, +29 points self-service against earlier versions | grounded answers are a grading rule, no rate / no / self-service share | A big bank runs one agent per topic, not a team in one talk |

**Short pointers.** MAST ([2503.13657](https://arxiv.org/abs/2503.13657) v3): 7 open team systems failed on 41 to 86.7% of tasks (code, maths, general; not service); causes: design 44.2%, agents misunderstanding each other 32.3%, checking 23.5%. MASEval and Exgentic: notes 01 and 02; they compare toolkits, not these designs. BenchAgent ([2606.05670](https://arxiv.org/abs/2606.05670)): five of six teams below one agent (GPT-4.1, not service). Summaries passed between agents keep the facts but lose the rules attached to them ([2608.29028](https://arxiv.org/abs/2608.29028) [abstract]). ShopEase ([2609.13856](https://arxiv.org/abs/2609.13856)): its router never recognised an "unknown" request, 0 of 205. Agent-as-a-Tool ([2612.08227](https://arxiv.org/abs/2612.08227)): no gain from the wrapping itself. tau2 list entries Cortex 0.1, ButtonAgent, Pine Voice: self-described, no clean comparison. Sierra, Gladly, Richpanel: descriptions, no error rates.

## 6. What the evidence says about each family

**F, checkers.** Useful, not free. They help weak agents most. Four findings repeat:
- *Separate beats self.* PolicyGuard: self-check +4 points, separate checker +12 (GPT-5.4). NOD: self-reflection down in the shop, small gains in the airline. T-Tech: 1.7 points fewer flagged answers. Penn: an internal plan-and-check step made no clear difference.
- *Advice beats a bare "no"* (SteerGen; LeanGuard points the same way).
- *A small guard can hurt a strong agent* (DynaGuard with GPT-6 Sol).
- *Checkers make agents steadier over repeats.* PolicyGuard: the 4-of-4 score as a share of the 1-try score rose from 0.72 to 0.82, 0.88 to 0.92, 0.69 to 0.86. ToolGuard was steadier too, but often steadily wrong. **I found nobody who tested reworded questions.**

**E, teams.** For one customer in one conversation, no reliable gain. Costs rise in every study that counts them, except MARCO. Teams earn their place when the instructions or tools are too many for one agent, or when the model is weak. They fail when each helper sees only a slice of the rules, or when a middleman retells the answer.

**A, one agent.** A strong baseline, not a straw man. Any other design should have to beat it at the same budget.

## 7. Results that contradict each other

| Clash | Likely reason |
|---|---|
| MARCO, AWS, LangChain: teams win. Penn, Amazon 2026, hand-off study: they do not | The first three are sellers or builders, with 2024 to mid-2025 models and longer or more crowded prompts. The later ones use newer models and count the budget |
| "Teams help while one agent is below about 45%" ([2512.08296](https://arxiv.org/abs/2512.08296) [abstract]). Penn: not in service talks | Different tasks. Talking to a customer cannot be split into parallel parts |
| ToolGuard +6 with GPT-5.4, -14 with Sonnet 4.6 | Rigid rules fit one agent's habits and not another's. Test every checker with more than one model |
| PolicyGuard +12 in the airline, about +1 in shop and telecom | The airline set has many "must refuse" cases. The mix of questions decides the result |
| "-90% invented facts" (DoorDash) against 1.7 points (T-Tech) | DoorDash gives no method and changed several things. T-Tech is a self-check with a stated sample |

## 8. What to test on the five desks

**Pick: one agent plus a separate text checker before sending (F2).** It is what companies say they run, I found no full public account of its price, and it touches all three of our measures. **Skip a team arm** in the main test: each desk has one handbook and few tools, so theory and evidence both predict no gain. If the paper needs one E row, run one small arm: a router in front of the five desks, scored on wrong-desk errors and "none of these".

**Arms (same answering model, same handbook, same look-up tool):**
1. One agent, no checker (baseline A or B).
2. The same, with a self-check in the same prompt style and the same call budget.
3. The same, with a separate checker. It sees the question, the draft, the full handbook and the look-up results. It lists each claim as supported or not. Output: *send*, *rewrite once with the named problem*, or *hand to a person*.
4. A program check only: every number, date, price and name in the draft must appear in the handbook or list. Almost free, and HALO suggests it fits fields, not prose.

**Fair rules.** Save the first draft in arms 2 to 4, so the same draft is scored before and after. Judge with another model than the checker, plus a person. Let a person read *every* blocked good answer (section 2, warning a). Use at least two answering models, one strong and one cheap.

**Report per desk:** errors before and after; good answers blocked, spoiled by the rewrite, or handed over without need, per 100 good answers; errors missed; same answer across rewordings, before and after; extra calls, seconds, cost.

**Size (mine).** 30 questions x 3 wordings x 5 desks = 450 answers per arm. A true 8% false-block rate would show as about 6 to 11%; the real range is wider because wordings of one question are not independent. Real errors will be few (about 22 at a 5% error rate), too few to measure the catch rate. So add a second small set: about 150 good answers with one planted error each (wrong number, missing condition, wrong date, rule of another desk). If 120 are caught, the range is 73 to 86%. Report planted and natural errors apart.

**What I expect, to be written down before the run:** fewer invented facts, 5 to 15% of good answers touched, one more call per answer, no big change in the same-answer measure. This is a guess, not a finding.

## 9. Changes I suggest to the map

- Split F: **F1 checks actions, F2 checks the text**, and mark **self-check** as its own sub-type.
- Program rules (ToolGuard, four gates, symbolic, SteerGen) belong in J; show the overlap with F1.
- A trust score that leads to a person (Cleanlab) is F+I.
- Split E: **router** (one hand-off, the specialist then owns the talk), **supervisor** (a middleman retells), **background helper** (one voice to the customer). They behave differently.
- Add a column "price of safety": good answers blocked and needless hand-overs. Most published designs would show "not reported".
- Note for business readers: a checker that must see the whole answer conflicts with showing text while it is written (GOV.UK Chat says this openly).

## Not checked

- DoorDash's own page (blocked; read through a ZenML summary and search extracts). The Qiscus conference paper (blog only). A Stanford review of agent checkers (access refused).
- Chart-only values: LangChain, Cleanlab (including its hand-over share).
- PolicyGuard's code is not out as far as I read; I did not search for it elsewhere. No code was run.
- Licences, except those marked "checked". Sierra, Gladly and Richpanel pages were seen only as descriptions or search extracts.
- DynaGuard's own false-alarm figure (0.139 in an appendix table): I did not confirm which model and data it belongs to, so it is not used above.
- Most papers were read in part. Kim et al., the summary-loss paper and the hand-off study: abstract or introduction only. MASEval and Exgentic: from notes 01 and 02.
- Near-Miss (IBM, 2603.29665), EntCollabBench (2605.08761), an OpenAI cookbook page on support agents: found, not read in depth.
- The T-Tech false-alarm count is rebuilt from published precision, recall and totals. It reproduces their agreement value (0.378), but the paper does not print it.
- No newer judge model with a published false-alarm rate on service text was found. That may exist inside companies.

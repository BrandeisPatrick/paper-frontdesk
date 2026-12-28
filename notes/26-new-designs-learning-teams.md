# Newest designs: teams, learning, look-up, trained models (helper's report, 28 Dec 2026, unchecked by me)

**Main finding.** None of these is proven for your purpose. Most results come from τ²-bench, which scores right actions by tool-using agents, not true statements. No paper here tested reworded questions, and handover is hardly measured. An 8–12 page handbook also fits whole in the prompt, so look-up designs have little room to win. Unless I say otherwise, numbers are the makers' own.

**1. GEPA** ([paper](https://arxiv.org/abs/2507.19457), ICLR 2026 oral; Berkeley, Stanford, Databricks and others)
- **New:** a model reads failures and rewrites the prompt, keeping what scores better. Design: learns from past conversations.
- **Result:** Qwen3-8B averaged 45.2→54.9 over six tests, none in customer service.
- **Others' tests are mixed:** τ² average 56.5→57.8, but Qwen3-32B 23.3→22.9 ([ARISE](https://arxiv.org/abs/2611.23588)). Retail 32.5→39.2, telecom 19.2→17.5 ([Microsoft](https://arxiv.org/abs/2609.26261)).
- **Per company:** practice questions plus a scoring rule. That rule could punish false facts (my idea, untested).
- **Code:** [MIT](https://github.com/gepa-ai/gepa), last commit 9 Dec 2026, a full library. Pass `api_base` (`src/gepa/lm.py:67-69`). About half a day.
- **Verdict:** promising. Proven in general, not for service desks.

**2. ARISE** ([paper](https://arxiv.org/abs/2611.23588), 17 Nov 2026; Amazon; not peer reviewed)
- **New:** turns failures into "when X, do Y" rules, kept only if accuracy on held-back tasks rises. Same design as GEPA.
- **Result:** five models, three training runs. SOP-Bench (11 business areas) 76.5→87.4; τ² 56.5→62.3 (four tries). Qwen3-32B writing its own rules: 65.9→78.4 and 23.3→27.2.
- **Weak spots:** almost nothing on retail (48.1→48.5). 32% of runs accepted no rule.
- **Per company:** 30–74 practice tasks on τ², with known right answers.
- **Code:** none found, but the prompts are printed. Rebuildable in a day.
- **Verdict:** promising; unconfirmed.

**3. Corpus2Skill** ([paper](https://arxiv.org/abs/2604.14572), [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.172/); Magellan Technology Research Institute)
- **New:** turns documents into a folder tree the agent browses. Design: better look-up.
- **Result:** WixQA (200 real support questions, Claude Sonnet 4.6, three runs): factuality 0.767, against 0.705 for the next best.
- **Worse:** 4.5% of answers had made-up content, against 0–0.5% for simple one-shot look-up. With the smaller Haiku 4.5 it was 18%. Cost per question was 13–22 times higher. Across 11 datasets: 5 wins, 3 ties, 3 losses.
- **Per company:** only documents.
- **Code:** [MIT](https://github.com/dukesun99/Corpus2Skill), 6 Sep 2026, a first release. Answering is tied to Anthropic's service (`corpus2skill/serve.py:378, 434`), so that part needs rewriting.
- **Follow-up:** [Knowledge-as-Skill](https://arxiv.org/abs/2609.25991) (one author, one run) reports 0.889, also with 4.5% made-up content. Its author says the comparison is not controlled. Its three plain file tools are easier to copy. The [MIT repository](https://github.com/wjx-git/knowledge-as-skill) holds the converter, not the experiment.
- **Verdict:** promising for large document sets, doubtful for a short handbook.

**4. AgenticRAG** ([paper](https://arxiv.org/abs/2605.05538), 7 May 2026; Microsoft, sells Copilot Studio; not peer reviewed)
- **New:** the model searches, finds and opens documents repeatedly. Design: better look-up.
- **Result:** WixQA factuality 0.96 against 0.85 (GPT-5-mini, 200 questions). I saw no repeat count and no separate made-up-content rate. It used 2.6 times the tokens on another test.
- **Caution:** its simple baseline scores 0.85 where Corpus2Skill's scores 0.537, so WixQA scores do not compare across papers.
- **Code:** none found. The loop is printed, the instructions only in outline. Rebuildable in a day.
- **Verdict:** promising; unconfirmed.

**5. NOD** ([paper](https://arxiv.org/abs/2605.12240), [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1725/); Shanghai Jiao Tong University)
- **New:** one agent tracks the facts, one talks, one checks risky actions before they run. Design: team.
- **Result:** τ² retail, Qwen3-32B, three tries: 42.6→52.9 all local, 58.8 with GPT-5.1 as checker. Retail rule violations 20.6→9.2.
- **Worse:** Ministral-14B with a local checker fell 41.5→33.9.
- **Limits:** two industries. It checks actions, not statements, so on a question-only desk the checker never fires. You would have to change it to check answers, and say so.
- **Code:** none found; prompts printed. Rebuildable in a day.
- **Evidence against teams:** a [pre-registered study](https://arxiv.org/abs/2610.27655) of about 7,950 conversations found a different team design worse in 12 of 13 comparisons, by 28 points on average. Its planner never saw the tool descriptions.
- **Verdict:** promising, against the general trend.

**6. ACE** ([paper](https://arxiv.org/abs/2510.04618), ICLR 2026; Stanford, Berkeley, and SambaNova, which sells AI computing)
- **New:** a growing playbook, edited in small steps. Design: learns from past conversations.
- **Result:** AppWorld (not customer service), DeepSeek-V3.1: 42.4→57.2 without labels.
- **Others' test:** on τ² with GPT-5.5, plain 74.4, ACE 71.2, and 77.6 with ten expert-graded examples ([Microsoft](https://arxiv.org/abs/2609.33717); small samples).
- **Weak spot:** the authors say a weak model can write "noisy or even harmful" notes.
- **Code:** [Apache-2.0](https://github.com/ace-agent/ace), 24 Aug 2026. Change the fixed address at `utils.py:30`. About a day.
- **Verdict:** promising.

**7. PandaProbe Reflect** ([paper](https://arxiv.org/abs/2612.05227), 3 Dec 2026; Chirpz AI, sells the platform; not peer reviewed)
- **New:** the agent proposes changes to its own rules but cannot approve them. Design: learns from past conversations.
- **Result:** four open models, four tries, one seed. Solved-every-time rose in 16 of 16 comparisons, yet first-try success fell in 5. Kimi K2.5 retail: 7.9→21.1% every time, first try 47→45 of 114. Cost 2.8 times, time about 7 times.
- **Code:** [platform AGPL-3.0](https://github.com/chirpz-ai/pandaprobe), 23 Dec 2026; [toolkit MIT](https://github.com/chirpz-ai/pandaprobe-sdk), 10 Dec 2026. Your agent keeps its own model address, but you must also run the platform. Heavy for single questions.
- **Verdict:** promising but thin.

**8. Spark** ([paper](https://arxiv.org/abs/2607.22157), 24 Jul 2026; The Memory Company, sells it; not peer reviewed)
- **New:** writes a "when–then" note after each conversation. Design: memory.
- **Result:** τ-Banking 1.0.1, 97 tasks, four tries. Mistral Large 6.4→10.3% (told only right or wrong), 17.0% with corrections; Claude Sonnet 5 24.8→39.7%. The same tasks were repeated. Mistral's solved-every-time rate stayed at 3.1%.
- **Code:** [test code MIT](https://github.com/memcoai/spark-continual-learning-paper-data), 23 Jul 2026, but the memory server is "available on request".
- **Verdict:** only a promise for you.

**9. Apriel Agent Preview** ([paper](https://arxiv.org/abs/2612.25636), 15 Dec 2026; ServiceNow, sells service-desk software; not peer reviewed)
- **New:** ready-made [open weights, MIT](https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview), 26B, trained partly on support cases that need clarifying or passing on.
- **Result:** three runs, against its base Gemma: τ³-Banking 15.1→40.6, own support test 58.4→80.9.
- **Not better everywhere:** untuned Qwen 3.8 27B scores 51.9 on banking (74.9 on the support test). Knowing when not to answer did not improve (73.5→73.3).
- **Verdict:** promising. Using it changes the model, so treat it as a side test.

**Left out:** [Recuris](https://arxiv.org/abs/2608.24876) (Apache-2.0; Qwen3.6-27B retail 62.8→71.2). Nearly all its gain comes from tracking tool actions, which single questions do not have.

**Worth citing:** [T-Tech's trained agent](https://arxiv.org/abs/2611.34341) is one of the few that measures both things you care about: answers flagged as made up 13.6→8.6%, and chats closed without a person 63.3→80.8%. It is one company, in-house, with no code found.

**Top 5 for your test**
1. **GEPA:** open, maintained, peer reviewed, and the easiest to connect.
2. **ARISE:** best customer-service evidence for self-written rules, including on an open 32B model.
3. **Corpus2Skill idea, using Knowledge-as-Skill's file tools:** tested on real support questions, but watch false facts.
4. **NOD, changed to check answers:** best peer-reviewed team design I found.
5. **ACE:** open and peer reviewed, but the same family as 1 and 2, so drop it first if you want variety.

**Fairness warning:** 1, 2 and 5 need practice questions with known answers. Keep these apart from the test questions, and give the plain prompt the same material.

**Not checked**
- I ran no code. Work estimates come from reading it.
- I read main results and methods, not every appendix; for GEPA, ACE and Apriel only the key sections.
- The NAACL, KDD and SIGIR 2026 paper lists would not open; I used web search there.
- "None found" for code means no link in the paper.
- PandaProbe's own judge with a self-hosted address: no setting seen.

PDFs and code copies: a scratch folder and a scratch folder
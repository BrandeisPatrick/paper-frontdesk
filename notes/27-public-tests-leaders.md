# Who leads the public tests of service agents (helper's report, 28 Dec 2026, unchecked by me)

**Short answer.** Bare models, not designs, fill the public boards. The one design that tops a board (Cortex) is closed. In papers, the best-supported design is a fixed-code check before every action that changes data. With a 27B model, reported effects on tau2 success run from about -6.5 to +8 points, so the plain prompt is a serious rival.

"Success" = tasks solved per try; "all-four" = solved in all four tries. Numbers are the authors' own claims unless I name an outside check.

## 1. Leaderboards

Tau family ([source files](https://github.com/sierra-research/tau2-bench/tree/main/web/leaderboard/public/submissions); the live site's index is identical). "Custom" often only means another simulated customer. Real designs:

- **[Cortex 0.1](https://principledmachines.com/research/tau3-banking/)** (Principled Machines, 20 Oct 2026, v1.0.1, banking): 73.2%, one try, re-run by Sierra. Best bare model there: Qwen 3.8 Max, 55.2%. Closed; its language model is undisclosed, so design and model cannot be separated.
- **ButtonAgent** (Distyl, 25 Mar 2026, GPT-5.4, v0.2.1-dev, banking): 31.2%. No code link; not comparable with v1.0.1.
- **[ToolOrchestra](https://github.com/NVlabs/ToolOrchestra)** (NVIDIA, Dec 2025, v0.1.3): retail 84.2, airline 56.0, telecom 88.6. A trained model that picks other models. Apache-2.0, last commit 25 Mar 2026.
- **[Tool-mentor](https://github.com/pickle-com/tau2-bench/tree/tool-mentor-v1.0)** (Pickle, 7 Jul 2026, voice v1.0.0): Grok voice plus a second model checking tool calls; retail 76.3, airline 70.0, telecom 78.1; one try. MIT.

The 2.0 board holds only voice entries. Other boards rank models in one fixed loop, not designs: [EnterpriseOps-Gym](https://artificialanalysis.ai/articles/announcing-enterpriseops-gym-aa) (ServiceNow's test), [adherence-bench](https://decagon.ai/blog/how-we-built-adherence-bench) (Decagon), [CRMArena-Pro](https://arxiv.org/abs/2505.18878) (Salesforce). [JourneyBench](https://arxiv.org/abs/2601.00596) is a paper; I found no board. I found no IBM service board and no standard board for handing over to a person.

## 2. Top 5 general designs, by strength of evidence

**1. Fixed-code check before each write, with an explained refusal.** Several independent teams, and the only outside run of authors' code I found.
- [LedgerAgent](https://arxiv.org/abs/2606.20529), Qwen3.5-27B, four tries: airline 70.5→78.0 (all-four 52→62), retail 63.4→68.2 (28→37). No code found.
- Outside check: LedgerAgent's authors ran two other teams' code with Qwen3-8B. Airline all-four rose 14→28 for both. In retail, one gave no gain in success; the other (ToolGuard) generated checks that blocked every write.
- [NOMOS](https://arxiv.org/abs/2610.11030), Gemma 4 26B, five tries: forbidden airline writes 66%→3%; retail success no better.
- Against: [LeanGuard](https://arxiv.org/abs/2611.02332), Qwen3.8-27B, one try: 77.7→75.9, or 71.2 with feedback.
- Code: [IBM ToolGuard](https://github.com/AgentToolkit/toolguard) (Apache-2.0, 16 Aug 2026, own model address possible); [LeanGuard](https://github.com/DebarghaG/LeanGuard) (MIT, 15 Nov 2026); [SteerGen](https://github.com/uiuc-focal-lab/steergen) (24 Dec 2026, no licence file).
- Per company: 9–24 rules per domain in LedgerAgent.

**2. Learned skill memory.** Tested at your model size, with open code.
- [Recuris](https://arxiv.org/abs/2608.24876), Qwen3.6-27B, four tries: retail 62.8→71.2, airline 79.0→80.0. Without the learned memory, the harness adds nothing.
- [Code](https://github.com/Gen-Verse/Recuris): Apache-2.0, 30 Aug 2026, works with a vLLM address.
- Per company: graded example tasks to learn from. Not confirmed by others.

**3. Code-run flow graph showing only the current step's rules.** Largest gains, but contradicted.
- [STAGE](https://arxiv.org/abs/2608.22538) (BMO), Gemma 4 26B, three tries: telecom 47.5→91.7, retail 78.3→80.8, apparently on 40-task subsets (my inference). No code; one graph per procedure.
- Against: a [Singapore study](https://arxiv.org/abs/2606.06923) found a state machine significantly worse on four of five models when documents were supplied. [Compile, Then Page](https://arxiv.org/abs/2607.11346) found step-wise display helps strong models, harms weak ones, and has no clear overall effect on Qwen3.6-27B. Rewriting the policy as pseudo-code in the prompt gave that model 79.2→86.4 on bank tasks (not significant).

**4. Second model as guide or checker.** Good with strong models, weak with a local checker.
- [PolicyGuide](https://arxiv.org/abs/2608.19861), GPT-5.4, four tries: mean all-four 0.42→0.62, about $0.40 per conversation. No code found.
- NOMOS's authors rebuilt its predecessor, [PolicyGuard](https://arxiv.org/abs/2606.29225): equal to the code check on airline, but clearly behind when the checker was a local model.

**5. Small decision model beside the main one.** Tested on open 26–35B models, but thin evidence.
- [Jev harness](https://github.com/vamshibobby/jev-tau2-harness), Gemma 4 26B, four tries: airline all-four 0.22→0.42; Qwen3.6-35B gained nothing (one try). MIT, 24 Nov 2026.
- One author, airline only, needs a hosted model, so not fully self-hosted.

Left out:
- **Teams of agents:** worse than one agent in [12 of 13 settings](https://arxiv.org/abs/2610.27655), under a token budget.
- **[fastWorkflow](https://github.com/radiantlogicinc/fastworkflow):** a maker's claim without a same-model plain-prompt baseline.
- **[interwhen](https://arxiv.org/abs/2602.11202):** its headline 32→87 has no customer in the talk and uses checks drawn from each task's prompt. Policy checks alone, with a customer: 24.6→41.2.
- **[ABCAgent](https://arxiv.org/abs/2610.04824)** (policy as program): telecom all-four 47→72, airline no clear difference; no code.

## 3. Do designs matter with strong models?

Less, but not never.
- **Gains vanish** where the model already obeys: [SteerGen](https://arxiv.org/abs/2612.39241) lifts GPT-5.6 Sol on telecom by about 17 points (three runs), but GPT-6 Sol stays at 94.7 (one run). A check [changed nothing for Qwen3.6-35B](https://arxiv.org/abs/2609.25686), which rarely breaks policy.
- **Some claims fail outside:** [IRMA](https://arxiv.org/abs/2508.20931) claimed large gains with GPT-4o. LedgerAgent's authors ran its code with Qwen3-8B, and it fell below the plain agent on airline (28.0 or 20.5 against 37.5).
- **Some gains last:** Recuris reports Opus 5 retail 72.4→87.9.

For your 27B model (my reading): expect single-digit changes, sometimes negative. Run at least four tries, count forbidden actions separately from success, and publish the plain prompt as a full competitor. A check can make an agent much safer without solving more tasks.

## 4. What I could not check

- I ran nothing; no result here is reproduced by me.
- You asked for eight papers in full. I read four nearly in full (LedgerAgent, STAGE, PolicyGuide, [Reason Less, Verify More](https://arxiv.org/abs/2607.07405)); the others only in the parts on setup, results and limits.
- I did not read the live CRMArena or EnterpriseOps-Gym tables, or open NOMOS's Zenodo package.
- I found no neutral test of ready-made frameworks such as Parlant or LangGraph with one 27B model. Your paper would fill that gap.
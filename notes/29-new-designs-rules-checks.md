# Newest designs: rules, flows, checks before sending (helper's report, 28 Dec 2026, unchecked by me)

**Main finding.** Nearly all new work checks *actions* (bookings, refunds), not the *words* sent to the customer. On desks that only answer questions, those checks would never run. None of the ten papers measured reworded questions as a rate. Only EvidenT and HUMBR report unsupported text as a main result, and neither was tested on a customer desk. Only PolicyGuide counted wrong transfers to a person. I found no outside confirmation for any of the ten.

Scores are the share of tasks solved; "all 4" means solved in all four tries. τ²-bench is a public test with simulated customers (airline, shop, telecom). I ran nothing. Work estimates are my judgement.

**1. Parlant 4** ([code](https://github.com/emcie-co/parlant), Apache-2.0, last commit 24 Nov 2026). Maker: Emcie, which sells hosting. Papers not peer reviewed.
- New: small classifiers pick the rules for each message ([paper, 21 Oct](https://arxiv.org/abs/2610.29326)). A second model pass can block a reply before sending, including for invented facts ([docs](https://github.com/emcie-co/parlant/blob/develop/docs/review.md)).
- Results (maker's own): finds 93% of matching rules, but only 32% of those picked truly match. One airline domain, judged by a model. Older [paper](https://arxiv.org/abs/2503.03669): 90.2% against 81.5% on 87 own cases, five runs. I found no published result for the new reply check.
- Hand-over: supported, not measured.
- Per company: rules in plain text. No model training.
- Own model: through LiteLLM (`src/parlant/adapters/nlp/litellm_service.py:254`), address only by environment setting. Also needs an embedding model. About 1–2 days.
- Verdict: promising.

**2. CUGA** ([paper, May 2026](https://arxiv.org/abs/2605.20874), ACM CAIS demo; [code](https://github.com/cuga-project/cuga-agent), Apache-2.0, 27 Dec 2026). Maker: IBM. Not on your list.
- New: five kinds of short written policy, picked per question: block, step list, tool advice, human approval, fixed answer format.
- Results (IBM's own tests), GPT-OSS-120B: insurance desk, 27 tasks, 75→100%; back office, 26 tasks, 49→82%. The policies were written to fix failures on these same tasks, so expect less. A reworded question slipped past the blocker in their own demo.
- It has a handbook search and a check of each cited claim, but that check "never blocks an answer" (`src/cuga/backend/knowledge/citation_check.py`).
- Own model: `OPENAI_BASE_URL`, `src/cuga/backend/llm/models.py:1129`. No training. About a day.
- Verdict: promising; easiest fit.

**3. EvidenT** ([paper](https://aclanthology.org/2026.emnlp-industry.69/), EMNLP 2026 industry, reviewed). Maker: Bloomberg, own use. Not on your list.
- New: the model copies passages from the documents, and code checks they really occur there. Only checked passages reach the answer step.
- Results: about 500 real staff questions. Answers citing a correct source: 52→77% (Llama 8B), 73→93% (70B). Answers with invented links: 31→0% and 18→0%. That counts links, not false statements. About 2 seconds slower. Not meant for answers needing much rephrasing.
- One company, internal staff. No training. No code found, but prompts are printed: rebuild in a day.
- Verdict: promising; closest to "false facts".

**4. PolicyGuide** ([paper, Aug 2026](https://arxiv.org/abs/2608.19861), [NeurIPS workshop](https://neurips.cc/virtual/2026/172959)). Makers: KAIST, DeepAuto.ai.
- New: the policy becomes a step map. After each message a second model finds the place and tells the agent the next step.
- Results: τ²-bench, GPT-5.4, all 4: airline 46→62%, telecom 19→61%, shop 60→61% (no real gain). Giving the map only as prompt text made the shop worse (58→35%). 5.5–5.8 times slower.
- Hand-over: 10 of 18 telecom failures were needless transfers.
- No open model tested. No code found; main prompts printed: 1–2 days.
- Verdict: promising.

**5. STAGE** ([paper, Aug 2026](https://arxiv.org/abs/2608.22538), preprint). Maker: BMO bank, own use.
- New: a reviewed step map where code, not the model, picks the next step, and each step sees only its own rules.
- Results: five workflows, three tries. Gemma 4 26B, all 3: telecom 27.5→80%, shop 60→70%, abuse referrals 84.5→94.5%. Cost 0.8–1.3 times the plain agent; with Haiku 4.5, 5–14 times.
- Code is "proprietary". No training. A rebuild takes several days.
- Verdict: best evidence at our model size, but not testable as published.

**6. interwhen** ([paper](https://arxiv.org/abs/2602.11202), NeurIPS 2026 main conference; [code](https://github.com/microsoft/interwhen), MIT, 15 Jul 2026). Maker: Microsoft Research.
- New: turns a policy into small check programs that watch the model's reasoning and actions while it works.
- Results: τ²-bench telecom, Qwen3-30B, average of four tries. The headline 32→87% has no customer conversation and uses extra checks, some learned from trial runs. Policy checks alone: 32→42%. With a customer: 25→41%, full version 55%. Vague policies caused over-blocking.
- Own model: `interwhen/utils/llm.py:70` (localhost only). Research code. Several days for a handbook desk.
- Verdict: promising for desks with actions.

**7. LedgerAgent** ([paper, Jun 2026](https://arxiv.org/abs/2606.20529), preprint). Makers: Arizona State University and others.
- New: code records every looked-up fact and checks each record change against it.
- Results: eight domains, 611 tasks. Qwen3.5-27B: one try 36→52%, all 4 20→29%; telecom all 4 unchanged.
- Replies are sent unchecked. About 4,000 lines of rules for eight domains. No code found, pseudocode only.
- Verdict: promising for actions, no help for answers.

**8. SteerGen** ([paper, 23 Dec 2026](https://arxiv.org/abs/2612.39241), preprint; [code](https://github.com/uiuc-focal-lab/steergen), 24 Dec, **no licence file**). Maker: University of Illinois.
- New: formal rules decide each action and tell the agent what would be allowed.
- Results: τ²-bench telecom, GPT-5.6 Sol 63→83%, Qwen3-8B 22→35%, GPT-6 Sol 95→95%. Rules about conversation content are left out. Each policy must be written as formulas.
- Own model: `benchmark/common/llm.py:334`.
- Verdict: promising, actions only.

**9. fastWorkflow** ([paper, ACM CAIS 2026](https://doi.org/10.1145/3786335.3813158), reviewed; [code](https://github.com/radiantlogicinc/fastworkflow), Apache-2.0, 12 Dec 2026). Maker: Radiant Logic, which uses it in its product.
- New: small trained classifiers and parameter checks around a small model.
- Results: older τ-bench, GPT-OSS-20B: shop 83%, airline 78%; all 3 only 53% and 52%. No run of the same model without it.
- Every ability must be written as a command, so it fits a handbook poorly. Own model: `fastworkflow/utils/dspy_utils.py:190`.
- Verdict: promising.

**10. HUMBR** ([paper](https://arxiv.org/abs/2604.11141), KDD 2026, reviewed). Maker: Meta, own use. Not on your list.
- New: ask many times, send the answer most like the others, or refuse if they disagree.
- Results: TruthfulQA, 8 answers from two models: 69.5→80.3%. At Meta it had more uncited references than human drafts (25% against 12%).
- 8–16 times the calls; one model alone untested. No code found, formula printed: under a day.
- Verdict: promising add-on, not a desk framework.

None is proven. Also seen:
- [NOMOS](https://arxiv.org/abs/2610.11030): tested with Gemma 4 26B, but says rules on *speech* are out of scope. Its files are non-commercial.
- [PolicyGuard](https://arxiv.org/abs/2606.29225): a re-run by LedgerAgent's authors on Qwen3-8B found it helps airline, not shop.

**Top 5**
1. **Parlant 4**: the only complete open one I found that picks rules and can block a bad reply.
2. **CUGA**: complete, own model address, handbook search built in, simple policies.
3. **EvidenT**: directly targets unsupported answers; one-day rebuild.
4. **PolicyGuide**: best rebuildable flow design; STAGE supports the idea at 26B.
5. **interwhen**: open, main conference, tested at 30B, but only if the desks include actions. Otherwise HUMBR.

EvidenT and PolicyGuide would be *our rebuilds*, and the paper must say so.

**Not checked.**
- KDD and SIGIR: searched only by keyword through Crossref, not the full lists.
- NAACL 2026: no proceedings found.
- 27B model: nothing was run, so Parlant, CUGA, EvidenT and PolicyGuide are unproven with it.
- NOMOS and PolicyGuard: read only in part.
- Code: a release may exist that I missed.
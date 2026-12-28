# 17. Designs: look up first (B), approved answers only (C), several answers then vote (H), hand over when unsure (I)

Checked 27 Dec 2026, evening New York time. No AI model was called, nothing was tested by us.
"Unsupported" = the answer says something the given text does not say. "Right" = it matches the reference answer. These are two different things, and mixing them up explains most of the quarrels between studies.
"Judge" = an AI model that marks the answers. "Points" = percentage points. "Repeats" = same question asked again; "reworded" = same question in other words.
Reading: **main** = main text and tables; **part** = abstract, results and tables; **abstract** = abstract, sometimes a table. arXiv papers are mostly not peer reviewed.

## 1. What changes the plan

1. **Printing an approved text nearly removes invented facts. The error moves to picking the wrong text.** Same correct source given to all: an AI that writes its own answer had 7.4% and 13.2% unsupported answers, the approved text word for word 0.7% (136 questions, 2609.00844). But the right text came first in only 88 to 93% of questions. **This corrects notes/04, line 159** ("no measured effect of approved answers was found").
2. **Handing the AI the right record is not enough.** With the correct record in front of it, the AI gave a right answer to 62.6% of questions; a program that copied the cells got 96.6% (2612.32664, 500 questions; the scoring favours copied text).
3. **Letting the AI steer its own searches gives fuller answers that are less backed by the source.** Adobe: backed answers 95.7% with one fixed search, 82.9% with free searching. Corpus2Skill: 0 to 0.5% of answers flagged against 50.0%. DeclineCraft: honest "I don't know" 56.4% against 46.4%. "Self-checking search" therefore needs a test, not trust.
4. **I found no study in B, C, H or I that measures whether a reworded customer question gets the same answer.** Adobe repeats identical questions; nobody rewords and compares. This gap is our paper's place.
5. **Approved answers do not cover everything.** In 6,000 groups of real contact-centre questions, 59.1% should not get a direct answer: ask back 39.2%, person 17.1%, decline 2.8% (2609.00844). "Ask back" must be an allowed move in every design we test.
6. **Voting looks weak for our desks.** On simple fact questions three voters gained -1.0 to +0.3 points at three times the calls. And agreement is not truth: on a hard science exam 48% of gpt-4.1's high-agreement answers were wrong.
7. **Hand-over by confidence costs coverage.** Capital One: 90 to 95% right only by hiding 29.9% of answers. Always print "handed over without need" beside "invented".

**Most worth testing: C, with the model picking a card and the program printing it.** Section 7. But the total of errors may end in a draw: C removes invented facts and adds wrong picks. That is why both must be counted.

## 2. Family C: approved answers only

Columns "I / R / H" = did they measure invented facts / repeats or rewording / hand-over to a person.

| Design, maker, date, link | How it works | Tested on; compared with | Exact result | I / R / H | Calls, cost, delay; code | Leaves open; read |
|---|---|---|---|---|---|---|
| **Verified-unit answering.** Two independent researchers, Seoul; live contact-centre use, seller not named. 1 Sep 2026, v2. [2609.00844](https://arxiv.org/abs/2609.00844) | A checked answer is returned word for word, or the system asks back, declines or hands over. People write a recipe of customer wordings per answer; a model makes the variants beforehand. | 319 answers (car, electronics), Korean, 915 + 1,468 held-out questions. Against gpt-4o-mini and gpt-4.1-mini writing from the same sources | **Unsupported 0.7% vs 7.4 / 13.2%** (n=136); covers the reference 81.6 vs 74.3 / 80.9%. Right answer first: 0.609 / 0.588 with one question per answer, **0.881 / 0.930 with the wordings**; machine-made variants without recipe 0.685 / 0.611. Choosing between answer, ask, hand over is weak (F1 0.51; hand-over 0.39) | **yes** (AI judge, no human check) / no / yes, weak labels | No model writes anything while serving; about 14 ms vs 1 s. No code link seen | Test wordings come from the same recipe, so 88 to 93% is probably too kind. Main |
| **CharterQA / RouteFill.** Factorite, Bangladesh. 19 Dec 2026. [2612.32664](https://arxiv.org/abs/2612.32664) | Finds the service record, asks back if unclear, copies fee, time and papers needed from the record. | 38,742 government service records. Service named, n=500; not named, n=485; 50 volunteer questions. Against search + writing (Qwen3.5-9B) | Named: **96.6% right, 0.0% unsupported numbers** vs 55.2 / 1.8%; AI with the right record 62.6 / 2.4%. Not named: 68.7 / 0.0 vs 27.4 / 4.7%. Volunteers: 70% (95% range 56 to 81) vs at most 30% | **yes, numbers only** / no / no | [Code](https://github.com/ahmfuad/CharterQA) Apache-2.0, data CC BY 4.0 | Scoring by matching text favours copying; on short fee and time answers the gap is smaller (94.4 vs 74.1). Main |
| **Governed answering, State of Tlaxcala, Mexico.** Live government desk. 26 Oct 2026. [2610.36561](https://arxiv.org/abs/2610.36561) | Fixed templates first; free writing only for the rest, and code checks every amount. Three ways out: answer, ask, decline. | 380 real requests in 8 weeks; own set of 200 | 89.47% served by templates. 40 written answers checked: 0 invented amounts (could still be up to 8.8%), 37 backed. **A yes/no gate refused 29.23% of good questions, the three-way version 6.92%** | **yes, small** / no / declines yes | 0.445 s (template) vs 20.15 s (written, no graphics card) | No arm that writes everything. Part |
| **Evidence-in-the-Loop.** Live service, Shenzhen; own use. 20 Jul 2026. [2607.18039](https://arxiv.org/abs/2607.18039) (also in notes/16) | Search lists FAQ entries; the model picks an entry number, asks back or hands over; code sets the limits. | 309 questions for the pick; 200 sealed sessions | Right entry: 56.31% by the ranking tool, 81.23% when Qwen3.5-27B picks, 81.88% GPT-4o. Whole session right 86.5%, 92.5% after training. Live 89.52 vs 79.00% old search bot (not randomised) | no / no / labels only | not reported | No figure for invented facts. Part |
| **FAQ bot vs search + writing.** Three Indonesian universities. 4 Jul 2026. [G-Tech 10(3)](https://doi.org/10.70609/g-tech.v10i3.10019) | Old-style FAQ bot: 180 approved pairs, picked by word matching. | 60 student questions, a third reworded; three human markers; against search + GPT-4o-mini | **FAQ LOSES: 68.33 vs 88.33% right**; 0.62 vs 2.41 s | source-backing score 0.89, search bot only / no / fixed fallback, no rate | no code seen | Shows that a weak picker spoils C. Authors say it is not a strong FAQ baseline. Part |
| **Passages only.** Dalhousie University and Air Passenger Rights. Mar 2024. [2403.12678](https://arxiv.org/abs/2403.12678) | Splits the question into simple ones and shows the rule text itself; writes no answer. | 40 cases, right documents given; 15 users | Writing from the right documents: **27.5% with invented or wrong content (11 of 40)**; showing passages: none, by build | **yes, by hand** / no / no | - | Old model; reader must work out the answer. Part |
| **ACL-Verbatim.** TU Wien, KR Labs. May 2026. [2605.21102](https://arxiv.org/abs/2605.21102) | Shows exact quotes only. | Research papers | Picking the right words is mediocre: word F1 53.6 (small trained model), 48.7 (best large model) | by build / no / no | - | Not support. Abstract |
| **Fixed reply if sure, else search.** Oracle (sells AI cloud). Jun 2025, v2. [2506.02097](https://arxiv.org/abs/2506.02097) | A confident match gives the fixed reply, else search + writing. | 10,000 questions, mix chosen by the authors | "Accuracy" 95% hybrid, 91% search, 53% fixed only; but this is text similarity. People found 32 of 500 wrong (6%) | **claimed, not measured** / no / no | 180, 380, 68 ms | Maker's test. Part |
| **Beyond-RAG.** Minerva CQ (sells agent software). Oct 2024. [2410.10136](https://arxiv.org/abs/2410.10136) | FAQ match first, else search + writing. | Company call centre | Under 2 s; no invented-fact figure | no / no / no | - | CLAIM. Abstract |
| **Template picker.** Cash App (own use). May 2024. [2405.15765](https://arxiv.org/abs/2405.15765) | Model ranks 640 reply templates; a staff member picks and sends. | 250,000 messages | Older BERT model: right template first 46.39%, in top five 74.24%; staff 7.38 s faster | no / no / person always there | - | Not a free-standing bot. Part |
| **Intent matching for banks.** Slovak project (nettle, commercial bot). Oct 2024. [2410.04925](https://arxiv.org/abs/2410.04925) | Matches a message to a bank topic; each topic has a fixed reply. | About 300 real messages; made-up off-topic ones | Right topic / off-topic wrongly accepted: old bot 67.6 / 22.5%; trained small model 77.2 / 6.3; gpt-3.5-turbo 76.6 / 32.4, trained 79.5 / 4.3 | no / no / no | private data | Old models; could choose only among three. Part |
| **FAQ matching, JP Morgan Chase** (own use). 1 Jan 2026. [2601.00926](https://arxiv.org/abs/2601.00926) | Trains a small matcher from a large model's rankings. | Own bank questions; public BankFAQs | Right FAQ first: 0.23 to 0.48; the large model itself 0.61. BankFAQs 0.62 to 0.70 | no / no / no | - | Very short questions. Abstract, tables |
| **Marcel.** University of Marburg. Jul 2025. [2507.13937](https://arxiv.org/abs/2507.13937) | Staff write FAQs that point to pages; the model writes from those pages. | 95 student questions | Right page first 0.21 to **0.57** with the FAQ step | no / no / no | [open code](https://github.com/aix-group/marcel-chat) | A cheap mix of B and C. Part |
| **Exact response, Amazon Lex** (SELLS IT). [Docs](https://docs.aws.amazon.com/lexv2/latest/dg/built-in-intent-qna.html), no date | A model picks the stored answer; it is returned "as-is, without any content synthesis or summarization". | - | No figures | no / no / no | paid service | Shows that C is a standard product switch |

**Answer caches** (a stored answer is used again when a new question looks similar)

| Study | Exact result | Note |
|---|---|---|
| CacheVerifier, 30 Nov 2026, [2611.40702](https://arxiv.org/abs/2611.40702), [code](https://github.com/imxinchengyou/CacheVerifier) | Wrong stored answer on **11.4 and 34.3%** of requests at similarity 0.80; about 5% at 0.97; 2.68 and 1.37% at 0.99, where only 36.1 and 10.9% of requests are reused. On real support tweets only about 1 to 5% of near-matches could truly be reused | Labels are noisy, true rates are lower. About 210,000 requests. Main |
| SafeCache, 7 Nov 2026, [2611.10418](https://arxiv.org/abs/2611.10418) | Wrong hits 21.2 / 10.4 / 6.0 / 0.8% at 0.70 / 0.90 / 0.95 / 0.99; own method 0.18 to 0.42% | Makers' test. Abstract, tables |
| Surplus, 2 Nov 2026, [2611.02498](https://arxiv.org/abs/2611.02498) | A fixed cut-off broke its error limit in 5 to 6 of 15 cases | Abstract, tables |
| GPT Semantic Cache, 2024, [2411.05276](https://arxiv.org/abs/2411.05276) | Claims over 97% right at 61.6 to 68.8% reuse | Makers' test. Abstract |
| Bank case, [InfoQ](https://www.infoq.com/articles/reducing-false-positives-retrieval-augmented-generation/) (notes/04) | 100 FAQs, 1,000 questions: up to 99% wrong hits at first, 3.8% at best after a redesign. An ATM question got loan instructions | Rewordings were made by the authors. Part |

None of these reports whether the customer gets the same answer. A cache repeats a wrong answer as faithfully as a right one.

**Verdict on C.** Best evidence of my four families on invented facts: three separate comparisons in the same direction (2609.00844, CharterQA, Passages only), plus one live desk without a comparison (Tlaxcala). But part of the win is by build, since copied text cannot be "invented". The true risks are: wrong card, right card that does not fit this customer, no card, upkeep. No one measured sameness for reworded questions; since the text is fixed, sameness depends only on the pick.

## 3. Family B: look up first

| Design, maker, date, link | How it works | Tested on; compared with | Exact result | I / R / H | Calls, cost, delay; code | Leaves open; read |
|---|---|---|---|---|---|---|
| **Free searching vs one search, Adobe** (own product). 21 Oct 2026. [2611.31266](https://arxiv.org/abs/2611.31266) (details notes/04) | The model decides what and how often to search. | 739 questions x 10 runs | Free vs one search: right page 61.5 / 61.8; right 80.9 / 82.8; **backed 82.9 / 95.7**; complete 97.0 / 74.4. Right page in all ten runs 50.9%, in at least one 69.4% | **yes** / **yes, identical wording** / no | - | **Search choices cause 43.9% of differing answers, wording alone 18.0%.** Whether a fixed search cures it was not tested. Main |
| **Corpus2Skill.** Magellan Technology Research Institute, Japan. Apr 2026, v3. [2604.14572](https://arxiv.org/abs/2604.14572) | Documents are sorted into a tree beforehand; the agent browses the tree. | WixQA (real Wix help questions), 200, Claude Sonnet 4.6; ten more sets | Right / flagged as unsupported: word search 0.472 / 0.5%; meaning search 0.537 / 0.0%; summary tree 0.704 / 0.5%; **free searching 0.705 / 50.0%**; own 0.767 / 4.5%, with Haiku 4.5 18.0% | **yes, AI judge** / no / no | Per question $0.007, 0.007, 0.012, 0.082, 0.153. [Code](https://github.com/dukesun99/Corpus2Skill) MIT | Authors: one search is near zero "by construction", as it copies from one small passage. Main |
| **AgenticRAG.** Microsoft (sells it). 7 May 2026. [2605.05538](https://arxiv.org/abs/2605.05538) | Tools to search, find, open, summarise. | Same WixQA 200, GPT-5-mini | Right 0.96 vs 0.85 and 0.83 | **no** / no / no | 2.6 to 7.8 times the tokens | Says nothing on backing. Part |
| **DeclineCraft.** 20 Oct 2026. [2610.28340](https://arxiv.org/abs/2610.28340) | Compares no search, one search, repeated self-checked search. | 700 answerable + 300 unanswerable, 27 models | Admits not knowing: 17.1%, **56.4%**, **46.4%**; worse in 30 of 40 set-ups, never better. Right answers 24.3, 68.5, 69.3%. Ten passages instead of five also hurt (56.8 to 51.7) | **admitting ignorance** / no / no | [open](https://github.com/Thakur-Atharva/declinecraft-benchmark) | Not support questions. Part |
| **"Is agentic RAG worth it?"** Fondazione Bruno Kessler. Jan 2026. [2601.07711](https://arxiv.org/abs/2601.07711) | Fixed chain (route, rewrite, rerank) vs a free agent. | Four public sets | Mixed, no clear winner; deciding whether to search at all: agent slightly better on two sets, much worse on a third (found 49.3 vs 84.4%) | no / no / no | Free agent up to 3.6 times dearer | Part |
| **Knowledge graph from old tickets.** LinkedIn (own use, for staff). Apr 2024, SIGIR. [2404.17723](https://arxiv.org/abs/2404.17723) | Old tickets become linked trees; search follows the links. | Private set, size not given; GPT-4 | Right ticket first 0.400 to 0.860; ranking score 0.522 to 0.927 | **no** / no / no | no code | **The famous "28.6% faster" compares with staff who did not use the tool, not with plain search.** Main |
| **LinkedIn support agent.** Aug 2026. [2608.10224](https://arxiv.org/abs/2608.10224) (notes/03) | Full system with planning and checks. | 100 chats | Unsupported: plain search 5.3%, tool agents 4.8 and 6.2%, own below 0.1% | **yes** / no / routing yes | - | Own test, small. Part |
| **Fact triples as second index.** Korean support. 24 Dec 2026. [2612.40121](https://arxiv.org/abs/2612.40121) | Short facts taken from the documents are searched beside them. | 26,000 documents, 170 questions, GPT-5.1, 4 runs | Right 70.6 to 75.1% (+2.4 to +7.1); mixing the facts into the documents hurt | no / runs only for the average / no | - | A graph gain far smaller than LinkedIn's. Part |
| **TRACE.** Wichita State. 10 Aug 2026. [2608.10176](https://arxiv.org/abs/2608.10176) | Code applies the customer's conditions to a directory before the model writes. | Food-help directory, made-up questions, about 16 models | Recommends a place that is not in the list: 10.54 to **2.12%** on average (GPT-5.5 5.71 to 0.61%) | **yes** / no / no | - | **Closest to our "look up in a list" tasks.** Part |
| **Portable skill.** Airbnb (staff guidance). 10 Oct 2026. [2610.14428](https://arxiv.org/abs/2610.14428) | Agent reads indexed files instead of the live search. | 132 cases | Same guidance 99.2 vs 96.2% | no / no / no | about 90 s vs 8 to 9 s | A person checks every case. Part |
| **GOV.UK Chat.** UK government, not a seller. [16 Mar 2026](https://insidegovuk.blog.gov.uk/2026/03/16/5-things-we-learned-testing-gov-uk-chat-an-ai-assistant-for-government/) | Search + writing + guards. | 1,338 reviewed answers | Accuracy 76% to 90%; answers 88% of in-scope questions; 10.7 s | "accuracy" mixes wrong and incomplete / named, no figure / none yet | - | Own report. Part |
| **Legal research tools, Stanford.** 2024; J. Empirical Legal Studies 2025. [2405.20362](https://arxiv.org/abs/2405.20362) | Commercial search + writing tools. | 202 questions fixed in advance, marked by people | **Invented or wrong 17 to 33%** although sellers had promised "hallucination-free"; right 65, 41, 19% | **yes, by hand** / no / no | - | Law, 2024 tools. Part |

Also seen: Knowledge-as-Skill ([2609.25991](https://arxiv.org/abs/2609.25991), 4.5% flagged, no baseline); Purdue help desk ([2610.31703](https://arxiv.org/abs/2610.31703), joining two sources did not beat the better one, 400 tickets); ShopEase ([2609.13856](https://arxiv.org/abs/2609.13856), 85.37% with meaning search alone, 81.88 and 83.24% with a reranker added); CID-GraphRAG ([2506.19385](https://arxiv.org/abs/2506.19385), wording scores only).

**Long text against search.** T-Tech (notes/03): 17.5% flagged with search, 17.1% with the whole 47,000-token rule book, so no difference. tau-Knowledge (notes/01): about 12% success with everything in the prompt, 25.5% with the best search. "Don't Do RAG" ([2412.15605](https://arxiv.org/abs/2412.15605)): everything in the prompt slightly better on 21,000 tokens (0.795 vs at most 0.768 on HotPotQA, a text-similarity score). For small handbooks search buys little.

**Verdict on B.** Looking up is needed, it cuts invention strongly against no source at all (CharterQA: 48.6 to 66.2% unsupported numbers without a source). But it still leaves anything from near 0 to 33% unsupported or wrong answers, depending on field and marking. One fixed search is best backed and cheapest; free searching is most complete. Graphs: promising, badly measured.

## 4. Family H: several answers, then vote or pick

| Design, date, link | How it works | Tested on | Exact result | I / R / H | Calls; read |
|---|---|---|---|---|---|
| **HUMBR.** Meta (own use, legal drafts). KDD 2026. [2604.11141](https://arxiv.org/abs/2604.11141) | 16 answers from 4 models; takes the one nearest to all others; stays silent if they differ. | TruthfulQA; legal rules; 37 live drafts | True and informative 69.5% (one), 76.5 (vote), 80.3. Live: contradicts the source 2.5 vs 4.7% (human), but **claims without reference 25.2 vs 12.4%** | **yes** / no / silence yes | 16; a person signs off. Part |
| **VOTE-RAG.** Mar 2026. [2603.27253](https://arxiv.org/abs/2603.27253) | Three voters after search. | Four public question sets | 60.80 to 61.10; 38.20 to 37.20; 62.60 to 61.60; 25.80 to 29.80 (many-step questions) | no / no / no | 3 or more. Part |
| **CQC-RAG.** 11 Jun 2026. [2606.13438](https://arxiv.org/abs/2606.13438) | Rewords the question itself and takes the answer that stays the same. | Public sets, small models | +1.3 to +5.6 points over plain voting | no / **uses rewording, does not report sameness** / no | several. Part |
| **Agreement is not truth.** [2607.08065](https://arxiv.org/abs/2607.08065); [2610.07570](https://arxiv.org/abs/2610.07570) (6 Oct 2026) | Measures how often agreed answers are wrong. | 265,000 samples, hard science exam (GPQA) and maths; medical exam questions | On GPQA 77% of gpt-4.1 items had agreement of 0.8 or more, **48% of those were wrong**; 13.4% of unanimous medical votes wrong | wrong, not invented / within one wording / no | Part |

**Verdict on H.** No study on customer service found, none reports sameness for the customer. Gains come with hard or many-step questions, ours are mostly simple. Use it as a cheap measurement, not as a main arm.

## 5. Family I: hand over when unsure

| Design, maker, date, link | How it works | Tested on | Exact result | I / R / H | Leaves open; read |
|---|---|---|---|---|---|
| **Selective autonomy.** T-Tech, arm of T-Bank (own use). 26 Apr 2026. [2604.23855](https://arxiv.org/abs/2604.23855) | A trained checker lets sure steps run and passes the rest to staff. | Live trial, 15,500 customers per group | Staff time 227 to 139 s (-39%, range -42 to -35); 45% of chats without staff; no significant change in quality. Staff accepted 85 to 92% of clicks and transfers, **only 50.81% of written messages** | no / no / **yes** | Needs own training data. Part |
| **Confidence model.** Capital One (own use, for staff). Oct 2025. [2510.13750](https://arxiv.org/abs/2510.13750) | Reads the model's inner signals; hides unsure answers. | Private bank questions, size not given | Right among shown 0.90 to 0.95 by hiding 29.9%; 0.97 by hiding 31.3 to 52.0% | wrong, not invented / no / hides | Not possible with closed models. Part |
| **Real hand-overs, Alibaba.** May 2026. [2605.14830](https://arxiv.org/abs/2605.14830) | Compares when a person takes over. | 647 staff, 680,676 chats, Aug 2024 | AI chats 16.8% shorter, rating -0.412. Hand-over for technical reasons keeps quality (+19.1% time). **After the customer is angry: +40.8% time, rating -0.928** | no / no / **yes** | Not every comparison is randomised. Part |
| **BankGateBench.** Zafin (sells bank software: from memory, UNVERIFIED). 2 Dec 2026. [2612.04538](https://arxiv.org/abs/2612.04538) | Asks if a bank action needs a person; the whole rulebook is given; code sets the right answer. | 558 made-up cases in 83 groups of near-twins, 3 runs | All cases of a group right: 46.6% at best. **Misses / needless hand-overs: Sonnet 5.5 26.7 / 10.3%; GPT-5.6 Sol 14.3 / 25.5%; Haiku 5.5 16.9 / 43.0%** | no / 3 runs / **yes** | Actions, not questions. The near-twin idea fits our test. Abstract, tables |
| **IT ticket routing.** One author. 22 Oct 2026. [2610.31657](https://arxiv.org/abs/2610.31657) | Sends unsure tickets to a person. | 47,837 public tickets | Small trained classifier with a cut-off: wrong routes 15.3 to 3.5%. **AI models are far too sure: GPT-4o-mini, shown examples, said "100% sure" every time and was right in 45.9%** | wrong route / no / **yes** | Little prompting of the AI models. Part |
| **"I don't know" training.** Backbase (SELLS IT). [2605.05482](https://arxiv.org/abs/2605.05482) | Model trained to decline. | Bank questions | Declines 4.3% before, 12.0% after, GPT-4.1 20.2%; "+7.1 points solved at 40+ banks" is a CLAIM | no / no / declines | Part |

Also: "Act or Escalate?" (Harvard, Mar 2026, [2604.08588](https://arxiv.org/abs/2604.08588)): each model has its own hidden cut-off for passing work on, not explained by size. SupportAgentBench (Adelante, SELLS support software, [Jul 2026](https://www.getadelante.com/eval.md), 162 made-up shop chats): needless hand-over 2.5 to 22%, right hand-over from 75 to 100%, by model. RouteBR ([2611.07534](https://arxiv.org/abs/2611.07534), bank, 200 cases): rules checked in code 97.5%, the same rules in the prompt 95.5%, no rules 41.0%.

**Verdict on I.** Works in live use when a trained checker or a written rule decides. A model's own "I am sure" is a poor signal. So: a written hand-over list, "ask back" as a third way out, and no number from the model about its own confidence.

## 6. Results that contradict each other

| Question | One side | Other side | Likely reason (my reading) |
|---|---|---|---|
| Is free searching better? | Microsoft: 0.96 vs 0.85 right | Adobe, Corpus2Skill, DeclineCraft: less backed, less honest | Microsoft measured only "right". LinkedIn (100 chats) sees no gap: small test |
| How good is plain search on WixQA? | 0.47 to 0.54 | 0.83 to 0.85, same 200 questions | Other model, judge and passages. Never compare across papers |
| Are approved answers better? | 2609.00844, CharterQA: yes | Indonesian study: 68 vs 88%; Oracle: 53 vs 91% | The losers use a weak picker, or many questions have no card |
| Should the AI pick, or a ranking tool? | Shenzhen: AI 81 vs 56% | CharterQA: AI worse, 92.0 vs 96.6% | CharterQA's ranker was trained for the task |
| Do graphs help? | LinkedIn 2024: doubled | 2612.40121: +4.6 points | Private test of unknown size vs fair test with 4 runs |

## 7. What to test, and how to make it fair

**First choice: C2, "model picks, program prints".** One screen of Python, one model call.
1. Per desk 25 to 40 answer cards with a number, a title, one line "use when", one line "do not use when", and the approved text. Facts from lists (price, opening time, plan, room) are blanks which code fills from the table.
2. The model sees all titles and lines (they fit in the prompt, so no search is needed). It returns ONLY a card number and the values for the blanks, or "ask" with a fixed question, or "person".
3. Code rejects unknown numbers, looks up the row, prints the text. No row found = ask back or person.

**Arms** (same model, same handbook, same table, same hand-over list, "ask back" allowed in all)

| Arm | What the model gets | Who writes | Shows |
|---|---|---|---|
| A | whole handbook and tables | model | baseline |
| B1 | sections from ONE fixed search with the customer's words | model | usual practice |
| B2 | search tool, model decides how often | model | the biggest contradiction above; one setting changes |
| C1 | card picked as above, then the model words it | model | the price of the writing step alone |
| C2 | card picked as above | program | our candidate |

C1 against C2 is the cleanest comparison: same pick, only the last step differs. If money is short, keep A, C1 and C2, and reuse C1 for note 16's D3 (nearly the same thing).

**Fairness**
- Cards are written from the handbook BEFORE the questions exist, by someone who does not see them. At least a quarter of the questions fit no card: half of these answerable from the handbook, half not.
- C cannot "invent" by build. So the main count must be: **"the customer was told something false, or something that does not apply to the case"**. A wrong card is an error of the same weight as an invented fact.
- Report four numbers for every arm: false or not applicable; same facts for all wordings; needless hand-overs; missed hand-overs. Add incomplete answers, calls, tokens, seconds, and the hours to write the cards.
- Wordings are not written by whoever writes the "use when" lines. Include near-twin questions that need different answers (BankGateBench; the ATM and loan mix-up).
- A small handbook fits in one prompt, so B may equal A. Then say so, or add filler sections until search is really needed. Do not present B as tested on large collections.
- Compare facts, not wording, otherwise C2 wins "sameness" for free.

**Size (own calculation, paired questions, errors treated as independent, 5% level).** Chance of seeing a real difference:

| True error rates | 160 questions per arm | 200 | 400 |
|---|---|---|---|
| 7.4 vs 0.7% (writing step, as in 2609.00844) | 87% | 94% | 100% |
| 10 vs 5% (total errors) | 32% | 41% | 74% |

So a small test can show what the writing step costs (C1 against C2). It can probably NOT show which arm has fewer errors in total. Fix C1 against C2 as the main question before any run; call the rest exploratory.

**Free extras without any new call:** from the repeats planned anyway we can work out (H) what a majority over the repeats would have answered, (I) what happens if we hand over when repeats disagree, and how often a similarity cache would have served a wrong answer.

**What would count against C2:** wrong or unfitting cards as frequent as false statements in A, or clearly more needless hand-overs.

## 8. Not checked

- Downloaded but not read: vCache (2502.03771), cache scoring (2606.19719, abstract only), 2502.19545, 2409.03708, 2608.01718, 2607.25765, 2606.31156, 2608.29055, 2601.18267, 2612.30830, 2612.37492, 2607.12085, 2603.21172. Abstract only and not used: 2609.07075, 2609.01846, 2512.12858, 2612.33781, 2609.04611.
- Appendices of nearly all papers; code was not run, and licences are given only where I saw them. "No code seen" means I saw no link, not that none exists.
- Who runs the Korean contact centre (2609.00844) and whether the authors sell the system.
- Fixed-answer functions in Microsoft Copilot Studio, Google Dialogflow and Rasa: not read properly (UNVERIFIED). Seller blogs on invented facts (for example Intercom Fin) give no usable figure as far as I saw. Patents not searched.
- Four arXiv searches failed (repeatability of search; bank and insurance bots; faithfulness of free searching) and were only partly replaced by web searches. A missed paper on rewording in family C is possible.
- The full list of papers citing 2404.17723 (300 or more): only the newest 25 titles seen.

# 20 Map check 1: One prompt, Look up first, Free search, Guided steps, Approved text

Checked 28 December 2026 against the full texts (arXiv HTML), not against older notes.
**Not opened in full:** the Norwegian insurer study. Publisher page and SSRN copy both refused (403); only the abstract was read (OpenAlex, Semantic Scholar). GOV.UK Chat is a blog post, not a paper.
What the authors' companies sell comes from their own home pages where a web address is given.
"My reading" marks what I conclude and the paper does not say.
Short forms: "backed" = supported by the text the system had found. "Judge" = who scored the answers.

## Overview

| Cell | Verdict | Main fault |
|---|---|---|
| One prompt | one-sided | Simulated talks, AI judge from the same model family, no tools, higher price: all missing |
| Look up first | **wrong unit**, one-sided | 95.7% is of statements, not of answers; completeness missing; most of Tencent's fall comes from model training |
| Free search | **misleading**, one-sided | The half-flagged system is Corpus2Skill's comparison agent, not Corpus2Skill; completeness missing; Microsoft's gap also changes the model |
| Guided steps | one-sided | PolicyGuide's gain is almost all telecom; DeciderGraph's other test and mixed version missing |
| Approved text | one-sided | Numbers count only cases where the right text was found; wrong picks were measured and are missing |

---

## 1. One prompt

### In-Context Prompting, 2604.27891 (v2, 5 May 2026)
- **Cell says:** beat step-by-step LangGraph versions on three service desks: failed talks 11.5, 0.5, 5% against 24, 9, 17%.
- **Paper says:** Table 5: exactly these numbers (23, 1, 10 against 48, 18, 34 of 200 talks each). Failure = "task success" of 3 or less out of 5, that is, the talk did not reach a clear end of the procedure. It does not mean a wrong answer.
- **Judge:** Claude Sonnet, same family as the agent and the simulated customer (Section 2.3). GPT-4.1 as second judge: 11 of 15 comparisons still favour one prompt, 0 favour LangGraph, gaps mostly smaller (task success 4.89 against 4.69, 4.86 against 4.60, 4.81 against 4.64; Table 2). No failure rates are given for GPT-4.1. No human judge.
- **False statements: not measured.** "Information accuracy" asks whether the agent used the details *the customer gave* (Appendix I, travel version; the two others are not printed). The map's "one mark of a judge" is still too kind.
- **Limits a reader must know (Sections 5.2, 5.3):** invented procedures, simulated customers, no tools or databases, only LangGraph, only a top model (Claude Sonnet 4.5). Largest procedure 55 steps, about 4,000 tokens; so no long handbook. The authors say smaller models or tool use may still gain from steps. In their LangGraph version **a model call chose the next step** (Section 2.2), not a program.
- **Cost:** one prompt 1.3 to 1.4 times dearer per talk (Table 4), but fewer model calls.
- **Facts:** travel, Zoom support, insurance claims; 1,200 talks. Authors: i14 (sells its own small, cheap-to-run AI models, i14.ai) and University of Melbourne; they also promote training the procedure into a small model (companion paper, Section 4). Repeats no, reworded no, hand-over not scored.
- **Verdict:** right numbers, one-sided.
- **Corrected:** With simulated customers and no tools, one prompt failed in 11.5, 0.5 and 5% of talks, model-routed LangGraph in 24, 9 and 17%, by an AI judge.

### tau-bench, 2406.12045 (June 2024)
- **Cell says:** nothing (only linked).
- **Paper says:** the agent gets the whole policy in the prompt plus tools. GPT-4o solved 61.2% of shop and 35.2% of airline tasks (Table 2); solved in all eight tries: under 25% in the shop (Section 5, Figure 4). Without the policy text the shop fell only to 56.8%, the airline to 10.8% (Table 3).
- **Facts:** simulated shop and airline; 12 models of 2024. Authors: Sierra (sells customer service AI, sierra.ai). Scored by database state, not by a judge. Repeats yes; reworded only through the simulated customer; false statements no; hand-over not scored apart.
- **Verdict:** missing in the cell; it is the counterweight.
- **Corrected:** With the whole policy in the prompt, GPT-4o solved 61% of simulated shop tasks once, but under 25% in all eight tries.

### Nubank, 2606.08867 (June 2026)
- **Cell says:** nothing (only linked, "one agent per product").
- **Paper says:** five live agents, each with instructions, written step lists, answer templates, tools and a memory pad (Section 4.2). **Not "the whole handbook in one prompt".** The first card-delivery version had only a search tool and a hand-over tool. Later version: customer rating +37 points, solved without a person +29 points (Section 6.3); all five in Table 3. The comparison is old against new version, not one design against another.
- **Facts:** bank with 100 million customers, own use; GPT-4.1 and GPT-5; live A/B tests, talk numbers not given. False statements not reported, repeats no, reworded no; hand-over only as "solved without a person".
- **Verdict:** placed loosely; no support for this design against others.
- **Corrected:** Nubank's five live agents use modular prompts with step lists and tools; ratings rose 4.5 to 40 points over earlier versions, with no test of other designs.

---

## 2. Look up first

### Adobe, 2611.31266 (21 October 2026)
- **Cell says:** 95.7% of answers backed by the source with one fixed search.
- **Paper says (Table 2):**

| | One search | Free search |
|---|---|---|
| Right page found | 61.8 | 61.5 |
| Statements correct | 82.8 | 80.9 |
| **Statements backed** | **95.7** | **82.9** |
| **Completeness** | **74.4** | **97.0** |

- Answers are cut into single statements; "backed" and "correct" are rated **per statement** (Section 2). So "95.7% of answers" is the wrong unit. The authors' own summary: free search "trades grounding for coverage".
- **Judge:** GPT-4o, not checked against people (Section 6).
- **Facts:** product help pages of a live system; 739 questions, ten runs each for free search; runs of the one-search version not stated; answering model not named. Authors: Adobe, own product. Repeats yes, same words only (free search: right page in all ten runs 50.9%, in at least one 69.4%); reworded no; hand-over no. Whether a fixed search gives steadier answers was not tested (Section 4).
- **Verdict:** wrong unit, and one-sided.
- **Corrected:** With one search 95.7% of statements were backed, but answers were 74.4% complete; free search reached 82.9% and 97.0% (AI judge).

### Tencent, 2602.22584 (February 2026)
- **Cell says:** invented content from 1.17% down to 0.13% with several additions.
- **Paper says (Table 1, model Qwen3-32B, share of answers with any invented content):**

| | Plain search | Better search (graph of linked facts, run beside the plain search) |
|---|---|---|
| Model untrained | 1.17% | **0.60%** |
| Simple training (examples) | 1.17% | 0.47% |
| **Training with rewards** | **0.17%** | **0.13%** |

- Two additions, not "several": better search and model training. **Training alone gives nearly the whole fall.** Better search alone: 1.17 to 0.60%; GPT-5.2 0.57 to 0.23%; DeepSeek-V3.2 0.77 to 0.30%, without training.
- 3,000 questions: 0.13% is about 4 answers, 0.17% about 5 (my count); that last step may be chance. No test of significance in the paper.
- **Facts:** live advertising help desk, Chinese; judged by human experts. Live test of two weeks: invented links 0.0041 to 0.0003%, first word after 3.1 instead of 2.5 seconds (Table 3). Authors: Tencent, own use. Repeats no, reworded no, hand-over no.
- **Verdict:** right numbers, one-sided. The training part belongs to "Model trained for the desk".
- **Corrected:** Invented content fell from 1.17% to 0.60% with better search alone, to 0.17% with model training alone, and to 0.13% with both.

### LinkedIn, 2404.17723 (2024)
- **Cell says:** nothing (only linked).
- **Paper says:** past support tickets stored as linked facts, against plain text search: right ticket first 86 against 40%; overlap with the model answer (BLEU) 0.377 against 0.057 (Tables 1, 2). Middle time per case 5 against 7 hours, against staff *without* the tool (Table 3).
- **Facts:** helps staff, does not answer customers; GPT-4; test size not given; own use. False statements, repeats, reworded, hand-over: none measured.
- **Verdict:** background only.
- **Corrected:** For LinkedIn's support staff, searching linked tickets found the right ticket first in 86%, plain search in 40%; test size is not given.

### GOV.UK Chat, blog post (16 March 2026)
- **Cell says:** nothing (only linked).
- **Post says:** accuracy rose from 76 to 90%; 88% of in-scope questions get an answer; 10.7 seconds on average; two pilots, 10,777 users, 26,508 questions. Scored by experts and automatic tools; 1,338 in-scope answers reviewed in the app pilot. Claude models. The post does **not** say how many searches the system makes, so the place in this row is not proven by it.
- **Facts:** government, own use. Invented content is not reported apart; "inaccurate" is often an incomplete answer. Repeats no, reworded only as an observation, hand-over not yet possible.
- **Verdict:** background only; design not stated.
- **Corrected:** The UK government's assistant reached 90% accuracy and answers 88% of in-scope questions; invented content is not reported separately.

---

## 3. Free search

### Adobe, 2611.31266
- **Cell says:** less backed, 82.9%.
- **Paper says:** see table above. The gain, completeness 97.0 against 74.4, is missing.
- **Verdict:** right number, one-sided.
- **Corrected:** Free search gave more complete answers (97.0 against 74.4%), but fewer backed statements (82.9 against 95.7%) and slightly fewer correct ones (80.9 against 82.8%).

### Corpus2Skill, 2604.14572 (v4, 26 August 2026; EMNLP 2026 Findings)
- **Cell says:** half of the answers flagged in Corpus2Skill, against almost none with one search.
- **Paper says (Table 1, WixQA: 200 real help questions, 6,221 articles):**

| System | Flagged as not backed | Agrees with expert answer (0 to 1) | Cost per question |
|---|---|---|---|
| One search (three kinds) | 0.0 to 0.5% | 0.47 to 0.54 | $0.007 |
| One search in a summary tree (RAPTOR) | 0.5% | 0.70 | $0.012 |
| **Comparison agent: free choice of three search tools, up to ten rounds** | **50.0%** | 0.71 | $0.082 |
| **Corpus2Skill itself: agent browses a prepared folder tree** | **4.5%** (6.5% ± 1.8 over three runs, Appendix K) | **0.77** | $0.153 |

- So the 50% belongs to the comparison agent **the authors built**, not to their design. Both let the model steer; the prepared tree makes the difference.
- "Flagged" = support score below 0.6, by an AI judge (Claude Sonnet 4.6, also the answering model). The judge sees one standard window: the last five documents, cut to 8,000 characters (Appendix I). An agent that collects over many rounds may be flagged for text the judge no longer sees (**my reading**). The authors say one search is near zero "by construction".
- Ten more data sets (Table 2): comparison agent 7.1 to 69.5% flagged, one search 0 to 5%, own design 1.5 to 43%. Own design wins on 5 of 11 sets, ties 3, loses 3. With the smaller Haiku 4.5: 18.0% flagged (Table 3).
- **Facts:** Magellan Technology Research Institute, Japan; code open. Repeats: three runs, averages only; reworded no; hand-over no.
- **Verdict:** misleading as written.
- **Corrected:** The authors' comparison agent with free search had 50% of 200 answers flagged as unbacked, one search 0 to 0.5%, their own browsing design 4.5%.

### Microsoft AgenticRAG, 2605.05538 (May 2026)
- **Cell says:** more right answers (0.96 against 0.85), did not measure backing.
- **Paper says:** Section 5.2, Figure 3: 0.96 is the **average agreement with the expert answer, on a scale of 0 to 1, given by an AI judge**. It is not a share of right answers. 200 WixQA questions; free search with GPT-5-mini, against 0.85 with one meaning search (E5) and 0.83 with word search. Second set: 0.94 against 0.77 (Appendix C.3).
- **The comparison also changes the model (my check).** The four baseline values 0.85, 0.83, 0.77, 0.77 are identical to those in the WixQA paper (2505.08643, Tables 3 and 4), made with GPT-4o and Claude 3.7. Appendix C.3 names "E5+GPT-4o and E5+Claude 3.7". So part of the gap may come from the newer model.
- Backing: indeed not measured.
- **Cost:** 2.6 times the tokens on average on one test, 7.8 times on financial reports (Table 4); not given for WixQA. The authors send simple questions to one search in their trial use.
- **Facts:** help questions, science forums, financial reports. Microsoft; describes trial use on its own search system. Repeats no, reworded no, hand-over no.
- **Verdict:** right numbers, wrong meaning ("right answers"), one-sided.
- **Corrected:** Agreement with expert answers scored 0.96 with free search and GPT-5-mini, against 0.85 for one search, apparently with older GPT-4o; backing was not measured.

---

## 4. Guided steps

### STAGE, 2608.22538 (v3, 1 November 2026)
- **Cell says:** solved in all three tries, 7.5 to 66 points more, in all 18 comparisons.
- **Paper says (Table 1):** correct. Per field, gain in "solved in all three tries":

| Field | One agent with the whole policy | STAGE | Gain (points) |
|---|---|---|---|
| Referral abuse (public) | 73.0 to 88.0 | 88.5 to 95.5 | 7.5 to 16.0 |
| Shop (public) | 27.5 to 60.0 | 65.0 to 72.5 | 10.0 to 45.0 |
| Telecom (public) | 25.0 to 32.5 | 57.5 to 92.5 | 30.0 to 60.0 |
| Card disputes (own, 50 cases) | 24.0 to 54.0 | 70.0 to 96.0 | 42.0 to 66.0 |
| Payslip fraud (own, 51 cases) | 17.6 to 27.5 | 62.7 to 82.4 | 35.3 to 64.7 |

- **Baseline built by the authors**: same scaffold and same model, whole policy, one agent (Section 3.2). Models chosen for low price: GPT-5.6 Luna, Claude Haiku 4.5, Nova 2 Lite, Gemma 4 26B. No top model.
- **Parts (Table 2):** same steps, but the model may choose any next step: 12.0 to 56.0 points lower than STAGE, though still better than one prompt in 3 of 4 cases (Table 1 against Table 2, my comparison). Same steps, whole policy at each step: 22.5 to 74.0 points lower.
- **Cost (Table 3):** 0.77 to 14.0 times the one agent (my division; the ends are named in Appendix B). Work for writing and updating the steps not measured. Prompts and code not released.
- **Facts:** BMO Financial Group (bank, own trial). Bank cases are synthetic. Repeats yes; false statements no; reworded no; hand-over not reported apart.
- **Verdict:** right.
- **Corrected:** With four low-priced models, program-led steps solved tasks in all three tries 7.5 to 66 points more often than one agent holding the whole policy.

### PolicyGuide, 2608.19861 (v2, 9 November 2026)
- **Cell says:** 42 to 62% in all four tries.
- **Paper says:** 0.42 to 0.62 is the average of three fields (abstract). Per field (Tables 1 and 13, GPT-5.4):

| Field | Tasks | Plain agent | PolicyGuide | Gain, 95% range |
|---|---|---|---|---|
| Airline | 50 | 46.0% | 62.0% | +16.0 (2.0 to 30.0) |
| Shop | 114 | 59.6% | 61.4% | **+1.8 (-7.0 to 10.5): not proven** |
| Telecom | 114 | 19.3% | 61.4% | +42.1 (31.6 to 52.6) |

- **Baselines run by the authors:** plain agent, PolicyGuard (same first author), ToolGuard's released code, FlowAgent (rebuilt from the same graph, 40 telecom tasks: 35.0 against 67.5%, Table 3).
- **No program leads here.** A second model reads the step plan and *advises* the agent; code only stores the place reached. The agent can ignore the advice (Section 3.4). The plan put in the agent's prompt alone: airline 48, shop 35 (plain 57.5), telecom 32.5% (plain 25; Table 2).
- **Cost:** $0.34 to $0.56 more per task, 7.4 to 11.5 extra calls, 5.45 to 5.78 times slower (Tables 14, 15).
- **Facts:** KAIST and DeepAuto.ai. Repeats yes; false statements no; reworded no; hand-over only in a review of 18 failures (10 too early, 8 left out).
- **Verdict:** right average, one-sided.
- **Corrected:** Solved in all four tries: telecom 19 to 61%, airline 46 to 62%, shop 60 to 61% (not proven), at over five times the time.

### DeciderGraph, 2612.12067 (7 December 2026)
- **Cell says:** against it: 86.3% free, 78.8% guided.
- **Paper says:**

| Version | Shop (Table 3; 40 tasks x 4) | Factory faults: cause / place (Table 2; 461 cases) |
|---|---|---|
| Free agent (DeepSeek-V4-Flash) | **86.3 ± 3.7** | **44.0 / 38.8** (± 2.3) |
| Same model, held in the steps | **78.8 ± 5.3** | **49.0 / 45.1** |
| Small decision model in the steps | 79.4 ± 5.0 | 54.0 / 52.9; trained 70.5 / 65.9 |
| Steps, may hand over to the free model | 86.9 ± 4.2 (78% of talks did) | not tested |
| Steps only as advice | 85.6, improved 87.5 | 43.8 / 43.0, improved 47.5 / 49.9 |
| Cost per 1,000 right | free $45.83; small $4.80; mixed $23.35 | free $146.74; small $3.27 |

- So free wins in the shop and **steps win in the factory test**. The authors say their own step plan was probably the limit in the shop, and that 40 tasks allow no firm conclusion on small gaps (Sections 5.2, 6).
- The way out goes to a bigger model, not to a person.
- **Facts:** Interval (sells data and AI software for companies, ai-interval.com); decision models from Baseten; baselines built by the authors. Shop: four tries but only the average is reported. False statements, reworded: no.
- **Verdict:** right numbers, one-sided.
- **Corrected:** In a shop test of 40 tasks free beat guided (86.3 against 78.8%), mixed reached 86.9%; in 461 factory cases guided beat free (49.0 against 44.0%).

### JourneyBench, 2601.00596 (January 2026)
- **Cell says:** nothing (only linked).
- **Paper says (Table 3):** one prompt against program-led steps, score for exactly right tool calls: GPT-4o 0.564 against 0.717; GPT-4o-mini 0.437 against 0.649; Claude 3.5 Haiku 0.253 against 0.578; Llama 3.3 0.252 against 0.330. **When nothing goes wrong, GPT-4o gains nothing (0.871 against 0.873, Table 2).** The gain comes from failed tools (0.511 against 0.857) and missing details (0.309 against 0.530).
- **Facts:** Observe.AI (sells AI agents for contact centres, observe.ai; its live phone system uses this design). 703 simulated talks: shop, loans, telecom. Older models. False statements no (only invented tool values, as examples), repeats no, reworded no, hand-over no.
- **Verdict:** left out, although it fits this row best.
- **Corrected:** In 703 simulated talks, steps led by a program scored 0.72 against 0.56 for one prompt (GPT-4o), only because of failed tools and missing details.

### Agent-S, 2503.15520 (2025)
- **Cell says:** nothing (only linked).
- **Paper says:** **the model, not a program, picks the next step** from the written procedure (Section 2.2). Right next step: GPT-4o-mini 97.8%, GPT-3.5 56.5% (Table 2). 220 synthetic talks with 1,221 steps, three seller procedures. No comparison with another design.
- **Facts:** Flipkart, one author, own use. False statements, repeats, reworded, hand-over: none.
- **Verdict:** wrong row, or only background.
- **Corrected:** At Flipkart GPT-4o-mini chose the right next step in 97.8% of 1,221 synthetic steps; no other design was compared.

---

## 5. Approved text

**The row's description does not fit its papers.** "The model picks a checked answer": in all three an ordinary search or matching program picks, not a language model. Only CharterQA tried a language model as picker; it picked worse (right record first 92.8 against 98.0%, and 51.1 against 56.5%, Table 2).

### Verified-unit answering, 2609.00844 (v2, 7 September 2026)
- **Cell says:** unsupported answers 0.7%, against 7.4 and 13.2% when a model writes.
- **Paper says (Table 3):** correct, but only for the **136 of 150 answerable questions where the right text was found**. The 0.7% is one flag by the judge on copied text; the authors call it judge noise. Writers: GPT-4o-mini 7.4%, GPT-4.1-mini 13.2%, both with the five best texts found. Covers the right answer: 81.6 against 74.3 and 80.9%. Judge: GPT-4o, no human check (Section 8).
- **Wrong text picked first (Tables 1, 2; my subtraction):**

| Questions | Electronics | Cars |
|---|---|---|
| One stored question per answer | 39.1% | 41.2% |
| With wordings prepared by people and a model | **11.9%** | **7.0%** |
| Prepared wordings, test questions made by another method | not tested | **34.8%** (0.652 right) |

- The first two rows test wordings from the same recipe as the stored ones (1,468 and 915 questions), so they flatter the design. The authors say a test with real customer questions was not possible.
- When to ask back, decline or hand over: weak (F1 0.51), labels unreliable. 59% of 6,000 real question groups should not get a direct answer.
- **Facts:** two independent researchers, Seoul; live contact centre since 2025, 74,298 requests, 89% without a person (says nothing about correctness). 319 answers, Korean. Repeats no; reworded yes; hand-over yes, weak.
- **Verdict:** right numbers, one-sided.
- **Corrected:** When the right text was found, 0.7% of copied answers were flagged, 7.4 and 13.2% of model-written ones; the wrong text came first for 7 to 12% of reworded questions.

### CharterQA, 2612.32664 (December 2026)
- **Cell says:** nothing (only linked).
- **Paper says (Table 3):** answers copied from records of government services. 50 questions by volunteers: 70% right, against at most 30% for search plus writing model; 84% if the service is named, 56% if only the situation is described. Numbers without a source: 0%, against 4 to 6%. Generated questions: 96.6% (500, service named) and 68.7% (485, not named), against at most 61.8 and 31.1%. Wrong record first: 2.0 and 43.5% (Table 2).
- **Limits:** scored by matching the text, which favours copying (authors' words, Section 4.1); only *numbers* are checked as unsupported; writing models were mostly small (Qwen3.5-9B; GPT-6 Luna did no better).
- **Facts:** Bangladesh government services; Factorite and four universities. Repeats no; everyday wordings yes; hand-over no.
- **Verdict:** missing in the cell; it supports the design and shows its weak point.
- **Corrected:** On 50 volunteer questions copied records were right in 70%, search plus writing in at most 30%. In generated questions without a service name, the wrong record led in 43.5%.

### Norwegian insurer, 10.1080/10447318.2026.2774635 (22 December 2026): **abstract only**
- **Cell says:** 574 real talks; fitted 62 against 83%; to a person 42 against 19%.
- **Abstract says:** the same numbers. Also: help probably used in 21 against 61% of talks; the model-written side also made fewer wrong matches; "some response generation errors occurred" there. **Customers chose the system themselves**, so the two groups may differ (my reading). Scored by the researchers reading the talks.
- **Facts:** SINTEF (research institute), Tryg (insurer), boost.ai (sells such assistants, boost.ai). Model, share of errors and limits: not seen. Repeats: not seen; hand-over yes.
- **Verdict:** right as far as visible; one-sided without the free choice and the 21 against 61%.
- **Corrected:** In 574 real talks, customers choosing the system themselves, ready answers fitted in 62 against 83%, and 42 against 19% went to a person.

---

## Corrected "What was found" (at most 45 words)

**One prompt.** Simulated customers, no tools, AI judge: 11.5, 0.5 and 5% of talks failed, against 24, 9 and 17% in LangGraph steps routed by a model. In tau-bench GPT-4o solved 61% of shop tasks once, under 25% in all eight tries.

**Look up first.** Adobe: 95.7% of statements backed, but answers only 74.4% complete; free search 82.9 and 97.0%. Tencent, human judges: answers with invented content 1.17%; better search alone 0.60%, model training alone 0.17%, both 0.13%.

**Free search.** More complete, less backed: Adobe 97.0 against 74.4%, and 82.9 against 95.7%. Corpus2Skill's comparison agent: half of the answers flagged, one search under 1%, its own browsing design 4.5%. Microsoft: agreement with experts 0.96 against 0.85, but with a newer model.

**Guided steps.** STAGE: solved in all three tries 7.5 to 66 points more, 18 of 18 comparisons. PolicyGuide: telecom 19 to 61%, airline 46 to 62%, shop unchanged. DeciderGraph: shop 78.8% guided, 86.3% free; factory faults 49 against 44%.

**Approved text.** Right text found: 0.7% flagged, against 7.4 and 13.2% when a model writes. Wrong text first: 7 to 12% of reworded questions, 35% with foreign wordings. Insurer: fitted 62 against 83%, to a person 42 against 19%.

## Fits when / extra cost (at most 20 words)

- **One prompt.** Fits: strong model, procedure up to about 4,000 tokens, no tools. Cost: 1.3 to 1.4 times the LangGraph version.
- **Look up first.** Fits: backing matters more than completeness. Cost: lowest measured, $0.007 per question, against $0.082 for free search.
- **Free search.** Fits: answers spread over several pages. Cost: 2.6 to 7.8 times the tokens; twelve times the money in Corpus2Skill.
- **Guided steps.** Fits: long, ordered procedures, cheaper models. Cost: STAGE 0.8 to 14 times; PolicyGuide over five times slower.
- **Approved text.** Fits: recurring questions with fixed answers. Cost: people prepare wordings for every answer; effort not measured.

## For the review

1. **Nobody in these five rows counts false statements to customers across all designs.** Measured: Adobe, Tencent, Corpus2Skill, verified-unit, CharterQA (numbers only). Not measured: every paper under "One prompt" and "Guided steps".
2. **One-prompt study and STAGE do not simply contradict each other.** In the first a model chose the next step, in the second a program did; the first used a top model, the second low-priced ones. This is my reading; no paper tests it.
3. **Older note to correct:** notes/19, line on Tencent, "+ training 0.47%" is better search plus *simple* training. Reward training alone gives 0.17%.
4. "Leaves open" to change: Approved text, "The wrong card" is measured (above), but not with real customer wordings. One prompt, "False facts only as one mark of a judge" should be "False facts not measured".

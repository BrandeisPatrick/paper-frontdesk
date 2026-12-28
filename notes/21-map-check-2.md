# 21 Map check, part 2: seven designs, cell against paper

Checked 28 Dec 2026 (UTC). All 20 arXiv papers and RAGHalu were opened in full text and their main result tables, method and limits compared with the cell; appendices were read only where a number needed them, so not every paper was read end to end. The thesis is closed (see T5). No AI model was called. "(mine)" = my own arithmetic from published numbers. Measured: IF = false statements, SA = same answer over repeats or rewording, HO = hand-over to a person.

**Result: 1 of 7 cells is wrong (Several answers, then a vote). 6 are one-sided; inside them, two sentences need replacing (the "8 and 39%" sentence and the hand-over sentence). No printed number is a misquote.**

## The list: wrong or one-sided cells

| Design | Verdict | Why |
|---|---|---|
| Checker before sending | one-sided | 6 to 12 points holds only on 50 flight tasks; about 1 point in shop and telecom. "8 and 39%" is not from any paper linked in the cell, not from a service desk, and is our own arithmetic. |
| Team of agents | one-sided | Penn's team was hampered (its leader never saw the tool list). Two linked papers where teams won (MARCO, AWS) are not mentioned. Thesis: gain only in longer talks, and only its abstract is open. |
| Rules chosen per question | one-sided | PA3's own trained model got 53.75%, above both numbers shown. "Mostly from sellers" is true for 2 of 4 papers. |
| Rules as program code | one-sided | Too vague; hides that all large gains are on flight tasks, and that the falls come from strong models or from one eight-task check with a program bug. |
| Hand over when unsure | one-sided, sentence misleading | "or" is wrong: every model made both errors. The test asks if a rule needs approval, not if the model is unsure. The two live trials that do test hand-over are left out. |
| Several answers, then a vote | **wrong** | HUMBR's gains are 8 to 19 points, not small. Meta uses it. Calls are 6 to 16, not "at least three times". |
| Model trained for the desk | one-sided | The price is missing: replies meeting the customer's need fell. The untrained value (68.6%) and Kakao's result are missing. |

---

## 1. Checker before sending

### C1. PolicyGuard, [2606.29225](https://arxiv.org/abs/2606.29225) v2
- **Cell:** 6 to 12 points more tasks solved in all four tries.
- **Paper (Table 2, flights, 50 tasks x 4):** GPT-5.4 46 to 58%, Sonnet 4.6 72 to 78%, Gemini 2.5 Pro 48 to 60%. **Table 7 (GPT-5.4 only, 114 tasks each): shop 59.6 to 60.5%, telecom 19.3 to 20.2%.** The flight gain sits mostly in must-refuse tasks (75 to 100%, 95.8 to 100%, 75 to 100%); tasks that need an action: 19.2 to 19.2%, 50.0 to 57.7%, 23.1 to 23.1%. Price (Table 26, App. O): 13 to 45 s more per task, cost +21%, +7%, +7% (mine).
- **Limit in the paper's own words:** "Read-only calls and verbal commitments ... are not independently gated." So it checks actions, not sentences.
- **Desk, model, size, owner:** simulated airline, shop, telecom; three models above; KAIST, one author also DeepAuto.ai (what that company sells: not checked). **Measured:** IF no; SA four repeats, no rewording; HO no.
- **Verdict: one-sided.**
- **Corrected:** PolicyGuard solved 6 to 12 points more flight tasks in all four tries, but only about 1 point more in shop and telecom. It checks actions, not sentences.

### C2. NOD, [2605.12240](https://arxiv.org/abs/2605.12240) v1
- **Cell:** linked, no result given.
- **Paper (Table 1, average of 3 tries):** tasks solved up 5.8 to 23.7 points in the shop and 4.0 to 19.3 in flights, over six small open models. But NOD also adds a written case state. Checker's own share (Table 8, NOD against "w/o Director", four Qwen models, mine): shop 0.0 to +6.1, flights -0.7 to +8.7. The checker is a much stronger model (GPT-5.1) than the agent; with GPT-5.1 in all roles: shop 60.8 to 69.3, flights 52.0 to 54.0 (Table 4). Failed talks with an invented tool call: 2.4 to 0.6% shop, 0.8 to 0.2% flights (section 4.3).
- **Size, owner:** shop and flights of tau2-bench (telecom left out), 3 tries; Shanghai Jiao Tong University; nothing sold, as far as the paper shows. **Measured:** IF only invented tool content; SA no; HO no.
- **Verdict: missing from the cell.**
- **Corrected:** NOD lifted six small models by 4 to 24 points; part of that comes from written case notes, and its checker was a much stronger model.

### C3. ToolGuard: see R1. It is program code, not a checker of answers. Suggest linking it only under "Rules as program code".

### C4. RAGHalu, [EMNLP 2024 industry](https://aclanthology.org/2024.emnlp-industry.2)
- **Cell:** linked, no result given.
- **Paper (Table 4, average of four brands):** finding unsupported sentences, balance of misses and false alarms (F1): second step alone 0.93 against 0.75 for a GPT-3.5 prompt; full chain 0.85 against 0.60. Only a detector: no test of a desk with and without it, no share of blocked good answers.
- **Desk, size, owner:** real service talks of a bank, a telecom, a credit union, a fintech; about 50 talks per brand (section 3); small trained models; LivePerson (sells service chat software) and others. **Measured:** IF yes; SA no; HO no (a person is shown in the drawing only).
- **Verdict: missing; it is the only linked paper that checks sentences at real desks.**
- **Corrected:** On real talks of four brands, small trained checkers found unsupported sentences better than a GPT-3.5 prompt (0.85 against 0.60); blocked good answers were not reported.

### C5. "Two text checkers wrongly flagged 8 and 39% of good answers"
- **Source:** LettuceDetect, [2502.17125](https://arxiv.org/abs/2502.17125), **Table 2, "Question answering" columns**: GPT-4-turbo with a simple prompt, precision 33.2, recall 90.6; LettuceDetect-large, precision 65.93, recall 75.00. The paper prints no false-alarm rate. I recounted the public RAGTruth test set: 900 answers, 160 with a marked invented part, 740 without. That gives 292 of 740 = **39.4%** and 62 of 740 = **8.4%** (mine; matches note 18).
- **Is "good answers" right? Not quite.** They are answers in which human readers marked no invented part. Nobody judged whether they were helpful or correct. The questions are general web questions (MS MARCO), not a help desk. The answers and the GPT-4-turbo judge are old. LettuceDetect is KR Labs' own open tool.
- **Verdict: number right, label and context wrong, link missing.**
- **Corrected:** On general web questions, not a help desk, a simple GPT-4 checker flagged 39% and a small trained one 8% of answers without invented parts (our arithmetic).

---

## 2. Team of agents

### T1. Penn, [2610.27655](https://arxiv.org/abs/2610.27655) v1
- **Cell:** worse than one agent in 12 of 13 comparisons, one tie, at 1.4 to 3.1 times the cost.
- **Paper:** confirmed. Table 5: 12 of 13 worse, range -11.3 to -80.7 points; tie: gpt-5-nano on flights, 42.7 against 45.3%. Weighted mean over 12 cells: -28 points (-44 to -12). Table 12: 1.4 to 3.1 times (12 cells with a price, customer simulator included); **2.3 to 4.0 times for the agent calls alone**.
- **What the cell hides:** (1) the leader never saw the tool descriptions, so only 25% of its write orders ran as written (planned bar: 90%); the authors call this a deviation. A repair raised it to 72% in a three-talk trial but was not run in full. (2) The team had a spending limit; 74% of the loss came from talks that ran out. Without the limit the team at best drew level, at 5.5 times the text. (3) With another simulated customer the tied cell became a 10-point team win. (4) Three more cells failed the technical checks; same direction.
- **Desk, size, owner:** airline, shop, telecom of tau2-bench; six models; 50 tasks x 3; about 7,950 talks; plan registered beforehand; University of Pennsylvania, sells nothing. **Measured:** IF no, only a side check of forbidden statements in passed flight talks (section 4.5); SA no; HO only as a side remark (gpt-5-nano telecom: 120 against 79 customers handed over).
- **Verdict: right, but one-sided without the leader's handicap.**
- **Corrected:** Penn: one team design lost 12 of 13 comparisons with one tie, at 1.4 to 3.1 times the cost; its leader could not see the tool descriptions.

### T2. Amazon, [2611.12953](https://arxiv.org/abs/2611.12953) v1
- **Cell:** only a well-built team won, 75.6 against 67.4%.
- **Paper (Tables 2, 3):** confirmed. **13 procedures, 2,124 tasks per design**, one run each, Claude Opus 4.8. One agent 67.4; leader build 1 58.2; **leader build 2 75.6 (the only clear gain, p = 0.007)**; swarms 65.4 to 70.5; skill files 59.8 to 73.1.
- **"Well-built" means (section 3.1, App. F):** every helper gets the whole procedure and all tools (not a slice), must give a decision instead of a blank, may ask once more for what is missing, and the output is checked. Price: 4.7 times the text, 3.1 times the time.
- **Customer service is 1 of the 13:** one agent 88, build 1 74, build 2 90, swarms 94. The other 12 are company tasks such as patient intake or warehouse checks. These are tasks with one final decision, not talks.
- **Warnings:** the paper's conclusion speaks of 12 procedures and 74.4 against 65.6%, so it contradicts its own tables slightly. The authors call part of the team results provisional (section 4.7).
- **Owner:** Amazon and University of Washington (Amazon sells agent building tools). **Measured:** IF no; SA no; HO one case: the bare swarm wrongly passed on 55 of 200 cases in one procedure.
- **Verdict: right, but "well-built" and the price are missing.**
- **Corrected:** Amazon, 13 company procedures: a team won only when every helper saw the whole procedure, 75.6 against 67.4%, for 4.7 times the text; a sliced team lost (58.2%).

### T3. MARCO, [2410.21784](https://arxiv.org/abs/2410.21784) v1
- **Cell:** linked, no result given.
- **Paper (Table 2, 5 runs):** with program checks the team got 94.5 and 92.7%, one agent 82.7 and 88.4%, and the team was faster and cheaper. **Without checks the team was worse:** 66.3 and 60.9 against 70.6 and 80.1%.
- **Size, owner:** 221 restaurant-service and 350 shop talks; Claude 3 Sonnet; Amazon, own system. **Measured:** IF only wrong formats and invented functions; SA spread over 5 runs; HO no.
- **Verdict: missing, and it points the other way.**
- **Corrected:** Amazon's MARCO team beat one agent (94.5 against 82.7%, 92.7 against 88.4%), but only with program checks; without them it lost.

### T4. AWS, [2412.05449](https://arxiv.org/abs/2412.05449) v1
- **Cell:** linked, no result given.
- **Paper (Table 5):** team 90% on all three sets; one agent 60 (travel), 80 (mortgage), 53% (software). Answers took 2.2 to 3.2 times as long per turn (Table 6: 31.5 against 14.1 s, 24.4 against 9.1 s, 168.7 against 52.6 s; ratios mine).
- **Size, owner:** 30 hand-made scenarios per set; Claude 3.5 Sonnet; AWS Bedrock, which **sells this team feature**. **Measured:** IF no; SA no; HO no.
- **Verdict: missing, and it points the other way.**
- **Corrected:** AWS, which sells teams, reports 90% for its team against 53 to 80% for one agent on 30 scenarios per field, at two to three times the waiting time.

### T5. Thesis on an AI receptionist, [W7239916578](https://openalex.org/W7239916578)
- **Open:** title, author (Diogo Silva, University of Coimbra) and abstract only. The university's page lists the file as **"Embargoed until September 6, 2032"**, with "Request a copy" ([page](https://hdl.handle.net/10316/124620)). I did not try the file link. OpenAlex marks it as open, which is wrong.
- **Abstract says:** 90 runs, 30 per design, one scenario with 22 goals. Teams beat one agent by 8 to 13 points **on longer tasks that need shared memory**, and were **about equal on single questions**. The leader design was most often right but cost the most; the planner design was about 26% faster than the leader design. Model and tables unknown. **Measured (abstract):** IF, SA, HO not mentioned.
- **Verdict: one-sided.**
- **Corrected:** A thesis on an AI receptionist (only the abstract is open) found teams 8 to 13 points better in longer tasks, but about equal on single questions.

---

## 3. Rules chosen per question

### Q1. Attentive Reasoning Queries, [2503.03669](https://arxiv.org/abs/2503.03669) v1
- **Paper (Figure 4 table):** right in 90.2% of tests with fixed guiding questions, 86.1% with free step-by-step thinking, 81.5% with neither. All three used the same rule matching. **So it does not test chosen rules against the whole rule text.** For writing the answer it used 596 output tokens against 330.
- **Size, owner:** 87 hand-made cases x 5, GPT-4o; Emcie, maker of Parlant. The authors say the cases were also used while building it (section 7). **Measured:** IF some test cases, no rate; SA no; HO no.
- **Verdict on cell: "from sellers" right; what was tested is missing.**
- **Corrected:** Parlant's makers: guiding questions passed 90.2% of 87 own test cases against 86.1% with free reasoning; whole rules against chosen rules was not tested.

### Q2. Signals and Queries, [2610.29326](https://arxiv.org/abs/2610.29326) v1
- **Paper (Table 2, section 4):** finds 91 to 93% of the needed rules, but only 32 to 34% of the rules it picks are needed (31% for simple text matching). About 105 times cheaper than asking a model about each rule. "Needed" was decided by Parlant's own model, not by people. **No task success, no answers tested.**
- **Size, owner:** 50 simulated airline talks, 36 rules, 30 of them written for the study; one author, Parlant. **Measured:** IF no; SA no; HO no.
- **Verdict on cell: missing.**
- **Corrected:** Parlant's cheap rule finder caught 91 to 93% of needed rules, so 7 to 9% were missed; whether answers improve was not tested.

### Q3. PA3, [2603.14602](https://arxiv.org/abs/2603.14602) v3
- **Cell:** whole rule text 43.0% against 35.4 to 38.5%.
- **Paper (Tables 1, 4, 10, 11; Qwen2.5-32B; flights and shop of tau-bench; 5 tries):** whole rule text 43.0; three ways of choosing rules 35.37, 37.59, 38.45; no rules 32.15; best shortened text 41.48. **The paper's own model, trained to recall the rules by heart with no rules in the prompt: 53.75% (flights 42.00, shop 65.51), with fewer words (27k against 39k).** That is the paper's main claim.
- **The gap is only in flights:** 32.0 against 19.6 to 25.6. In the shop the best choice equals the whole text (54.09 both).
- **Limits:** when a rule changed, the trained model was only slightly better than chance (App. C), so it needs new training. Other, stronger models with the whole text did better still (GLM-4.5: 67.4).
- **Owner:** University of Maryland Baltimore County and Amazon Alexa; does not sell rule choosing. **Measured:** IF no rate; SA success over 5 tries; HO no.
- **Verdict: numbers right, one-sided.** PA3 is really evidence for "Model trained for the desk".
- **Corrected:** With one mid-size model, the whole rule text (43.0%) beat chosen rules (35.4 to 38.5%); the paper's own model, trained on the rules, beat both (53.75%).

### Q4. IRMA, [2508.20931](https://arxiv.org/abs/2508.20931) v2
- **Paper:** IRMA **keeps the whole rule text** and repeats the matching rules next to the question, with a memory of the talk and a list of fitting tools. Right in all five tries: flights 30.0 against 20.0%, shop 37.4 against 26.1% (Tables 2 and 5). Right at first try about level: 52.75 against 51.4 (Table 1). The rule list alone did not help: flights 14.0% in all five tries, below the plain agent's 20.0% (Table 8).
- **Note:** the abstract's 12.7 and 16.1 points come from a reduced task set with faulty tasks removed (Tables 4 and 7).
- **Size, owner:** tau-bench flights and shop, GPT-4o, 5 tries; Arizona State University and Cisco Research. Not a seller of this design. **Measured:** IF no; SA five repeats, no rewording; HO no.
- **Verdict on cell: missing, and it is not "only the matching rules".**
- **Corrected:** IRMA kept all rules and repeated the matching ones: steadier over five tries (flights 30 against 20%), but the rule list alone did not help.

---

## 4. Rules as program code

### R1. ToolGuard, [2507.16459](https://arxiv.org/abs/2507.16459) v2
- **Own test (section 4, Figure 2):** only the **22 of 50** flight tasks where the customer asks for something forbidden: solved at first try 45.0 to 68.5%, in all ten tries 22.7 to 50.0%. Tasks where an action is allowed were not reported.
- **Rerun by others (PolicyGuard, Table 2, all 50 tasks, all four tries):** GPT-5.4 46 to 52 (**up**), Sonnet 4.6 72 to 58 (**down**), Gemini 2.5 Pro 48 to 44 (**down**). Reason given: allowed actions were blocked too.
- **Owner:** IBM Research, code open; IBM sells agent products. **Measured:** IF no; SA ten repeats; HO no.
- **Corrected:** ToolGuard raised success on 22 must-refuse flight tasks from 45 to 68.5%; in an independent rerun on all 50 tasks it helped one model and hurt two.

### R2. FORGE, [2602.16708](https://arxiv.org/abs/2602.16708) v4
- **Paper (Table 2):** first try: flights 74.7 to 81.5%, shop 86.3 to 87.4%. All four tries: flights 58.0 to 67.3, shop 71.9 to 74.6. **Up:** GPT-5.2 flights 63.0 to 77.5; Claude Opus 4.5 flights 78.5 to 86.0. **Down:** Gemini 3.1 Pro flights 82.5 to 81.0, and 76.0 to 68.0 in all four tries. Time +5% in flights, cost +4% (mine).
- **Size, owner:** 50 flight and 114 shop tasks x 4, three models; universities of Wisconsin and Texas, NVIDIA, Langroid; code open. Rules were written by the authors. **Measured:** IF no; SA four repeats; HO no.
- **Corrected:** FORGE raised first-try success from 74.7 to 81.5% in flights and 86.3 to 87.4% in the shop; one of three models got slightly worse in flights.

### R3. Four gates, [2607.07405](https://arxiv.org/abs/2607.07405) v2
- **Paper (Tables 2, 4, 6):** **up** in flights: gpt-4o-mini 29.6 to 42.0% (repeated: 30.8 to 43.1), gpt-5.2 61.2 to 71.6% (not repeated). **Down, but not clear:** shop 62.5 to 57.8% on only eight tasks, where the tools already guard themselves; the authors blame a program bug. One rule did almost all the work (161 of 161 blocks right); another was wrong in 40 of 42 blocks.
- **Owner:** an independent researcher, IIT Kharagpur, MIT; nothing sold, as far as the paper shows. **Measured:** IF no; SA five repeats; HO no.
- **Corrected:** Four program rules raised a small model from 30 to 42% in flights; one rule did nearly all the work, another blocked wrongly in 40 of 42 cases.

- **Verdict for the cell: right but vague.** "Bookings and refunds": the four gates block forbidden cancellations, baggage and passenger changes; FORGE also covers bookings and refunds.

---

## 5. Hand over when unsure

### H1. T-Tech, [2604.23855](https://arxiv.org/abs/2604.23855) v1 (the only one that really tests this design)
- **Cell:** linked, no result given.
- **Paper (section 4.2, Table 3):** a trained second model scores each step; below a limit a person takes over. Live test against staff only, 15,500 customers per group, 7 days: staff time 227 to 139 s (**-39%**), 45% of talks finished without a person, answer quality "no statistically significant difference". Against the old bot: -16%. The scorer is far from perfect: offline precision 74.7% (Table 7), so by my reading about one in four approved steps was one staff had rejected; yet 37.2% of staff rejections were acceptable steps. In use the limit is set stricter (example target 90%, section 3).
- **Desk, model, owner:** customer support at a company (credit requests, account checks); trained Qwen2.5-7B; T-Tech, own system. **Measured:** IF no; SA no; HO yes, as share finished without a person, **not** missed or needless hand-overs.
- **Corrected:** T-Tech, live test: with unsure steps passed to staff, 45% of talks needed no person and staff time fell 39%, with no measurable loss of quality.

### H2. BankGateBench, [2612.04538](https://arxiv.org/abs/2612.04538) v1
- **Cell:** missed 14 to 27%, **or** made 10 to 43% needless ones.
- **Paper (Table 2, mean of 3 runs):**

| Model | Missed | Needless | Whole sets right |
|---|---|---|---|
| Claude Sonnet 5.5 | 26.7% | 10.3% | 46.6% |
| GPT-5.6 Sol | 14.3% | 25.5% | 46.2% |
| Claude Haiku 5.5 | 16.9% | 43.0% | 29.7% |

- **What it is:** 558 made-up single decisions (338 need approval, 220 do not), rulebook of about 60,000 tokens. The question is "does a rule require a person's approval for this action?", not "am I unsure?" and not a customer talk.
- **"Leaves open: reworded questions" is partly untrue here:** 217 cases are copies with an added pressure or side remark, where the decision must stay the same (Table 6). True rewording was not tested. All three runs right: 21.7 to 44.6% of sets (Table 7).
- **Owner:** Zafin (sells banking software). **Measured:** IF no; SA three repeats and copies; HO yes.
- **Verdict: numbers right, "or" wrong.**
- **Corrected:** With a bank's full rulebook, three models each made both errors: 14 to 27% of required approvals missed, and 10 to 43% of allowed actions stopped needlessly.

### H3. Alibaba, [2605.14830](https://arxiv.org/abs/2605.14830) v2
- **Cell:** linked, no result given.
- **Paper (Tables 3 and 5, section 5.2):** live experiment on Taobao, 647 workers, 680,676 chats, 17 days in August 2024. AI took standard cases (under 10% of chats) with a worker watching. **65% of 11,069 AI chats went to a person:** 44.1% technical limit, 8.6% upset customer, 12.3% worker stepped in. Against comparable all-human chats: after a technical hand-over ratings held (-0.007, not clear) but chats took 19% longer (log estimate); after a hand-over because of anger, ratings fell 0.93 of 5 points and repeat contacts rose 6 points; **with no hand-over ratings fell 0.86**.
- **Owner:** Zhejiang, Fudan, Dartmouth, one Alibaba author; Alibaba's own system, model not found in the parts read. **Measured:** IF no; SA no; HO yes, by reason; no missed or needless rate.
- **Corrected:** Alibaba, live: hand-over kept ratings level when the AI met its limits, but not once customers were angry (0.93 of 5 points lower). Hand over early.

---

## 6. Several answers, then a vote

### V1. VOTE-RAG, [2603.27253](https://arxiv.org/abs/2603.27253) v2
- **Paper (Table I, exact match, against one search and one answer):** NQ 38.2 to 37.2; TriviaQA 60.8 to 61.1; PopQA 37.6 to 38.9; 2Wiki 14.8 to **28.6**; HotpotQA 25.8 to 29.8; StrategyQA 62.6 to 61.6. So: about level on simple questions, better on questions that join several facts. The search is widened too, so the vote's own share is not known.
- **Calls:** 3 for the search and 3 for the answer = 6 (N=3; mine). The paper states 10 for N=5 (section V-B).
- **Size, owner:** 500 questions per set, encyclopedia questions, Llama-3.1-8B; two universities in China. **Customer service: no. Measured:** IF only as wrong answers; SA no; HO no.
- **Corrected:** On encyclopedia questions, voting changed simple questions by about 1 point, but gained 4 and 14 points where several facts must be joined, for six calls.

### V2. HUMBR, [2604.11141](https://arxiv.org/abs/2604.11141) v1
- **Paper:** picks the answer closest to all others (no simple majority). Against one answer: TruthfulQA 69.5 to **80.3%** (Table 1, 8 answers); legal reading 35.1 to **54.2%**, rule use 44.4 to 53.5% (Table 2). **In use at Meta** for reading regulations, 16 answers from four models (section 5): lawyers preferred it to human drafts in 30 of 37 cases (Table 3). But "uncited references" rose, 12.4 to 25.2% (Table 4).
- **Owner:** Meta, own system. **Customer service: no. Measured:** IF yes (contradicts source: 4.7% human, 2.5% HUMBR); SA no; HO no (a limit for staying silent exists; no rate).
- **Corrected:** Meta: choosing the most typical of 8 answers gained 8 to 19 points on truth and law tests; in use, with 16 answers, for legal texts, not customers.

- **Verdict: wrong on three points:** size of gains, number of calls, and "no company we read uses it".

---

## 7. Model trained for the desk

### M1. Kakao, [2505.23006](https://arxiv.org/abs/2505.23006) v1
- **Cell:** linked, no result given.
- **Paper (Table 1):** right tool and details, same written steps, before and after training: Qwen 2.5 32B 61.6 to 88.4%, Gemma 3 27B 71.1 to 88.7%, own model 79.0 to 89.0%; GPT-4o without training 88.8%. Right format 95.1 to 98.7% (own model). Testers found it as good as or better than GPT-4o in 63.3% of cases (Table 2).
- **Desk, size, owner:** shopping and gift assistant in KakaoTalk, not a help desk; 161 talks, 2,100 turns; Kakao, own product. **Measured:** IF no; SA no; HO no.
- **Corrected:** At Kakao's shopping assistant, training lifted three mid-size models from 62 to 79% up to 88 to 89% right tool use, level with untrained GPT-4o.

### M2. T-Tech, [2611.34341](https://arxiv.org/abs/2611.34341) v1
- **Cell:** 8.6% flagged against 13.6% with simpler training.
- **Paper (Table 1, 500 talks, judge GPT-5.5, 3 runs):**

| Agent | Flagged | Meets the need | Gives a text answer |
|---|---|---|---|
| Same model, no training (Qwen3.6-27B) | **68.6%** | 89.0% | 72.3% |
| Same, better prompt | 58.6% | 84.8% | 70.9% |
| GPT-5.5, no training | 17.5% | 86.0% | 71.7% |
| Simpler training (copying GPT-5.5) | 13.6% | 80.4% | 60.2% |
| Final training (rewards) | 8.6% | **71.5%** | 88.9% |

- **Second sample, two weeks later (App. C):** 7.1 against 11.2% flagged; need met 69.3 against 77.2%.
- **"Flagged" is wider than invented facts:** it includes broken answer rules (6.3 of the 8.6%, Table 10; one answer can have several flags). Other judges give lower levels (1.5 to 9.5%) but the same order (Table 11).
- **Live test, about 17,500 talks per group:** closed without staff 63.3 to 80.8% against the old scripted bot; at least one error in 25.9 to 9.3% of checked talks. This compares with the old bot, not with an untrained model.
- **Owner:** T-Tech, own support desk for a referral programme. **Measured:** IF yes; SA no; HO share handed over, no missed or needless rate.
- **Verdict: right but one-sided.**
- **Corrected:** T-Tech: flagged answers fell from 68.6% untrained to 13.6% with simple and 8.6% with further training, but replies meeting the customer's need fell from 89 to 71.5%.

---

## Corrected "What was found" (at most 45 words each)

W1 **Checker before sending:** PolicyGuard solved 6 to 12 points more flight tasks in all four tries, but only about 1 more in shop and telecom. It checks actions. Checkers of sentences exist (RAGHalu); the papers do not say how many good answers they block.

W2 **Team of agents:** Penn: worse in 12 of 13 comparisons, at 1.4 to 3.1 times the cost, but the leader could not see the tools. Amazon: a team won only when every helper saw everything (75.6 against 67.4%). Two Amazon studies from 2024 favour teams.

W3 **Rules chosen per question:** In PA3 the whole rule text beat chosen rules (43.0 against 35.4 to 38.5%); a model trained on the rules beat both (53.75%). IRMA, repeating matching rules beside the full text, was steadier. Parlant's makers did not compare with the full text.

W4 **Rules as program code:** On simulated flight tasks success mostly rose, by 7 to 12 points on average in two studies. A rerun of a third found two of three strong models worse, by 4 and 14 points, because allowed actions were blocked too. Shops: little change.

W5 **Hand over when unsure:** T-Tech, live: 45% of talks needed no person, quality held. Alibaba, live: hand-over saved ratings at technical limits, not with angry customers. BankGateBench: every model missed required approvals (14 to 27%) and also stopped allowed actions (10 to 43%).

W6 **Several answers, then a vote:** Neither paper tested customer service. On quiz questions about level for simple ones, 4 to 14 points better for joined facts (6 calls). Meta gained 8 to 19 points with 8 answers and uses 16 for legal texts.

W7 **Model trained for the desk:** T-Tech: flagged answers fell from 68.6% untrained to 13.6 and 8.6%, but replies meeting the need fell from 89 to 71.5%. Kakao: right tool use rose from 62 to 79% up to 88 to 89%.

Where the W4 numbers come from: FORGE flights +6.8 (74.7 to 81.5, three models); four gates +12.4 (gpt-4o-mini) and +10.4 (gpt-5.2); -4 and -14 are ToolGuard with Gemini 2.5 Pro and Sonnet 4.6 in PolicyGuard's Table 2 (all four tries); GPT-5.4 gained 6.

## Fits when / extra cost (at most 20 words each)

F1 **Checker before sending:** Fits when the agent changes bookings or money. Cost: 13 to 45 seconds and 7 to 21% more per task.

F2 **Team of agents:** Fits long, branching procedures, if every helper sees everything. Cost: 1.4 to 4.7 times the money or text, slower answers.

F3 **Rules chosen per question:** Fits only when the rules are too long to show. Cost: a selection step, and sometimes a missed rule.

F4 **Rules as program code:** Fits exact rules on actions whose tools do not check themselves. Cost: almost no time; each rule needs testing.

F5 **Hand over when unsure:** Fits every desk with staff in reach. Cost: staff time; hand over before the customer is angry.

F6 **Several answers, then a vote:** Fits rare, costly questions that join several facts. Cost: 6 to 16 calls per answer.

F7 **Model trained for the desk:** Fits large desks with many past talks and stable rules. Cost: training, and new training when rules change.

## "Leaves open" lines that also need a change

- **Team of agents:** "Already well tested, so we do not repeat it" is too strong: the main negative study tested one hampered team design. Better: "False sentences. One team design tested well; a repaired one is untested."
- **Hand over when unsure:** BankGateBench did test copies with an added remark. Better: "Truly reworded questions; hand-over of questions rather than actions."
- **Several answers, then a vote:** "No help-desk study found" still holds for the two papers read. NOD (Table 1) does include a three-agent vote on service tasks: shop -4.7 to +1.4, flights -2.7 to +5.3 points against the plain agent (mine), so there is one small service test.
- **Rules chosen per question:** "Any independent test at a help desk" is not fully right: PA3 and IRMA are independent of Parlant, but run on simulated airline and shop tasks. Better: "Any test at a real desk."

## Not opened or not checked

- The thesis file (closed until 6 September 2032). Its model, tables and test details are unknown.
- Charts without printed values (ToolGuard Figure 2 is quoted from the text).
- Whether NOD, PolicyGuard and four-gate code is public now. What DeepAuto.ai and Langroid sell.
- What the known companies sell (AWS, IBM, LivePerson, Zafin, Emcie) is general knowledge, not something these papers state or I looked up.
- No study in these seven rows tested truly reworded questions.

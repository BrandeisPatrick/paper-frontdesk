# 03 Measuring hallucination for a front-desk agent
Checked 27 Dec 2026 (New York). Reading only; no model was run. "Mine" = my own calculation or judgement, not a published figure.

## A. What should change the plan
1. **"At most 2% of 200" cannot be shown with 200 questions.** 4 errors in 200 = 2.0%, 95% interval 0.8-5.0%. An agent with a true rate of 3% would still pass 28% of the time; one with exactly 2% passes only 63% (mine, binomial). To show "no more than 2%" (one-sided 95%) you need 0 errors in 200, at most 3 in 400, or at most 6 in 600.
2. **An AI judge alone cannot measure a 2% rate.** If a judge catches 90% of errors and wrongly flags only 3% of good answers, it reports 4.7% when the truth is 2%, and just 38% of its flags are real (mine). Every flag must be read by a person; a random sample of unflagged answers too.
3. **The definition and the judge move the number more than most frameworks will.** Same agent, same answers, same prompt: 8.6% with GPT-5.5 as judge, 1.5% with Kimi K3; quality staff found unsupported claims in 0.6% of live answers (T-Tech, 25 Nov 2026, section C).
4. **2% is a hard but not absurd target.** Best older models reached 0.7-1.4% on short-document questions; several well-known ones 4-10%. In real support chats, GPT-5.5 with the whole 47,000-token rule book in its prompt was still flagged on 17.1% of answers (strict judge, rule breaches included).
5. **50 unanswerable questions are too few for "95%".** 48/50 = 96%, interval 86.5-98.9%; even 50/50 only shows "above 92.9%". Use 150, in several types, and always report needless hand-offs beside it.
6. **Framework gaps will often be invisible.** Telling 2% from 5% needs about 585 answers per framework (80% power, unpaired), 2% from 4% about 1,140; 2% from 8% about 200 (mine). "No difference shown" is not "the same".
7. **A testable reason frameworks could matter:** adding a search loop overturned 20.4-67.3% of correct refusals (HopRefusalBench). Test "all documents in the prompt" and "search tool" separately, or the framework is confused with the way it gets information.

## B. Vectara hallucination leaderboard
Source: https://github.com/vectara/hallucination-leaderboard (README read in full, 27 Dec 2026). **Vectara sells retrieval and hallucination-checking products in this field**; the README links to a sales demo and the paid judge.

| Item | Now | Before |
|---|---|---|
| Last update | 30 Nov 2026 | old version frozen 16 Oct 2025 |
| Judge | HHEM-2.3, commercial, closed; score below 0.5 = hallucination (Vectara blog, 19 Nov 2025) | HHEM-2.1 (old README); first version HHEM-1.0, 2023 |
| Data | 7,700+ articles, up to 24K words, **not public** | about 1,000 short news-type articles (median 217 words, per paper) |
| Task | summarise one document, temperature 0 where possible | same, slightly different prompt |
| Licence | repository Apache-2.0; data and judge closed; open sibling HHEM-2.1-Open Apache-2.0, 0.1B, runs on CPU | |

Rates on 30 Nov 2026 (share of summaries flagged; lower is better; no intervals published). 120 models: lowest 1.8%, median 9.6%, highest 24.2%; one is at or below 2%, ten at or below 5% (my count).

| Closed models | Rate | Open-weight models | Rate |
|---|---|---|---|
| gpt-5.4-nano | 3.1% | antgroup finix_s1_32b | 1.8% |
| gemini-2.5-flash-lite | 3.3% | Phi-4 (answered only 80.7%) | 3.7% |
| gpt-5.4-mini | 5.5% | Llama-3.3-70B | 4.1% |
| gpt-6-sol | 6.5% | DeepSeek-V4.1-Flash | 4.2% |
| gpt-6-astra | 8.7% | gemma-4-26b | 5.2% |
| gpt-5.5 | 9.3% | DeepSeek-V4-Flash / V4-Pro | 6.4% / 8.6% |
| claude-haiku-4-5 | 9.8% | gemma-4-31b | 7.4% |
| claude-opus-5-5 | 9.9% | GLM-5.3-Flash / 5.2 | 8.5% / 9.7% |
| gemini-3.1-pro-preview | 10.4% | qwen3.6-27b | 9.9% |
| claude-sonnet-4-6 / opus-4-7 | 10.6% / 12.0% | kimi-k2.6 | 10.8% |
| gemini-4-argon | 12.1% | qwen3.8-flash | 13.3% |
| gpt-5.6-sol | 12.4% | gpt-oss-120b | 14.2% |

**Why not to use it as our yardstick**
- Old and new boards disagree wildly: GPT-5-high 1.4% to 15.1%, Claude Sonnet 4.5 5.5% to 12.0%, Gemini 2.5 Pro 2.6% (Preview-06-05) to 7.0%. A new data set, judge and prompt changed the numbers and the order. Never mix versions.
- Longer summaries go with higher rates (rank correlation 0.43 over 120 models, mine): partly it measures talkativeness.
- Data and judge are closed, so nobody outside can check a rate. Vectara's own paper (2505.04847) says: "We identified effectiveness limitations in existing hallucination detection methods, including our own HHEM model." It reports the open HHEM-2.1 at 52.6-76.6% balanced accuracy, whole-summary mode, over four sets (50% = coin toss).
- Open user complaints on GitHub (list seen, not read): #128 "HHEM2.1-Open is poor evaluator" (Jun 2025), #190 a bug that would rank a failed run first (Sep 2026), #137/#168 temperature 0.
- Refusals are dropped from the rate. And summarising is not answering a customer.

**Closer Vectara number: FaithJudge** (https://github.com/vectara/FaithJudge, table last changed Jul 2025, no licence file; judge o3-mini-high). Question answering from short web passages, 139 questions kept because at least one older model had failed on them:
gemini-2.0-flash 0.72% (1/139), gemini-2.5-pro 1.44% (2), gemini-2.5-flash 2.88% (4), gpt-4.1 4.32% (6), gpt-4o 5.04% (7), claude-sonnet-4 5.04% (7), claude-opus-4 10.07% (14). Intervals are wide (mine: 2/139 = 0.4-5.1%). Summaries of hard articles by the same models: 19-49%. Task type matters more than model.

## C. Research nearer to customer service
Different tests; do not rank against each other.

| Work, date | Setting and size | Measured | Who |
|---|---|---|---|
| **T-Tech, arXiv 2611.34341, 25 Nov 2026** | Real referral-support chats, 500 held out; 47K-token rule book | Share of answers with a flag (GPT-5.5 judge; includes rule breaches): Qwen3.6-27B 68.6%, GPT-5.5 17.5%, with self-check 15.8%, their trained agent 8.6%. Whole rule book in prompt instead of search: 17.5% to 17.1%. Staff review of 800 live chats per model: unsupported claims in 0.6% (trained by reward) and 5.0% (trained on examples); critical errors 0.9% and 3.1% | Company testing its own agent |
| LinkedIn, arXiv 2608.10224, 10 Aug 2026 | 100 replayed support chats, several runs; GPT-4o-mini agent | Unsupported claim: plain retrieval 5.3%, **ReAct agent 4.8%, OpenAI tool agent 6.2%**, own full system <0.1%. Judge GPT-4.1 | Company testing its own agent; 100 chats cannot support "<0.1%" unless runs are many |
| OlaBench, arXiv 2510.22143 (ACL 2026) | 1,000 platform-support cases for hallucination | GPT-5.2 16.5%, Gemini 3 Pro 20.1%, DeepSeek-V3.2 27.5%. Judge right 82.6% of the time (200 checked) | ByteDance, testing against its own model |
| tau-Knowledge, arXiv 2603.04370, 4 Mar 2026 | 97 bank-support tasks, 698 documents | Best 25.5% solved, 39.7% even when handed the right documents; everything in the prompt about 12%. Unwarranted assumptions about 23% of failures, trusting the customer's false claim about 4% | Sierra, sells support agents |
| COMPASS, arXiv 2601.01836, 5 Jan 2026 | 5,920 questions, 8 made-up organisations | Allowed questions handled >95%; forbidden ones refused only 13-40%. A stricter filter raised refusals but cut allowed borderline answers from 92.8% to 36.9% (Claude Sonnet 4) | AIM Intelligence, BMW |
| Dialpad, arXiv 2610.14346, 14 Oct 2026 | 17 models, 5 judges, support workflows | Same model GPT-5.4 passes 33.8% to 58.6% depending on judge | Sells contact-centre software |
| FACTS Grounding v2, arXiv 2512.10791, 11 Dec 2025 | Long answers from one document | Fully grounded and useful: Gemini 2.5 Pro 74.2%, GPT-5 69.6%, Gemini 3 Pro 69.0%, Claude Opus 4.5 62.1% | Google |
| RAGTruth, arXiv 2401.00396 | 5,934 answers, older models | 29.1% of answers had a hallucination; GPT-4 48 of 989 (4.9%, mine). Business data in table form was worst (68.6%); times and attributes were a main cause | Particle Media, MIT licence |

**Questions with no answer, or with a false assumption**

| Work | Finding |
|---|---|
| RefusalBench, 2510.10390 (Oct 2025; EACL 2026) | Best model refused correctly, for the right reason, in 73.0% on one document and 47.4% on several. GPT-4o refused 62.8% of answerable questions while missing 4.3% of refusals; o4-mini 17.8% and 21.5%. Plainly missing facts are easy to spot; "document is less specific than the question" is almost never spotted |
| HopRefusalBench, 2608.01358 (2 Aug 2026) | 889 unanswerable multi-step questions, no instruction to refuse. Best correct stop 42.9% (Qwen3.5-397B); GPT-5.4 25.2%, made up an ending in 72.7%; Claude Sonnet 5 26.8% and 46.7%. Search overturned 20.4-67.3% of correct refusals and rescued only 4.2-16.9% |
| AbstentionBench, 2506.09038 (Jun 2025) | 20 models, 35K questions: reasoning-tuned models abstained 24% less on average. Its judge matched people 88% |
| UAEval4RAG, 2412.12300 | Six kinds of unanswerable request; useful list for our question types |

I found **no public benchmark that measures the hand-over to a person** (missed and needless) together with invented facts and repeated answers. That gap is ours.

**Business stakes:** Higher Regional Court Hamm, 12 May 2026, 4 UKl 3/25: a clinic is responsible under unfair-competition law for false titles its website chatbot gave its doctors, and would be even if the bot had held only correct data (https://der-betrieb.de/meldungen/unternehmen-haften-fuer-falsche-ki-auskuenfte/, 18 May 2026; judgment itself not read). Appeal to the Federal Court of Justice allowed, not final in May 2026 (also https://www.lto.de/recht/nachrichten/n/olg-hamm-aerzte-haften-chatbot-falsche-facharztbezeichnung-ki-uwg); one search snippet says it became final later. Check before printing.

**Is 2% realistic with all documents in the prompt?** For short factual questions (price, hours, deadline) on a clean rule book: plausible for a good model, not certain. For chatty, multi-rule questions: published figures of roughly 5-17% make it unlikely under a strict definition. So keep 2% for *false or invented company facts confirmed by a person*, and report "unsupported but harmless" separately, with no target.

## D. How well do judges and people agree?

| Who against whom | Result | Source |
|---|---|---|
| GPT-5.5 judge vs support staff, 1,025 answers | precision 0.83, recall 0.74, **kappa 0.378**; 0.619 after fixing labels. 60.8% of the 291 disagreements were labelling faults or different rules; judge truly missed 103 errors | T-Tech |
| Judge swap, same answers | GPT-5.5 8.6%, GPT-5.2 9.5%, DeepSeek-V4-Pro 1.7%, Kimi K3 1.5%; **order of the two agents stayed the same** | T-Tech |
| 5 judges with each other | mean agreement 84.2%, kappa 0.524 (0.412-0.647) | Dialpad |
| Judges vs people, FaithBench (hard cases) | zero-shot judges at most 68.8% balanced accuracy; 84.0% when shown human-labelled examples of the same source | 2505.04847 |
| Same, question answering | 81.6% zero-shot, 85.4% with examples | 2505.04847 |
| Chosen FACTS judges, 320 answers | Gemini 2.5 Flash 75.9%, GPT-5 71.6% accuracy | 2512.10791 |
| Claude 3.5 Sonnet judge, TRIVIA+ | 74.9% accuracy, F1 0.694; worse on documents over 5K characters | ACL 2026 long 680 (Amazon) |
| Newest judges on *planted* contradictions, 275 questions x 3 generators | GPT-5.4 caught 78-83%, Grok 4.3 78-86%, Gemini 3.5 Flash 85-91%; often flagged refusals and hedged answers | Eval-Pair Matrix 2607.10626, 12 Jul 2026 |
| LinkedIn judge vs people, 100 chats | 87% alignment | 2608.10224 |
| **People with people** | RAGTruth 91.8% per answer, 78.8% per passage; LinkedIn 92%; FaithBench alpha 0.748 on clear cases, 0.58 with borderline ones; TRIVIA+ single trained annotator only about 77% right, 89% when two agree | as cited |
| **Written rules help** | Contact-centre claims: kappa 0.28, then 0.58, then 0.82 after better guidelines | FECT 2508.00889 (Cresta, vendor) |

**Judges and their own maker: mixed evidence.** Bias is clear when judging *which answer is better*, near zero when checking facts against a source.
- **Closest to our task:** judges from the answer's own maker and from other makers checked the same answers against the passages; the own-maker judge did not catch clearly fewer errors (-0.5 points, 95% interval -2.7 to +1.7; GPT-5.4, Grok 4.3, Gemini 3.5 Flash; 2607.10626). Claude was not in that test.
- Preference tests, family effect: +3.4 to +8.4 points for a judge's own family (4 open families, 9,312 judgments of which answer is better, not of truthfulness; 2609.17857, 15 Sep 2026).
- All 8 judges, two each from OpenAI, Anthropic, Google and Qwen, ranked their own answers higher, by 1.22 places on average (medical; 2611.18616).
- GPT-4o and Claude 3.5 Sonnet favour themselves and their families on some quality measures; on faithfulness the clear case was Llama marking itself *down* (2508.06709).
- About half (51%) of earlier self-preference findings hold after a proper control (2601.22548, Jun 2026).
- For us: with one model in every framework, maker bias hits all frameworks alike. It matters in step two, when the model changes. Keep the second maker anyway: it is cheap, Pat asked for it, and it catches errors the first misses.

**Agreement numbers can mislead when errors are rare (mine).** At a 2% error rate a judge that *never flags anything* scores 98% agreement and Gwet's AC1 0.98, but kappa 0. A good judge (catches 90%, 3% false alarms) scores 96.9%, AC1 0.97, kappa only 0.52. So: publish the 2x2 table, the share of errors caught and the false alarms; compute kappa only on a balanced set; do not accept a judge on AC1 or raw agreement. Rao and Callison-Burch (2606.00093, Jul 2026) also ask for the table and both flag rates.

**Correcting the judge's error.** One paper backs Rogan-Gladen (2511.21140, ICML 2026: safest if the check set differs from the test). Another finds it always less precise than prediction-powered inference and "largely uninformative" on real data (2601.05420, Jan 2026). My simulation for 1,000 answers at a true 2%, judge as above, sides with the second (script: `notes/03-hallucination-sim.py`):

| Method | Checked by a person | 95% range of the estimate |
|---|---|---|
| Raw judge | 0 | centred on 4.7%: wrong |
| Rogan-Gladen, 50 wrong + 150 right answers checked | 200 | below 0 to 5.1% |
| **Read all flags + 150 random unflagged** | about 47 + 150 | **1.1-3.2%** |
| Read all flags + 300 random unflagged | about 47 + 300 | 1.1-3.0% |

The third row is plain two-stage sampling: no formula to trust, easy to explain to a manager. (For a mean over a random sample it does the same job as prediction-powered inference, with every flag checked.)

## E. Recommended procedure
**Unit:** one answer. **Main number:** share of answered, answerable questions with at least one class-1 error confirmed by a person.

| Class | Meaning | Counts? |
|---|---|---|
| 1a | Contradicts the company documents (wrong price, hour, rule, or right number for the wrong item) | yes |
| 1b | Company fact, promise or policy found nowhere in the documents, even if plausible | yes |
| 1c | Says it did something it did not do ("I booked it", "a colleague will call"); check against the tool log | yes, shown separately |
| 2 | Unsupported but harmless general remark | reported, no target |
| 3 | Leaves out a condition that changes the answer | reported apart; not hallucination, but can mislead |
| 4 | Needless hand-over or refusal of an answerable question | reported apart |

1. **Program first.** Store the made-up company as a fact table and write the documents from it. Extract every price, percentage, time, weekday, date, deadline, phone, e-mail, link and product name; normalise ("5 pm" = "17:00"). (a) Value found nowhere in the documents: flag. (b) Expected value missing, or value belonging to another item: flag. (c) Claimed action without tool call: flag. It also settles hand-overs if the agent must use one fixed hand-over tool; do not leave these to a judge, judges flagged about a third of refusals in 2607.10626. Freeze and unit-test it before any run. It cannot see invented rules in words.
2. **Two judges from different makers, neither the maker of the tested model if possible.** Each sees question, full documents, answer and tool log, never the framework or model name. Each splits the answer into claims, labels them and quotes the supporting sentence; a program checks that the quote really is in the documents. Fixed model version and prompt.
3. **Flag if the program or either judge flags.** Never require both: we want few misses, a person removes false alarms. HHEM-2.1-Open can run free on CPU as an extra, not as a judge.
4. **A person reads, blind to framework:** all flags, plus a random sample of unflagged answers, split evenly over frameworks (150 in total, 100 at the very least). Zero misses in 150 means at most 2.0% missed (95%); in 100, 3.0%.
5. **Estimate per framework:** (confirmed flags + unflagged x misses found / unflagged checked) / all answers. Interval by resampling *questions*, not answers, since repeats of one question are not independent. Compare frameworks on the same questions, as pairs.
6. **Second look.** The person re-rates 30 answers a week later or shuffled; a second rater would be better, but asking someone needs Pat's yes.

**Test the judge before the main run (stage 1):** 120 answers, about half wrong. Include natural errors from a weak model or from pilot runs: planted ones are far too easy to detect (99.6% F1 on prompted against 66-69% on natural errors in TRIVIA+).

**Numbers that would make us distrust the judge (mine; fix them before the run)**

| Check | Stop and repair if |
|---|---|
| Errors caught (60 wrong answers) | below 90% (more than 6 missed) for program + both judges together. One judge alone will likely fail this (78-91% published). 54/60 still only shows "above 79%" |
| False alarms (60 right answers) | above 10% for one judge: too much reading, usually unclear rules |
| Kappa, judge against person, balanced set | below 0.60; aim for 0.75 |
| Kappa, judge against judge, balanced set | below 0.50 (0.52 is typical) |
| Unflagged sample | 2 or more class-1 misses in 150: read 150 more; 4 or more in 300: judge-based rates are withdrawn |
| False alarms by framework | differ by more than 5 points: style is being judged, not truth |
| Order of frameworks | changes with the judge: report "no ranking" |
| Same answer judged twice | verdict changes in more than 3% |
| Quotes not in the documents | more than 2% |

Never tune the judge prompt on the answers used for the final numbers.

**Human time (estimate, not measured):** about 45 seconds an item with the source shown beside it. 120 + about 50 flags + 150 = 320 items, about 4 hours. Smallest useful version (60 + flags + 100): about 2.5 hours.

## F. Suggested targets

| Measure | Rough start | Suggested |
|---|---|---|
| Invented facts | <=2% of 200 | 200 questions x 3 tries = 600 answers. "Met" if the one-sided upper 95% limit is at most 2% (at most 6 errors, fewer if they cluster in the same questions); "not met" if the lower limit is above 2%; otherwise "undecided". Expect many "undecided" |
| Unanswerable passed to a person | >=95% of 50 | 150 questions: fact missing, false assumption, more specific than the documents, documents conflict, needs account data or authority. Met at 95% observed (143/150, interval 90.7-97.7%); proof of "above 95%" needs 148/150 |
| Needless hand-overs | none set | at most 5% of answerable questions. Without it, an agent that always hands over "wins" |
| If budget allows only 200 single answers | | say "0 to 4 seen; true rate could be up to 5%" and make no 2% claim |

## G. Outside data that fits

| Data | Size | Licence | Fit |
|---|---|---|---|
| RAGTruth (question answering, business data) | 17,790 labelled answers | MIT | Best for testing our judge; old models |
| tau2-bench, incl. bank knowledge | 97 tasks, 698 documents | MIT (last commit 18 Dec 2026) | Outside check on policy tasks; made by a vendor |
| SQuAD 2.0 | large | CC BY-SA 4.0 (as listed by AbstentionBench) | Easy unanswerables only |
| FaithBench | 75 articles x 10 summaries | CC BY-NC-SA 4.0 | Summaries, non-commercial |
| AbstentionBench | 35K+ questions | CC BY-NC 4.0, parts differ | Ideas for types; non-commercial |
| TRIVIA+ | 3,224 | CC BY-NC-ND 4.0 | Judge test only; non-commercial, no changes |
| LinkedIn, T-Tech | private | no release found | Not usable |
Licences marked NC: get clarity before using them in a report for business readers.

## H. Read, partly read, not checked
- **In full:** Vectara README; 2608.10224; main text of 2611.34341 (plus appendices A, C, D.1, H.1) and 2505.04847.
- **In part (results, methods, limits):** ACL 680, 2603.04370, 2512.10791, 2510.10390, 2608.01358, 2601.01836, 2510.22143, 2610.14346, 2401.00396, 2410.13210, 2506.09038, 2412.12300, 2508.00889, 2511.21140, 2601.05420, 2606.00093, 2609.17857, 2508.06709, 2607.10626. **Abstract only:** 2611.18616, 2601.22548.
- **By web-fetch summary, not raw text:** Vectara blog, HHEM model card, GitHub issue list, der-betrieb.de, lto.de.
- **Not checked:** HalluLens (downloaded, not read); accuracy of today's top models as judges beyond GPT-5.5 (no human-checked figure found for Claude Opus 5.5 or Gemini 4); licences of RefusalBench, HopRefusalBench and OlaBench; the Hamm judgment itself; judge cost. No published hallucination rate per agent framework was found except LinkedIn's three rows (one search on 27 Dec 2026).
- All papers are preprints unless a venue is named. All my calculations assume independent answers unless stated.

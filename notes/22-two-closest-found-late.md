# Two close studies found by the fourth search (read 27 December 2026, about 21:47 New York time)

## 1. Retrieval-Verified Generation (RVG)
Jooyoung Kim, independent researcher, preprint version 1, 30 October 2026, https://doi.org/10.5281/zenodo.23796302, CC BY 4.0. Code Apache-2.0; the evaluation records are private. The author built the system that is tested. Not peer reviewed.
Read: the full text except the appendix tables.

- **Designs compared:** plain look-up (one search, best 10 pieces, same writer), the author's own design (look-up, a judge model checks every sentence, rewrite once, second try with more evidence, else hand over to a person), and plain look-up with a filter that keeps the same share of answers.
- **Data:** 13 document collections in six languages, 1,000 questions each, asked three times live; 12,658 reworded questions; 4,000 questions on 5.23 million Wikipedia passages. Public question sets, not a service desk.
- **False answers (13 collections, first run, graded by a model):** 8.4% with the author's design, 13.6% plain, 9.5% with the filter at the same share answered. At 5.23 million passages: 6.2% and 8.0%.
- **Same question three times:** the decision (answer or hand over) changed for 10.6% of questions, 3.1% with plain look-up, 11.8% with the filter.
- **Reworded:** same decision in 89.6% (plain 96.0%, on half of the set). Where both wordings got an answer, it was the same in 85.2% (plain 76.8%).
- **Hand-over:** 15.5 to 37.7% of answerable questions in six of seven sets (74.4% in TechQA). About two thirds of the withheld drafts were correct. Of questions without an answer in the documents, 76.9 to 89.2% were handed over.
- **The author's own main point:** at the same share answered, the design is not more accurate than plain look-up with a filter. The gain comes from answering less.
- **Limits named by the author:** graded by models only, one combination of models (writer Claude Haiku), one rewording per question written by the same model family, no human study, private records.

## 2. Evaluating Reliability in Conversational AI Agents for E-Commerce
José Pinheiro, master's thesis, University of Porto, 17 July 2026, https://hdl.handle.net/10216/176641
Read: goals, test set, results on rewording, limits.

- **Designs compared:** one agent with all tools; a planner with a critic before each action; specialised agents with a router and a judge that decides when to stop.
- **Data:** a web shop with about thirty invented products; 58 questions and 31 rewordings in 17 groups; two older models (gpt-3.5-turbo, gpt-4o-mini); each question asked once.
- **Correct (original questions):** 0.872 and 0.956 (one agent), 0.960 and 0.862 (critic), 0.968 and 0.976 (specialised).
- **Groups with different correctness after rewording, of 17:** 5 and 0 (one agent), 3 and 3 (critic), 2 and 1 (specialised).
- **Limits:** one run per question, answers judged by hand by the author, passing to a person not measured.

## What this changes in the plan
- The sentence "We found no paper that compares designs on all three" is wrong and is replaced. RVG does so for two designs and a filter, on public question sets.
- What we still did not find: a study that compares the main designs (one prompt, look up, guided steps, approved text, checker) at service desks on all three.
- RVG supports our rule that "better" needs few false answers and no extra needless hand-overs.
- Suggested for the design check after Pat's yes, at no extra cost: show each design also at the same share of questions answered.

## Other reviews found by the fourth search (abstracts only)
- "RAG Agentic AI as Digital Frontline in Service-Based Organizations" (Journal of Digital Business and Innovation Management, June 2026): systematic, 61 papers 2020 to 2026, three themes. The nearest in topic. Read in full before writing.
- "Institutional Document Chatbots for User Support" (Nexus Science Review, October 2026): 23 sources, narrative. Calls for matched questions, a fixed model, independent reference answers, blind grading.

## Corrections and additions (27 December, about 22:10, after the critics' round)
- RVG, same 13 sets, per 100 answerable questions: answered 73.7 (checker) and 93.0 (plain); right answers 67.6 and 80.4; false 8.4% (229 of 2,731) and 13.6% (468 of 3,444). TechQA, the one set of real IT support questions: answered 112 and 276 of 314; false 28.6 and 39.9%. The author says that the AI grader counts about 3 points too many errors on both sides.
- RVG's checker sits on plain look-up. Our design 6 sits on the whole handbook in the prompt, so the two results cannot be compared directly.
- Porto thesis, wrong answers with the newer model: 2, 8 and 0 of 58 (one agent, critic, specialised). Temperature 0.9 for the main agents and one run per question, so an effect of wording cannot be told from chance.

## 3. The Harness Is the Model (bank study)
Mehmet Murat Huyut, Kuveyt Türk Participation Bank and Bilgi University, 4 November 2026, https://arxiv.org/abs/2611.06116. Read: the main text.
- Five designs, same rules and tools: fixed pipeline, free tool loop, rules only by search, long customer memory, checker by the same model. Four open models, 156 cases in 39 variants, two wordings, two pressure levels; 3,120 talks of two turns. Plan fixed before the main run (one amendment after a pilot). Scored by a program from the actions.
- Broken rules: 9.6% free loop, 6.4% with checker (24 against 4 pairs, p < 0.001), 11.5% rules by search (p = 0.10; 17.1% when the right rule was not found), 11.1% long memory. Refusing too much: 1.6% without and 1.4% with the checker. Checker: 1.8 times the input.
- By model: spread between best and worst design 11.5, 8.3, 3.8 and 1.9 points. Interaction p = 0.07: a pattern, not proven.
- 26% of the violations came with a message to the customer that denied the action (AI judges, 100 checked by a person).
- Leaves open: false sentences in general, the same answer again (two wordings, not reported apart), hand-over.

## 4. From Deterministic Routing to Agentic Systems (IKEA)
IKEA Retail staff, 18 December 2026, https://arxiv.org/abs/2612.30628. Read: results and limits.
- Two weeks of real calls in Australia, Italy, Sweden; fixed steps against a free agent. Only relative changes: calls contained +148%, handed over -16%, called again within 30 minutes +20%, median waiting time +110%, model cost per talk about 1.8 times.
- Limits named by the authors: the two used different models (Gemini 3.1 Flash Lite and Claude Haiku 5.5), analysed after the fact, no check of answer quality, no absolute figures.

## 5. Medicare questions put to public assistants
The Gerontologist 2024, https://pubmed.ncbi.nlm.nih.gov/38832398 (summary only read). Summer 2023: Bard 96.3% and ChatGPT-4 92.6% right on general Medicare content, people on Medicare twenty years earlier 53.0%. Asked again 4 to 6 weeks later: Bard and Alexa the same, ChatGPT-4 slightly lower. Two conference summaries report the same study. Our earlier note that nothing had been published on Medicare advice by such assistants was wrong; the record had been found and dropped by a word rule.

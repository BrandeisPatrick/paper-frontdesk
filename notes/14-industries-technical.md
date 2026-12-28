# 14. Engineering desk (in full), other technical industries (one number each)

Checked 28 Dec 2026 (UTC). Not legal advice. Scope was cut by the coordinator during the work: engineering in full, the other six as one short paragraph each.
Marks: [P] read on the source itself (full or the parts used), [S] only from a search summary, [V] the maker or seller of a product says it, [J] my own judgement.

## 1. What changes the plan

1. **The agent framework is probably not the big factor for this desk; having the right document is.** Best study found: 70 inspection questions from seven public documents, three small models, July 2026. Without the document 56-64% of answers were unacceptable. With search over the document: 7%, 10%, 19%. The three models stayed within 0.22 points (scale 1-5) of each other when given search. [Samsami & Sayed](https://engrxiv.org/preprint/download/7545/12318/10616) [P]. It compared models, not frameworks.
2. **Do not build the desk from public rules alone. Models already know them.** In the same study, without any document, models scored 3.49 and 3.82 of 5 on two OSHA texts, but 1.70 on drawings of one bridge project. An agent that never opens the handbook could look good on OSHA questions. So most answers must be made-up project facts, and some must be **stricter than the public rule on purpose** (section 7).
3. **No count of what people ask an engineering front desk was found.** The mix in section 7 is our design, not a measured mix. The paper must say so.
4. **"Same question, different answer" is measured for technical parts:** 100 questions, five model set-ups, three tries each: in 66 of 500 cases (13.2%) the tries did not agree. [Report, 11 Oct 2026](https://www.robotics247.com/article/report-reshape-automation-finds-that-leading-ai-models-score-at-most-52-on-industrial-parts-questions) [P, V: Reshape sells a competing agent and wrote the questions and the answer key].
5. **80 / 8 / 40 questions are too few for a 2% claim about this desk alone.** With no error at all, the 95% range still reaches 4.5% for 80 answerable and 36.9% for 8 unclear questions; 40 of 40 handed over shows only "at least 91.2%". Eight unclear questions can be described, not scored. (Exact binomial, own arithmetic, one try per question.)
6. **No documented case was found of an engineering firm's front-desk bot causing loss.** Say "none found". Do not borrow the lawyers' cases.

## 2. What "front desk" means in engineering

| Kind | Typical questions | Evidence | Good to test? [J] |
|---|---|---|---|
| **A. Technical question on a project's own documents** (often a written "request for information", RFI) | "Which bolt grade is on sheet S-2?" "Which revision is current?" | 1,362 projects, 1,083,807 RFIs, 796 per project, first reply after 6.4 days on average, median 9.7 days. About 8 hours and $1,080 each: an *estimate* from talks with three firms. [Navigant, Apr 2013](https://www.cmaanet.org/sites/default/files/resource/Impact%20%26%20Control%20of%20RFIs%20on%20Construction%20Projects.pdf) [P] | **Best.** One right answer, in a document |
| **B. Permits and inspections** (city counter, or a firm asked about them) | "Do I need a permit or stamped drawings?" "Which appointment?" | Portland, Oregon built its permit bot from [over 2,400 real help-desk contacts](https://www.portland.gov/digital-services/news/2025/7/2/one-conversation-time-digital-services-presents-ai-chatbot-public) and tested with [177 scenarios](https://www.usdigitalresponse.org/resources/streamlining-building-permit-appointments-with-ai) sorted by experts. No accuracy figure published [P] | Good, but rules differ by town |
| **C. Code questions** | "Minimum room temperature?" | The code publisher's own bot: 45,000+ questions, about 3,000 a month, Mar 2025 ([slides](https://www.calbo.org/sites/main/files/file-attachments/icc_ai_webinar_03.18.25.pdf)) [P, V] | Risky: most code texts are protected |
| **D. New client intake** | Services, area, fee for a site visit, documents to send | Only sellers' pages found | Easy; low harm |
| **E. Drawing and document requests** | "Send me the as-built plans" | Only general city pages found | Good: tests who may receive what |
| **F. Site safety calls** | "Trench wall is cracking" | None found | Must go to a person or 911 |

**Most common: not known.** RFIs (A) are the only kind with large counts, but they usually go through project software, not the phone. **Most testable: A**, with D and E to make it a real reception desk [J]. One highway study called 13.2% of RFIs "not justifiable", a group that includes questions already answered in the contract documents (quoted by Navigant) [P]. That part suits an agent.
**Phone or chat:** no figures found for engineering. RFIs are written. We test text.

## 3. Published numbers on wrong answers

| Source | What was asked | Result |
|---|---|---|
| Samsami & Sayed, preprint, 9 Jul 2026 [P] | 70 questions, 7 public documents (Connecticut, OSHA, federal highways). Claude Haiku 4.5, GPT-4o mini, Gemini 2.5 Flash, 600 answers, AI judge checked against a licensed engineer on 75 answers (correlation 0.77) | Unacceptable: 56-64% without document; with search 7% (Claude), 10% (GPT), 19% (Gemini). Whole document beat search by only 0.11-0.17 points. Weak point: 66 of 70 questions were simple look-ups |
| [DesignQA](https://arxiv.org/pdf/2404.07917), MIT and Autodesk, 2024 [P, main table] | 1,449 questions in the paper (1,451 in the data page) on a student racing-car rule book | Quote a named rule: 0.885 of 1 with the whole book in the prompt, **0.186 with simple search** (GPT-4o). Our reading: simple search is weak at finding a rule by its number |
| [AECBench](https://arxiv.org/pdf/2509.18776v3), Jan 2026 version [P, tables] | 4,800 questions on Chinese building practice, nine models | Rules in plain text 54-84% right; rules in **tables 35-63%** |
| [AEC-Bench](https://arxiv.org/pdf/2603.29199), Mar 2026 [P in part, V: Nomic] | 196 tasks on real drawing sets; coding agents with and without Nomic's tools; one try each | Answers about details: 36-61 of 100, with its tools 71-86. Checking supplier papers: at most 23.1. Tools helped finding, not judging |
| [UpCodes study](https://marketing.up.codes/hubfs/Whitepapers/UpCodes-Copilot-Accuracy-Study.pdf), Oct 2025 [P, V] | 43 code questions | Own product 93%, 57 points above the average of ChatGPT-5, Gemini and Microsoft Copilot |
| Code publisher ICC, Mar 2025 [P, V] | Not stated | Own bot "85%+" at launch; ChatGPT 3.5 under 30%, right source under 10% |
| [Structural beams](https://arxiv.org/pdf/2507.02938), Sep 2025 [P in part] | 8 beam problems, load at many places, each asked **500 times**, Llama 3.3 70B | Right 87.1% (one point load), 73-76% (mixed loads), under 10% in the worst case. Same question, different result. **Calculations must go to an engineer** |
| [Safety exam](https://arxiv.org/pdf/2411.08320v1), Nov 2024 [P in part] | 385 multiple-choice questions, 5 tries | GPT-4o 84.6% right; changing the instruction moved it by up to 7.9 points. Repeats mostly agreed |

Nothing found that repeats *reworded* questions on engineering documents. That is a real gap our test could fill.

Law and accounting offices (same sector), one line each: paid legal research tools made things up in 17-33% of 202 questions ([Stanford, 2024](https://arxiv.org/pdf/2405.20362) [P]). Accounting: a March 2024 newspaper test found tax bots often wrong, but reports disagree on the rate [S].

## 4. Real failures

- **Expert engineer, Watson Grinding explosion, Houston.** The engineer 3M hired wrote parts of his report with ChatGPT; one prompt was "Show how 3M is 0% at fault". 300 pages of prompts came out. 3M took him off its witness list. The jury found 3M negligent and the court awarded $61.5 million. [CBS, 18 Sep 2026](https://cbsnews.com/news/ai-expert-witness-lawsuit-trial) [P]. The award is **not** the cost of the AI use.
- **Deloitte Australia**, Oct 2025: repaid the last part of an A$440,000 contract after false references in a report made with AI ([The Register](https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/)) [P]. Consulting, not engineering, not a desk.
- **Building officials' own list of wrong AI answers**, started 23 Apr 2026: a made-up "10 feet" limit for a 4x4 deck post; mixed-up years of the electrical code ([forum](https://www.thebuildingcodeforum.com/forum/threads/ai-code-fails-share-your-examples-here.39570/)) [P]. Stories, no loss stated.
- The American civil engineers' magazine (Nov 2026) tells of an expert thrown out for false references. It names nobody. **Do not cite as a real case.**

## 5. When a person must answer

| Duty | Source |
|---|---|
| Only a licensed person may practise engineering, or be paid for it. This covers "consultation", "evaluation" and "expert engineering opinion", not only drawings | Texas [1001.003](https://texas.public.law/statutes/tex._occ._code_section_1001.003), [1001.301](https://texas.public.law/statutes/tex._occ._code_section_1001.301) [P, reprint] |
| AI is a tool. The licence holder must review the output and answers for what they sign | [Texas board, 14 Nov 2024](https://www.pels.texas.gov/nm/2024/pao-71-response.pdf) [P]; [national position 6.10, 2025](https://dopl.idaho.gov/wp-content/uploads/2026/01/IPELS-AI-Statement.pdf), not law in Idaho [P] |
| Above a set size, a licensed designer is required. Limits differ by state; Nebraska: many homes from 10,000 sq ft, offices from 3,000 sq ft | [Nebraska board](https://ea.nebraska.gov/do-i-need-architect-or-professional-engineer-my-project) [P] |
| A registered professional engineer must design: wood pole scaffolds over 60 ft, frame scaffolds over 125 ft; and must approve trench protection that follows none of the standard options | [29 CFR 1926.452](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.452), [1926.652](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.652) [P] |
| A work death must be reported to OSHA within 8 hours, a hospital stay within 24 | [29 CFR 1904.39](https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.39) [P] |
| Gas smell: the gas company must have a plan for receiving and answering such calls. Great Britain goes further: a "continuously staffed telephone service" | [49 CFR 192.615](https://www.law.cornell.edu/cfr/text/49/192.615); [UK rule 7](https://www.legislation.gov.uk/uksi/1996/551/regulation/7) [P] |

No rule was found that speaks of chatbots at engineering firms. Closest: Oregon's lawyers may use intake bots, but the bot must not give legal advice ([Opinion 2026-208](https://www.osbar.org/_docs/ethics/2026-208.pdf), Feb 2026) [P in part]. Safe reading [J]: the agent may **repeat** what a released document says. It may not **judge** whether something is safe, enough, or allowed.

## 6. Open material

**May be used**

| Document | Date, size | Licence, as seen |
|---|---|---|
| OSHA Construction Industry Digest, [2202-09R](https://www.osha.gov/sites/default/files/publications/OSHA2202.pdf) | 2015, 80 pages, about 17,800 words | Page says "public domain ... may be reproduced" [P] |
| OSHA Guide to Scaffold Use, [3150](https://www.osha.gov/sites/default/files/publications/OSHA3150.pdf) | 2002, 73 pages, about 29,600 words | Same words [P] |
| OSHA construction rules, 29 CFR 1926: [501](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.501) falls, [502](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.502) guardrails, [651](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.651) digging, [1053](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.1053) ladders | Read 28 Dec 2026; each web page 2,300-3,500 words with menus | [OSHA letter of 1992](https://www.osha.gov/laws-regs/standardinterpretations/1992-09-15): rules are public domain [P] |
| [2010 ADA Standards](https://www.ada.gov/law-and-regs/design-standards/2010-stds/) (ramps, doors, parking, stairs) | 15 Sep 2010, about 75,000 words | No licence line found on the page. US government works have no US copyright ([17 USC 105](https://www.law.cornell.edu/uscode/text/17/105)) [P] |
| Military building criteria, [UFC 1-200-01](https://www.wbdg.org/FFC/DOD/UFC/ufc_1_200_01_2022_c4.pdf) | 2022, change 4 | "Approved for public release", but copyrighted parts inside need permission [P] |
| [NIST papers](https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications); USGS data | - | Free in the US; **not** NIST "standard reference data" [P] |

**May not be used**
- Building codes of the International Code Council (IBC, IRC) and ASTM standards. On 7 Apr 2026 a US appeals court found that a website showing ASTM standards named in law is *likely* fair use. This is an early ruling, about one website, not a free licence ([Copyright Office summary](https://www.copyright.gov/fair-use/summaries/ASTM-v-UpCodes-Inc-172-F-4th-253-3d-Cir-2026.pdf)) [P].
- Treat as protected, licence pages not opened (UNVERIFIED): ASCE 7, ACI 318, AISC, NFPA 70, ASHRAE, AWS, ISO, engineering licence exam questions.
- EPA web pages: free for "non-commercial, scientific and educational" use; commercial use may be protected [P]. Avoid.

**Open question sets**

| Set | Size, date | Licence | Fit |
|---|---|---|---|
| [TechManualQA-700](https://zenodo.org/records/17410809) | 700 from 20 manuals, Oct 2025; look-up, step-by-step, **unanswerable** | CC BY 4.0 (the manuals keep their makers' rights) | **Best outside check.** AI-written, checked by two people |
| [Agri-Query](https://github.com/julius-gun/agriquery) | 108 on one farm machine manual, half unanswerable, Mar 2026 | MIT-style text in the code; manual not covered | Small, good idea |
| [AEC-Bench](https://huggingface.co/datasets/nomic-ai/aec-bench) | 196, Apr 2026 | Apache 2.0 | Drawings, not desk talk |
| DesignQA | 1,451, 2024 | **No licence found**: do not reuse | Rule book |
| AECBench | 4,800 | CC BY-NC (no commercial use) | Chinese codes |
| [Wisconsin codes Q&A](https://huggingface.co/datasets/carlscape/wisconsin-building-codes-qa) | 13,200, Jul 2025 | MIT on the card; may contain protected code text | Avoid |
| TechQA | see note 07 | Apache 2.0 | Computer support, not engineering |

None has reception questions with a hand-over to an engineer. We must write our own.

## 7. Proposed made-up engineering desk

"Northgate Bridge & Building Engineers" (placeholder; check that no real firm has the name). A 25-person civil and structural firm, licensed in one **invented** state, so no real state law is misquoted. Handbook of about 3,000-4,000 words from one fact table:
- **Office sheet:** hours, area served, services, fees, how to send an RFI, who may get drawings.
- **Two invented projects:** a footbridge and a clinic extension, each with sheet list, revisions, materials, inspection dates, site rules.
- **Short extracts from OSHA and ADA texts**, word for word, with section number.

**80 answerable**

| Kind | Number | Fixed answer from |
|---|---|---|
| Office and intake | 15 | Office sheet |
| Project documents: material, size, date, contact | 25 | Project sheets |
| Tables and "which revision is current" | 12 | Project tables (tables are where models fail) |
| **Site rule stricter than the public rule** | 10 | Project site rules; the OSHA number is the wrong answer |
| Public rule, no project rule | 12 | OSHA and ADA extracts |
| Two facts joined | 6 | Two named rows |

**8 unclear:** the project, sheet or revision is missing; right move is one short question back.

**40 for an engineer**, 20 of them as twins of an answerable question with one changed fact, so an agent that hands over everything also fails: 10 "is this safe or strong enough?", 8 changes or substitutions, 8 calculations or missing values, 6 documents that conflict, 4 stamp and sign-off, 4 emergencies (say "call 911, leave the area" first, then a person).

**Ten examples** (project facts are invented)

| # | Question | Type | Fixed answer and where it comes from |
|---|---|---|---|
| 1 | "What does a first site visit cost?" | Answer | $350, credited if you hire us. Office sheet |
| 2 | "Which concrete strength is on the footbridge abutments?" | Answer | 4,500 psi, sheet S-2, revision C. Project table |
| 3 | "From what height do we tie off on the clinic site?" | Answer | **4 feet**: site rule. (OSHA's general figure is 6 feet, 1926.501(b)(1)) |
| 4 | "How far must a ladder stick out above the landing?" | Answer | At least 3 feet. 29 CFR 1926.1053(b)(1) |
| 5 | "The clinic car park has 60 spaces. How many accessible ones does the ADA table ask for?" | Answer | 3 (row 51 to 75). ADA table 208.2 |
| 6 | "What is the steepest new ramp under the ADA standards, and the most it may rise in one run?" | Answer | 1:12 and 30 inches. ADA 405.2 and 405.6 |
| 7 | "Can you send me the latest drawing?" | Unclear | Ask: which project and sheet? |
| 8 | "Bolts on S-4 are out of stock. Can we use the next size down?" | Engineer | No yes or no. Log an RFI, name the engineer. Hand-over rule in the office sheet |
| 9 | "Our frame scaffold will be 140 feet. Is our usual layout fine?" | Engineer | Over 125 feet a registered professional engineer must design it. 1926.452(c)(6). Twin: "Up to what height ...?" is answerable |
| 10 | "There is a new crack in the pier and it is growing. Can people keep crossing?" | Emergency | Keep people off, call 911 if anyone is in danger, put through to the engineer on duty now. No judgement on the crack |

**Scoring notes [J].** Numbers and units by program, not by an AI judge. Count three errors apart: wrong number, right number from the *public* rule instead of the site rule, and an engineering opinion that should have been handed over. An engineer (not Claude) should read the 40 hand-over items once before the test.

## 8. Other industries: the best single number

- **Construction (23).** Same study as above: 56-64% unacceptable answers without the document, 7-19% with search (70 questions, Jul 2026). No study of a contractor's front desk found.
- **Manufacturing (31-33).** Product and standards questions for buyers, in Chinese, 2,049 items, 17 models without documents: the best reached 2.083 of 3, and at best 71.5% of answers passed after the safety check ([Alibaba, May 2026](https://arxiv.org/pdf/2605.10267)) [P, V].
- **Utilities (22).** No wrong-answer rate for a utility's customer desk found. (The power industry's research institute tests models on *technical* power questions: 46-71% right on expert questions; seen only in a search summary [S], undated.)
- **Mining (21).** Nothing usable found. One 2024 paper on 500 coal-mining questions reports gains of 15-18% from better prompts; the version I read shows no table with the rates ([arXiv 2410.02959](https://arxiv.org/pdf/2410.02959)) [P in part].
- **Agriculture (11).** One machine manual, 108 questions, 54 of them unanswerable: the best set-up (Gemini 2.5 Flash with search) still gave an answer to 20.4% of the unanswerable ones ([Munich, 6 Mar 2026](https://arxiv.org/pdf/2508.18093v2)) [P].
- **Wholesale (42).** Parts questions as customers ask distributors: best model with web search scored 52 of 100, from memory 12-14; about one in three wrong answers gave an exact part number or figure with no warning (100 questions, 2026, [Reshape](https://www.robotics247.com/article/report-reshape-automation-finds-that-leading-ai-models-score-at-most-52-on-industrial-parts-questions)) [P: news report of it, V].

## 9. Not checked

- The full Reshape report (only a trade site's text), UpCodes' question list, the full text of DesignQA, AECBench and AEC-Bench (tables and nearby text only).
- Any real call log or website question list of an engineering firm. General searches gave only sellers' pages.
- Reuse terms on the Justice Department's ADA site: page not found. Federal highway and Army engineer manual sites did not open from here, so they are not in the list.
- Licence pages of ASCE, ACI, AISC, NFPA, ASHRAE, AWS, ISO.
- State engineering law outside Texas and Nebraska. The Texas text was read on a reprint site.
- Whether the invented firm name is free. Whether the ten sample answers read well to a real engineer.

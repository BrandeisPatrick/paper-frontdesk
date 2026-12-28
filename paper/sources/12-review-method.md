# 12 How to make this a sound review paper
Checked 28 Dec 2026 (UTC). Scope as changed by the owner: deep on **Medicare, engineering, banking, online shopping, hotels**; other industries only in a short overview table.
How read: **F** full text, **P** the parts used, **A** abstract or register entry only, **S** search extract only. "Mine" = my own count, judgement or estimate. No model or paid service was called; relevance was judged by me from title and first lines, one reader, so treat shares as rough.

## 1. Findings that change the plan
1. **arXiv will not take the review first.** Its computer science section wants proof of acceptance and finished peer review (section 6).
2. **TMLR is out.** Its FAQ: "As of September 1, 2026, TMLR no longer considers survey papers for review." [P](https://jmlr.org/tmlr/faq.html)
3. **I found no review that covers our three questions across industries.** The nearest is very new (5 Dec 2026) and small (17 sources).
4. **Obvious search words miss the best studies.** My industry strings caught 0 of 12 key papers we already know. Those papers say "benchmark" or "policy compliance", not "hallucination", and often name no industry. One extra string repaired much of this (section 5).
5. **Evidence is uneven.** Medicare is thin (64 hits, perhaps 6 usable). Engineering studies are mostly about staff asking manuals or building codes, not customers at a front desk.
6. **Best fit: a scoping review** with a separate stream for trade and government reports. Plan for about 1,000 records to screen, 190 to read, 75 to include (mine).
7. **AI may help but not decide alone.** Two people are the normal standard; at least one person must check samples and every headline number.

## 2. Reviews that already exist
| Review | Date, size, method | Main point | What it leaves open |
|---|---|---|---|
| [GenAI and retrieval for customer service: scoping review](https://doi.org/10.21275/sr261128202951), IJSR [A] | 5 Dec 2026; 5 databases, 2022 to Apr 2026; 127 records, 17 included | Accuracy depends on sources, search design, human checks, hand-over | **Closest.** Abstract gives no rates; nothing on repeat answers or frameworks |
| [Chatbots and "operational consistency"](https://doi.org/10.1109/chiuxid68326.2025.11323691), IEEE [A] | 5 Dec 2025; 26 studies, 2019-2025, PRISMA | Speed, availability, quality drive satisfaction | "Consistency" means service delivery, not same answer to same question |
| [Conversational AI in hospitality and tourism](https://doi.org/10.1080/23311975.2026.2613599) [A] | 14 Jan 2026; 71 articles, Scopus 2010-2025 | What builds trust and bookings | Customer feelings, not truth of answers |
| [Chatbots in financial entities](https://doi.org/10.24294/jipd10122) [A] | 27 Dec 2024; 61 publications, 2018-2024 | Efficiency and satisfaction | Same |
| [AI chatbots in e-commerce support](https://doi.org/10.48009/1_iis_130) [A] | 2025; 5 databases, PRISMA; number not in abstract | Interactivity, personalization | Same |
| [Challenges of customer service chatbots](https://doi.org/10.1109/ice/itmc69012.2026.11815139) [A] | 1 Jun 2026; 23 challenges in 7 groups | A list of problems | No rates |
| [LLM-based agents suffer from hallucinations](https://arxiv.org/abs/2509.18970) [A] | 23 Sep 2025; number not in abstract | Types and 18 causes | No customer service focus, no business reader |
| [Reliability and risk of bias in agent tests](https://doi.org/10.17605/osf.io/tma4y), OSF register [A] | 27 Jul 2026; 51 studies, PRISMA 2020 | How well agent tests are done | Test quality, not front desks. Watch for the paper |
| [Reliability measures, multi-agent systems](https://doi.org/10.17605/osf.io/ca6up), OSF register [A] | 3 Dec 2026; plan only, search not yet run | Which measures exist | Same |
| [Security and reliability of AI agents](https://doi.org/10.5281/zenodo.25645753), data set [A] | 26 Dec 2026; 536 papers, 2022-2026 | Papers "screened and labelled by an AI assistant (Claude, Anthropic) and not by people" | Not customer service. Shows how fast such reviews now appear |

General hallucination surveys are plentiful (145 titles in OpenAlex since Jun 2025, mine, some false hits). We must not write another one.
**Honest claim for us:** "to our knowledge, the first review that puts measured rates of untrue answers, same-answer results and framework effects side by side for front desks." Repeat this search in the week of submission.

## 3. Strong examples to copy
| Paper | Why it is good | Figures and tables |
|---|---|---|
| [Leakage and the reproducibility crisis](https://doi.org/10.1016/j.patter.2023.100804), Kapoor and Narayanan, Patterns, Aug 2023 [A; captions of preprint] | **Review plus own test, our model.** 17 fields, 294 papers, then one re-run case (civil war prediction) that tests the review's message | One big table: field x type of error; a form others can fill in |
| [Measuring what Matters](https://arxiv.org/abs/2511.04703), Nov 2025 [P] | 445 benchmarks, 29 experts. **AI screened first (2,189 to 522), people did the rest.** The AI step was checked on 50 human-labelled papers (F1 84%) and could only exclude | Figure 1: what was reviewed. Figure 2: answers per checklist question. Ends in 8 recommendations |
| [LLMs in health care](https://doi.org/10.1001/jama.2024.21700), JAMA, Oct 2024 [A] | 519 studies, three reviewers. One line everybody quotes: only 5% used real patient data | Counts by task and measure |
| [When humans plus AI help](https://doi.org/10.1038/s41562-024-02024-1), Nature Human Behaviour, Oct 2024 [A; captions] | Plan fixed beforehand; 106 experiments, 370 effects; clear answer to a business question | Figure 1: all effects in one plot. Figure 2: what changes the effect |

**Copy:** a flow chart; one evidence table per industry; one "gap map" (industry x question, dot size = number of studies, colour = quality); one dot plot of rates with intervals, sellers' numbers in a different mark; a one-page checklist for buyers.

## 4. Which type of review, which rules
| Type | Fit |
|---|---|
| **Scoping review** | **Yes.** Broad questions, mixed measures, uneven evidence. It maps what is known and where nothing is known |
| Systematic review with one pooled number | No. Rates use different definitions, models and judges; an average would mislead |
| Rapid review | No. Takes shortcuts we would have to defend; its PRISMA version is still "under development" |
| Multivocal review (papers plus trade and government reports) | Take the idea: a second, separate stream. Do not mix the counts |

Name to use: "a scoping review of research and practice reports, with a new test". The new test gets its own section. It is **not** counted among the included studies, and it is judged with the same checklist.

**Reporting rules**
- [PRISMA-ScR](https://www.prisma-statement.org/scoping) (2018): 20 required and 2 optional items [P]. Main checklist. An update is being prepared.
- [PRISMA 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC8005924/): 27 items [P]. Use its flow chart. Items 8, 9 and 11 ask how many people screened, whether they worked alone, and "details of automation tools".
- [PRISMA-S](https://pmc.ncbi.nlm.nih.gov/articles/PMC7839230/) (26 Jan 2021): 16 items on the search [P]: every string word for word, date of each search, hits per source, how duplicates were removed.
- **No official PRISMA rule on AI yet.** The [PRISMA site](https://www.prisma-statement.org/extensions) lists a "partial update of PRISMA 2020 to incorporate guidance on use of AI tools" as under development [P].
- [PRISMA-trAIce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12694947/) (10 Dec 2025) is a proposal without a formal consensus process [P]. Useful as an extra checklist: tool and version, prompts, who checked, AI and human decisions counted separately. A 2026 [letter](https://ai.jmir.org/2026/1/e104210) objects to its use of the PRISMA name [S]. [PRISMA-LLM](https://arxiv.org/abs/2609.11559) (10 Sep 2026) is another proposal [P].

**Rules on using AI**
- [Joint statement of Cochrane, Campbell, JBI, CEE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/), 6 Nov 2025 [P]: use AI only "with human oversight"; authors must "demonstrate that it will not compromise the methodological rigor"; report any AI that "makes or suggests judgments".
- [Cochrane rapid review group](https://pmc.ncbi.nlm.nih.gov/articles/PMC12644243), 24 Nov 2025 [P]: "Do not rely on AI to fully automate any step of a rapid review." Earlier tests found 0-29% wrong AI inclusions and 4-31% wrong extractions. No fixed pass mark is given.
- A 2026 [pooled study](https://journal.hep.com.cn/jebm/EN/10.1111/jebm.70166) of AI screening: finds 92% of relevant records (81-96%) [S]. So about 1 in 12 may be lost, and more in a bad case.

**Our check (mine)**
1. Person and AI both label the same 50 records; talk through differences; fix the rules.
2. Two separate AI passes screen everything. Any "yes" or disagreement goes forward. AI may only exclude when both passes agree.
3. A person screens a random 200 of the excluded, without seeing the AI's view. No miss in 200 means at most about 1.5% missed (95%, one-sided). One or more misses: widen the rules and repeat.
4. Report raw agreement and Cohen's kappa (agreement beyond chance), person against AI. **Two AI passes are not "two independent reviewers"; never write that.**
5. A person checks every number in the main tables against the source, plus all fields for a random 20% of studies.

## 5. Protocol draft
**Questions**
1. How often do AI agents give customers statements that are false or not supported by the organization's own information, and how was this measured?
2. How often do they give the same answer when a question is repeated or reworded?
3. With the same model, how much do results differ between agent frameworks, and how does that compare with changing the model?
4. For each of the five industries: what is measured, how well, and what is missing?

**Dates:** 1 Jan 2023 to the day of the final search. Rerun shortly before submission. English; other languages listed, not read.

**Include:** a system based on a large language model; it answers customers, patients, guests, members or the public, or staff who serve them; it reports a number for at least one question. For question 3 the setting may be any, if the model is held equal.
**Exclude:** opinion surveys on trust or buying intention only; rule-based bots; exam questions for doctors; code writing; no method shown; withdrawn papers. (One of 30 sampled shopping records was a withdrawal notice.)

**Other industries:** one overview table, one or two best studies per sector, marked "examples, not a full search".

### Sources tested from here, plain requests
| Works | Works with care | Did not work |
|---|---|---|
| OpenAlex, arXiv, Crossref, Europe PMC, DOAJ, ERIC, OSTI, Zenodo, OpenReview, Federal Register, CMS search page, CFPB search page, ACL Anthology (whole list as a file) | PubMed (at most 3 requests a second). Semantic Scholar: the bulk search answered, but "too many requests" (429) came often; a free key would help | DBLP (asks for a browser check), SSRN, OSF and GAO (403), CORE and GovInfo (429 without a key) |

**No access:** Scopus, Web of Science, ACM and IEEE search were not tried; say so as a limit. ACM and IEEE papers are partly in OpenAlex and Crossref.

### Hits (title and abstract, 2023 to 28 Dec 2026)
| String | OpenAlex | arXiv | PubMed | Semantic Scholar |
|---|---|---|---|---|
| S1 setting + AI + untrue | 607 | 58 | 47 | 355 |
| S1b same, also "accuracy" | 2,378 | 172 | 193 | 1,484 |
| S2 setting + AI + same answer | 154 | 18 | 5 | 84 |
| S2b same, also "reliability" | 1,577 | 200 | 110 | 429 error |
| S3 setting + AI + framework | 125 | 15 | 1 | 72 |
| S4 framework + comparison, any setting | 6,620 | 2,551 | 26 | 4,673 |
| S6 setting + agent + benchmark words | 2,174 | 397 | - | - |

Five industries, wide string (OpenAlex; random 30 each; 95% ranges in brackets):
| Industry | OpenAlex | arXiv | PubMed | Worth reading | Likely usable | So perhaps |
|---|---|---|---|---|---|---|
| Medicare and health insurance | 64 | 2 | 14 | 5 of 30 | 3 of 30 | 6 [2-17] |
| Engineering, technical support | 137 | 15 | 0 | 12 of 30 | 5 of 30 | 23 [10-47], mostly staff-facing |
| Banking | 573 | 50 | 24 | 7 of 30 | 3 of 30 | 57 [17-149] |
| Online shopping | 541 | 33 | 5 | 4 of 30 | 2 of 30 | 38 [11-114] |
| Hotels, tourism | 262 | 37 | 5 | 4 of 30 | 2 of 30 | 18 [5-55] |
| All five joined | 1,508 | - | - | | | |
| **All five, narrow string** | **376** | - | - | 12 of 50 | 7 of 50 | **53 [26-98]** |

Other samples, worth reading: S1 12 of 45, S2 6 of 40, S3 6 of 30, S6 about 6 of 40.
Much of the rest is about trust, marketing or medical exams. Also expect weak journals and the same work posted several times.

**Test against 14 papers from our notes** (12 found in OpenAlex by arXiv number). Caught: five-industry strings 0; S1 0; S1b 2; S3 1; S4 4; **S6 5**. All strings together: 9 of 12. Missed: tau-bench, BankGateBench, Science of Agent Reliability. So also follow references forward and back from about 15 key papers, and report this test in the paper.

### Size of the review (mine)
| Step | Number |
|---|---|
| Hits: narrow five 376 + S6 in arXiv 397 + S2 154 + S3 125 | 1,052 |
| Plus PubMed, ACL (62 titles with setting words), references, targeted framework search | + 150 to 300 (guess) |
| To screen after removing duplicates | **about 1,000** (900-1,200) |
| To read in full | **about 190** (150-250) |
| Included research studies | **about 75** (40-120) |
| Trade and government reports, separate | 15-30 (guess) |

The wide string would add about 1,100 records for a low yield. Not advised. Stay with these limits and say so.

### Strings (OpenAlex form; words in one list joined by OR, lists joined by AND)
- **Industry:** Medicare, Medicaid, "health insurance", "insurance coverage", "insurance plan", beneficiaries / "engineering firm", "engineering consultancy", "engineering services", "technical support", "technical documentation", "building code(s)", "product support", "field service", "equipment manuals" / bank(s), banking, "credit union", "financial services", fintech / "e-commerce", ecommerce, "online shopping", "online retail", "online store", retailer / hotel(s), hospitality, resort, tourism
- **Contact:** "customer service", "customer support", "customer care", "contact center", "call center", "help desk", "front desk", receptionist, "customer-facing", "customer questions", "customer queries", "customer inquiries", chatbot, "virtual assistant", "conversational agent", "question answering"
- **System:** "large language model(s)", LLM(s), "generative AI", "AI agent", "retrieval-augmented generation", ChatGPT, "GPT-4", chatbot, "conversational AI"
- **Outcome, narrow:** hallucination(s), hallucinate, factuality, "factual accuracy", faithfulness, groundedness, fabricated, "incorrect information", "incorrect answers", "unsupported claims", "false information", "response accuracy", "answer accuracy", "response consistency", "answer consistency", "inconsistent answers", "inconsistent responses", repeatability, paraphrase, rephrased, "prompt sensitivity", nondeterminism, "test-retest"
- **Outcome, wide:** narrow list roughly, plus accuracy, correctness, consistency, reliability
- **S6 outcome:** benchmark(s), benchmarking, "failure rate", "success rate", reliability, consistency, hallucination, fabrication, "policy compliance", "policy adherence", unsupported
- **S6 agent:** "LLM agent(s)", "language agents", "AI agent(s)", "language model agents", agentic, "tool-calling", chatbot, "voice agent", "conversational agents", "large language models", LLM(s)
- **S6 setting:** contact words (service, support, care, contact/call centre in both spellings, help desk, front desk, receptionist, patient-facing, citizen service, appointment scheduling, technical support) plus "customer experience", "customer interactions", "service agents", "support agents"
- **S3 framework:** LangGraph, LangChain, CrewAI, AutoGen, "OpenAI Agents SDK", "Agent Development Kit", "Semantic Kernel", LlamaIndex, Parlant, "agent framework(s)", "multi-agent framework"

### What to write down for each study
Industry; who asks; real or made-up questions; number of questions and tries; model, version, date; framework and version; how the agent finds facts; definition of "untrue"; who judged, and judge's agreement with people; result with interval; same-answer measure; hand-over to a person; who paid; what is open; page or table of each number.

### Quality of each study: eight yes/no questions (mine)
1 Model version and date named. 2 Questions counted and their origin given. 3 "Untrue" defined against a fixed source. 4 Judge checked against people. 5 Interval, or enough data to compute one. 6 Repeated tries. 7 No product interest, or interest stated. 8 Data or prompts open.
Strong 6-8, medium 4-5, weak 0-3. Show the grade beside each number. Try the list on 10 studies first.

### Sellers kept apart
Mark every source: **I** independent; **S** seller tests its own product, method shown; **C** seller claim, no method; **G** regulator, court, government. C never enters a rate table. S gets its own mark in every figure and is never joined with I. Conclusions must hold with S left out.

**Register the plan** on OSF before the final search (needs the owner's account; not done). The pilot above must be named there.

## 6. Where it can go
**arXiv** ([blog](https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/), 31 Oct 2025, F): "review articles and position papers must now be accepted at a journal or a conference and complete successful peer review." Workshop review "generally does not meet the same standard". Proof: journal reference and DOI in the submission. Without it the paper "will likely be rejected". I saw no later change on arXiv's moderation page or blog category. Also, since 21 Jan 2026 a university email alone no longer qualifies a new author; a new author may need an endorser ([notice](https://blog.arxiv.org/2026/01/21/), P).
**Our own test is a research result.** As a separate research paper it may go to arXiv, where moderators decide. Do not dress up the review as a research paper to get round the rule.

| Venue | Takes reviews? | Length | Cost | Speed | AI-written text |
|---|---|---|---|---|---|
| **Communications of the AIS** ([format](https://aisel.aisnet.org/cais/format.html), [about](https://aisel.aisnet.org/cais/about.html), [fees](https://aisel.aisnet.org/cais/policies.html)) [P] | Wide range of paper types; also articles for practitioners. No written rule for reviews found: ask the editor first | about 8,000-12,000 words | **$75 if no author is a member** | 61 days on average for reviewed papers, 2 rounds (since 2018) | Allowed; must be declared, including use in analysis |
| **AI Magazine** (AAAI) [P](https://aaai.org/ai-magazine/) | **Yes: "general survey articles"**; clear for non-specialists, little technical content | Not found | No author charge [S; page did not open] | Not found | Allowed only if its role is documented; AI is not an author |
| PeerJ Computer Science | Yes, literature reviews [S] | Not found | **$2,370** plus tax ([FAQ](https://peerj.com/computer-science/faq-cs), P) | Not found | With disclosure [S] |
| ACM Computing Surveys | Yes; official page refused access (403) | Not checked | $1,450, members $950 [S, third party] | 6-12 months [S, third party guess] | Not checked |
| Electronic Markets (Springer) | Likely; site returned errors | 8,000-10,000 words, pages disagree [S] | No submission fee [S]; open access price not found | Not found | Not found |
| Business & Information Systems Engineering | Site returned errors | - | - | - | - |
| TMLR | **No, since 1 Sep 2026** | | | | |

**First choice: Communications of the AIS.** Business readers, cheap, a clear AI rule, known speed. Risk: only 13% of regular research papers are accepted (their figure, since 2018).
**Fallback: AI Magazine.** Shorter, simpler version. Warning: it says it does not publish articles "published elsewhere in whole or in part". So **ask before posting any public preprint**, and ask both journals whether a preprint is allowed.
After acceptance, post to arXiv with the DOI.

## 7. Effort (mine)
| Step | Who | Time |
|---|---|---|
| Fix questions and rules, sign the plan, register it | Owner | 2-3 h |
| Label the 50 trial records and agree on rules | Owner + second person | 1-2 h each |
| Check 200 excluded records and the unclear ones | Second person or owner | 3-4 h |
| Check every main number at the source, plus 20% of studies in full | Owner + second person | 10-14 h |
| Grade 15 studies without seeing the AI's grade | Second person | 3-4 h |
| Read, correct and stand behind the text; submit | Owner | 6-8 h |
| Answer reviewers (one or two rounds) | Owner | 8-15 h |
| **Total for people** | | **about 35-50 h, of which 10-15 h a second person** |
| Search, duplicates, two AI passes, first extraction, tables | AI | a few hours of run time, plus waits for rate limits |

If there is only the owner: say openly "one human reviewer, with AI as second check". It is weaker but allowed if reported. A second person for 10-15 hours is the best use of spare help.

## 8. Not checked
- All reviews in section 2 were read as abstracts or register entries only. The closest one (IJSR) must be read in full; its PDF arrived cut off.
- Springer, ACM and Wiley author pages did not open. Prices and lengths marked S must be confirmed there.
- CAIS and AI Magazine: rules on preprints, and whether CAIS wants a scoping review.
- PRISMA-S: only the first part of the page was read (all 16 items). PRISMA-ScR explanation paper and the RAISE guidance were not opened; OSF refused access.
- Overlap between databases was not measured; the "about 1,000" is an estimate.
- Relevance shares come from one reader on small samples and need a person's check.
- Court and regulator sources were not searched for content, only for access.
- The AI rules (joint statement, rapid review group, PRISMA-trAIce, PRISMA-S items) were read through a page-reading tool that summarises. Compare the quotes with the page before printing them.

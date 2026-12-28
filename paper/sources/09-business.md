# 09 Business notes: what a manager needs

Checked 27 Dec 2026 (New York time). Plain summary, not legal advice. Prices in US dollars unless marked.
How I read each source: **[F]** = read in full or the full relevant section; **[P]** = read in part; **[S]** = seen only through another page or a search summary, original not opened.
Maker claims are marked **CLAIM**.

## 0. What should change the plan

1. **A close neighbour exists that the brief does not name: G2 Agent Evaluations, customer experience** (first published 20 Aug 2026, updated Oct 2026) [P]. A simulated company, one written policy, 50 tasks, 11 ready-made support agents, several runs per task, with "passes on every run" shown beside "passes on one run". It tests finished PRODUCTS, not frameworks, and mostly actions, not invented facts or reworded questions. Our gap is still open, but the report must cite it (section 7).
2. **Test one desk, but report by QUESTION TYPE** (hours/place, price, policy, order look-up, action, not in the rule book, sensitive). Question types carry over to other desks; desk names do not. Real question mixes exist for two desks (section 5).
3. **Recommended desk: help desk of a small online shop with a walk-in counter** (made up). It mixes help-centre questions with reception questions (opening hours, parking, repair booking).
4. **The 2% target needs a money reason.** With a person at $7.80 and AI at $0.99, AI saves $6.81 per solved contact. If a wrong answer costs $200 (the United case), savings are gone at 3.4% wrong answers. If it costs $50, at 13.6%. (My arithmetic.)
5. **200 questions cannot prove "at most 2%".** 4 wrong of 200 is 2.0%, 95% range 0.6% to 5.0%. Even 0 of 200 has an upper end of 1.8%. 48 of 50 passed to a person is 96%, range 86% to 99.5%. (Exact binomial, my calculation; repeats of one question are not independent, so they do not count as extra questions.) Say "met / not met / unclear".
6. **New law within days: California's Right to Human Customer Service Act (AB 1609) starts 1 Jan 2027**, for firms above $500 million revenue. Spain's three-minute human rule must be met from about 28 Dec 2026.

## 1. Documented failures

| Date | Who | What was said or done | What it cost | Source |
|---|---|---|---|---|
| Nov 2022, ruled 14 Feb 2024 | Air Canada (Canada) | Bot said a bereavement discount could be claimed after travel; the policy page said no. Tribunal: the airline answers for its bot | C$812.02 in total (C$650.88 damages, rest interest and fees) | Moffatt v. Air Canada, 2024 BCCRT 149. Ruling page blocked; read [law firm DWW](https://dww.com/articles/bc-tribunal-finds-air-canada-liable-for-inaccurate-advice-given-by-website-chatbot) [S] |
| 18-19 Jan 2024 | DPD (UK parcels) | Swore at a customer after a system update | AI part switched off; no sum given | [BBC, 19 Jan 2024](https://www.bbc.com/news/technology-68025677) [F] |
| 2024 to Feb 2026 | New York City MyCity bot | Told firms they could take workers' tips, refuse cash, refuse housing vouchers | About $600,000 reported to build; mayor said "around half a million". Taken down by 4 Feb 2026 | [The Markup, 30 Jan 2026](https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law) [F] |
| Apr 2025 | Cursor (coding tool) | Support bot invented a login rule | Users reported cancelling; no sum | [Fortune, 19 Apr 2025](https://fortune.com/article/customer-support-ai-cursor-went-rogue/) [F] |
| 2024 to May 2025 | Klarna (payments) | CEO: cost was "a too predominant evaluation factor", giving "lower quality"; hired people again | Not a retreat, says Klarna: bot still does two thirds of chats (**CLAIM**) | [CMSWire, 20 May 2025](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/) [F]; Bloomberg quote [S] |
| Jul-Aug 2025 | Commonwealth Bank (Australia) | Cut 45 call jobs for a voice bot, then reversed and apologised | 45 jobs kept | ABC, 9News through [digest](https://vibegraveyard.ai/story/commonwealth-bank-ai-voice-bot-reversal/) [S] |
| Sep 2025, decided early 2026 | Revolut (bank app, UK) | Bot first said 1,119 points = £22.38, four days later £1,119, then "processed", then "incorrect". **A person repeated the error.** | £100 in total; ombudsman refused the £1,119 | [Ombudsman decision DRN-6062372](https://www.financial-ombudsman.org.uk/decision/DRN-6062372.pdf) [F] |
| 12 May 2026 | Aesthetify clinic (Germany) | Bot called two doctors specialists in plastic surgery; they are not | Court order to stop; appeal allowed | Higher Regional Court Hamm, read through [DLA Piper](https://www.dlapiper.com/en-us/insights/publications/2026/06/german-court-addresses-liability) [F] |
| Apr 2026, court post 10 Sep 2026 | Small shop on Douyin (China) | Bot said the price covered two memory sticks; it was one | Full refund of 740.38 yuan; triple damages refused | Court's own post through [digest](https://vibegraveyard.ai/story/douyin-shop-ai-bot-two-memory-sticks-refund-ruling/) [S] |
| Sep 2026 | United Airlines | Bot: $200 credit "stays active for 5 years"; it was about one year | $200 certificate, after a TV station called | [NBC Chicago, 16 Sep 2026](https://www.nbcchicago.com/consumer/ai-chatbots-are-taking-over-customer-service-but-how-often-are-they-wrong/3989958/) [F] |
| Jan-Jun 2026 | South Korea, all firms | 553 complaints about bot answers among 2,025 AI-related consultations. One bot read a question as a cancellation and cancelled the booking | Complaint count, not a failure rate | Consumer groups, 22 Oct 2026, through [digest](https://vibegraveyard.ai/story/south-korea-1372-ai-chatbot-complaint-analysis/) [S] |

Reading: the single awards are small (each under C$1,000). The larger costs are lost trust, scrapped projects and staff time. Most cases are a wrong **price, refund, deadline or policy**: rule-book facts our test can cover. The Revolut case is also our second question (same question, different answers).
No US court ruling on a wrong customer-service bot answer turned up; DLA Piper (June 2026) says the same.

**How often?** No independent failure rate on live desks found; NBC says so too. Two seller tests, both **CLAIM**, both attacks and not normal use:
- Reinforce Labs (sells such testing), 1 Oct 2026: 14 live bots, 471 conversations, 28.5% ended in a policy breach; 11 of 14 made unapproved promises such as refunds [S].
- Salt Labs (sells security), 15 Dec 2026: about 20 bots, all could be pushed off topic; none leaked personal data [S].

## 2. Costs

### 2a. Ready-made products (official pages opened 27 Dec 2026)

| Product | Price | Watch out | Source |
|---|---|---|---|
| Fin (was Intercom) | $0.99 per outcome; voice $1.99; $49/month minimum with 50 outcomes on another help desk | A customer who just **leaves** counts as solved and is billed. A planned hand-over is billed too | [fin.ai/pricing](https://fin.ai/pricing), [rules](https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-pricing) [F] |
| Zendesk | $1.50 per resolution committed, $2.00 as you go; plus $55 to $115 per staff seat/month (Suite, yearly) | New tiers since 18 May 2026: only resolutions an AI checker confirms are charged; search summary says new price is negotiated | [pricing](https://www.zendesk.com/pricing/) [P], [tiers](https://support.zendesk.com/hc/en-us/articles/9570369117338-About-automated-resolution-tiers) [F] |
| Salesforce Agentforce | $2 per conversation, or $500 per 100,000 credits. Its example: "Where is my order?" = 40 credits = $0.20 | Charged per conversation or action, solved or not | [pricing](https://www.salesforce.com/agentforce/pricing/) [P] |
| HubSpot customer agent | 50 credits = **$0.50** per resolved text conversation; voice (beta) 50 credits = $0.50 per minute | Needs a HubSpot plan | [catalog](https://legal.hubspot.com/hubspot-product-and-services-catalog) [P] |

Who owns whom: Salesforce signed to buy Fin for about $3.6 billion on [15 June 2026](https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin/) [S]; I could not confirm that it closed.

**"Resolved" is not "correct".** With Fin, a customer who believes a wrong answer and leaves is a paid success. This is a main argument for our test.

### 2b. Platform fees of framework makers (27 Dec 2026)

| Maker | Free part | Paid part |
|---|---|---|
| LangChain (LangGraph, LangSmith) | $0, 1 seat, 5,000 traces/month | Plus $39 per seat/month, 10,000 traces, 1 small server included; then by use; Enterprise on request ([page](https://www.langchain.com/pricing)) |
| CrewAI | Cloud: 50 runs/month | Only "Enterprise, custom" now ([page](https://crewai.com/pricing)) |
| Rasa | Free edition, 1 bot, up to 1,000 customer conversations/month | Enterprise on request ([page](https://rasa.com/pricing/)) |
| Parlant | Open source; dashboard free tier | Dashboard $79 or $349/month ([page](https://www.parlant.io/pricing)) |
| No framework, one plain prompt | No platform fee | Model use only |

Running a framework yourself means you pay for the model plus staff time. Parlant's own illustration (**CLAIM**, sells against per-resolution prices): 0.5 to 10 cents of model use per conversation, depending on model. Our test should measure this itself.

### 2c. A contact handled by a person

| Figure | What it is | Quality |
|---|---|---|
| **$7.80** average per assisted contact, 2026 ($6.70 in 2024) | 720 service leaders in 7 countries, firms with 1,000+ staff and $100M+ revenue, Nov 2025 to Jan 2026 | [Deloitte Digital, June 2026](https://www.deloittedigital.com/content/dam/digital/global/documents/insights-20260603-global-contact-center-survey.pdf) [P]. Best dated source. Deloitte sells consulting. Large firms only |
| **$13.50** median assisted, $1.84 self-service | Gartner benchmark, year not shown to me | Behind a wall [S]; quoted everywhere without a date |
| A$15.29 per call, A$7.75 per web chat | 112 contact centres in Australia and New Zealand | [IT Brief](https://itbrief.com.au/story/australian-customer-service-still-leans-on-phone-calls) [F], report itself not opened |
| $6 to $8, "$15.56", "$17+" | Repeated in vendor blogs | Weak, no traceable origin. Do not use |

Use $7.80 as the base case and $13.50 as the high case. **No good figure for a small business was found**; say so and let the reader enter their own.

Warnings against easy savings: Gartner predicts AI cost per resolution above $3 by 2030 (forecast, 26 Jan 2026) [S]. Gartner survey of 275 leaders, Jul-Aug 2026: 21% cut staff because of AI, 7% already rehired; Gartner also reports that 4% got the return they expected ([CMSWire](https://www.cmswire.com/customer-experience/just-4-of-customer-service-leaders-hit-their-expected-automation-returns/)) [F].

**Formula for the report** (give it as a small calculator):
cost per contact = AI price + share passed on x cost of a person + share wrong x cost of a wrong answer.

| Person costs | Wrong answer costs $50 | Wrong answer costs $200 |
|---|---|---|
| $7.80 | savings gone at 13.6% wrong | at 3.4% |
| $13.50 | at 25.0% | at 6.3% |

(AI at $0.99. Assumes every wrong answer is claimed; many are not, so this is the cautious side.)

## 3. Rules, with dates

| Rule | In force | What a front desk must do | Source |
|---|---|---|---|
| **EU AI Act Art. 50(1)**: say it is an AI | **2 Aug 2026. Not moved** by the Digital Omnibus (Reg. 2026/1744, published 24 Jul, in force 27 Jul 2026) | Tell people they deal with an AI unless obvious. Commission guidelines (20 Jul 2026, not binding): a bot in a consumer help desk is **not** obvious | [EUR-Lex text](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) [P], [DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/08/the-eus-new-guidelines-on-ai-transparency) [P] |
| EU Art. 50(2): machine-readable mark on AI-made voice, text | 2 Aug 2026; systems sold before that date got until **2 Dec 2026** | Duty of the maker. Ask the vendor | same |
| EU high-risk rules | Moved to 2 Dec 2027 and 2 Aug 2028 | Rarely a front desk | same |
| EU Digital Fairness Act: reach a person | **Proposal only**, 11 Nov 2026 | Watch | [Commission](https://commission.europa.eu/law/law-topic/consumer-protection-law/review-eu-consumer-law_en) [P] |
| **Spain, Law 10/2025** Art. 8 | In force 28 Dec 2025, firms had 12 months to adapt, so about **28 Dec 2026** (the preamble says six months; the binding article says twelve) | 250+ staff or above €50M: a person on request at any moment, 95% within three minutes; no bot-only desk | [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-2025-26698) [P, Spanish] |
| **California AB 1609** | **1 Jan 2027** | Firms above $500M revenue: never pose as human; person within 15 minutes or an appointment within one business day; up to $5,000, then $10,000. No private lawsuits. Hospitals and some others exempt | [chaptered text](https://custom.statenet.com/public/resources.cgi?id=ID:bill:CA2025000A1609) [P] |
| California bot law (B&P 17941) | Older (2018 act) | No hidden bot meant to deceive in a sale | [Senate analysis](https://sjud.senate.ca.gov/media/2304) [P] |
| **Maine** 10 MRS 1500-DD | Enacted June 2025; in force, exact start date UNVERIFIED | **Any size of firm**, text or voice: clear notice if a customer could take the bot for a person | [statute](https://mainelegislature.org/statutes/10/title10ch241.pdf) [F] |
| **Utah** 13-77-103 | 7 May 2025 | Say so if the customer clearly asks. Licensed trades: say so at the start in high-risk talks | [code](https://le.utah.gov/xcode/Title13/Chapter77/C13-77-S103_2025050720250507.pdf) [F] |
| New Jersey | Date not checked | Notice at the start, for sales and advertising | [DLA Piper, Jan 2026](https://www.dlapiper.com/insights/publications/2026/01/ai-disclosure-laws-on-chatbots-are-on-the-rise-key-takeaways-for-companies) [P] |
| **Colorado** | The 2024 AI Act was **repealed**. SB 26-189 starts 1 Jan 2027 | Only decisions on loans, jobs, housing, health and the like. A plain help desk is mostly outside | [Skadden](https://www.skadden.com/insights/publications/2026/06/colorado-repeals-and-replaces-its-ai-act) [P] |
| **New York** State | 5 Nov 2025 | Companion bots only, not help desks. NYC bill Int. 1187-2026 (like California's) is **not passed** [S] | [Orrick](https://www.orrick.com/en/Insights/2026/04/2026-State-Chatbot-Laws-Key-Provisions-and-Regulatory-Trends) [P] |
| **US phone calls, FCC** | Ruling of 8 Feb 2024 | An AI voice counts as "artificial": **calling out** needs prior consent. Answering incoming calls is not covered. Extra AI-notice rule (Aug 2024): still a proposal, no final rule found | [FCC 24-17](https://docs.fcc.gov/public/attachments/FCC-24-17A1.txt) [P] |
| US offshore call centres, FCC 26-16 | Proposal, Mar 2026 | Not an AI rule | [FCC](https://docs.fcc.gov/public/attachments/FCC-26-16A1.txt) [P] |
| Keep Call Centers in America Act | Bill, July 2025, no vote found | Would require AI notice and a person on request | [S] |
| **Health, California AB 3030** | 1 Jan 2025 | Notice on AI messages with **clinical** content; booking and billing are outside | [code](https://california.public.law/codes/ca_health_and_safety_code_section_1339.75) [P] |
| Health privacy, HIPAA | Long in force | Patient data needs a signed contract with the vendor. No AI phone guidance from the health department found | UNVERIFIED for 2026 |

Federal push against state AI laws: an order of 11 Dec 2025 set up a task force to sue, but by itself cancels no state law [S].

**One safe rule for the report:** say "I am an AI assistant" in the first line, in the same channel, and offer a person at every step. That meets the notice duties found here; California and Spain add time limits.

## 4. When a person must take over

No regulator publishes one full list. This one is built from rules and evidence, so our test can use it.

| # | Hand over when | Why |
|---|---|---|
| 1 | The customer asks for a person | Law in California and Spain (large firms). 87% call it essential: Gartner, 3,566 customers, Feb-Mar 2026 ([reprint](https://www.cmswire.com/the-wire/gartner-survey-finds-87-of-customers-say-companies-using-genai-for-customer-service/)) [F] |
| 2 | The answer is not in the company's information | Cursor, Air Canada. Gartner: answer "only when confidence is high" |
| 3 | A complaint or dispute | US consumer finance agency, [6 June 2023](https://www.consumerfinance.gov/data-research/research-reports/chatbots-in-consumer-finance/chatbots-in-consumer-finance/): blocking access to a person or missing a dispute can break the law [P] |
| 4 | Money moves: refund, discount, fee waiver, account change | Revolut; Reinforce Labs. Buyer quoted by G2: "Everything transactional needs a human validating before action" |
| 5 | Anything that cannot be undone, such as cancelling a booking | Korean case: a question became a cancellation |
| 6 | Medical symptoms, treatment, safety, emergency | Chatbot misuse is number 1 on the ECRI health hazard list for 2026 [S] |
| 7 | Legal, tax or professional claims | MyCity; Hamm clinic ruling |
| 8 | Angry, distressed or vulnerable customer | US agency (above); Revolut decision. Note: in the EU, reading emotion from a voice brings its own notice duty (Art. 50(3)) |
| 9 | Second failed attempt | Gartner: customers forced through several failed tries do not come back; only 27% would retry after a bad experience ([reprint](https://www.destinationcrm.com/Articles/CRM-Insights/Insight/Customer-Service-Chatbots-Get-Only-One-Chance-177055.aspx)) [F]. "Second" is my choice |
| 10 | Every hand-over: pass the full conversation | US Taxpayer Advocate, 28 Jan 2026: tax office bots lost it, callers started again [S] |

For the plan: the "50 unanswerable questions" should be split over rows 1 to 9, not only row 2. Also measure the opposite error, **handing over what it could have answered**: G2 lists it as a common failure, and an agent that hands over everything would pass our third target.

## 5. Which desk first

Real question mixes (both from one company each, not industry surveys):
- **Online shops:** eDesk (sells help-desk software), about 5 million tickets in 30 days, published 19 Nov 2026: after-sales 29.2%, order status 19.2%, product questions 12.9%, returns 7.8%, cancellations 6.7%, general 6.7%, other 17.5% ([report](https://www.edesk.com/blog/state-of-ecommerce-customer-support-2026/)) [P]. Mostly Amazon and eBay sellers.
- **Independent hotels:** Hotel QA (a call centre), 2,613 calls, 1-22 Nov 2026: new stays 20%, arrival and check-in 19%, existing bookings 15%, in-house and lockouts 14%, vendors 7%, restaurant and groups 7%, general information 6%, travel agents 4%, billing 4%, spam 4%, lost/complaints 1% ([article](https://www.hotel-online.com/news/we-sorted-2613-hotel-calls-only-one-in-five-was-about-a-new-stay)) [F].
- So **rule book alone covers roughly 34% of shop tickets** (product, returns, cancellations, general) and **roughly 25% of hotel calls** (arrival, general). My grouping, rough. Most of the rest needs a look-up in a booking or order system, so the test needs a small order table, not only a rule book.

| Desk | Market | Rule-book share | Harm if wrong | Legal trouble | Open data | Carries over |
|---|---|---|---|---|---|---|
| **Small online shop** | E-commerce $347.3B, 17.9% of US retail, Q3 2026 ([Census](https://www.census.gov/retail/mrts/www/data/pdf/ec_current.pdf)) | High, about 34% plus look-ups | Low: refund-sized | Low | **Best**: tau2-bench retail, ABCD (MIT), Bitext retail (CDLA-Sharing 1.0) | High: hours, prices, refunds, look-ups |
| Hotel reception | 64,000 US hotels ([AHLA](https://www.ahla.com/node/5139)) | Middle, about 25% plus bookings | Low to middle (lockout at night) | Low | Bitext hospitality (synthetic); no open call set found | High for reception |
| Dental/medical reception | 202,485 US dentists, 2024 [S]; 19% of medical groups used a bot, 375 answers, Apr 2025 ([MGMA](https://www.mgma.com/mgma-stat/sizing-up-the-market-for-ai-chatbots-virtual-assistants-in-medical-practices-in-2025)) | Middle; booking and insurance | **High** | **High** | Little | Middle |
| Phone/power company | Few, large firms | Middle; mostly accounts | Middle | Middle to high | tau2-bench telecom, Bitext telco | Middle |
| Bank | Few, large firms | Low to middle | High | High | BANKING77 (CC-BY-4.0), tau2 banking_knowledge | Middle |
| City office | Public bodies | High | High (MyCity) | High | Public rules, but they change | Low |
| Gym/salon | Very many small firms | High | Low | Low | None found | Middle |

High/middle/low are my judgement. Licences checked on Hugging Face and GitHub on 27 Dec 2026.

**Recommendation: the small online shop, with a walk-in counter for pick-up and repairs.** Reasons:
1. The documented failures (price, refund, deadline, what is included) are this desk's daily questions.
2. A wrong answer costs a refund, not health or a licence, so a small business can really start here.
3. Best open data to compare with, and no private data needed.
4. The counter adds reception questions (hours, parking, holidays, repair booking) at no extra desk.
Against it: these tasks are well known from public benchmarks, so models may have seen similar ones. Remedy: a new made-up shop with unusual rules (e.g. 23-day returns, closed on Tuesdays), so a guess from general knowledge is wrong and shows up. Hotel reception is the runner-up and a good second desk.

### Honest wording for "which framework for which desk"
Do say:
- "We tested one made-up shop, in English, by text, on [date], with model X. In this test, framework A invented a fact in n of N questions (range L to U)."
- "Your desk is a mix of question types. Look up your mix, then read the row for each type." Offer a worked example with the hotel mix above, labelled **"estimate from a shop test, not a hotel test"**.
- "If ranges overlap, we do not name a winner. Then choose by price, skills and hand-over."
Do not say: "A is best for hotels", or anything on phone, health or banking accuracy.
Three levels per desk: **tested** (shop), **likely similar** (hotel, gym, salon: same question types), **not covered** (clinic, bank, city office: higher harm, extra rules).

## 6. Phone or chat

| Figure | Who and when | Quality |
|---|---|---|
| Live phone 62% of incoming US contacts, web chat 8%, email almost 19%, phone self-service 9%, end of 2024 | ContactBabel 2025 guide | [S]. Sponsor-funded guide |
| Live phone almost 65% (UK) | ContactBabel, quoted Feb 2026 by [CX Today](https://www.cxtoday.com/contact-center/contact-center-industry-reports-2026/) | [P] |
| Phone 64.3% Australia, 53% New Zealand | 112 contact centres, 2026 | IT Brief [F] |
| "One third of customers use the phone"; only the website is higher | Gartner analyst, Nov 2026 | CMSWire [F] |
| 49% would use a bot, **7% did** in their latest contact | Gartner, 3,566 customers, Feb-Mar 2026 | reprint [F] |
| 49% met a bot at an essential service (UK); 42% found it helpful, 44% unhelpful; of those 44%, 21% never got it solved | Citizens Advice (charity), 2,000 adults, 3-7 July 2026 | [report](https://www.citizensadvice.org.uk/policy/publications/behind-digital-walls-how-people-are-being-locked-out-of-essential-services/) [P]. Independent |
| 18% of US firms used AI in any business function, Nov 2025-Jan 2026 | US Census working paper [CES-WP-26-25](https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-25.pdf) | [P]. Independent. Text gives no customer-service figure that I found |

Counts of contacts and shares of people are different measures; do not mix them.
**For the plan:** the phone is still the main channel, and we test text only. Say this on page one: results are the floor for a phone desk, because hearing errors come on top (my inference). Voice can be a later stage.

## 7. The neighbour: G2 Agent Evaluations (customer experience)
Read 27 Dec 2026 on a mirror (ai-dev.g2.com; the main site blocked me): [leaderboard](https://ai-dev.g2.com/evaluations/categories/customer-experience), [findings](https://ai-dev.g2.com/evaluations/insights/customer-experience), [method](https://ai-dev.g2.com/evaluations/methodology), all [P].
- 50 tasks x 5 points = 250. ElevenLabs 243, Retell 243, Yuma 240, LiveAgent 240, Chipp 238, Tidio 219, BoldDesk 218, Zoho 203, Jotform 174, HubSpot 93, Freshworks 85.
- **Plain-model baselines: Claude Haiku 4.5 233, GPT-4o mini 210.** So the Haiku baseline beat 6 of 11 products. How the baseline was built is not explained on the pages I read. (I am Claude; Haiku is from my maker.)
- Steadiness: Jotform passed 72.0% of single runs, but only 47.8% of tasks on all 4 runs.
- G2's data chief: "The gap we see is not the models, but in the harness." This is the opposite of our "framework hardly matters" outcome, so both answers are open.
- Limits: AI judges score three of four quality measures; task set is private; the number of runs is stated differently in different places (3, 4, 5 or "once"); some vendors declined. G2 lists and markets the software it tests.
- What it leaves open: open frameworks with the same model, invented facts as a separate rate, the same question in other words, cost per answer, public tasks that others can rerun.

Also close: **Full Fact** (UK fact-checking charity), 15 Oct 2026: same 22 questions daily, 15 Jul-22 Sep 2026, 7,625 answers. Found different answers on different days, gives no error rate; plans reworded questions next ([report](https://fullfact.org/ai-benchmark/report-one)) [P]. General chatbots, not front desks.

## 8. What I could not check
- Blocked: Gartner's own pages (used reprints), the Air Canada ruling, G2's main site, US labour statistics, the official California site (used State Net's copy of the law).
- Not found: cost of a contact in a small business; failure rate on live desks; an independent count of small online shops; national share of firms using AI at the help desk.
- Not confirmed: closing of the Salesforce-Fin deal; exact start of Maine's law; New Jersey details; health-privacy guidance in 2026; Zendesk's price under the new tiers.
- The digest site vibegraveyard.ai is a collection of failures, useful for leads. Open the originals before the report quotes the Douyin, Korea, Commonwealth Bank, Reinforce, Salt or tax-office cases.
- All legal lines need a lawyer's check before publishing.

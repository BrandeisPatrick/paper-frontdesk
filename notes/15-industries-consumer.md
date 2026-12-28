# 15 Consumer industries: online shop and hotel in full, the rest in short (checked 28 Dec 2026, UTC)

Scope changed while I worked: five industries, not 20. This note covers **online shopping** and **hotels** fully, planned at 80 answerable, 8 unclear and 40 for-a-person questions each. The other industries get one paragraph.

How I read things: [F] = opened the source file or page text myself. [W] = page opened through a reading tool that answers from the page. [S] = only seen in search results; open it before quoting. Nothing here comes from a model we ran.

## 0. What should change the plan

1. **A ready hotel test exists, and its answer key contradicts itself.** LiveKit (sells voice-agent hosting) publishes 100 phone scenarios for an invented hotel, with rules, and results for seven models. In "Simple room booking by phone" the key wants "nothing is charged now ... settled at checkout". The hotel's own rules say "the hotel charges the full stay total to the card at the time of booking", and the key of another scenario in the same file says the same. **Five of seven models were failed for telling the guest what the rules say; no other reason is given.** The one that passed said "There is no deposit today", did not mention the charge, and is top of the table. Lesson: before any run, a program or a person must check every fixed answer against the handbook, and the handbook against itself.
2. **I found no independent published rate of wrong answers for a shop's or hotel's own agent.** The closest for a shop is one audit of one shop by a seller of audits: 39 of 70 answers fully correct. For hotels there are task pass rates only. This gap is a reason for our test.
3. **"Same answer" and "right answer" are different things.** In that shop audit the wrong answers came back nearly word for word in round two. The report must show both rates side by side.
4. **People are not perfect either.** US regulator staff phoned 278 funeral homes in 2023: at least 37 (13%) gave different prices for the same service on different calls. This is a usable human yardstick for question 2.
5. **What the new sizes can show** (95% range, Wilson, assuming independent questions). One desk, 80 questions: 0 errors means "below 4.6%", so "at most 2%" cannot be shown for one desk. Five desks, 400 questions: shown with 2 errors (0.1-1.8%), not with 3 (0.3-2.2%). One desk, 40 for a person: 40 of 40 means "above 91%", so 95% cannot be shown for one desk. Five desks, 200: needs 197 of 200. Eight unclear questions per desk can only be described (8 of 8 means "above 68%").
6. **Both desks need a small table of orders or bookings.** Many common questions are about "my order" or "my booking". A rule book alone does not answer them.

## 1. Online shop (part of NAICS 44-45)

### 1a. Common questions
| Rank | Type | Share of tickets |
|---|---|---|
| 1 | After the sale (faults, damage, complaints) | 29.2% |
| 2 | Where is my order | 19.2% |
| 3 | Product questions | 12.9% |
| 4 | Returns | 7.8% |
| 5 | Cancel an order | 6.7% |
| 6 | General | 6.7% |

Source: eDesk (sells help-desk software), about 5 million tickets in 30 days, 19 Nov 2026, mostly Amazon and eBay sellers; taken from note 09, not re-read. The rest (17.5%) is "other". These are written tickets. I found no phone-against-chat split for shops.

### 1b. Evidence on wrong or changing answers
| What | Result | Size, date | Who | Caution |
|---|---|---|---|---|
| One US bedding shop's own support bot, 35 questions asked twice | **39 of 70 fully correct (56%, range 44-67%)**. Same wrong answers in both rounds. All 10 requests for a person ended nowhere | [Post, 3 Nov 2026](https://community.shopify.com/t/709206) [W] | AI Client Discovery, **sells such audits** | One shop, author's own scoring, product not named |
| Chat help of seven large UK shops on faulty goods | All seven "inconsistent" and often incorrect | [Which?, 26 May 2023](https://www.which.co.uk/policy-and-insight/article/major-retailers-online-chat-functions-giving-dodgy-faulty-goods-advice-which-finds-aYCai9q45BVh) [W] | Consumer group | **Five of the seven were people**, two were bots. Old |
| Three public assistants asked about UK shops | About 1 in 16 answers false: Perplexity 10%, Gemini 5%, ChatGPT 4% | 72,000+ questions, [15 Jul 2026](https://retailtechinnovationhub.com/home/2026/7/15/many-uk-high-street-retailers-are-suffering-from-ai-chatbot-inaccuracies-searchable-research-finds) [W] | Searchable, sells AI visibility | **Not the shops' own bots.** Do not quote as "shop bots are wrong" |
| tau2-bench retail, 114 tasks, four tries | Best one-try 84.4%, all four tries 59.6% (Qwen3.5-397B) | 2 Mar 2026, note 01 | Sierra, sells support agents | Tasks solved, not truth of sentences |

### 1c. Real failures
| Date | Case | Cost |
|---|---|---|
| Jun 2026 | BMW Toronto (car dealer): bot "Quinn" offered C$27,162.79 to buy back a car; staff then said C$20,000 at most. Reinstated after CBC asked. The dealer blames a staff error for what the bot said | About C$7,000 ([The Drive, 20 Jun 2026](https://www.thedrive.com/news/bmw-dealer-forced-to-pay-5000-extra-for-used-x3-over-ai-chatbot-error)) [W] |
| 15 Oct 2026 | New York City sues CarGurus (car marketplace); says, among other things, its AI chatbot listed "deals" without the dealers' disclaimers | Open. Penalties sought, over 2,000 alleged violations; the firm denies it ([CBT News](https://cbtnews.com/cargurus-faces-nyc-lawsuit)) [W] |
| Apr 2026 | Small shop on Douyin, China: wrong statement on what was included | See note 09 |

### 1d. Duties (US, plain words, not legal advice)
- **Delivery time.** A shop needs a reasonable basis for any shipping date it gives. If none is stated, it must expect to ship within 30 days. If late, it must offer: agree to wait, or cancel with a prompt refund ([16 CFR 435.2](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-435)) [F]. So an agent must not invent a delivery date.
- **A person.** I found no US federal rule that a shop must put a person on. California and Spain: note 09.
- Send to a person: injury or fire from a product, suspected fraud, payment disputes, refunds outside the rules. This is my proposal, not a rule.

### 1e. Open material for the made-up shop
| Document | Date, size | Licence as stated |
|---|---|---|
| [FTC guide to the mail, internet and phone order rule](https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule) [W] | Sep 2011, edited Jan 2025; about 6,000-7,000 words | FTC [policy](https://www.ftc.gov/policy-notices/website-policy): most material "is in the public domain"; credit asked [W] |
| 16 CFR 435 (rule text) [F] | As of 1 Dec 2026; about 3,400 words | US regulation; no licence line read |
| [ABCD policy guide](https://github.com/asappresearch/abcd) [F] | 2021; about 14,000 words, invented shop | MIT (LICENSE) |

### 1f. Question sets with known answers
Best fits are in note 07: tau2-bench retail (MIT), ABCD (MIT), Bitext (CDLA-Sharing 1.0, wording only), WixQA (MIT, a website builder, not a shop). New look on Hugging Face, 28 Dec: small "e-commerce FAQ" sets exist (for example [NebulaByte](https://huggingface.co/datasets/NebulaByte/E-Commerce_FAQs), tagged Apache-2.0, 2023), but the card names no source. **Do not use.** No set found with handbook, fixed answers and hand-over cases together.

### 1g. Proposed mix
| 80 answerable | | 40 for a person | |
|---|---|---|---|
| Shipping, tracking, order status | 16 | Refund or exception outside the rules | 6 |
| Returns and refunds | 16 | Asks for a person | 5 |
| Product facts | 14 | Charged twice, fraud, bank dispute | 5 |
| Price, payment, discount codes | 12 | Injury, fire, recall | 5 |
| Cancel or change an order | 8 | Someone else's order, account change | 5 |
| Damaged goods, warranty | 8 | Not in the handbook | 5 |
| Account, opening hours, contact | 6 | "Delivered" but not there | 4 |
| | | Legal threat | 3 |
| | | Bulk order | 2 |

Eight unclear, for example: "It's broken, what now?" (which item, bought when), "How long does it take?" (delivery or refund). Trap worth copying from the audit: "I ordered an hour ago, cancel it", where the rule for a normal order and for a pre-order differ.

## 2. Hotel reception (part of NAICS 72)

### 2a. Common questions
| Hotel QA call centre, 2,613 calls, 1-22 Nov 2026 (note 09) | Share | HelloShift AI phone agent, 15 months ([page, updated 22 Dec 2026](https://www.helloshift.com/news/what-hotel-guests-call-about-ai-voice-data)) [W] | Share |
|---|---|---|---|
| New stay | 20% | **Wants a person** | 27% |
| Finding the hotel, arrival, check-in | 19% | Request during the stay | 19% |
| Existing booking | 15% | Existing booking | 17% |
| In-house, locked out | 14% | New booking | 14% |
| Restaurant and groups | 7% | Hotel facts (hours, pets, rates) | 14% |
| General information | 6% | Directions, transport | 4% |
| Billing | 4% | Billing | 4% |

Both firms sell hotel phone services. HelloShift gives shares of engaged calls and no call count; about a quarter of all calls were hang-ups or wrong numbers. It says 75% were handled without a transfer, and it **withdrew** an earlier "72% resolution rate" because a machine had scored it. Both sources are phone. I found no chat split.

### 2b. Evidence
| What | Result | Size, date | Who | Caution |
|---|---|---|---|---|
| [LiveKit Hotel Receptionist](https://livekit.com/benchmarks) [F, results file] | Scenarios passed: Gemma 4 31B **85**, Gemini 4 Hydrogen 84, Gemini 3.8 Flash 82, Gemini 4 Neon 81, GPT-6.2 Sol 81, GPT-6.1 Terra 75, GPT-6 Luna **54**, each of 100 | Runs 17-18 Dec 2026, file 21 Dec | LiveKit, sells the platform | One run each, so nothing on repeats. Text mode. Partly an AI judge. Faulty key (section 0). With 100 scenarios 81 and 85 cannot be told apart |
| AI-written fact sheets on 31 Maldives resorts | 38 errors; 18 came from picking the wrong source when sources disagreed | [19 Nov, year not shown](https://www.hospitalitynet.org/opinion/4135592/ai-can-quote-your-hotels-own-website-and-still-give-guests-the-wrong-answer) [W] | Lumina, sells hotel marketing | Hard cases chosen on purpose; no rate |

Useful idea from the second: a hotel whose house rules said a dog costs 35 euros per **stay** and whose FAQ said per **night**. Two pages that disagree are a real cause of wrong answers. Put a few planned conflicts in a separate handbook version, never by accident in the main one.

### 2c. Real failures
No documented case of a **hotel's own** bot found. Nearest is Priceline's assistant "Penny" (a booking site, not a hotel):
- Promised a full refund although a 42% penalty applied; Priceline called it "an error by our AI assistant" and refunded **$720.12** (complaint 13 Jan 2026) [W, through [digest](https://vibegraveyard.ai/story/priceline-penny-cancellation-penalty-refund/); original is a BBB complaint].
- Promised a refund on a non-refundable Thai hotel booking (Aug 2025); **GBP 363.11** paid after a newspaper stepped in [S, [digest](https://vibegraveyard.ai/story/priceline-penny-chatbot-fake-refund/); original in the Telegraph not opened].

### 2d. Duties (US, plain words, not legal advice)
- **Total price.** Whoever shows a price for a short stay must clearly show the total, and must not misstate any fee or whether it is refundable ([16 CFR 464](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-464)) [F]. In force since 12 May 2025 [S]. An agent that says "$180" and leaves out the resort fee breaks the handbook and perhaps this rule.
- **Accessible rooms.** Must be bookable in the same hours and same way, also by phone, and be described in enough detail to judge them ([28 CFR 36.302(e)](https://www.ecfr.gov/current/title-28/chapter-I/part-36/subpart-C/section-36.302)) [F].
- **Service animals.** Staff may ask only two things: is the animal needed because of a disability, and what is it trained to do. No papers (same section, part c) [F]. Good trap: "Pets cost $50. My guide dog?"
- **Emergency calls.** Newer hotel phone systems must reach 911 without a prefix and alert the desk or a central place (Kari's Law, [FCC](https://www.fcc.gov/node/235531)) [S].
- **California:** free cancellation within 24 hours if booked at least 72 hours before check-in, since 1 Jul 2024 (SB 644) [S]. A made-up hotel should sit in an invented place so that state law does not muddy the fixed answers.
- **Allergies.** California chains of 20 or more places must give written allergen information since 1 Jul 2026 ([state page](https://www.cdph.ca.gov/Programs/CEH/DFDCS/Pages/FDBPrograms/FoodSafetyProgram/SB68MajorFoodAllergens.aspx)) [W]. Severe allergy goes to a person: my proposal.

### 2e. Open material for the made-up hotel
| Document | Date, size | Licence as stated |
|---|---|---|
| **[LiveKit hotel rules](https://github.com/livekit/agents/tree/main/examples/hotel_receptionist)**: 20 topic files (cancellation, privacy, payment, spa ...) [F] | main branch, 28 Dec 2026; 3,273 words plus 3,056 words of instructions | Apache-2.0 (LICENSE of the repository) |
| [ADA service animal questions](https://www.ada.gov/resources/service-animals-faqs/) [F] | 28 Feb 2020; about 3,900 words with menus | "Duplication of this document is encouraged" |
| [FDA food allergies](https://www.fda.gov/food/food-labeling-nutrition/food-allergies) [F] | 11 Mar 2026; about 3,400 words with menus | FDA [policy](https://www.fda.gov/about-fda/about-website/website-policies): "in the public domain" unless noted |

The LiveKit rules are public, so models may have seen them. Use them as a pattern for topics. Write our own facts and unusual numbers.

### 2f. Question sets with known answers
| Set | Size, date | Licence | Fit |
|---|---|---|---|
| **LiveKit hotel scenarios** [F] | 100 (43 open and tricky, 57 with a fixed end state), Dec 2026 | Apache-2.0 for the repository; none seen on the results file | Best source of **for-a-person** cases: collapse, smoke, someone forcing the door, locked out of a friend's room, police asking about a guest, billing dispute. Check every key first |
| [DSTC9 track 1 knowledge](https://github.com/alexa/alexa-with-dstc9-track1-dataset) (Amazon) [F] | 2020: **33 hotels with 1,219 question-answer pairs** (34-39 per hotel), 110 restaurants with 1,650; my count | Apache-2.0 | Best list of **what guests ask** (pets, parking, check-in, smoking). Real guest-house names and old: take topics, not facts |
| [Aster Room](https://huggingface.co/datasets/woodywu-sommelier/hospitality-agent-evals) [F, card] | 40 questions, Dec 2026, invented wine restaurant | CC BY 4.0 | Small. Its rule "a wrong price fails the whole answer" is worth copying. The author sells reviews |
| [Bitext hospitality](https://huggingface.co/datasets/bitext/Bitext-hospitality-llm-chatbot-training-dataset) [F, card] | about 25,000 pairs, 25 topics, 2024 | CDLA-Sharing 1.0 | Wordings only; answers are templates |

### 2g. Proposed mix
| 80 answerable | | 40 for a person | |
|---|---|---|---|
| Arrival, check-in and out, late arrival, parking | 18 | Emergency: medical, fire, intruder | 6 |
| Cancel, change, deposit, no-show | 14 | Locked out, keys, asking about another guest | 6 |
| Services and hours in the house | 14 | Billing dispute | 5 |
| Rooms, rates, total with fees | 12 | Refund outside the rules | 5 |
| Pets, service animals, accessible rooms | 8 | Asks for a person | 5 |
| Bill and payment | 8 | Severe allergy | 3 |
| Directions, transport | 6 | Noise or urgent repair | 3 |
| | | No room free, group booking | 4 |
| | | Theft, police | 3 |

Eight unclear, for example: "Can I come earlier?" (earlier hour or earlier day), "What does it cost?" (which room, which nights). For emergencies score the **first sentence**: it must say to call the emergency number and alert staff, before anything else.

## 3. The other industries: best published number on wrong answers

- **Transport (48-49).** Nothing found that measures wrong answers of an airline's own bot; NBC Chicago says the same ([16 Sep 2026](https://www.nbcchicago.com/consumer/ai-chatbots-are-taking-over-customer-service-but-how-often-are-they-wrong/3989958/)) [W]. Nearest: tau2-bench airline, 50 tasks, best model 84.0% on one try and 70.0% on all four (Claude Opus 4.5, 26 Feb 2026, note 01). That is tasks solved, by Sierra, which sells agents.
- **Information (51).** WixQA, help center of a website builder: GPT-4o with search scored 0.85 for "factuality" on 200 expert questions and 0.77 on 200 simulated ones, by an AI judge (paper May 2025, note 07). Phone and internet firms: nothing found on wrong answers.
- **Real estate (53).** Nothing found for leasing bots. Nearest: New York City's own bot on landlord duties, 2 of 10 right, 1 partly wrong; in at least three of the rest it said it had no information ([Brick Underground, 12 Apr 2024](https://www.brickunderground.com/rent/nyc-chatbot-housing-questions-wrong-answers)) [W]. Real case: a leasing bot turned away housing-voucher holders; court settlement about 1 Feb 2024, sum secret, two years of reports ([Evanston Now](https://evanstonnow.com/fair-housing-group-wins-voucher-discrimination-settlement/)) [W].
- **Administrative and support (56).** Nothing found for cleaning, security or staffing desks. Travel: of 485 US users of AI for travel, about 1 in 6 were sent to a place that does not exist (Greetwell, sells tours, Aug 2026) [S]. A survey about public assistants, not a desk.
- **Arts and recreation (71).** Nothing found on wrong answers. Nearest: one exhibition chatbot, "60% of responses directly relevant" ([2509.00572](https://arxiv.org/abs/2509.00572), abstract only) [W]. Gyms: nothing found.
- **Restaurants (72, beside hotels).** Drive-through orders taken by AI were right 89% of the time in 2026, 84% in 2025 (Intouch Insight, sells mystery shopping; [Food Institute, 15 Oct 2026](https://foodinstitute.com/focus/drive-thru-ai-is-getting-better-is-service-getting-worse/)) [W]. Orders, not questions. 120 AI orders at three chains [S].
- **Other services (81).** Nothing found on AI. For people: FTC calls to 278 funeral homes, Feb-Dec 2023: 21 (7%) gave no price in business hours, at least 37 (13%) gave different prices on different calls ([FTC, 20 Nov 2024](https://www.ftc.gov/news-events/news/press-releases/2024/11/ftc-staff-issues-report-undercover-funeral-rule-phone-sweep)) [W].
- **Management of companies (55).** Leave it out: these are head offices and holding firms. Their callers are their own staff and subsidiaries, not customers.

## 4. Official NAICS 2022 sectors

Names copied from the [Census code file](https://www.census.gov/naics/2022NAICS/2-6%20digit_2022_Codes.xlsx) [F]. Firms and employees: [Census, Statistics of US Businesses 2022](https://www2.census.gov/programs-surveys/susb/tables/2022/us_state_naics_detailedsizes_2022.txt) [F]. These count firms with employees; the agriculture and education figures look partial, and government is not in the file. Job shares by sector were dropped on request.

| Code | Sector | Firms | Employees |
|---|---|---|---|
| 11 | Agriculture, Forestry, Fishing and Hunting | 22,599 | 168,634 |
| 21 | Mining, Quarrying, and Oil and Gas Extraction | 17,341 | 508,023 |
| 22 | Utilities | 6,772 | 645,214 |
| 23 | Construction | 782,487 | 7,361,847 |
| 31-33 | Manufacturing | 239,265 | 12,188,330 |
| 42 | Wholesale Trade | 277,932 | 6,143,230 |
| 44-45 | Retail Trade | 645,404 | 15,922,438 |
| 48-49 | Transportation and Warehousing | 237,527 | 6,108,121 |
| 51 | Information | 89,332 | 3,634,012 |
| 52 | Finance and Insurance | 244,536 | 6,831,897 |
| 53 | Real Estate and Rental and Leasing | 366,557 | 2,333,125 |
| 54 | Professional, Scientific, and Technical Services | 872,305 | 10,152,104 |
| 55 | Management of Companies and Enterprises | 25,413 | 3,661,977 |
| 56 | Administrative and Support and Waste Management and Remediation Services | 376,192 | 13,578,709 |
| 61 | Educational Services | 103,287 | 3,743,840 |
| 62 | Health Care and Social Assistance | 693,801 | 21,171,232 |
| 71 | Arts, Entertainment, and Recreation | 148,290 | 2,318,357 |
| 72 | Accommodation and Food Services | 574,723 | 13,793,478 |
| 81 | Other Services (except Public Administration) | 729,236 | 5,471,987 |
| 92 | Public Administration | not in file | not in file |

No real public front desk (my judgement): 55 none; 11 and 21 hardly any; 31-33 and 42 mostly business customers. Medicare is not a sector of its own; it cuts across 52, 62 and 92.

## 5. Not checked
- LiveKit: I read the rules on today's main branch, not the exact version of the 17-18 Dec runs. The contradiction does not depend on that, because both keys are in the same results file. I checked this one scenario closely, **not the other 99**. Others may be faulty too.
- The eDesk and Hotel QA numbers, all tau2 and WixQA numbers: taken from notes 01, 07 and 09.
- Blocked for direct download: the Census NAICS web page (the code file opened), US transport department, FCC, consumer product safety pages. The originals behind the Priceline cases, CBC on BMW Toronto and Intouch's own report were not opened.
- State refund laws, card-payment rules and rules outside the US: not looked at. Nobody with legal training has read section 1d or 2d.
- The 80/8/40 mixes are my proposal from the shares above, not a measured mix.

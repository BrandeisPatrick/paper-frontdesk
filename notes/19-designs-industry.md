# 19 Designs in industry: what companies publish about their front-desk agents

Checked 28 Dec 2026 (UTC). No AI model was called, no company's bot was tried.
**How read:** [F] = whole page or whole relevant part. [P] = part. [W] = through a page-reading tool, not word for word. [Z] = only through another writer's summary.
**CLAIM** = the company says it, without a method we can check. "Sells" = sells this kind of agent.
Letters A to J are the families of the brief. Two are new:
- **K one agent that decides itself:** the model chooses at each turn to look up, ask, act or hand over. (In B the program always looks up first.)
- **P AI helps, a person answers.**

## 1. What should change the plan

1. **No company has published how often its agent gives the same answer to a reworded question.** 43 company designs read, 0 such numbers. Sierra says openly that "the same input can deliver different outputs". Closest: MindFlow (shop) ran each of 53 simulated tasks five times with varied wording. It counted *tasks solved* all five times, not sameness, and gives only relative gains in the text. Our second measure is a real gap in industry too.
2. **Only three operators print absolute rates of invented facts**, each counted differently:
   - **Tencent's advertising desk**, people as judges, share of answers with anything made up or unsupported: plain search **0.57 to 1.17%**, best design **0.13%** (internal customer-service set, 3,000 questions). In live use only invented links were counted: 0.0041% to 0.0003%.
   - **Amazon's shopping assistant**, model as judge, share of *claims* backed by a source, on real questions: **83.86%** without and **95.46%** with "cite your source" in the prompt.
   - **Ryt Bank**, live logs: under 1.5% of cases, mostly in the FAQ part. How cases were counted is not explained.
   All others give relative drops ("half", "90% less") or nothing.
3. **Easy questions will not separate the designs.** At Tencent's level (1.17% against 0.60%) a test needs about **4,200 questions per design** to see the difference (my calculation: 80% chance, 5% error level). At 10% against 5% it needs about 430. So our questions must be hard: look-alikes, missing facts, false assumptions. Otherwise all designs will look the same.
4. **The usual product is a layered mix, not one family:** look up (B) + fixed procedure for risky steps (D) + hand-over (I), often + checker (F). 33 of 43 designs mix two or more. Our plan should have one arm "**the industry mix**" (B + F + I), or readers will say we tested straw men.
5. **Voting on answers (H) is not used.** 0 of 43 do it. MindFlow compares several *plans* before acting; in its simulation this raised "solved all five times" by 62.5% (relative, own test, 53 tasks). So H is not proven useless, only absent. Keep it as a low-priority arm.
6. **One prompt with the whole handbook (A) is in no company design.** Only one guide (Anthropic's) starts there. But our handbooks are small, and A beat a step-by-step flow in a paper (note 02, arXiv 2604.27891). So A stays as the baseline, with this said openly.
7. **Best cheap design to add: approved answer + yes/no check.** OpenRouter (sells model access) tested it on a made-up product, very like our set-up: matching by likeness alone gave 11 to 30 wrong answers per 100 questions; with a yes/no check by a cheap model, 340 served answers, 0 wrong. Small: only 94 different question-answer pairs, so up to 3.8% wrong is still possible (my calculation).
8. **"Resolved" is not "right".** When sellers give a result, it is mostly a resolution rate. Fin counts a customer who leaves without asking again as resolved. UnitedHealthcare's "90% did not need an advocate" (March) became "resolved 90%" in the press (October).

## 2. Designs sold as products (22)

| Name (maker) | Family | What is documented | Only claimed, and numbers | Date, link, how read |
|---|---|---|---|---|
| **Fin** (Intercom; Salesforce has signed to buy it, note 09) | B F I, with C D G | Clean the question, search, re-rank, write, check the answer against the sources. Before that it checks for a ready "Custom Answer" or a workflow. If unsure it asks back or hands over. Procedures mix plain text with if/else and code | 76% average resolution (CLAIM). **Own A/B test:** Apex 3 against Apex 2: replies flagged for unsupported claims **down 50%**, all resolutions +2.8%, confirmed ones +12.3%. Judge is their own model; no absolute rate, no sample size | [Engine, 14 May 2026](https://www.intercom.com/help/en/articles/9929230-the-fin-ai-engine) [F]; [Procedures, 26 Nov 2026](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained) [F]; [Apex 3, 17 Dec 2026](https://fin.ai/research/how-we-post-trained-apex-3) [P] |
| **Fin, choosing the rules per turn** | **G** | Small model picks at most 10 matching rules per talk; also decides if tools or a procedure are needed at all | Best G evidence from a live product, see section 4 | [25 Sep 2026](https://fin.ai/research/how-fin-scales-customer-defined-behaviour) [F] |
| **Fin, hand-over model** | **I** | Three choices: answer, offer a person, hand over now. Own small model does 90% of cases, a big model the rest | 97.4% right on the test set, "over 98%" on the 90%. Resolution up (p < 0.01, size not given), cost per resolution about -3%. The first training labels came from a language model | [11 Sep 2025](https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question) [F] |
| **Sierra** | K F J I B | 15+ models by task; the agent gets "goals and guardrails"; supervisor models screen the question and the reply; hard program guards (a tool is not offered before login) | No number. "A one-in-ten-thousand hallucination rate is a daily occurrence" is an example, not a result | [3 Dec 2025](https://sierra.ai/blog/constellation-of-models) [F]; [2 Oct 2025](https://sierra.ai/blog/enterprise-grade-agents) [P]; [13 Aug 2026](https://sierra.ai/blog/defense-in-depth-in-the-age-of-agents) [P] |
| **Decagon** | D B F I | Find the intent, pick one written procedure (AOP); if none fits, search and answer; a supervisor model reads every reply and may rewrite or hand over | "Compile into validated workflows": how, is not shown. No number | [Platform page](https://decagon.ai/modules/decagon-platform) [F]; [guardrails, 29 Jul 2025](https://decagon.ai/blog/designing-layered-guardrails-for-reliable-ai-agents) [F] |
| **Salesforce Agentforce** | E D B F J I | Request goes to a sub-agent (formerly "topic"). Six levels of control, up to Agent Script, where code runs before and after the model. A grounding check reads the draft | "2x relevance, 33% more end-to-end accuracy" than rivals and home-made systems: no test set, no method (CLAIM) | [Six levels](https://www.salesforce.com/agentforce/levels-of-determinism/) [P]; [engine, 10 Dec, year not shown](https://engineering.salesforce.com/inside-the-brain-of-agentforce-revealing-the-atlas-reasoning-engine/) [P] |
| **Google** CX Agent Studio, Dialogflow CX | E D J F | Root agent with sub-agents; older flows and playbooks can call each other; "callbacks" are program code outside the model; ready guardrails and supervisor agents | No number. Warns that the model can invent the *order* of tool calls | [Best practices](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/best-practices) [P]; [playbooks, 10 Dec 2026](https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook) [P] |
| **Amazon Connect** | K D I | One agent reasons and uses tools; special tools return control to the fixed call flow; "Escalate" is a tool | No number. Its example is a **hotel booking** call | [Guide](https://docs.aws.amazon.com/connect/latest/adminguide/agentic-self-service.html) [P] |
| **Amazon QnABot** (open code) | C B | Lex finds the intent, curated questions and answers; can also write from documents | No number | [Overview](https://docs.aws.amazon.com/solutions/latest/qnabot-on-aws/solution-overview.html) [P] |
| **Amazon Bedrock** Automated Reasoning checks | F | Policy text is turned into formal rules; the answer is tested against them. Reports findings, does not block by itself. Covers only what the rules capture | "Up to **99% verification accuracy**": that is the checker, not the bot; no test described on the pages read (CLAIM) | [Docs](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html) [P]; [blog, Aug 2025](https://aws.amazon.com/blogs/aws/minimize-ai-hallucinations-and-deliver-up-to-99-verification-accuracy-with-automated-reasoning-checks-now-available/) [P] |
| **Microsoft Copilot Studio** | K D B I | New agents: a planner picks topics, tools, knowledge. Classic: trigger phrases, then a written answer as fallback, then a fallback topic that can pass on. Advice: payments and deletions stay in a fixed topic | No number | [4 Nov 2026](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/generative-orchestration) [P]; [fallback](https://learn.microsoft.com/en-us/microsoft-copilot-studio/nlu-boost-node) [P] |
| **Microsoft healthcare agent service** | B F K | Answers from the customer's sources, shows the evidence, checks each answer (evidence, codes, origin) | "The safeguards are not foolproof"; the buyer must measure | [Transparency note](https://learn.microsoft.com/en-us/azure/health-bot/transparency-note) [P] |
| **Rasa CALM** | D C B | The model only turns the message into commands; a program runs the flow. Replies are templates, rewording is **off** unless switched on. Search can return a stored answer word for word | $0.04 against $0.10 per message, 2.08 against 7.4 s (LangGraph tutorial bot, GPT-4, Aug 2024). Consistency: **5 talks**, 1 without a fault. CLAIM, own rival test; code published | [CALM](https://rasa.com/docs/learn/concepts/calm) [P]; [test](https://rasa.com/blog/cutting-ai-assistant-costs-the-power-of-enhancing-llms-with-business) [P] |
| **Parlant 4** (open code) | G F B | Only matching policies are shown; a second model can review the draft. **Change:** "canned responses" are now examples to imitate, "the customer always receives words the model wrote" | No number | [16 Nov 2026](https://www.parlant.io/blog/parlant-4/) [F]; [canned responses](https://www.parlant.io/docs/customizing-behavior/canned-responses/) [P] |
| **Zendesk** | D B I | Per topic: a scripted dialogue or a written procedure that the model follows; search if no procedure | "Path to 80% automation" (CLAIM) | [Docs](https://support.zendesk.com/hc/en-us/articles/8966284087066-About-AI-agents-with-agentic-AI) [P] |
| **Ada** | K B F D I | Engine chooses: ask, knowledge, tool, playbook, person. Each reply is checked: safe, relevant, matches the knowledge base | No number on the page opened | [Docs](https://docs.ada.cx/docs/welcome/agent-logic) [F] |
| **Cognigy**, **Genesys**, **PolyAI** | D B I, Cognigy also K | All three: an agent step inside a drawn flow, and a way to pass to a person. PolyAI: curated FAQ topics, search finds the closest, the model words the reply | PolyAI: its model "says I don't know instead of hallucinating" (CLAIM) | [Cognigy](https://docs.cognigy.com/ai/agents/develop/node-reference/ai/ai-agent), [Genesys](https://help.genesys.cloud/articles/ai-guides-overview/), [PolyAI](https://docs.poly.ai/knowledge/faqs/introduction) [P] |
| **Kore.ai** | K D E B I J | **Best public decision guide:** free agent for questions, fixed flow where wording must not vary, supervisor only if owners differ. No search result: say so and pass on | No number | [Agent or flow](https://koreai.mintlify.app/agent-platform/abl/how-to/choose-reasoning-agent-or-flow.md), [policy questions](https://koreai.mintlify.app/agent-platform/abl/how-to/build-policy-qa-agent.md) [P] |
| **Inbenta Encore** | **C** | Answers are written and signed off before, then matched. The page also says "the model shapes the wording", so not fully word for word | "98 to 99% accuracy" (CLAIM, no method) | [1 Dec 2026](https://www.inbenta.com/articles/ai-for-banking) [P] |
| **Infinitus** (health calls) | nearest C, I | Knowledge graph limits what may be said; passes on outside its scope | "Hallucination-free" (CLAIM of the CEO) | [Press, 24 Apr 2025](https://www.fiercehealthcare.com/ai-and-machine-learning/infinitus-adds-ai-voice-agent-patients) [P] |
| **Tencent ADP** for a medical-device maker | B I | First fix the exact model number, then search; every step cites a page; below a score of 0.78 it refuses and offers an engineer | 93.4% "verified accuracy" against 60-63% for plain search; no number of questions (CLAIM) | [2 Sep 2026](https://adp.tencentcloud.com/blog/medical-device-after-sales-agent-production-practice) [P] |
| **deepsense.ai** for a US telecom | D I | Decision trees lead, the model classifies and rewords | No number | [Case page](https://deepsense.ai/case-studies/smarter-customer-support-at-lower-cost-automation-that-scales/) [P] |

The Fin sub-rows count as one product. Cognigy, Genesys and PolyAI count as three.

## 3. Designs that companies describe for their own desks (21)

| Company | Family | How it works | Result and how measured | Invented? / Same answer? / Hand-over? | Date, link, how read |
|---|---|---|---|---|---|
| **Ryt Bank** (Malaysia) | E B | Input guard, intent router, then a payment or an FAQ agent; the FAQ agent rewrites the question and searches | **< 1.5% of cases invented** in production logs; limit 2% for harmless, 0.5% for high-stakes ones | Yes, way of counting not given / no / no | EMNLP industry, Nov 2025, [paper](https://arxiv.org/abs/2510.07645) [P] |
| **Nubank** (bank, Latin America) | K I J B | One agent with written routines, ready text blocks that it adapts, and tools; passes on when unsure, off-routine or data is missing | Card delivery: +37 points satisfaction, +29 points self-service. Compared with "prior agent variants" (summary) or the "legacy solution" (section 6.3): the paper says both. GPT-4.1, GPT-5 | No rate / no / rate not given | KDD 2026, [paper](https://arxiv.org/abs/2606.08867) [P] |
| **Bank of America, Erica** | **C** I | More than 700 intents with reviewed answers. "Nothing generative goes in front of clients" (Aug 2025). Generative help only for staff | "98% find what they need" (CLAIM) | No / by design, not measured / yes | [Banking Dive, 25 Aug 2025](https://www.bankingdive.com/news/bank-of-america-erica-virtual-assistant-ai/758519/) [W]; [15 Apr 2024](https://www.bankingdive.com/news/bank-of-america-erica-ai-assistant-mobile-digital-banking-nikki-katz/713198/) [W] |
| **Klarna** | E | Requests are routed to different tasks; prompts fitted to the case | "80% faster resolution" (CLAIM in a LangChain advert) | No / no / no | [12 Feb 2025](https://www.langchain.com/blog/customers-klarna) [F] |
| **Booking.com** (hosts answer guests) | **C** I K P | Three outcomes: host's own template (preferred), free text, or **no answer**. Refunds are never answered. Host approves | "73% more partner satisfaction" (CLAIM) | No / no / yes, as "refrain" | Design [Z: ZenML](https://www.zenml.io/llmops-database/genai-agent-for-partner-guest-messaging-automation); number [Booking](https://news.booking.com/bookingcom-debuts-agentic-ai-innovations-adding-to-its-robust-suite-of-genai-tools-for-customers/) [P] |
| **DoorDash** (drivers) | B F I | Cheap likeness check first, model check only if suspicious; failed reply: try again or a person | "90% fewer hallucinations, 99% fewer severe breaches": no base rate, no method. A second "about 90%" (2026) is for a different fix, tidying what the model sees, measured in simulation before launch | Relative only / no / no | [Z: ZenML](https://www.zenml.io/llmops-database/building-a-high-quality-rag-based-support-system-with-llm-guardrails-and-quality-monitoring), [Z: InfoQ, 13 Mar 2026](https://www.infoq.com/news/2026/03/doordash-llm-chatbot-simulator/); own site refused us |
| **Yelp** | E B C F | Router to five paths. Questions: search, then write. **Cancel and review: fixed text**, because of legal and money risk. Every link is checked against the source article | Right article among 5: about 94%. Resolution "doubled" in an A/B test. Model invented links "frequently" before the check | Links only, no rate / no / no | [27 May 2026](https://engineeringblog.yelp.com/2026/05/beyond-menu-tree.html) [F] |
| **Lyft** | E | Router to rider or driver intent, then a specialist; safety checks run beside it | "87% shorter resolution time" (CLAIM) | No / no / no | [27 May 2026](https://www.langchain.com/blog/lyft-built-a-self-serve-ai-agent-platform-for-customer-support-with-langgraph-and-langsmith) [P] |
| **Airbnb** | K F D | Moved from drawn flows to a model that picks tools; old flows live on as tools; strict checks (claims) stay in flows; guards run side by side | "A third of issues" in North America (CLAIM) | No / no / no | [Z: ZenML](https://www.zenml.io/llmops-database/evolving-a-conversational-ai-platform-for-production-llm-applications); [talk abstract, Nov 2026](https://qconsf.com/presentation/nov2026/how-airbnb-guardrailed-its-ai-customer-support-agent); [TechCrunch, 13 Feb 2026](https://techcrunch.com/2026/02/13/airbnb-says-a-third-of-its-customer-support-is-now-handled-by-ai-in-the-u-s-and-canada/) [P] |
| **Shopify Sidekick** (merchants) | K G | One agent; instructions come with the tool result, only when needed. Warns against many agents early | "Improved across all metrics", no figures. Judge agreement with people 0.61, people among themselves 0.69 | No / no / no | [26 Aug 2025](https://shopify.engineering/building-production-ready-agentic-systems) [F] |
| **Wix** site chat | B G I | Owner's remarks become searchable facts or searchable instructions | None | No / no / no | [5 Jan 2025](https://www.wix.engineering/post/how-wix-s-ai-site-chat-redefines-chatbots-with-adaptive-feedback-and-dynamic-knowledge) [P] |
| **Amazon** shopping assistant | B + cite | The model must cite the source while it writes; no extra model call | Claims backed by a source, prompt without against with citing: **83.86% to 95.46%** (real questions), 96.52% to 98.65% (made-up set); judge Llama-3.1-70B. But only about 70% of the citations were right. A/B test, over 10 million customers: use +3 to 10% | Yes, against the source / no / no | [v3, 13 May 2025](https://arxiv.org/abs/2503.04830) [P] |
| **MindFlow** (shop, household goods) | K, H on plans | Proposes several plans, scores them, takes one | Share handled by AI, against fixed rules: product advice 31.4% to 89.8%; **logistics and orders 64.56% to 65.15%, no gain** | No / tasks solved five times of five, varied wording, simulation, relative only / no | [7 Jul 2025](https://arxiv.org/abs/2507.05330) [P] |
| **Tencent** advertising desk (advertisers ask about rules and accounts) | B F | Search in text and in a graph of linked facts; model trained to stay with the sources; links are checked before sending | Answers with invented content, judged by experts: Qwen3-32B plain search 1.17%, + graph 0.60%, + simple training 0.47% (reward training alone 0.17%; corrected 27 Dec, see note 20), **all together 0.13%**; GPT-5.2 0.57% to 0.23%; DeepSeek-V3.2 0.77% to 0.30%. 3,000 questions, so 0.13% is 4 answers and 0.30% is 9: **that gap may be chance** (my test, p = 0.27). Two-week A/B: invented links 0.0041% to 0.0003%, first word 2.5 to 3.1 s | **Yes, absolute, by people** / no / no | [2602.22584, 26 Feb 2026](https://arxiv.org/abs/2602.22584) [P] |
| **LinkedIn** (support staff) | B P | Search over a graph of old tickets | Median time per issue -28.6%, random split of the team; GPT-4 | No / no / no | [2404.17723](https://arxiv.org/abs/2404.17723) [P] |
| **Uber** (engineers ask) | B | Helpers clean the question and pick the document, then search | 27% more acceptable answers, **60% less wrong advice** than plain search; 100+ questions, 40+ policy documents, model judge | Yes, relative / no / no | [29 May 2025](https://www.uber.com/blog/enhanced-agentic-rag/) [W] |
| **Exelon ELECTRA** (power engineers) | B + word-for-word quotes | Answers must quote the standard with page number | Backed by source **3.46 to 4.73 of 5**, flow of text 4.65 to 4.31; 932 checked questions, GPT-4o judge | Yes, as a mark / no / no | [IEEE PES 2026](https://index.mirasmart.com/PESGM2026/PDFfiles/PESGM2026-001740.pdf) [P] |
| Energy utility assistant | B | Question cleaning, mixed search | Small pilot; time 14.2 to 8.3 minutes | No / no / no | [2607.24792](https://arxiv.org/abs/2607.24792) [abstract only] |
| **GoHealth PlanGPT** (Medicare sales) | B P | Licensed agent asks, tool answers from the plans' Evidence of Coverage | "10 minutes shorter calls", with other changes (CLAIM) | No / no / person always answers | [2024 season](https://www.gohealth.com/newsroom/brand-stories/harnessing-ai-to-enhance-medicare-enrollment-how-gohealths-plangpt-delivered-clarity-this-aep/) [P] |
| **Humana** (health plan) | P | Helps 20,000 advocates during calls; "human in the loop" | None | No / no / person always answers | [2026](https://techinformed.com/humana-rolls-out-google-cloud-built-agent-assist-for-member-calls-as-payer-scales-agentic-ai/) [P] |
| **UnitedHealthcare Avery** | I, rest not published | Talks to members, passes on with a summary | "90% did not need an advocate" (CLAIM) | No / no / yes | [26 Mar 2026](https://www.uhc.com/news-articles/newsroom/avery-announcement), [Oct 2026: 21 million members](https://www.fiercehealthcare.com/payers/unitedhealthcare-expands-ai-companion-avery-21m-members) [P] |

Cigna ([W]) and Aetna ([P]) also have member assistants; nothing on the design is published, so they are not counted. Extra model calls, cost or delay were given only by Rasa, Fin (relative), Tencent and OpenRouter.

## 4. The strongest evidence, and where it disagrees

**Choosing the rules per turn (G).** Fin's live A/B tests, 2026: 97% of the needed rules kept, 57% of the unneeded ones removed. Rules were followed more often, cost fell, answer quality "held steady". But **resolution fell a little** with rule selection; Fin explains that following the rules means asking back more often. Sizes are kept secret. Shopify reports gains only. Fin switches G on only above a certain number of rules. *For us: with a short handbook G will show little. Test it only with many rules, or leave it out.*

**Approved answers + check (C).** [OpenRouter, 8 Dec 2026](https://openrouter.ai/blog/tutorials/semantic-caching/) [F]: 20 FAQs, 180 questions, 60 of the first 100 reworded and 40 look-alikes ("turn on" against "turn off").

| Set-up (four search models) | Answered, of 100 | Wrong |
|---|---|---|
| Likeness score above 0.75 | not shown | **11 to 30** |
| Very strict score | 5 to 27 | 0 |
| Loose score + yes/no check by a cheap model | 58 to 60 (at most 68 to 71 possible) | 0 |

The check wrongly refused 20 right pairs. One small own test by a seller. The look-alike idea fits our question set well.

**Program leads (D) or model leads (K)? Industry moves both ways.**
- Towards the program: Salesforce ([Dec 2025](https://www.salesforce.com/news/stories/ai-learned-to-play-by-rules/) [P]: "agents can reason creatively without being allowed to guess"), Rasa, Decagon, Genesys.
- Towards the model: Airbnb, Zendesk, Microsoft, Sierra. Salesforce's own help desk team said in [July 2025](https://www.salesforce.com/news/stories/ai-agent-customer-service-salesforce-learnings/) [P] that it had to drop its "deterministic mindset".
- Nobody shows a fair comparison. Rasa's has 5 talks.

**Salesforce changed its own help desk to Fin in September 2026** ([page](https://www.salesforce.com/agentforce/use-cases/customer-zero) [F]): 62% resolution since then. In July 2025 it had reported "the 85% range" with Agentforce. Do **not** read this as "Fin is worse": definitions and time differ. It shows how little resolution rates say.

**One agent or many (E)?** For routers: Lyft, Yelp, Klarna, Ryt, Salesforce. Against splitting early: OpenAI, Shopify, Kore.ai, Parlant ("splitting a conversation into pieces breaks it"). No numbers on either side.

**Fixed text.** Yelp and Erica keep it for risk. Booking.com prefers it. Parlant has just given it up. MindFlow's test hints that for logistics and order questions fixed rules do as well as the agent.

**Seller against seller.** Fin against Zendesk (Intercom's own test, 200 made-up questions on 48 articles): Fin's answers judged better, but **"no statistical difference in the hallucination levels"** ([page](https://www.intercom.com/blog/intercom-vs-zendesk-two-ai-agents-put-to-the-test) [P], undated, GPT-4 time). The levels are not given.

## 5. Design guides of the model makers (4)

| Guide | Says | Family |
|---|---|---|
| [OpenAI](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) [P] | Get the most out of one agent first; then manager or hand-offs; several layers of guards; plan for a person | K E F I |
| [Anthropic, support chat](https://platform.claude.com/docs/en/about-claude/use-case-guides/customer-support-chat) [P] | Put the company facts in the prompt with examples; add tools; search only when text gets long; router if tasks vary a lot. Targets: 95% right hand-overs, 100% right basic facts. These are goals, not results | A K B E |
| [Google patterns](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system) [P] | Start with one agent; coordinator routes a service desk; "review and critique" as checker | K E F |
| [Microsoft patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns) [P] | One agent if possible; hand-off between agents, telecom support as example | K E |

None gives a measured comparison. Anthropic makes the model that writes this note.

## 6. Is there a published design for our five desks?

| Desk | Found | Missing |
|---|---|---|
| **Medicare, health plan** | Staff tools: GoHealth (closest to our desk), Humana. For members: Avery (Medicare included), no design published. [Sierra's guide](https://sierra.ai/learn/ai-agents-for-health-plans) [P] says connect records, check identity, set rules for passing on. Infinitus calls Medicare plan members for a health questionnaire | Any rate of wrong answers |
| **Engineering office** | No customer desk of an engineering office found. Close: ELECTRA and Uber (own engineers), Tencent (device repair), LinkedIn (support staff) | The desk itself. Pattern to copy: quote the standard, refuse below a score |
| **Bank** | Best covered: Ryt, Nubank, Erica, Klarna. **Two opposite schools:** approved answers only (Erica) and look up then write (Ryt) | Rate for reworded questions |
| **Web shop** | Amazon (share of backed claims), MindFlow, Shopify (for merchants), [Fin for shops, 7 May 2026](https://fin.ai/research/structured-agentic-rag-for-e-commerce) [P]: hard limits such as price go into a filter, not into the likeness search | Invented policy facts |
| **Hotel** | Booking.com (host approves). Amazon Connect's example. Hotel sellers (Canary, HiJiffy, Asksuite): only automation shares in search results, not opened | Any design with a truth check |

## 7. Which designs to test, small and fair

Same handbook, same model, same list look-up tool, same hand-over rule in all arms.

1. **A** One prompt with the whole handbook (baseline).
2. **B + F + I "industry mix":** always search, write only from the hits and cite them (Amazon: large gain, no extra call), second call checks each fact against the hits, fail = person. This is Fin, Ada and Decagon without the brand. Costs at least one more call.
3. **C + check:** approved answers written from the fact table before any test question exists; closest match, yes/no check, no match = person. Repeats should be near word for word. **Most worth testing:** closest to banks, cheap, strong on both of our measures by design, and its weak spot (too many hand-overs, look-alike questions) is measurable.
4. **K** One agent that decides itself when to search. This is where sellers are heading, and note 17 (interim) reports a paper where it invented more than one plain search.
5. **D** if there is room: router to fixed steps.

Fairness: the writer of approved answers must not see the test questions. Report the share answered beside the share wrong, or arm 3 wins by refusing. The questions must be hard enough (point 3 above). Put look-alike questions ("with" / "without", "Part B" / "Part D") into every desk.

## 8. How common is each family?

Count of designs whose own description contains the family. 22 products, 21 companies' own desks, 4 guides. One design can count several times. My coding, one reader, so a count can be off by one or two; not a market survey, and firms that publish are not typical.

| Family | Products (22) | Own desks (21) | Guides (4) | All (47) | Industry and papers: where they differ |
|---|---|---|---|---|---|
| B look up, then answer | 16 | 12 | 1 | **29** | Same idea. Papers score the answer, firms mostly score search or "resolved" |
| I hand over by rule or when unsure | 15 | 6 | 1 | **22** | Firms mix written rules, customer's wish and doubt; papers mostly study doubt alone. Only Fin gives an accuracy |
| K one agent decides itself | 7 | 5 | 4 | **16** | Default in new products and all guides. Papers warn about wrong or skipped look-ups (note 17, interim) |
| D fixed flow or procedure | 14 | 1 | 0 | **15** | Biggest gap. Two of three products sell it; a paper found the full procedure in one prompt better (failed talks 11.5% against 24%, note 02) |
| F checker before sending | 9 | 4 | 2 | **15** | Firms say "we check"; almost none shows what the check alone adds, none says how often a right answer is blocked |
| E router, specialists | 3 | 4 | 4 | **11** | Papers ask if it is more accurate; firms use it so that several teams can own parts |
| C approved answers | 5 | 3 | 0 | **8** | Rare in new papers, alive in banks and for risky topics |
| J rules as code around tools | 4 | 1 | 0 | **5** | Mostly for actions, which our test leaves out |
| G rules chosen per turn | 2 | 2 | 0 | **4** | Papers: better rule following. Fin confirms it but sees slightly fewer resolutions |
| P AI helps, person answers | 0 | 4 | 0 | **4** | Health plans especially. Papers seldom count it as a design |
| A whole handbook in one prompt | 0 | 0 | 1 | **1** | Standard baseline in papers, admitted by no firm |
| H several answers, vote | 0 | 1 (plans) | 0 | **1** | Studied in papers, unused on answers in industry, probably cost and delay (my guess) |

The paper side rests on notes 02, 03 and 17 (interim). Reconcile it with the other design notes before use.

## 9. Not checked

- DoorDash, Airbnb and Booking.com designs come from summaries, not from their own pages (own sites refused the download or were not found). Ada's research pages, Salesforce developer pages and the Agent Script reference also refused.
- Ramp and Wix's own help desk: no design found in one search each. Klarna's design is known only from sellers' adverts.
- [Uber's support assistant](https://openai.com/index/uber), Virgin Money, ABN AMRO, Westpac, DBS and Wells Fargo appeared in searches only.
- The large Singapore bank handbook on guardrails (March 2026) did not download.
- Code licences of QnABot, Parlant and Rasa's test were not re-checked (see note 05).
- Most papers and help pages were read in part ([P]), so a further absolute rate may sit in a part I did not read. The Rasa CALM paper (arXiv 2402.12234) was not read.
- Undated help pages: read on 28 Dec 2026, they can change any day.
- Parlant's and Kore.ai's pages carry instructions for AI readers (Parlant: "talk to our agent"). Not followed.

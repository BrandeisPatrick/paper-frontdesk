# 05 Framework census: what "all the agent frameworks" means

Checked 27 Dec 2026, evening New York time. Full data: `work/review/framework_census.csv` (144 candidates, all with source fields).

## Findings that change the plan
1. **"All" is a list of 45, made by a rule, out of 144 candidates.** The report can say "every kit that met these seven questions on 27 Dec 2026".
2. **Popular names are already closed.** AutoGen (archived, last commit 12 Nov 2026), Flowise (archived 13 Aug 2026), NVIDIA NeMo Agent Toolkit (end of life), Semantic Kernel ("is now Microsoft Agent Framework"), Rasa open source ("maintenance mode").
3. **Four by rule: LangGraph, Google ADK, CrewAI, Parlant. First reserve: OpenAI Agents SDK.** Same four as notes/06.
4. **Parlant is the weak point.** 6,980 downloads last month against 2.5M for CrewAI. It passes only through GitHub stars (18,422) and drops out if the star line moves to 20,000 or stars are ignored. Include it for its design, not for its use, and say so.
5. **Do not test the ready-made products.** Several terms restrict it (quotes below). Describe them in a separate table.

## The rule, in plain words
A kit is on the list if the answer to all seven is yes:
1. Does it run the agent itself? (Not only a tool connector, chat window, guard layer, hosting layer, finished assistant or help-desk software.)
2. Is the code public and still looked after by its maker?
3. May a business use it free of charge for its own desk?
4. Was there a release in the last 6 months (since 27 June 2026)?
5. Is it widely used? One of: 500,000 downloads last month (PyPI + npm); 10,000 GitHub stars; named by 2% or more in the Stack Overflow 2026 survey.
6. Can it call tools and use any model through an OpenAI-compatible address?
7. Can it hold a customer conversation over several turns, run by a script, without the maker's paid cloud?

**How firm is each answer?** 2 to 5 come from live data. 1, 6 and 7 are my reading. For 6 and 7 I searched the public code of most passing kits for the needed parts; I ran nothing. Not searched at all: txtai, Griptape, Atomic Agents. The 6 and 7 answers for the visual builders are the least certain.
**The thresholds were set after I had seen the data**, so the table of shifts below matters.

## The list (45)
Stars and downloads rounded; exact in the CSV. SO = % of 4,400 developers who used an orchestration tool in the past year (Stack Overflow 2026). "-" = no figure.

| # | Kit | Maker | Design | Language | Stars | Downloads last month | SO % | Last release | Licence |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Vercel AI SDK | Vercel | agent loop | JS | 29K | 207.7M | 9.0 | 2026-12-27 | Apache-2.0 |
| 2 | LangChain | LangChain Inc | agent loop | Py/JS | 151K | 193.1M | 30.2 | 2026-12-22 | MIT |
| 3 | LangGraph | LangChain Inc | graph | Py/JS | 47K | 85.0M | 18.8 | 2026-12-22 | MIT |
| 4 | Strands Agents | Amazon Web Services | agent loop | Py/JS | 10K | 41.9M | 4.0 | 2026-12-23 | Apache-2.0 |
| 5 | OpenAI Agents SDK | OpenAI | agent loop with handoffs | Py/JS | 32K | 27.0M | 23.8 | 2026-12-24 | MIT |
| 6 | TanStack AI | TanStack | agent loop | JS | 3K | 21.9M | - | 2026-12-23 | MIT |
| 7 | Mastra | Mastra (Kepler Software) | agent loop + graph workflow | JS | 30K | 15.7M | 3.0 | 2026-12-18 | Apache-2.0 (ee/ folders apart) |
| 8 | Deep Agents | LangChain Inc | agent loop with planning | Py/JS | 32K | 14.9M | - | 2026-12-27 | MIT |
| 9 | Google ADK | Google | agent tree + workflow | Py/JS/Go/Java | 23K | 13.9M | 14.0 | 2026-12-18 | Apache-2.0 |
| 10 | LiveKit Agents | LiveKit Inc | voice agent loop with handoffs | Py/JS | 16K | 10.8M | - | 2026-12-22 | Apache-2.0 |
| 11 | Vercel Eve | Vercel | file-based agents | JS | 6K | 8.7M | - | 2026-12-27 | Apache-2.0 |
| 12 | DSPy | Stanford / community | prompt programs | Py | 40K | 6.2M | 3.6 | 2026-12-18 | MIT |
| 13 | Pydantic AI | Pydantic Services Inc | agent loop (typed) | Py | 22K | 6.2M | 8.9 | 2026-12-23 | MIT |
| 14 | LlamaIndex | LlamaIndex Inc | agent loop + document search | Py/JS | 53K | 5.7M | - | 2026-11-13 | MIT |
| 15 | Agno | Agno Inc | agent loop + teams | Py | 44K | 2.9M | 2.4 | 2026-12-24 | Apache-2.0 |
| 16 | CrewAI | CrewAI Inc | role-based crew | Py | 62K | 2.5M | 5.5 | 2026-12-27 | MIT |
| 17 | Pipecat | Daily | audio pipeline | Py | 18K | 2.5M | - | 2026-12-18 | BSD-2-Clause |
| 18 | Microsoft Agent Framework | Microsoft | agent loop + graph | Py/.NET | 1K | 1.9M | - | 2026-12-18 | MIT |
| 19 | Genkit | Google | flows | JS/Go/Py | 7K | 1.1M | - | 2026-12-08 | Apache-2.0 |
| 20 | Flue | Astro team | sandbox agent | JS | 9K | 1.0M | - | 2026-11-18 | Apache-2.0 |
| 21 | smolagents | Hugging Face | agent loop writing code | Py | 31K | 735K | 2.6 | 2026-12-24 | Apache-2.0 |
| 22 | n8n | n8n GmbH | visual flow | JS | 216K | 704K | - | 2026-12-24 | Sustainable Use License |
| 23 | Haystack | deepset GmbH | pipeline graph | Py | 27K | 639K | - | 2026-12-10 | Apache-2.0 |
| 24 | AgentScope | Alibaba | agent loop + multi-agent | Py/Java | 38K | 201K | - | 2026-12-08 | Apache-2.0 |
| 25 | VoltAgent | VoltAgent Inc | agent loop + supervisor | JS | 11K | 175K | - | 2026-11-04 | MIT |
| 26 | Atomic Agents | BrainBlend AI | typed pipeline | Py | 6K | 54K | 2.6 | 2026-12-22 | MIT |
| 27 | PraisonAI | Mervin Praison (individual) | role-based crew | Py/JS | 11K | 47K | - | 2026-12-25 | MIT |
| 28 | Langflow | IBM (DataStax) | visual flow | Py | 158K | 40K | - | 2026-12-15 | MIT |
| 29 | Griptape | Griptape Inc (Foundry) | pipelines | Py | 3K | 35K | 2.1 | 2026-12-16 | Apache-2.0 |
| 30 | AstrBot | community | chat-app bot | Py | 49K | 27K | - | 2026-12-16 | AGPL-3.0 |
| 31 | RAGFlow | InfiniFlow | document search + flow | Py | 96K | 22K | - | 2026-12-07 | Apache-2.0 |
| 32 | txtai | NeuML | search + agents | Py | 14K | 15K | - | 2026-12-22 | Apache-2.0 |
| 33 | Parlant | Emcie Co | conversation rules (guidelines, journeys) | Py | 18K | 7K | - | 2026-11-24 | Apache-2.0 |
| 34 | AutoGPT | Significant Gravitas | visual blocks | Py/JS | 189K | - | - | 2026-12-27 | PolyForm Shield / MIT |
| 35 | Dify | LangGenius Inc | visual flow | Py/JS | 164K | - | 2.9 | 2026-12-25 | modified Apache-2.0 |
| 36 | Sim | Sim Studio Inc | visual flow | JS | 30K | - | - | 2026-12-23 | Apache-2.0 |
| 37 | FastGPT | Sealos (labring) | visual flow | JS | 30K | - | - | 2026-12-23 | modified Apache-2.0 |
| 38 | Activepieces | Activepieces Inc | visual flow | JS | 26K | - | - | 2026-12-14 | MIT (ee/ folders apart) |
| 39 | MaxKB | FIT2CLOUD | visual flow | Py | 24K | - | - | 2026-12-10 | GPL-3.0 |
| 40 | Windmill | Windmill Labs | workflow | multi | 19K | - | - | 2026-12-26 | AGPL-3.0 / Apache-2.0 |
| 41 | Eino | ByteDance | graph | Go | 14K | - | - | 2026-12-14 | Apache-2.0 |
| 42 | LangChain4j | community / Red Hat, Microsoft help | agent loop | Java | 14K | - | - | 2026-12-10 | Apache-2.0 |
| 43 | Spring AI Alibaba | Alibaba | graph | Java | 11K | - | - | 2026-11-29 | Apache-2.0 |
| 44 | TEN Framework | Agora origin | audio graph | C++/Py/Go | 11K | - | - | 2026-11-24 | modified Apache-2.0 |
| 45 | Typebot | Typebot | visual chat flow | JS | 11K | - | - | 2026-12-26 | FSL-1.1-Apache-2.0 |

Own use allowed, but not open source: n8n ("only for your own internal business purposes"; whether a public customer chat counts should be asked), Dify and FastGPT (no multi-tenant service, keep the logo), Typebot, AutoGPT and TEN (no competing product).

## Left out (99), first reason that applies
- **1 Not an agent kit (23):** Composio (tool connector); OpenClaw (ready-made personal assistant); MS Copilot SDK (coding-agent harness); Instructor (output-control library); Amazon Bedrock AgentCore SDK (hosting layer); Microsoft 365 Agents SDK (channel layer); CopilotKit (chat window); OpenAI ChatKit (chat window); NeMo Guardrails (guard layer around another agent); Hermes Agent (ready-made personal assistant); NVIDIA NeMo Agent Toolkit (add-on over other frameworks); Omnigent (coding-agent harness); IBM watsonx Orchestrate ADK (client for a paid vendor cloud); Guidance (output-control library); Llama Stack / OGX (model and agent server); Cossistant (help-desk software); AgentStack (BeeAI) (hosting layer); DeepSeek Harness (coding-agent harness); Chatwoot (help-desk software (its AI agent Captain sits in the paid "enterprise" folder)); Rowboat (ready-made team workspace app); OpenAI CS Agents demo (sample app); Papercups (help-desk software); TGO (help-desk software).
- **2 Not public or not looked after (14):** Microsoft Bot Framework (archived); Antigravity SDK (runs on a compiled binary); Letta (repo retired); AutoGen (archived 2026-11); Semantic Kernel (maker says it "is now Microsoft Agent Framework"); Rasa (maker says "maintenance mode"); Pipecat Flows (merged into Pipecat); Flowise (archived 2026-08); Lyzr (no public repository at the address tried); Nerve (archived); OpenAI Swarm (replaced by OpenAI Agents SDK); TaskWeaver (archived); BCG AgentKit (archived); OpenDialog (no public repository at the address tried).
- **3 Licence (1):** Solace Agent Mesh (Business Source License, "Additional Use Grant: None").
- **4 No release since 27 June 2026 (22):** Inngest AgentKit (2025-11-13); Qwen-Agent (2026-02-16); mcp-agent (2025-12-05); CAMEL (2026-03-22); PocketFlow (2025-07-28); DeepPavlov (2024-08-12); Upsonic (2026-05-19); ControlFlow (2025-02-06); MetaGPT (2025-03-09); Julep (2025-10-03); Lagent (2024-10-21); Vocode (2024-06-17); Council AI (2025-01-16); AgentLite (2024-05-13); GPTSwarm (2024-03-03); TaskflowAI (2024-11-18); MotleyCrew (2026-03-26); AutoAgent (2024-11-22); Coze Studio (2026-01-20); SuperAGI (2024-01-12); OpenSage (none found); AutoAgents (none found).
- **5 Too little use (36):** Ax, AG2, fast-agent, BeeAI Framework, Marvin, Mirascope, Langroid, Bolna, Burr (Apache), Vision Agents, Swarms, LazyLLM, Botonic, Agent Squad, Agently, Agency Swarm, agentUniverse, AgentFlow, EvoAgentX, Dograh, OctoTools, Spring AI, Rig, Google ADK Go, Astron Agent, Agents (GetStream Go), Koog, Embabel, RubyLLM, Neuron AI, Laravel AI SDK, Symfony AI, Hexabot, MS Agent Framework Go, Tock, Jambonz.
- **6 One maker's models only (1):** Claude Agent SDK. No OpenAI-style address found in its code.
- **7 Needs the maker's cloud (2):** Botpress (open part is SDK and add-ons; agents run on Botpress Cloud), Cloudflare Agents (built on Cloudflare Durable Objects).

## How the list moves with the thresholds
| Change | Kits | What changes |
|---|---|---|
| **Base rule** | **45** | |
| Release within 3 months | 45 | nothing |
| Release within 12 months | 48 | + CAMEL, Coze Studio, Qwen-Agent |
| Downloads line 100,000 | 48 | + AG2, Ax, fast-agent |
| Downloads line 1M | 45 | nothing |
| Downloads line 5M | 42 | - Flue, Genkit, Microsoft Agent Framework |
| Stars line 5,000 | 55 | + AG2, Agent Squad, GetStream Agents, Astron Agent, Dograh, ADK Go, Marvin, Rig, Spring AI, Swarms |
| Stars line 20,000 | 35 | - Eino, LangChain4j, **Parlant**, PraisonAI, Spring AI Alibaba, TEN, Typebot, VoltAgent, Windmill, txtai |
| Ignore stars | 26 | - 19 kits, among them **Parlant** and most visual builders |
| Ignore the survey | 43 | - Atomic Agents, Griptape |
| Open-source licences only | 39 | - AutoGPT, Dify, FastGPT, TEN, Typebot, n8n |

The release date hardly matters. The star line matters most. LangGraph, Google ADK, CrewAI and OpenAI Agents SDK stay in under every change tested.

## Choosing four, also by rule
1. Start from the 45. Keep kits with a Python version, so one test program drives them all.
2. One kit from each of four designs: graph, agent loop, role-based crew, conversation rules.
3. In each design take the one most named in the Stack Overflow survey; with no survey figure, the most downloaded.
4. Each maker once. LangChain and Deep Agents install LangGraph, so they count with it.
5. At most one kit that adds no words to the prompt. notes/06 found that 8 of 12 kits add none, so a second one would mostly repeat the first.

| Design | Chosen | Why | Next in line |
|---|---|---|---|
| Graph | **LangGraph** (LangChain Inc; sells LangSmith) | SO 18.8%, 85.0M downloads; stands for the kits that add nothing | Microsoft Agent Framework, Haystack |
| Agent loop | **Google ADK** (Google; sells Gemini, Google Cloud) | SO 14.0%, 13.9M; OpenAI Agents SDK is ahead (23.8%) but blocked by step 5 | OpenAI Agents SDK |
| Role-based crew | **CrewAI** (CrewAI Inc; sells CrewAI AMP) | SO 5.5%, 2.5M; adds a role, goal and backstory | PraisonAI |
| Conversation rules | **Parlant** (Emcie; sells a paid Dashboard) | the only open Python kit of this design that passes | none; see below |

**First reserve: OpenAI Agents SDK.** Without step 5 it takes the agent-loop place. **Second reserve: a visual builder**, n8n or Dify, if the reader is a business without programmers.

What to admit in the report:
- **Step 5 was added after reading notes/06.** It is not a blind choice.
- **Strands has more downloads than CrewAI** (41.9M against 2.5M) and is not chosen: it is an agent loop and adds no words. By downloads instead of the survey, the four stay the same.
- **By stars the agent-loop place could change.** AgentScope (38K) and smolagents (31K) are ahead of Google ADK (23K). smolagents adds 6,780 characters to the prompt (notes/02); AgentScope is not in the install check (notes/06).
- **The Python step removes big kits:** Vercel AI SDK (207.7M npm downloads), TanStack AI, Mastra, n8n.
- **Rasa is no simple stand-in for Parlant.** The open version is in maintenance mode (last release 14 Jan 2025). The current one needs a licence key and accepted terms (Pat's yes); the free edition covers "up to 1,000 external or 100 internal conversations a month".
- Parlant's bank customers are testimonials on its own page, a vendor's claim.

## Ready-made help-desk products: describe, do not test
They fail questions 2 and 6 (closed; the maker picks the model), so "same model in every framework" is impossible. Testing also needs accounts and accepted terms.

| Product | What the terms say | Source |
|---|---|---|
| Salesforce Agentforce | **Forbids.** "The Services may not be accessed for purposes of monitoring their availability, performance or functionality, or for any other benchmarking or competitive purposes." | Main Services Agreement, 15 Oct 2026, https://www.salesforce.com/company/msa.jsp |
| Intercom Fin | **Forbids publishing.** Customer may not "publicly disseminate information regarding the performance of the Services" or "use the Services for competitive analysis purposes" | https://www.intercom.com/legal/terms-and-policies |
| Zendesk | **Forbids through the API:** "monitor the availability, performance, or functionality of any API or the Services, including for any similar benchmarking purposes". The word "benchmark" is not in the Customer Agreement | Developer Terms, 12 Aug 2025, https://www.zendesk.com/company/agreements-and-terms/application-developer-api-license-agreement/ |
| Freshworks | **Forbids** use "for competitive intelligence or performance benchmarking purposes" | 1 Apr 2026, https://www.freshworks.com/terms/ |
| Retell AI (voice) | **Needs consent:** no "benchmarking or competitive analysis without Retell AI's prior written consent" | 25 Oct 2026, https://www.retellai.com/legal/terms-of-service |
| Amazon Connect, Lex | **Allows, with conditions.** "You may perform benchmarks or comparative tests or evaluations"; publish what is needed to repeat it; AWS may test your products in return | Service Terms 1.8, 4 Dec 2026, https://aws.amazon.com/service-terms/ |
| Google CX Agent Studio | **Allows, with conditions.** "Customer may itself (but may not permit a third party to)" test, and publish if others can repeat it and Google may test the customer's products. General Google Cloud clause; I did not confirm the product is covered | Service Specific Terms, General 7, https://cloud.google.com/terms/service-terms |
| Microsoft Copilot Studio | **No ban found.** The "Competitive Benchmarking" clause binds customers who sell a competing service. Read through a page summary, not in full | https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all |
| Vapi, Botpress, Gorgias, Tidio | The word "benchmark" is not in the terms page I searched. Not proof that testing is allowed | vapi.ai, botpress.com, gorgias.com, tidio.com |
| Sierra, Decagon, Ada | **Not found.** Addresses tried gave no contract text; Ada blocked the request | - |

I searched these pages for clauses and did not read them in full. This is not legal advice.

## Sources and limits
- **GitHub:** the brief asked for `gh api repos/...`. That call is refused in this session for repositories not attached to it (HTTP 403). I did not attach them. Stars, licence and archived status come from GitHub's search API; last commit and version tags from public git reads. "Last release" is the newest of the PyPI, npm and git-tag dates, not GitHub's `/releases/latest`.
- **Downloads:** pypistats.org and the npm API (npm window 27 Nov to 26 Dec 2026). They include automated installs and swing widely: since ADK Arena's April 2026 table, Strands on PyPI went from 5.1M to 38.3M and CrewAI from 6.7M to 2.5M. Do not read them as businesses.
- **No download figure** for Java, Go, Rust, Ruby, PHP and self-hosted tools. They can pass only on stars, which is unfair to Spring AI (9,800 stars).
- **Odd figure:** microsoft/agent-framework shows 521 stars; ADK Arena recorded 9.9K in April 2026. I do not know why. It passes on downloads (1.9M for `agent-framework-core`).
- **Stars not found** for Vision Agents, ControlFlow, MotleyCrew, Lyzr, AutoAgents, OpenDialog. Vision Agents could pass if it has 10,000.
- **Survey:** https://survey.stackoverflow.co/2026/ai/data.md, n = 4,400. It counts developers, not businesses.
- **ADK Arena** (https://arxiv.org/abs/2606.05548): read in part (selection method, results text, adoption table). All 51 are in the CSV; its "Anthropic Agent SDK" is counted here as Claude Agent SDK, a different package. It covers Python only and leaves out no-code tools.
- **Candidates** came from ADK Arena, 13 GitHub topics, 10 GitHub searches, the survey and general knowledge. I did not work through any awesome list.
- **"Maker" and "what it sells"** are mostly general knowledge, UNVERIFIED line by line. Check them for the four before printing.

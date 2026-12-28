# New open source projects for service agents (helper's report, 28 Dec 2026, unchecked by me)

**New open source projects for front desk agents, read 28 December 2026**

I read code in shallow clones and ran nothing. Stars come from GitHub's search API, growth from star-history.com charts (approximate).

**Main finding:** no new project is general, growing, and proven at real front desks all at once. The one with a large known user (Eclipse) has few stars. The fast growers name no customers that I found.

## The 8 strongest

**1. [CUGA](https://github.com/cuga-project/cuga-agent)** (IBM Research; IBM sells enterprise AI)
- **Releases:** [12 Sep 2025 to 14 Dec 2026 (0.4.7)](https://pypi.org/project/cuga/). Apache-2.0.
- **Growth:** 870 stars on 1 October, 1,222 now; [9,870 downloads last month](https://pypistats.org/packages/cuga).
- **New:** Policies act at [five checkpoints](https://arxiv.org/abs/2605.20874), from blocking a request to shaping the reply. A sister library, [polisys](https://github.com/cuga-project/polisys), turns a written policy into checks (experimental).
- **Built in:** rules, playbooks, document answers with citations, approval before actions. It can check each cited claim, but [by default only re-used citations](https://github.com/cuga-project/cuga-agent/blob/46c05a5e45e49f69384818630d2434a53fb88a06/src/cuga/backend/knowledge/config.py#L539). I found no handover to a person.
- **Own model:** [models.py:1175](https://github.com/cuga-project/cuga-agent/blob/46c05a5e45e49f69384818630d2434a53fb88a06/src/cuga/backend/llm/models.py#L1175). **Call:** Python `agent.invoke()`, sdk.py:3230.
- **Measured, all by IBM:** 93.5% on AppWorld (office tasks, not service). Polisys gained 18.9 and 8.8 points with a 120B open model, on already-seen test sets.
- **Use:** [an internal IBM pilot](https://arxiv.org/html/2510.23856), "rather than full production deployment".
- **Weak:** built for office work; 307 open issues.

**2. [Eclipse ADL](https://github.com/eclipse-lmos/adl) on [ARC](https://github.com/eclipse-lmos/arc)** (started by Deutsche Telekom, now at the Eclipse Foundation)
- **Releases:** ARC began in 2024, latest 0.235.0 (November). ADL was announced in October 2025 as [alpha](https://techstrong.ai/building-with-ai/eclipse-foundation-adds-agent-definition-language-to-open-source-lmos-project/); no GitHub releases. Apache-2.0.
- **Growth:** almost none: 145 and 4 stars.
- **New:** Business staff write each case as text: description, steps, solution, fallback. The engine turns that into the prompt.
- **Built in:** flows, a fixed reply on [NO_ANSWER](https://github.com/eclipse-lmos/arc/blob/4732fb1f8aeeabc3771d6d9eb6d6ce263f01d704/arc-assistants/src/main/kotlin/filters/UnresolvedDetector.kt#L18), test generation and runs. The "hallucination detector" checks only links, emails and bank numbers. Handover code passes between agents; I found none to a person.
- **Own model:** [OpenAiBuilder.kt:25](https://github.com/eclipse-lmos/arc/blob/4732fb1f8aeeabc3771d6d9eb6d6ce263f01d704/arc-langchain4j-client/src/main/kotlin/builders/OpenAiBuilder.kt#L25). It uses OpenAI's newer Responses format, so test your server first. **Call:** ADL's server offers `/v1/chat/completions`.
- **Use:** Telekom says its assistant handled [2.6 million service calls in the first half of 2026](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/10/deutsche-telekom-boosts-growth-efficiency-and-quality-through-t). That page does not mention this software; the link comes from the article above.
- **Weak:** Kotlin; no other named user found.

**3. [AgentDesk](https://github.com/huabeitech/agent-desk)** (huabeitech, China; what it sells is unclear)
- **Releases:** 16 Apr to 24 Dec 2026 (1.6.4). Apache-2.0.
- **Growth:** 152 stars in July, 254 in October, 335 now.
- **New:** A full help desk with a visual flow. A gate decides between answering and falling back.
- **Built in:** flows, document answers, refusal, handover, tickets, an evaluation route.
- **Claim against code:** the README says the gate judges whether knowledge is "strong enough". The [code](https://github.com/huabeitech/agent-desk/blob/b4a8a2ccb4281dd0b0399bdfb51132a2cbdb637a/internal/ai/runtime/workflow/executor.go#L839) only checks that the search returned something.
- **Own model:** [openai_client.go:19](https://github.com/huabeitech/agent-desk/blob/b4a8a2ccb4281dd0b0399bdfb51132a2cbdb637a/internal/ai/provider/openai_client.go#L19). **Call:** `/api/message/send`.
- **Measured / users:** none found.
- **Weak:** 6 contributors; some fixed replies are in Chinese.

**4. [WeKnora](https://github.com/Tencent/WeKnora)** (Tencent; also runs a hosted WeChat version)
- **Releases:** 8 Sep 2025 to 25 Dec 2026 (0.9.3). MIT.
- **Growth:** [39,835 stars on 22 December](https://repos.ecosyste.ms/hosts/GitHub/repositories/Tencent%2FWeKnora), 40,144 now; 934,145 Docker pulls.
- **New:** Search, a tool-using agent and a self-kept wiki share one document store.
- **Built in:** document answers; a [fixed reply by default](https://github.com/Tencent/WeKnora/blob/a6494cc4ce4ca8f6d84ecc285e3b5d736dc99f65/internal/application/service/session_knowledge_qa.go#L87) when nothing is found; retrieval and text scores. I found no handover to a person.
- **Own model:** [chat.go:204](https://github.com/Tencent/WeKnora/blob/a6494cc4ce4ca8f6d84ecc285e3b5d736dc99f65/internal/models/chat/chat.go#L204); a private address may need `SSRF_WHITELIST`. **Call:** `/api/v1/knowledge-chat/:session_id`.
- **Use:** Tencent says its WeChat question-answering platform runs on it (maker's claim).
- **Weak:** a knowledge tool, not a service agent; 706 open issues.

**5. [Dograh](https://github.com/dograh-hq/dograh)** (Zansat; sells cloud and enterprise versions)
- **Releases:** 9 Oct 2025 to 15 Dec 2026 (1.55.0). BSD-2.
- **Growth:** 4,583 stars in July, 5,745 in October, 6,475 now.
- **New:** A visual builder for phone agents, which coding assistants can also edit.
- **Built in:** flows, document answers, call transfer, review after the call. I found no check before sending.
- **Own model:** `base_url`, in the `OpenAILLMService` settings under api/services/configuration. **Call:** [text chat route, line 333](https://github.com/dograh-hq/dograh/blob/c2555acd3528e58063ad9b87a97eb7fd2dff49a9/api/routes/workflow_text_chat.py#L333), so no voice is needed.
- **Measured / users:** none found.
- **Weak:** transfer works only on phone calls.

**6. [AI Native Call Center](https://github.com/rasonyang/ai-native-callcenter)** (individual maker)
- **Releases:** 14 Sep to 28 Dec 2026 (0.10.0). Apache-2.0.
- **Growth:** 116 stars in October, 740 in December, 1,088 now: the fastest in proportion.
- **New:** Calls run in phases with allowed tools; people take over in real queues.
- **Built in:** flows, handover, a scenario simulator. Document answers need a separate service.
- **Own model:** voice needs a realtime gateway. The text simulator takes [`-endpoint`](https://github.com/rasonyang/ai-native-callcenter/blob/9d4332f4a666d3800e7bf93a66d19191e08e4d9b/cmd/aicc/flowsim.go#L39).
- **Weak:** three months old; no named users found.

**7. [NexusDesk](https://github.com/GroundedCoreAI/nexusdesk)** (GroundedCoreAI)
- **Releases:** 9 Oct to 27 Dec 2026 (0.4.0). Apache-2.0.
- **Growth:** falling: 198 stars on 22 November, 181 now.
- **New:** A free-reasoning agent inside fixed permission limits.
- **Built in:** document answers, handover, a scorer that includes grounding.
- **Own model:** model_gateway/adapters.py:161. **Call:** session messages route.
- **Weak:** its README says "not yet production ready".

**8. [TGO](https://github.com/tgoai/tgo)**
- **Status:** 692 stars, but no commits since 28 April 2026; last tag 0.5.0 (February).
- **Built in:** document answers and a handover tool.
- **Licence:** modified Apache; no multi-tenant use without permission.

**Looked at and left out**
- [OpenAI's service demo](https://github.com/openai/openai-cs-agents-demo): still a demo, tied to OpenAI.
- [Salesforce Agent Script](https://github.com/salesforce/agentscript): the language is open, the runtime is not.
- [Alibaba AssistantAgent](https://github.com/spring-ai-alibaba/AssistantAgent): quiet since June.

## News on the known ones
- **Parlant:** [version 4.0 came out on 2 November 2026](https://github.com/emcie-co/parlant/blob/develop/CHANGELOG.md) and changed the interface, so code for 3.x will not run as is. Star growth has flattened (18,235 in October, 18,422 now). It names slice, a bank (maker's claim).
- **Rasa:** the open version is in [maintenance mode](https://github.com/RasaHQ/rasa).
- **Rowboat:** now a group chat for agent teams, no longer customer service.
- **Hexabot:** version 3 uses the Fair Core licence, which bans competing use.
- **MICA:** no commits since 9 February.
- **Chatwoot:** active (4.21.0, December); I did not check Captain.

## Top 5 for your test
1. **CUGA:** best research fit, with rules, claim checking and a simple Python call. *Pilot only.*
2. **Eclipse ADL/ARC:** the only one tied to a large service desk. *In use at its maker; not growing.*
3. **AgentDesk:** closest to a complete front desk. *Promise.*
4. **WeKnora:** strongest for document answers. *Widely downloaded; service use is Tencent's claim.*
5. **Dograh:** steady growth and testable by text. *Growing; no confirmed users.*

If handover is scored, CUGA, ADL and WeKnora need a handover tool added; count that as your work, not theirs.

## Not checked
- Whether any of them works well with a 27B model.
- Whether stars are genuine.
- The AppWorld leaderboard (page not found).
- Independent tests: I found none for any of the eight.
- Product Hunt and Hugging Face, which I did not search directly.
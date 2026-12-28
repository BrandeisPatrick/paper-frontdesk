# Kore.ai: what it offers, checklist (helper's report, 28 Dec 2026, unchecked by me)

**Short answer:** Kore.ai documents all the parts you listed. I found no published independent test of its wrong answers or hand-over. Two names on most "open source" lists, Rasa and Botpress, need a licence and upkeep check before you pick five.

## 1. What Kore.ai contains
Everything here is the seller's claim; I tested nothing. Kore.ai documents two product lines:
- **Artemis (Agent Platform)**, the newer one: [v1.11.2, 23 Dec 2026](https://docs.kore.ai/agent-platform/release-notes/recent-updates).
- **[AI for Service](https://docs.kore.ai/ai-for-service)**: Automation AI, Search AI, Contact Center AI, Agent AI and Quality AI. Automation AI is at [v11.31.0, 5 Dec 2026](https://docs.kore.ai/ai-for-service/release-notes/automation-ai).

The table covers Artemis. Dates are 2026 last-changed dates from the site map.

| Part | Kore.ai's name | What it does | Date |
|---|---|---|---|
| Flows | [FLOW](https://docs.kore.ai/agent-platform/concepts) | Runs set steps; a step can run without the language model. | 23 Nov |
| Document answers | [Knowledge base](https://docs.kore.ai/agent-platform/knowledge) | Searches your documents and can cite sources. | 9 Dec |
| Tools | [Tools](https://docs.kore.ai/agent-platform/tools-overview) | Calls other systems (HTTP, MCP, workflows). | 19 Nov |
| Hand-over | [ESCALATE](https://docs.kore.ai/agent-platform/escalate) | Pauses the agent and passes chosen context to a person. | 16 Nov |
| Guardrails | [Guardrails, Constraints](https://docs.kore.ai/agent-platform/safety-and-guardrails) | Checks messages, replies and tool calls. | 23 Dec |
| Testing | [Evaluations (Evals)](https://docs.kore.ai/agent-platform/evals) | Scores simulated chats and document answers. | 23 Dec |
| Analytics | [Quality insights](https://docs.kore.ai/agent-platform/analytics-insights/performance-quality) | Reports a "Faithfulness Score" and knowledge gaps. | 24 Dec |
| Channels | [Channels](https://docs.kore.ai/agent-platform/channels) | Connects web, voice, WhatsApp, email and others. | 7 Dec |
| Versions | [Deployments](https://docs.kore.ai/agent-platform/deployment) | Moves versions from test to live and rolls back. | 14 Dec |
| Roles | [Project roles](https://docs.kore.ai/agent-platform/administration/workspace-and-team) | Separates admin, developer, tester and viewer. | 7 Dec |
| Own hosting | [Self-hosted](https://docs.kore.ai/agent-platform/faq) | Enterprise plans only. | 25 Dec |
| Own model | [Custom Model](https://docs.kore.ai/agent-platform/administration/ai-configuration) | Accepts a self-hosted model address. | 24 Dec |

Three limits in Kore.ai's own documentation:
- If a guardrail check fails to run, the default setting lets the message through ([source](https://docs.kore.ai/agent-platform/safety-and-guardrails)).
- A guardrail's "Escalate" action does not transfer the conversation by itself (same page).
- Live transfer needs a connected contact centre, such as Kore SmartAssist, Genesys or Zendesk ([source](https://docs.kore.ai/agent-platform/transfer-sessions)).

## 2. Proposed checklist
This is my proposal. ★ marks the five that matter most here. "No" means not documented.

| Point | Yes | Partly |
|---|---|---|
| ★1 Answers show their source | Source link, plus a minimum match score | Only one of these |
| ★2 Says "I don't know" | A setting forces a fixed reply when nothing matches | Only an instruction to the model |
| ★3 Hands over to a person | Built in, on request and on failure, with chat history | Needs own code, or no history |
| ★4 Fixed steps | Chosen steps run without the model | Only through instructions or own code |
| ★5 Checks replies before sending | Can block a reply, and states what happens if the check fails | Checks input only, or needs an add-on |
| 6 Testing | Repeatable test set with expected answers | Manual test chat only |
| 7 Records | Full chat trace, plus counts of unanswered questions and hand-overs | Logs only |
| 8 Channels and tools | Web chat, two more channels, and calls to other systems | Web chat and calls only |
| 9 Versions and roles | Rollback and two or more roles, in the free edition | One of these, or paid only |
| 10 Open and self-run | OSI-approved licence, current version self-hosted, any model | Extra licence terms, or maintenance mode |

On point 2, Kore.ai would score "partly" on the pages I read: it advises [giving the agent the sentence to say](https://docs.kore.ai/agent-platform/knowledge).

## 3. Market name and open source lists
- **Gartner:** "Conversational AI Platforms". Its required features include flows, tools, document answers, guardrails, analytics and testing, [as reported by Kore.ai](https://www.kore.ai/blog/kore-ai-named-a-leader-in-the-2026-gartner-r-magic-quadrant-tm-for-conversational-ai-platforms) (seller).
- **Forrester:** ["Conversational AI Platforms For Customer Service"](https://www.forrester.com/go?objectid=RES192755), 16 Apr 2026.

Names as the lists give them; some are libraries or models, not platforms:
- [AlternativeTo](https://alternativeto.net/software/kore-ai/?license=opensource) (directory, Jun 2026): Khoj, Syllabi, Pipecat, CopilotKit, Botpress, DocsGPT, Hubot, rasa NLU, Onyx, Stella.
- [openapps.pro](https://openapps.pro/alternatives/kore-ai) (directory, offers services): MaxKB, Rasa, Botpress, Obot, Hexabot, AI Native Call Center, Skrun.
- [OpenAlternative](https://openalternative.co/categories/productivity-utilities/automation/chatbot-platforms) (sells ads): Parlant, LiveKit, Botpress, Typebot, Dograh, ChatbotX, Ethora, MDMA, Tiledesk.
- [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) (community list, searched by keyword): Tiledesk, Typebot, AnythingLLM, LibreChat, Onyx.
- [eesel](https://eesel.ai/blog/open-source-chatbot-platforms) (sells a rival, Nov 2026): Rasa, Botpress, Microsoft Bot Framework, LibreChat, Typebot, Botkit, Tock, Dify, Open WebUI.
- [Featurebase](https://www.featurebase.app/blog/open-source-chatbot) (sells a rival, Dec 2026): Rasa, Botpress, Bot Framework, LibreChat, Tock, Chatwoot, AnythingLLM, Jan, Wit.ai.
- [Chatbase](https://www.chatbase.com/blog/open-source-chatbot-platforms) (sells a rival, Dec 2026): Rasa, Botpress, Bot Framework, Botkit, Tock, Typebot, Wit.ai, OpenDialog, Claudia, BotMan, Bottender, DeepPavlov, Llama, GPT-2, ChatterBot, Golem, QnA Maker, Langchain, Haystack, Juji.
- [Voiceflow](https://www.voiceflow.com/blog/open-source-chatbot.md) (sells a rival, Jan 2026): itself, Botkit, Tock.

Check first: Rasa's own page says its open source version is [in maintenance mode](https://github.com/RasaHQ/rasa). eesel says self-hosted Botpress is closed to new deployments, and that Typebot and Dify carry extra licence terms; I did not confirm this.

## 4. Independent tests
**Kore.ai: none found.** The nearest work names no chatbot platform:
- [Entermind](https://www.thestar.com.my/business/business-news/2026/05/11/study-highlights-shortcomings-in-msian-chatbots) (consultancy, May 2026): 24 Malaysian service chatbots averaged 49.5%.
- [Consumentenbond](https://www.consumentenbond.nl/acties-claims/nieuws/2026/chatbots-helpen-klanten-vaak-niet-verder) (Dutch consumer group, Aug 2026): 71.2% of surveyed panel members got no answer or help. This is a survey, not a test.
- [OlaBench](https://aclanthology.org/2026.acl-long.439.pdf) (ByteDance, Jul 2026): scores models, including on invented answers, and promotes its own.
- [ZenML](https://www.zenml.io/benchmarks/tau2-telecom) (sells testing tools, Oct 2026): 117 of 143 failed model runs ended in a needless transfer, so count those too.

## Not opened
- Gartner's pages refused access (403).
- Forrester's full report is paid.
- Kore.ai's pricing address returned "not found".
- AlternativeTo refused my second check, so its names rest on one reading.
- On developer.kore.ai I read only the menu, which covers the older XO Platform.
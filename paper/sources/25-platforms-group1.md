# Open source platforms, group 1 (helper's report, 28 Dec 2026, unchecked by me)

**Group 1: Dify, RAGFlow, FastGPT, MaxKB, Coze Studio, BISHENG, Astron Agent.** Read 28 December 2026 from shallow clones in a scratch folder. Paths below start there. I installed and ran nothing, so every behaviour is read from code or docs.

**In short:** Dify, RAGFlow, MaxKB and FastGPT are serious candidates. I would leave out Coze Studio, BISHENG and Astron Agent. None of the seven has a built-in live takeover of a customer's chat, as far as I found.

## Licence, life, use

Stars are rounded (shields.io). Pulls are from hub.docker.com.

| | Licence | Last release / commit | Stars; pulls |
|---|---|---|---|
| Dify (LangGenius; sells cloud and Enterprise) | Modified Apache 2.0 | 1.21.1, 25 Dec / 28 Dec | 164k; 27.7M (api image) |
| RAGFlow (InfiniFlow; cloud, enterprise build) | Apache 2.0 | 1.1.0, 7 Dec / 28 Dec | 96k; 4.26M |
| FastGPT (Sealos/labring; cloud, commercial edition) | Apache 2.0 plus conditions | 4.18.4, 23 Dec / 28 Dec | 30k; about 463K (GitHub registry) |
| MaxKB (FIT2CLOUD; Pro ¥48,000, Enterprise) | GPLv3 | 3.0.0, 10 Dec / 28 Dec | 24k; 1.14M |
| Coze Studio (ByteDance; commercial Coze) | Apache 2.0 | 0.5.1, early 2026 / **29 Jul** | 22k; 313K |
| BISHENG (DataElem; commercial edition) | Apache 2.0 | 3.1.3, 23 Dec / 23 Dec | 13k; 279K |
| Astron Agent (iFlytek; its cloud) | Apache 2.0 | 2.0.1, 15 Dec / 15 Dec | 9k; not found |

Limiting sentences:
- **Dify** (`dify/LICENSE`): "you may not use the Dify source code to operate a multi-tenant environment", where one tenant is one workspace. Also: "you may not remove or modify the LOGO or copyright information in the Dify console or applications."
- **FastGPT** (`FastGPT/LICENSE`): "you may not use the FastGPT.AI source code to operate a multi-tenant SaaS service that is similar to the FastGPT." The logo must stay in the console.

**Published benchmark on our own hosting:** I see no obstacle in any of the seven. No licence file contains the word "benchmark". This is my reading, not legal advice. I did not check the makers' cloud terms.

## The four candidates

| | Dify | RAGFlow | FastGPT | MaxKB |
|---|---|---|---|---|
| Self-hosted, no cloud account | Yes. Usage reporting is on by default (`DISABLE_TELEMETRY`) | Yes | Yes | Yes |
| Documented need | Minimum 2 cores, 4 GB | "Recommended starting" 4 cores, 16 GB | 2 cores/4 GB test; 4 cores/8 GB for 1M vectors | At least 4 cores, 8 GB |
| Default set-up | 15 containers: Postgres, Redis, Weaviate | 6: Elasticsearch, MySQL, MinIO, Kvrocks, NATS | About 12: MongoDB, Postgres, Redis | 1 container |
| Fits 4 cores, 15 GB | Yes | Borderline, 1 GB under the recommendation | Yes | Yes |
| vLLM and own embedding model | Yes, plug-in "OpenAI-API-compatible" | Yes, model provider page | Yes, AI Proxy channels | Yes, vLLM and OpenAI providers |
| Visual flows; own documents; HTTP/tools | Yes | Yes | Yes | Yes |
| Asks for missing details | Yes, parameter extractor | Yes, "Await Response" form | Yes, form and choice nodes | Yes, form, question and extraction nodes |
| Hand-over to a person | Partly: Human Input node pauses the flow and sends a form by email or team chat | Not found | Not found | Not found, only sample texts |
| Guardrails | Keyword list, OpenAI or own API check | Prompt and fixed "empty response" | Prompt; content check is **paid** | Prompt or fixed answer |
| Answer testing | **Enterprise/Cloud only** (`api/services/feature_service.py`, `is_evaluation_supported`) | Retrieval test only | **Paid** | Not found |
| Logs | Yes | Yes | Log list free, dashboard **paid** | Yes; system operation logs **paid** |
| Web widget; question API | Yes; yes | Yes; yes, OpenAI style | Yes; yes, OpenAI style | Yes; yes, see warning |
| Temperature, prompts settable | Yes | Yes | Yes | Yes |
| App as file | YAML, also by API | JSON (workflows) | JSON; import creates a new app | `.mk` file |

**MaxKB API warning:** the price page says "Open API" is not in the free edition. The open code does accept an application key at `chat/completions` (`apps/common/auth/handle/impl/application_key.py`). The V3 docs no longer recommend that key, so try it before choosing MaxKB.

## Default chatbot with documents attached

**Dify**
- Takes 4 pieces, with no score cut-off (`web/config/index.ts`, `api/core/rag/datasource/retrieval_service.py`).
- Prompt (`api/core/prompt/prompt_templates/common_chat.json`): "Use the following context as your learned knowledge… If you don't know, just say that you don't know."
- If nothing at all is found, this block is left out and the model answers freely.

**RAGFlow**
- Made on screen: up to 8 pieces, similarity 0.2 (`web/src/pages/next-chats/hooks/use-create-chat.ts`).
- Prompt (`web/src/locales/en.ts`): "Your answer must be derived **solely** from this dataset… must contain this exact sentence: 'The answer you are looking for is not found in the dataset!'"
- Made by API: 6 pieces, a different prompt, and the fixed reply "Sorry! No relevant content was found in the knowledge base!" (`internal/service/chat.go`). **The two routes differ, so a test must state which it used.**

**FastGPT**
- Counts tokens, not pieces: 3,000 tokens, similarity 0.4 (`packages/global/core/app/utils.ts`). The flow node uses 5,000.
- Prompt is in Chinese (`packages/global/core/ai/prompt/AIChat.ts`): "如果你不清楚答案，你需要澄清" ("if you are unsure of the answer, you need to clarify").
- No fixed refusal. A stricter template can be chosen.

**MaxKB**
- Takes 3 pieces, similarity 0.6 (`ui/src/views/application/create-application/SimpleCreateDialog.vue`).
- English screen prompt (`ui/src/locales/en-US/application/settings.json`): "Known information: {data} … Answer the user's question **in Chinese**". This must be changed for English tests.
- If nothing is found, the bare question goes to the model, so it does not refuse. The ready-made workflow template does give a fixed "no relevant content" reply.

## The three I would leave out

- **Coze Studio:**
  - Stalled: no commit for five months, 498 open issues. Not archived.
  - Light (2 cores, 4 GB) and works with OpenAI-style models. It has flows, a question node, an API and a web chat kit.
  - I found no app export/import or evaluation routes (`backend/api/router/coze/api.go`).
  - A new agent is set to 1 piece (`backend/application/singleagent/create.go`). Its prompt has no rule to refuse.
- **BISHENG:**
  - Needs at least 8 cores and 32 GB (`README_EN.md`), so it does not fit our machine.
  - Now aimed at "office productivity". It does have flows, evaluation, a sensitive-word module, web embedding, JSON export and an API.
  - Its knowledge prompt refuses: "simply reply: 'No relevant content found'" (`src/frontend/platform/public/locales/en-US/flow.json`).
- **Astron Agent:**
  - Has no document search of its own. It needs a separate RAGFlow (16 GB more) or iFlytek's cloud (`docs/DEPLOYMENT_GUIDE.md`).
  - Without documents: 2 cores, 4 GB. It has flows, a question node, workflow export/import and an API.
  - The knowledge node takes 5 pieces. Its content check is off by default and uses an iFlytek service.
  - No web widget or evaluation found.

## Papers

I found none testing any of the seven on customer service.
- [FAB-Bench](https://arxiv.org/abs/2605.26476): 200 semiconductor questions; average MaxKB 0.574, RAGFlow 0.545. It says MaxKB's API does not return the passages it used, which matters if we score sources.
- [2610.41172](https://arxiv.org/abs/2610.41172): describes RAGFlow's own pipeline.
- [2509.06026](https://arxiv.org/abs/2509.06026): a privacy attack tried on Dify and MaxKB.
- FastGPT: no arXiv abstract mentions it.

## Ranking

1. **Dify:** most used, most general, fits the machine, full set-up by file.
2. **RAGFlow:** plain Apache licence, widely used, strictest default answers, has a [customer support guide](https://ragflow.io/docs/build_customer_support_agent). Memory is tight.
3. **MaxKB:** simplest to host, names customer service as a use. API and default prompt need care.
4. **FastGPT:** good flows, but testing, dashboard and content check are paid.
5. **BISHENG:** complete, but too heavy and office-focused.
6. **Coze Studio:** easy to host, but stalled.
7. **Astron Agent:** documents depend on another product; least used.

## Not checked

- Real memory use, and whether any of it works as written.
- Exact star counts: GitHub's API and pages refused (403).
- Pulls from Chinese registries, so FastGPT and Astron use is understated.
- Plug-in stores for a hand-over add-on: one web search found none for Dify.
- Dify 2.0 is in beta (2.0.0-beta.2), so fix the version before testing.

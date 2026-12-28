# Open source platforms, group 3 (helper's report, 28 Dec 2026, unchecked by me)

**Result:** the best fits in this group are DocsGPT, Tock (both added by me) and AnythingLLM. Chatwoot suits a front desk best by function, but its AI agent is not free. I read code and docs and ran nothing.

Clones: a scratch folder; paths below are relative to each clone. Figures read 28 Dec 2026: stars from shields.io (rounded), pulls from hub.docker.com, downloads from pypistats.org.

## Dropped
- **Rowboat** (Apache 2.0, 18k stars): now a group chat for agent teams (README). The old `apps/rowboat` folder was still in tag v0.1.11 (Jan 2026) and is gone today.
- **Haystack** (Apache 2.0, deepset, 27k stars, 627k downloads/month, v3.6.0, 10 Dec): a Python library. Its platform is a separate enterprise product.
- **Cheshire Cat** (GPL 3, 3.1k stars): README says "Version 2 is unstable alpha!… Not recommended for production use yet". Last commit July.
- **DeepPavlov / Dream** (Apache 2.0): dead. Dream's last commit is Feb 2024 (185 stars), the library's Nov 2024.

## Facts

| | Licence | Maker; what they sell | Last release / commit | Use |
|---|---|---|---|---|
| Chatwoot | MIT, except `enterprise/` | Chatwoot Inc; cloud, paid self-hosted plans | 4.21.0, Dec / 25 Dec | 42k stars, 12.5M pulls |
| AnythingLLM | MIT | Mintplex Labs; hosting, support | 1.21.0, Dec / 23 Dec | 70k, 5.8M |
| Onyx | MIT, except `ee` folders | DanswerAI; cloud, enterprise | 6.0.1, 24 Dec / 25 Dec | 34k, 2.2M |
| Open WebUI | Own licence, logo must stay | Open WebUI Inc; enterprise licence | 0.14.3, 18 Dec / 18 Dec | 162k, 1.4M PyPI/month |
| Parlant | Apache 2.0 | Emcie; hosted Dashboard, $0–349/month | 4.0.9, 24 Nov / 24 Nov | 18k, 6.9k PyPI/month |
| DocsGPT (added) | MIT, "including SSO, teams and quotas" | Arc53; cloud | 1.3.0, Dec / 27 Dec | 18k, 142k |
| WeKnora (added) | MIT | Tencent; hosted version | 0.9.3, 25 Dec / 28 Dec | 40k, 934k |
| Tock (added) | Apache 2.0 | SNCF Connect & Tech holds copyright; nothing for sale found | 26.9.3, Dec / 27 Dec | 612, 122k; its docs name SNCF Connect and Enedis customer bots |

**Limiting sentences**
- **Chatwoot** (`enterprise/LICENSE`): "may only be used in production, if you… have agreed to… the Chatwoot Subscription Terms". Exception: "you may copy and modify the Software for development and testing purposes, without requiring a subscription."
- **Onyx** (`backend/ee/LICENSE`): the same wording.
- **Open WebUI** (`LICENSE`, clause 4): "strictly prohibited from altering, removing, obscuring, or replacing any "Open WebUI" branding", except up to 50 users per 30 days, or with permission or an enterprise licence.

**Benchmarks:** no licence file I read forbids publishing them, so the open parts look usable (my reading, not legal advice). Caution for Chatwoot's paid part: its terms call the licensed materials "Chatwoot Proprietary Information", not to be divulged to third persons. Ask them first.

**Is Captain free? No.**
- All its code sits in `enterprise/`.
- `enterprise/config/premium_features.yml` lists `captain_integration`, and `reconcile_plan_config_service.rb` switches it off on the community plan.
- The [price page](https://www.chatwoot.com/pricing/self-hosted-plans) says "Not included in Community Edition"; paid plans start at $19 per agent per month.
- The free edition still gives the inbox, website chat, human handover and a connection for outside bots.

## Hosting and own model
All can be self-hosted without a cloud account. Sizes exclude the language model, which needs its own machine.

| | Needs | 4 cores / 15 GB? | Own model / embedding |
|---|---|---|---|
| Chatwoot | Postgres, Redis, 2 app containers | Yes: [4 cores, 4 GB](https://developers.chatwoot.com/self-hosted/deployment/requirements) | Yes / partly: vector fixed at 1536 numbers. Super Admin > Captain |
| AnythingLLM | 1 container | Yes: [2 cores, 2 GB](https://docs.anythingllm.com/installation-docker/system-requirements) | Yes / yes. `docker/.env.example` |
| Onyx | About 12 containers | Tight: [minimum 4 cores, 10 GB; 16+ preferred](https://docs.onyx.app/deployment/getting_started/resourcing) | Yes / yes. Admin pages |
| Open WebUI | 1 container | Likely; no official minimum | Yes / yes. `OPENAI_API_BASE_URL`, `EMBEDDING_OPENAI_API_BASE_URL` |
| Parlant | Python service | No minimum found | Partly: `docs/providers.md` shows no address setting; LiteLLM may work |
| DocsGPT | Postgres, Redis, about 4 app containers | No minimum found | Yes / yes. `OPENAI_BASE_URL`, `EMBEDDINGS_BASE_URL` |
| WeKnora | Postgres, Redis, 3 or more app containers | Yes: 4 cores, 8 GB suggested | Yes / yes. Model settings |
| Tock | MongoDB, vector store, several containers | Unclear: examples use 2 cores, 4 GB per server | Yes / yes. `base_url` |

## Features
Y = yes, P = partly, N = not found by my search.

| | Chatwoot + Captain | AnythingLLM | Onyx | Open WebUI | Parlant | DocsGPT | WeKnora | Tock |
|---|---|---|---|---|---|---|---|---|
| Flows | P scenarios | P simple steps | N | N | P written policies | Y visual | N | Y stories |
| Own documents | Y | Y | Y | Y | P own code | Y | Y | Y |
| Tools / HTTP | Y | Y, not in widget | Y | Y | Y code | Y | Y | P code |
| Asks back | Y | P agent form | Y | Y | Y | Y | Y | P |
| Handover to person | Y built in | N | N | N | Y via API | P | N | Y iAdvize, or signal |
| Guardrails | Y | P fixed refusal | P | P plug-in | Y | Y | P | Y prompt |
| Testing | P playground | N | P needs Braintrust | P ratings | P Dashboard | Y | Y API | Y datasets |
| Logs / analytics | Y | P | Paid | Y | P Dashboard | Y | P Langfuse | Y |
| Web widget | Y | Y | Y | N | Y copy code | Y | Y | Y React/Vue kits |
| Question API | P playground | Y | Y | Y | Y | Y | Y | Y |
| Temperature / prompts | Y / Y | Y / Y | Y / Y | Y / Y | not checked / Y | Y / Y | Y / Y | Y / Y |
| Bot export / import | N | N | N | Y JSON | P code is the file | Y YAML | N | Y dumps |

**Main sources**
- **Chatwoot:** `enterprise/lib/captain/`
- **AnythingLLM:** `server/utils/agentFlows/`, `server/models/embedConfig.js`
- **Onyx:** `widget/README.md`, `backend/onyx/evals/README.md`, `backend/ee/onyx/server/`
- **Open WebUI:** `backend/open_webui/routers/`
- **Parlant:** `docs/sessions.md`, `docs/retrievers.md`
- **DocsGPT:** `docs/content/Agents/` (nodes, guardrails, benchmarking), `docs/content/Using/web-app.mdx`
- **WeKnora:** `website-docs/03-features/`
- **Tock:** `docs/docs/en/gen-ai/`, `docs/docs/en/channels/iadvize.md`

DocsGPT's handover is an "Ask a Person" step, or its Chatwoot bridge, which stops on the label `human-requested`. The bridge sends each message without history.

## Default bot with documents

| | Pieces | Default prompt (quote) | Nothing found |
|---|---|---|---|
| Captain | 5 question-answer pairs generated from the documents (`assistant_response.rb`) | "Do not use your own understanding or training data to provide answers" (`core_rules.liquid`) | Says so; may offer a person |
| AnythingLLM | 4, similarity ≥ 0.25 (`schema.prisma`) | "Given the following conversation, relevant context, and a follow up question, reply with an answer…" (`systemSettings.js`) | Only "query" mode (widget default) refuses: "There is no relevant information in this workspace…". New workspaces use "automatic" |
| Onyx | Up to 25 (`chat_configs.py`) | "You are an expert assistant who is truthful, nuanced, insightful, and efficient." (`chat_prompts.py`) | No refusal rule found |
| Open WebUI | 10 (`config.py`); 5 when the model searches itself | "If the sources don't contain the answer, say so, then answer from your own knowledge if you can." | Does not refuse |
| Parlant | None; you write the search | – | – |
| DocsGPT | 6 (`Agents/basics.mdx`) | "…say so briefly, then answer from your general knowledge" (`classic_default.txt`) | Refuses only with the "strict" prompt |
| WeKnora | 10 (`builtin_agents.yaml`) | "If the materials do not answer the question, say what is missing" (`system_prompt.yaml`) | Model may use general knowledge; fixed reply can be set |
| Tock | 4 (`rag-settings.component.ts`) | "must be grounded exclusively in the retrieved documents" (`engines-configurations.ts`) | Refuses |

**Test trap in Open WebUI** (from code, `utils/middleware.py`): a plain API call appears to ignore documents attached to a bot unless `function_calling` is set to `legacy`. Verify before testing.

## Papers
- **Parlant:** [arXiv 2503.03669](https://arxiv.org/abs/2503.03669), by its makers, 87 scenarios.
- **AnythingLLM:** compared with Botpress and custom code in [arXiv 2509.13326](https://arxiv.org/abs/2509.13326), an education venue.
- A short search found no paper testing the others on customer service.

## Ranking (my judgement)
1. **DocsGPT:** all MIT; flows, guardrails, tests, widget and YAML export. Fewer users.
2. **Tock:** real customer service bots, handover, refuses by default. Few stars, harder to set up.
3. **AnythingLLM:** widely used, easiest to host, widget refuses. No handover or export.
4. **WeKnora:** popular, light, has a widget. Its README advises against exposing it to the public internet.
5. **Chatwoot:** the best front desk, but paid AI. Useful as the free handover desk beside another platform.
6. **Onyx:** strong search, but aimed at staff; heavy, and analytics are paid.
7. **Open WebUI:** most starred, but a staff chat screen without a website widget.
8. **Parlant:** made for customer service, but built in code, with no document search of its own.

Seen but not added: LibreChat (49k stars, similar to Open WebUI) and LangBot (28k, mainly connects messaging apps).

## Not checked
- Nothing was run, so memory use and vLLM operation are unproven.
- GitHub pages and API refused; exact star counts and Open WebUI's main image pulls (ghcr.io) are missing.
- Onyx's enterprise terms page did not load as text.
- "Not found" means my search found nothing, not proof of absence.
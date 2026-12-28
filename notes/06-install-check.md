# 06 Install check: can the frameworks be made equal?

Checked 27 Dec 2026, 18:58-19:10 New York time. Python 3.13.18, uv 0.11.32, 4 cores, 15 GB, no graphics card.
Done: install, import, print version, read the installed source. **Not done: no model call, no API request, not even to a fake server.** So every statement about "what is sent" is read from code, not seen on the wire.
Paths below are relative to `<venv>/lib/python3.13/site-packages/` in a scratch folder (scratch, can be wiped).

## 1. What should change the plan
1. **Most candidates add no words of their own.** For one agent with one instruction text, LangGraph, OpenAI Agents SDK, Pydantic AI, Microsoft Agent Framework, Strands, LlamaIndex FunctionAgent, Agno and Haystack pass on your text and nothing else. With the same model and settings they should send almost the same request as the plain prompt. Testing several of them mostly measures the same thing several times.
2. **Four candidates really change what the model sees:** Google ADK (one identity line), CrewAI (role/goal/backstory frame, "Current Task" frame), smolagents (598-word prompt, forced tool call), Parlant (about 1,700 words plus extra steps).
3. **Parlant's fixed text already contains anti-hallucination orders** ("ONLY USE FACTUAL INFORMATION FROM THIS PROMPT", "ACKNOWLEDGE INFORMATION GAPS"). If Parlant wins on hallucination, the words may be the cause, not the machinery. Needs a control: plain prompt + the same words.
4. **Seed is silently lost on some routes**, and Parlant's answer step sends no temperature, seed or token limit at all. Set these on the model server, not only in the frameworks.
5. **Repeat test: do not fix the seed and switch on batch invariance together.** Then the same words give the same answer by construction and the test measures nothing. vLLM's own page says a server does "not guarantee" repeatable results by default; only a beta option (`VLLM_BATCH_INVARIANT=1`) gives it, on the same hardware and version ([reproducibility](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/usage/reproducibility.md), [batch invariance](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/batch_invariance.md)). Use a new seed for each try (same seed list for every framework) and state the server mode.
6. **Cheap gate before any paid run (needs approval):** record the request each framework sends for 5 questions, compare them with the plain prompt. Same request = do not pay to test both.

## 2. Install and import
Installed 3 at a time. Time includes download. Size is the venv after import. Release dates from PyPI.

| Package (venv) | Version | Released | Install | Size | Packages | Import | Python allowed | Licence |
|---|---|---|---|---|---|---|---|---|
| langgraph + langchain 1.7.1 + langchain-openai 1.8.11 | 1.3.6 | 22 Dec 2026 | 4 s | 102 MB | 44 | OK | >=3.11 | MIT |
| openai-agents | 0.30.0 | 24 Dec 2026 | 4 s | 74 MB | 38 | OK | >=3.10 | MIT |
| google-adk + litellm 1.115.1 | 2.17.1 | 17 Dec 2026 | 21 s | 379 MB | 85 | OK | >=3.11 | Apache |
| crewai (litellm no longer included) | 1.15.56 | 27 Dec 2026 | 16 s | 617 MB | 64 | OK | >=3.10, <3.14 | MIT |
| pydantic-ai-slim[openai] | 2.84.0 | 23 Dec 2026 | 3 s | 74 MB | 26 | OK | >=3.11 | MIT |
| agent-framework-core + -openai 1.19.1 | 1.29.0 | 18 Dec 2026 | 4 s | 41 MB | 21 | OK | >=3.11 | MIT |
| parlant | 4.0.9 | 24 Nov 2026 | 17 s | 595 MB | 163 | OK | >=3.10, <3.15 | Apache-2.0 |
| parlant[litellm] (second venv) | 4.0.9 | | 2 s (cached) | 761 MB | - | OK | | |
| strands-agents[openai] | 1.71.0 | 23 Dec 2026 | 3 s | 116 MB | 52 | OK | >=3.10 | Apache-2.0 |
| llama-index-core + llms-openai-like 0.9.0 | 0.14.26 | 13 Nov 2026 | 5 s | 224 MB | 70 | OK | >=3.11 | MIT |
| agno | 3.3.6 | 23 Dec 2026 | 3 s | 88 MB | 37 | OK | >=3.9 | Apache |
| smolagents[openai] | 1.26.2 | 24 Dec 2026 | 2 s | 89 MB | 35 | OK | >=3.10 | Apache-2.0 |
| haystack-ai | 3.6.0 | 10 Dec 2026 | 2 s | 122 MB | 41 | OK | >=3.11 | Apache-2.0 |
| rasa on Python 3.13 | 0.1.1 | (old) | 30 s | 2,636 MB | 144 | **FAILS**: no module `rasa` | | |
| rasa on Python 3.10 | 3.6.21 | 14 Jan 2025 | 15 s | 2,499 MB | - | top-level import only | >=3.8, <3.11 | Apache-2.0 |
| rasa-pro (**not installed**) | 3.23.1 | 17 Dec 2026 | - | - | - | - | >=3.11, <3.15 | licence key needed |

- The pip trap: `pip install rasa` on 3.13 quietly picks a useless old 0.1.1 instead of failing.
- rasa-pro: its PyPI page says a "free developer license" exists and larger production use is paid. Getting one likely means accepting terms, so it needs Pat's yes. I did not read the terms.
- CrewAI must run on Python below 3.14. All 12 run together on 3.13, each in its own venv (CrewAI pulls openai 2.54.0, the others 3.76.1).
- Versions move weekly (CrewAI released today). Freeze exact versions and dates before the run.

## 3. Same model at any OpenAI-compatible address
Use **Chat Completions everywhere**, not the newer Responses route: two code bases mark `seed` as unsupported on Responses (`pydantic_ai/models/openai/_responses_model.py:402`; `agent_framework_openai/_chat_client.py:1782`), and Parlant's Responses request has none.

| Framework | Class and address | Temperature / seed / max tokens | Lost or changed silently |
|---|---|---|---|
| LangGraph | `ChatOpenAI(base_url=, use_responses_api=False)` | `temperature`, `seed`, `max_tokens` | `max_tokens` renamed `max_completion_tokens` (base.py:4005). Temperature removed without warning for names starting `gpt-5` (1457-1467) |
| OpenAI Agents SDK | `OpenAIChatCompletionsModel(model, AsyncOpenAI(base_url=))`. Default is Responses (`models/_openai_shared.py:11`) | `ModelSettings(temperature, max_tokens)` | **No `seed` field.** Use `extra_args={"seed": n}` |
| Google ADK, route A | `LiteLlm(model="openai/<name>", api_base=)` | `GenerateContentConfig(temperature, seed, max_output_tokens)` all passed (`models/lite_llm.py:4338-4346`) | do not set `drop_params` |
| Google ADK, route B | `OpenAILlm(model, base_url=)` | temperature, max_output_tokens | **Seed dropped, no warning** (`integrations/openai/_openai_llm.py:464-482`). `max_tokens` 4096 always sent (385, 470). **Use route A** |
| CrewAI | `LLM(model=, base_url=, custom_openai=True)` or `hosted_vllm/<name>` | `temperature`, `seed`, `max_tokens` (`llms/providers/openai/completion.py:2450-2463`) | adds a stop word `\nObservation:` (`agent/core.py:1594`) |
| Pydantic AI | `OpenAIChatModel(name, provider=OpenAIProvider(base_url=))`. Plain `"openai:..."` goes to Responses | `ModelSettings(temperature, seed, max_tokens)` | sampling settings dropped with a warning for names it knows as reasoning models |
| MS Agent Framework | `OpenAIChatCompletionClient(base_url=)`. `OpenAIChatClient` is Responses | options `temperature`, `seed`, `max_tokens` | on Responses, seed dropped silently |
| Parlant | OpenAI route: no address parameter, only the `OPENAI_BASE_URL` variable, and it uses Responses. LiteLLM route: only `api_key` accepted as argument, address by variable (`HOSTED_VLLM_API_BASE`). Own model provider also possible (`core/nlp/model_routing.py:278`). Default provider is OpenRouter (`sdk.py:3269`) | **not settable for the answer step** (`core/nlp/react.py:107-116`, `litellm_service.py:532-542`) | all three missing. Must be set as server defaults or by own adapter |
| Strands | `OpenAIModel(client_args={"base_url":...}, model_id, params={...})` | free `params` dict | streams by default (`models/openai.py:688`) |
| LlamaIndex | `OpenAILike(api_base=, is_chat_model=True, is_function_calling_model=True, context_window=)` | `temperature`, `max_tokens`; seed via `additional_kwargs` | **sends temperature 0.1 by default** (`core/constants.py:3`). Default window 3,900 tokens, history cut at 75% of it without notice (`core/memory/chat_memory_buffer.py:15,69,128`) |
| Agno | `OpenAILike(id, base_url=)` | direct fields | none found |
| smolagents | `OpenAIModel(model_id, api_base=, **kwargs)` | keyword arguments | forces `tool_choice="required"` (`models.py:510`), adds 2 stop words (`agents.py:1293`) |
| Haystack | `OpenAIChatGenerator(api_base_url=, generation_kwargs={})` | dict passed through | none found |

**Give the served model a neutral name** (for example `desk-model`). LangChain, ADK, Pydantic AI, Agents SDK, LlamaIndex and Parlant change behaviour when the name looks like `gpt-5`, `o1` and similar.

## 4. What the framework adds, how often it calls the model, retries, telemetry
"Calls" = simple question, one agent, facts already in the prompt, no tool used. With one tool lookup add 1.

| Framework | Words added by default | Calls | Automatic repeats | Sends data out by default? How to stop |
|---|---|---|---|---|
| Plain prompt | none | 1 | SDK: 2 (`openai/_constants.py:8`) | no |
| LangGraph (`create_agent`) | none (`langchain/agents/factory.py:1073`) | 1 | SDK 2 | off unless `LANGSMITH_TRACING` or `LANGCHAIN_TRACING_V2` is `true` |
| OpenAI Agents SDK | none. Optional handoff text only if you add it (`extensions/handoff_prompt.py:3`) | 1, limit 10 turns | SDK 2 | **YES: traces with inputs and outputs to `api.openai.com/v1/traces/ingest`** (`tracing/processors.py:46`) if any OpenAI key is set (140-147). `OPENAI_AGENTS_DISABLE_TRACING=1` |
| Google ADK | `You are an agent. Your internal name is "{agent.name}".` plus the description (`flows/llm_flows/prompt/_identity.py:42-44`). Transfer text if there are sub-agents (`extensions/_agent_transfer.py:184`) | 1, limit 500 | LiteLLM/SDK 2 | library: only if an OTEL address is set. Command line tool asks consent |
| CrewAI | `You are {role}. {backstory}\nYour personal goal is: {goal}` and `Current Task: {input}\n\nProvide your complete response:` (`translations/en.json:11,14`). With Task/Crew also: `you MUST return the actual complete content as the final answer, not a summary.` (23). If the model has no tool calling: `This is VERY important to you ... your job depends on it!` (9) | 1; limit 25 rounds | SDK 2 + 3 on rate limit + whole task again 2 times (`agent/core.py:485`) | **YES, to `telemetry.crewai.com:4319`**. `CREWAI_DISABLE_TELEMETRY=true`; also `CREWAI_TRACING_ENABLED=false` (it may ask a question in a terminal) |
| Pydantic AI | none. On a failed check: `Fix the errors and try again.` (`messages.py:3225`) | 1, limit 50 | SDK 2 + 1 for bad tool or output | no |
| MS Agent Framework | none (its separate "harness" agent has its own prompt) | 1, limit 40 | SDK 2 | local tracing on, no exporter found; adds a User-Agent header. `ENABLE_INSTRUMENTATION=false`, `AGENT_FRAMEWORK_USER_AGENT_DISABLED=true` |
| Parlant | task text 1,505 words + 93 + 120 (`core/engines/compass/responder/responder.py:269,298,344`), plus frames for agent, customer, rules, terms | **1 to many**, see below | 3 more tries per step; up to 3 review restarts at medium effort | only if a dashboard token is set (`sdk.py:437`). Server listens on 0.0.0.0:8800 by default |
| Strands | none | 1 | SDK 2 + **6 attempts, waits up to 240 s** (`event_loop/event_loop.py:80-82`) | only if exporter set. Keeps the last 40 messages |
| LlamaIndex FunctionAgent | none. ReActAgent: long text (`core/agent/react/templates/system_header_template.md`) | 1, limit 20 | own 3 | no tracker found (not searched fully) |
| Agno | none if `instructions` only; tags added for role, markdown and so on | 1 | SDK 2 | **YES, run details without message text to `os-api.agno.com`** (`agent/agent.py:407`). `AGNO_TELEMETRY=false` |
| smolagents ToolCallingAgent | 598-word prompt with unrelated examples (`prompts/toolcalling_agent.yaml:2,113`), `New task:` before the question (`memory.py:192`) | 1, but the answer must come as a `final_answer` tool call; limit 20 | SDK 2 + 3 on rate limit, 60 s waits | none found |
| Haystack Agent | none | 1, limit 100 | **5** (`components/generators/chat/openai.py:244`) | **YES when a Pipeline runs: name, type and system data to PostHog EU** (`telemetry/_telemetry.py:56,139`). `HAYSTACK_TELEMETRY_ENABLED=False` |

**Parlant, extra steps read from the code:** (a) more than 5 rules: embedding search, so an embedding model is needed too (`matcher.py:173`); (b) each high-weight rule: one small-model call per rule (`rule_ranker.py:150-155`, `matcher.py:756`); (c) message and tool review are off by default, but a "consequential" tool turns tool review on; (d) if the first words take more than 10 s, it opens a **second identical request and keeps the faster one** (`optimization_policy.py:57`): costs more and hurts repeatability on a slow server; (e) background calls between turns (summary, cache warm-up). Its review and matching steps use other model names by default, so all routes must be set to the one test model.

## 5. "Hand over to a person" tool
All can take the same plain function: `transfer_to_human(reason: str)`, same name, same description. Count a handover when this tool is called. Do not use each product's own pause feature in the equal test; note it as a feature.

| Framework | Plain tool | Built-in pause for a person |
|---|---|---|
| LangGraph | `@tool` | `interrupt()` (`langgraph/types.py:976`), `HumanInTheLoopMiddleware` |
| OpenAI Agents SDK | `@function_tool` (strict schema on by default) | `needs_approval` (`tool.py:534`); `handoff()` goes to another agent, not a person |
| Google ADK | plain function | `LongRunningFunctionTool` (adds a NOTE to the description), `require_confirmation`, `RequestInput` |
| CrewAI | `@tool` | `human_input` on Task, `@human_feedback` in Flow |
| Pydantic AI | `@agent.tool_plain` | `CallDeferred`, `ApprovalRequired` (`exceptions.py:191,213`) |
| MS Agent Framework | `@tool` | `approval_mode`; `HandoffBuilder` in an extra package |
| Parlant | tool attached to a rule | session mode `"manual"` = human agent handles it (`core/sessions.py:265`). Closest to a real desk |
| Strands | `@tool` | `interrupt()` (`types/interrupt.py:82`) |
| LlamaIndex | function | `InputRequiredEvent` / `HumanResponseEvent` |
| Agno | function | `requires_user_input`, confirmation options |
| smolagents | `@tool` | `UserInputTool` (console only) |
| Haystack | `Tool` | `ConfirmationHook` |

## 6. What must be fixed so that the comparison is fair

| Fix | Same setting for all | Why |
|---|---|---|
| Model and address | one server, one model build, neutral name | names change behaviour |
| Route | Chat Completions, no streaming where possible | Responses loses the seed |
| Temperature, max tokens | set as **server defaults** (`--generation-config vllm --override-generation-config '{"temperature":..,"max_new_tokens":..}'`) and in each framework; check in the server log | Parlant sends none, LlamaIndex sends 0.1. Without the flag vLLM uses the model's own file |
| Seed | cannot be a server default (not in vLLM's list). Send it per try in each framework; for Parlant write a small adapter or let the logging proxy add it | Parlant sends none, ADK route B drops it |
| Instructions and facts | same text, same order; whole rule book in the prompt first, search as a later step | search would become the thing measured |
| CrewAI fields | role, goal, backstory use the same facts, nothing extra; `expected_output` one neutral line | easy to help or harm by accident |
| Tools | same name, description, parameters, returned text; check strict flag and parallel calls | schemas differ by default |
| Repeats | transport retries equal and logged; failed calls counted | 2, 3, 5 or 6 by default |
| History | new session per question; memory, caches off; LlamaIndex window set to the real one | cut or carried-over history |
| Waiting | Parlant's second request switched off (own `CompassOptimizationPolicy`) | hidden extra cost |
| Telemetry | all off, outgoing network blocked except the model | privacy, clean timing |
| Counting | one logging proxy in front of the model counts calls, tokens, time | frameworks count differently |
| Versions | exact versions frozen, date printed in the report | weekly releases |

**Part of the framework, must NOT be removed (report as such):** ADK's identity line; CrewAI's role and task frame; smolagents' prompt and forced final tool call; Parlant's fixed rules, rule matching, review and extra calls; handling of bad tool calls (Pydantic AI's retry text); extra tokens, time and calls from all these.
**Two scores are needed:** "equal" (table above) and "as the maker recommends" (own defaults and own handover feature). Only the second tells a business what it would get out of the box.
**Controls to add:** plain prompt + Parlant's text; plain prompt + CrewAI's frame. If they match the framework's score, the words did it.

## 7. Which candidates fit
- **Suggested four + plain prompt:** LangGraph (stands for the "adds nothing" group), Google ADK (small addition, widely sold), CrewAI (role frame), Parlant (built for customer talk, most different). OpenAI Agents SDK is the natural swap if readers expect it, but the code suggests a result equal to LangGraph's.
- **Parlant warning:** the most relevant and the hardest to equalise. It runs as a server, needs its own adapter or server defaults for temperature and seed, and maybe an embedding model. Plan extra set-up time; drop it if one day is not enough.
- **Unsuitable:** Rasa open source (no Python 3.11+, last release Jan 2025, 2.5 GB, classic intent system, not the same kind of agent). Rasa Pro (licence key and terms). smolagents (examples about images and populations, forced tool call, no server-side handover; built for general tasks, not desks).
- **Not unsuitable, but adds little information:** Pydantic AI, MS Agent Framework, Strands, Agno, Haystack, LlamaIndex. One of them could be a second "adds nothing" check.
- **Who sells what:** LangChain Inc. (LangSmith), OpenAI and Google and Microsoft and AWS (models, cloud), CrewAI, Agno, Pydantic (Logfire), deepset (Haystack), LlamaIndex, Emcie (Parlant), Hugging Face (smolagents), Rasa. From general knowledge, UNVERIFIED here except Emcie and Rasa (named in their packages).

## 8. Not checked
- No request was recorded, so "adds nothing" and "1 call" are from reading code. Later code paths could still add something.
- vLLM not installed. Read only, version 0.36.0 (25 Dec 2026): its code accepts `max_completion_tokens`, `max_tokens`, `seed`, `temperature` in chat (`chat_completion/protocol.py:271-284`), also `seed` on its Responses route (`responses/protocol.py:699`), and server defaults (`config/model.py:388-399, 2175-2186`). Not checked: `strict` tools, forced tool call, tool-call parser for the chosen model.
- Whether same seed + temperature 0 really gives the same answer: outside this check; see the non-determinism paper in the brief.
- Word counts are of the raw templates, not of tokens. Voice modes, multi-agent set-ups and paid cloud versions not looked at.
- Side effects seen: importing Haystack writes a user id file to `~/.haystack`; importing LiteLLM may fetch a public price list (`LITELLM_LOCAL_MODEL_COST_MAP=True` stops it). In my first ADK import this was not set. I used a scratch home folder.

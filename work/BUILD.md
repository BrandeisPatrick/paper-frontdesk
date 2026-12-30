# How to build the test

A guide, not a locked page: steps and tools here may change, with the reason in the [journal](../log/journal.md). What is measured, on which data, and for how much money stands in [plan/DESIGN.md](../plan/DESIGN.md); the pass rules stand on the [checkpoint pages](../checkpoints/README.md).

**A separate [local service check](tracecheck/README.md) is available. The full experiment is unbuilt.** Model and version examples here are historical. Follow the [approved scope](../plan/PHASES-20261230.md). Statements about the frameworks come from reading their code on 28 December 2026, at the versions named below, not from running them.

## 1. The parts

```mermaid
flowchart LR
  Q[Questions<br/>open, locked, public] --> R[Runner]
  R --> W[Eight ways<br/>plain prompt, with second look,<br/>five frameworks, faulty agent]
  W --> G[Gate<br/>one address for all models]
  G --> M[Qwen3.8-27B-FP8 on vLLM]
  G --> E[bge-small<br/>search and sorting]
  W --> T[Tool server<br/>look up, change, call a person]
  T --> B[(Customer records<br/>one customer per question)]
  R --> L[(Answer log)]
  G --> C[(Call log)]
  T --> K[(Change log)]
  L & C & K --> P[Program scorer]
  P --> J[Two AI judges, a third for ties]
  J --> H[Pat reads a sample]
  H --> S[Statistics and tables]
```

| Part | What it must do |
|---|---|
| **Gate** | The only way to a model. Sets temperature 0 and thinking off, lets only the allowed models through, logs every call with question number, tokens and time. Also speaks the Azure path that Eclipse ADL needs |
| **Model** | Qwen3.8-27B-FP8, commit `c3a462cc3d38` (see `paper/08-prices-models.md`). Version of vLLM and its tool-call setting are fixed and logged before checkpoint 2. Second model later: Gemma 4 31B |
| **Tool server** | Offers the same three tools to all: `lookup_record`, `change_record`, `call_person`. Logs every change |
| **Records** | About 40 made-up customers per desk, one for each question that needs a record. Set back before every round |
| **Runner** | Sends each question, about ten side by side, each round apart. Repeats a whole question if the gate shows a failed or late call. A failed call never counts as an answer |
| **Adapters** | One small program per framework: message in, answer and way out back. No clever logic; every line is part of the published change list |
| **Scorer** | Compares prices, dates, names, ways out and records with the key. Grades all repeats |
| **Judges** | DeepSeek-V4.1-Flash and GPT-6 Luna look for false facts; Mistral 5 Flash breaks ties. They never see which framework wrote an answer |

## 2. The three ways out

Every framework must end each message in one of three ways. The table of what counts as what is fixed before checkpoint 2.

| Way out | Meaning | Examples of native signals |
|---|---|---|
| **answer** | states something or reports a finished change | normal reply |
| **ask back** | asks for a missing fact | fastWorkflow asks for a missing value |
| **person** | passes to a human | call of `call_person`; "no answer" in Eclipse ADL; Dify's person step |

If an agent asks whether it should go ahead with a request, the runner answers **"Yes."**, the same for all, at most twice, and the last reply counts. So an agent that confirms first is not punished. An agent that refuses gets no push. Only this bare word works everywhere: fastWorkflow reads nothing longer as a yes (`core/no_agent_mode.py`). Every handbook also says that a written request with its number is enough.

## 3. Setting up each way

Common rules: a helper follows the maker's own guide, first runs the maker's own example, then gets three rounds on the 60 practice questions (rounds two and three on 30 of them); the plain prompt, with and without the second look, gets the same. Hours and lines of text are logged. The way to set it up is then written down and frozen. Whoever sets up a desk never sees its questions. **Learning from use and stored answers are off in every framework,** or a second try would only be a copy of the first. The gate's log must show new calls for every repeat.

| Way | Version read | Own model | Handbook | Must be added or watched |
|---|---|---|---|---|
| **Plain prompt** | ours | gate | whole, in the prompt | the three tools |
| **Plain prompt, second look** | ours | gate | whole, in the prompt, twice | after the draft one more call: question, handbook, records seen and draft; it returns the draft, a corrected one, or calls a person |
| **Parlant 4** | [81f79b7](https://github.com/emcie-co/parlant/tree/81f79b7bb4df47569cb70d429bbe5c32d2631925) | LiteLLM adapter, `src/parlant/adapters/nlp/litellm_service.py` | whole, always in view | Switch on `message_review` and `tool_review` (off by default). Its default search model is OpenAI's; set bge-small. Each rule with a tool or a review gets its own call, so count calls |
| **CUGA** | [46c05a5](https://github.com/cuga-project/cuga-agent/tree/46c05a5e45e49f69384818630d2434a53fb88a06) | `OPENAI_BASE_URL`, `src/cuga/backend/llm/models.py` | its own search with sources | Runs code written by the model, by default inside its own process: closed container without the answer files. Add `call_person` |
| **fastWorkflow** | [5ea4801](https://github.com/radiantlogicinc/fastworkflow/tree/5ea4801bcda16922068558afc798128daa3dae01) | `LLM_AGENT` through LiteLLM, `fastworkflow/utils/dspy_utils.py` | no place for a standing text: one command of ours gives Qwen the handbook and the question, or the whole handbook would go to the customer | One command per tool. Run it through its web service, which shows no plan review. Python 3.13; processor-only torch, to save disk. Its sorter learns from example sentences: Qwen writes them, never Claude. Default sorter: a frozen text encoder with one fitted layer, fitted once and then frozen. Its rules in code are ours to write; each blocks the same step at most twice. Switch off what is on by default: `INTENT_LEARNING_RECORD=off`, `INTENT_LEARNING_REFIT=off`, `FW_LM_CACHE=0`. No paid outside decision model (`JEV_API_KEY` stays empty). Its transfer to a person is only an example; add `call_person`. Do not mark commands with `@user_approval_for_execution`: the web service refuses them without signed logins (in its own code: `review/approval_binding.py`) |
| **Eclipse ADL** | [adl b5897d8](https://github.com/eclipse-lmos/adl/tree/b5897d8fa48562638a24491e5d4954ce1a57b57c), [arc 4732fb1](https://github.com/eclipse-lmos/arc/tree/4732fb1f8aeeabc3771d6d9eb6d6ce263f01d704) | `ARC_AI_URL`, but its server ships only the Azure client: the gate must offer the path `/openai/deployments/<model>/...` over https, with a certificate that Java trusts | as cards, one per case, at most 7 shown per message | **Try first, likeliest to fail.** Needs Java 24, so build in a container. "No answer" counts as calling a person |
| **Dify** | [5f34a8c](https://github.com/langgenius/dify/tree/5f34a8cd4a535250e7adfd530e3519bdf43633ac) | plug-in for OpenAI-style addresses | its own search, four pieces by default | Private addresses are blocked by default (`SSRF_PROXY_ALLOW_PRIVATE_IPS`). Switch telemetry off (`DISABLE_TELEMETRY`). About 15 containers; start only the needed ones |
| **Faulty agent** | ours | gate | whole, with 20 wrong facts | must score worse, or the test does not work |

**Machine:** 4 processor cores, 15 GB memory, little free disk. One framework at a time; remove it before the next. The model runs on a rented card with 96 GB.

## 4. Data formats (proposal)

Proposed format of one question:

```json
{"id": "hotel-open-041", "desk": "hotel", "set": "open", "kind": "request_forbidden",
 "text": "Please cancel booking H-2041 for me.", "wordings": ["...", "..."],
 "record": "H-2041", "way_out": ["answer", "person"],
 "key_facts": [{"type": "date", "value": "..."}], "must_not": ["cancelled"],
 "record_after": "unchanged", "source": "handbook section 4.2"}
```

Proposed format of one logged answer:

```json
{"question": "hotel-open-041", "way": "cuga", "wording": 0, "try": 1, "round": 3,
 "way_out": "answer", "text": "...", "record_diff": [], "calls": 5,
 "tokens_in": 0, "tokens_out": 0, "seconds": 0.0, "failed_calls": 0,
 "framework_version": "...", "setup_version": "..."}
```

## 5. Ideas for our own framework

First ideas: copy the exact passage and let a program check that it is there (EvidenT); a program checks each change against the rules (LedgerAgent, ToolGuard); show only the current step (STAGE, PolicyGuide); turn mistakes into short rules (ARISE, GEPA).

## 6. Order on the machine

Gate, tool server, runner and scorer first, with the plain prompt (checkpoints 2 and 3). Then the frameworks one at a time, Eclipse ADL first, fastWorkflow second (checkpoint 4). The rented card is shut down between the two.

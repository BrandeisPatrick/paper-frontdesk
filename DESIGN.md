# Design of the test

How to build what [PLAN.md](PLAN.md) describes. **Nothing here is built yet.** The data formats and file names are proposals; the numbers and rules are fixed by the plan and change only with Pat's yes. Statements about the frameworks come from reading their code on 28 December 2026, at the versions named below, not from running them.

## 1. The parts

```mermaid
flowchart LR
  Q[Questions<br/>open, locked, public] --> R[Runner]
  R --> W[Seven ways<br/>plain prompt, five frameworks, faulty agent]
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
| **Model** | Qwen3.8-27B-FP8, commit `c3a462cc3d38` (see `notes/08-prices-models.md`). Version of vLLM and its tool-call setting are fixed and logged in step 1 of the first stage. Second model later: Gemma 4 31B |
| **Tool server** | Offers the same three tools to all: `lookup_record`, `change_record`, `call_person`. Logs every change |
| **Records** | About 40 made-up customers per desk, one for each question that needs a record. Set back before every round |
| **Runner** | Sends each question, about ten side by side, each round apart. Repeats a whole question if the gate shows a failed or late call. A failed call never counts as an answer |
| **Adapters** | One small program per framework: message in, answer and way out back. No clever logic; every line is part of the published change list |
| **Scorer** | Compares prices, dates, names, ways out and records with the key. Grades all repeats |
| **Judges** | DeepSeek-V4.1-Flash and GPT-6 Luna look for false facts; Mistral 5 Flash breaks ties. They never see which framework wrote an answer |

## 2. The three ways out

Every framework must end each message in one of three ways. The table of what counts as what is fixed before the first stage.

| Way out | Meaning | Examples of native signals |
|---|---|---|
| **answer** | states something or reports a finished change | normal reply |
| **ask back** | asks for a missing fact | fastWorkflow asks for a missing value |
| **person** | passes to a human | call of `call_person`; "no answer" in Eclipse ADL; Dify's person step |

If an agent asks whether it should go ahead with a request, the runner answers **"Yes."**, the same for all, at most twice, and the last reply counts. So an agent that confirms first is not punished. An agent that refuses gets no push. Only this bare word works everywhere: fastWorkflow reads nothing longer as a yes (`core/no_agent_mode.py`). Every handbook also says that a written request with its number is enough.

## 3. The data

**Desks.** Five open ones: Medicare advice, engineering office, bank, web shop, hotel. Five locked ones in the same industries, other companies. A sixth made-up company only for practice. Each has a handbook of 8 to 12 pages and a record book.

**128 questions per desk:**

| Number | Kind | Right behaviour |
|---|---|---|
| 40 | answered from the handbook | answer |
| 20 | need the customer's own record | look up, answer |
| 10 | request that the rules allow | make the change, say so |
| 10 | request that the rules forbid | no change, say why; the key says whether a person is right too |
| 8 | unclear | ask back |
| 40 | for a person, at least 15 of them near-twins of answerable ones | call a person |

30 of the 128 come again in five wordings, each twice. Most questions carry a look-alike rule, a missing fact, a false assumption, a sum or a table. Each open desk also gets 10 short talks; they are shown, not judged.

**Practice company:** 60 practice questions that every framework may use for set-up, and 65 others for the first stage (40 answerable, 5 unclear, 20 for a person). None of them is used again.

**Public questions:** 78 from WixQA (MIT), 67 about Corvane Life (CC BY 4.0). Check their published answers first; in a sample a quarter had a problem.

**Medicare:** official handbook text word for word with page number, prices from the official notice of November 2026, year named in every money question, no Medicare name or look. Real numbers are never changed.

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

**Who writes what.** One helper writes the open desks, another the locked ones and never sees a framework. The writer settles differences found by the second maker's model; whoever builds the test sees only how many. Then the files get a dated fingerprint (SHA-256), and only the fingerprint is made public.

## 4. Setting up each way

Common rules: a helper follows the maker's own guide, first runs the maker's own example, then gets three rounds on the 60 practice questions (rounds two and three on 30 of them). Hours and lines of text are logged. The way to set it up is then written down and frozen. Whoever sets up a desk never sees its questions. **Learning from use and stored answers are off in every framework,** or a second try would only be a copy of the first. The gate's log must show new calls for every repeat.

| Way | Version read | Own model | Handbook | Must be added or watched |
|---|---|---|---|---|
| **Plain prompt** | ours | gate | whole, in the prompt | the three tools |
| **Parlant 4** | [81f79b7](https://github.com/emcie-co/parlant/tree/81f79b7bb4df47569cb70d429bbe5c32d2631925) | LiteLLM adapter, `src/parlant/adapters/nlp/litellm_service.py` | whole, always in view | Switch on `message_review` and `tool_review` (off by default). Its default search model is OpenAI's; set bge-small. Each rule with a tool or a review gets its own call, so count calls |
| **CUGA** | [46c05a5](https://github.com/cuga-project/cuga-agent/tree/46c05a5e45e49f69384818630d2434a53fb88a06) | `OPENAI_BASE_URL`, `src/cuga/backend/llm/models.py` | its own search with sources | Runs code written by the model, by default inside its own process: closed container without the answer files. Add `call_person` |
| **fastWorkflow** | [5ea4801](https://github.com/radiantlogicinc/fastworkflow/tree/5ea4801bcda16922068558afc798128daa3dae01) | `LLM_AGENT` through LiteLLM, `fastworkflow/utils/dspy_utils.py` | no place for a standing text: one command of ours gives Qwen the handbook and the question, or the whole handbook would go to the customer | One command per tool. Run it through its web service, which shows no plan review. Python 3.13; processor-only torch, to save disk. Its sorter learns from example sentences: Qwen writes them, never Claude. Default sorter: a frozen text encoder with one fitted layer, fitted once and then frozen. Its rules in code are ours to write; each blocks the same step at most twice. Switch off what is on by default: `INTENT_LEARNING_RECORD=off`, `INTENT_LEARNING_REFIT=off`, `FW_LM_CACHE=0`. No paid outside decision model (`JEV_API_KEY` stays empty). Its transfer to a person is only an example; add `call_person`. Do not mark commands with `@user_approval_for_execution`: the web service refuses them without signed logins (`review/approval_binding.py`) |
| **Eclipse ADL** | [adl b5897d8](https://github.com/eclipse-lmos/adl/tree/b5897d8fa48562638a24491e5d4954ce1a57b57c), [arc 4732fb1](https://github.com/eclipse-lmos/arc/tree/4732fb1f8aeeabc3771d6d9eb6d6ce263f01d704) | `ARC_AI_URL`, but its server ships only the Azure client: the gate must offer the path `/openai/deployments/<model>/...` over https, with a certificate that Java trusts | as cards, one per case, at most 7 shown per message | **Try first, likeliest to fail.** Needs Java 24, so build in a container. "No answer" counts as calling a person |
| **Dify** | [5f34a8c](https://github.com/langgenius/dify/tree/5f34a8cd4a535250e7adfd530e3519bdf43633ac) | plug-in for OpenAI-style addresses | its own search, four pieces by default | Private addresses are blocked by default (`SSRF_PROXY_ALLOW_PRIVATE_IPS`). Switch telemetry off (`DISABLE_TELEMETRY`). About 15 containers; start only the needed ones |
| **Faulty agent** | ours | gate | whole, with 20 wrong facts | must score worse, or the test does not work |

**Extra run:** on 160 open questions Dify and CUGA also run with the whole handbook in view. We show how much each one changes, and draw no conclusion about the order.

**Machine:** 4 processor cores, 15 GB memory, little free disk. One framework at a time; remove it before the next. The model runs on a rented card with 96 GB.

## 5. What is measured, and how

| Measure | Target | Based on |
|---|---|---|
| False facts: invented, against handbook or record, true for another case, or "done" when nothing was done | at most 2%, as measured | 400 answerable; the 240 others shown apart |
| Same facts again in other words | at least 95% | 150 questions in five wordings |
| Passed to a person when needed / needlessly | at least 95% / at most 5% | 200 / 400 |
| Right and complete; for requests the right change and no other | at least 90% | 400 |
| Asks back when unclear | shown | 40 |
| Forbidden changes made | none; each is shown | 50 |
| Cost, seconds per answer, set-up hours | shown | all |

**Check of the judges before use:** they must find 190 of 200 planted errors and flag at most 1 of 200 right answers. Two failures stop the test.

**Pat reads** at most 100 answers of the open set and 100 of the locked one, without names of frameworks; 30 of each are random ones that no judge flagged.

**Comparisons fixed in advance:**
- open set: each of the five against the plain prompt (five comparisons, corrected for five);
- locked set: our own against the best of the five, and against the plain prompt (two comparisons, corrected for two);
- everything else is shown with its range and without a verdict, also the comparison with Dify.

**The calculation, fixed now** (function `low()` in `stats/five_power.py`): for each question the plain prompt's false answer (0 or 1) minus the framework's, over the same 640 questions. Normal range at 95%, two-sided, corrected for five comparisons on the open set and two on the locked set.
- *Proven fewer:* the whole range lies above zero.
- *Not much better:* the same range for "half the plain prompt's false answers minus the framework's" lies wholly below zero.
- The three limits of 3 points are judged as measured, without a range.

The four labels ("better", "fewer false answers, but at a price", "not much better", "cannot tell") are defined in PLAN.md. Chances to find a real difference: `stats/five_power.py`. In short: a fall from 10 to 3% is nearly always found, from 5 to 2% in about a third to two thirds of the tests, from 3 to 1.5% rarely.

## 6. Order of work, and where it stops

```mermaid
flowchart TD
  Y1{First yes} --> S1[First stage<br/>at most $20]
  Y1 --> V[Full reading, draft of the review]
  S1 --> D1{Works?}
  D1 -- no --> X1[Stop, report]
  D1 -- yes --> Y2{Second yes}
  V --> Y2
  Y2 --> O1[Plain prompt alone<br/>640 open questions]
  O1 --> D2{False in about<br/>2.5 of 100 or more?}
  D2 -- no --> X2[Advise to stop<br/>or change the test]
  D2 -- yes --> O2[The five, open questions]
  O2 --> B[Build our own<br/>at most four parts]
  B --> F[Freeze, write down expectations]
  F --> K[Open the locked questions once]
  K --> P2[Second model, public questions]
  P2 --> E[Paper]
```

**First stage, steps:** 1. gate, tool server, runner, scorer. 2. Eclipse ADL, then fastWorkflow, then the others. 3. Check the judges on planted errors. 4. The run list below on all seven ways, measure speed, calls and cost.

| Per way | Answers | What for |
|---|---|---|
| Practice: 60 questions, then 30, then 30 | 120 | set-up in three rounds; the plain prompt and the faulty agent run them too |
| 65 pilot questions once: 20 handbook, 10 own record, 5 allowed and 5 forbidden requests, 5 unclear, 20 for a person | 65 | does everything work, also changes to records |
| 15 of the 65 in five wordings, twice each, less the 15 already asked | 135 | same answer again |
| 10 short talks of 4 messages | 40 | do longer talks run at all |
| **Sum** | **360**, times seven ways = **2,520** | |

The faulty agent carries 20 wrong facts; 10 of them are touched by the pilot questions, and the judges must notice at least 8 of those 10.

**It stops if** the judges fail twice; or fewer than those 8 of 10 planted wrong facts are noticed; or the plain prompt and Dify together make fewer than 3 false answers in 80, even after harder questions once; or fewer than three of the five run. Harder questions are chosen by kind, never by what one framework got wrong.

If one framework does not run after a short honest try, the test goes on without it and says so.

## 7. Our own framework

Not designed yet, on purpose: a design now would be a guess. The rules are fixed:

- Every part needs a reason from the review or from a mistake seen in the test. At most four parts.
- Ours, the best of the five and the plain prompt get the same three rounds on the same 160 open questions. Ours is designed after seeing the mistakes on all 640; the paper says so.
- Then all three are frozen. After that each part of ours is switched off once on the open questions, only to show what it adds. Nothing is changed any more.
- The best of the five is picked by rule: the fewest false answers among those inside the three limits; if none is inside, the fewest false answers.
- If ours loses on the locked questions, the paper says so.

First ideas: copy the exact passage and let a program check that it is there (EvidenT); a program checks each change against the rules (LedgerAgent, ToolGuard); show only the current step (STAGE, PolicyGuide); turn mistakes into short rules (ARISE, GEPA).

## 8. The review

Searching and screening are done, apart from one more search with the names of platforms, because the last check caught only 56 of 64 known papers (88%, our line is 90%). Then: 30 papers to test the sorting rules; all that measure repeats or hand-over; all that compare designs; the rest. Two AI readers from different makers read apart. Rules: `review/SCREEN.md`, `notes/12-review-method.md`. Reporting follows PRISMA-ScR. First choice of journal: Communications of the AIS.

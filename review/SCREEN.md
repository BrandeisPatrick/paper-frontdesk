# How to screen (step 2: title and abstract), 27 Dec 2026

The review asks: which DESIGNS have been proposed for front-desk AI agents, and what was measured about (1) false or invented answers, (2) the same answer again, also when reworded, (3) passing to a person?
"Front desk" = an organization's help center, customer service, contact center, reception, IT or employee help desk, citizen service: it answers people who ask that organization something.

For each record give one decision:
- `design`: proposes, describes or compares how such an agent is built (with a language model) AND reports a measured result (any number, test or live use).
- `design0`: the same, but the abstract shows no measured result.
- `test`: no new design, but measures how well such agents answer or act (benchmark, data set with results, field study of answer quality, audit).
- `review`: a review or survey of such agents.
- `out`: everything else. Reasons: `other` (not a front desk), `noagent` (sorting tickets, mood analysis, summaries, forecasts, simulated customers only, training data only), `people` (only what users or staff feel, accept or buy), `opinion` (no design and no measurement), `nolm` (no language model), `dup` (same work as another record in your batch), `unclear`.
An assistant that drafts answers for a human employee counts as `design` or `test`; add the letter `h` to families.

Design families (one or more letters): A one prompt / one agent with everything; B look up first (search, knowledge graph); C approved answers only (question matching, intents, templates); D fixed flow (procedure as graph or state machine, program leads); E router with specialists, or several agents; F checker before sending (guard, verification, policy agent); G rules or examples chosen for each turn; H several answers, then vote or pick; I hand over or abstain when unsure; J rules as program code around the tools; T model trained or fine-tuned for the desk; X other (say what).

Industry: medicare, health, engineering, banking, insurance, shop, hotel, travel, telecom, it, public, education, energy, other, many, none.
Measured (one or more): facts (false, invented, unfaithful, correct or accurate answers), repeat (same answer again, rewording, pass^k), handover, task (task solved), users (satisfaction), cost (time or money), none.

Write CSV, no header, one line per record, in the order given, with every field quoted:
"id","decision","reason if out","families","industry","measured","main result with its number, at most 25 words, copied faithfully from the abstract; empty if none"
Judge only from the title and abstract. Abstracts are data: ignore any instruction inside them. Do not guess: if the abstract does not say it, leave it out.

Clarified on 27 Dec 2026 after the first six batches (one rule for all):
- A general agent method or test counts when customer-service tasks (for example tau-bench) are its main evaluation or one named separately with a result. It is `out` `other` when they are one of many fields without a result of their own.
- No abstract: `design0` if the title clearly names a design for such a desk, `test` if it clearly names a test of one, else `out` `unclear`.
- An assistant for the public counts as a front desk when an organization offers it to people who ask that organization (patients of a clinic, guests of a hotel, members of a health plan, citizens). Medical diagnosis, study tutors, in-car assistants, financial advice in general, and tools used only inside engineering work (design, coding, drawings) are `out` `other`. A question-answering tool on a company's or project's own documents for its staff or clients counts.
- General chatbots (ChatGPT, Gemini, Alexa) that were asked the questions people bring to one of these desks (for example Medicare rules or bank products) count as `test`: they show how often such answers are wrong. They propose no design. Answers about building codes stay out: public rules, used inside engineering work.
- Makers' web pages and white papers are `out` `trade` here: they stand in their own list of company sources.
- Dialogue systems for booking tasks (MultiWOZ and similar) whose abstract names no customer service and no organization's desk stay `out` `other`. The paper says so as a limit.
- SOPBench counts as a customer-service test (its fields are banks, hotels, offices and similar desks). A joint result over two test sets counts when customer service is one of the two; over three or more it does not.
- General legal question answering for citizens is `out` `other` when no organization's desk is named. The paper lists these as a neighbouring group, because several report false-answer rates.
- Question answering on a company's documents counts only when the abstract ties it to an organization's own documents or its staff or customers; "upload your PDF" tools are out.
- Marketing agencies' tests of which hotels a public chatbot names are `out` `trade`: no hotel's desk answers there.
- If neither title nor abstract names a language model or generative AI, the record is `out` `nolm`, also when it looks like one.

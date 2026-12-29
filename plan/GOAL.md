# Frontdesk goal · approved 29 December 2026

This edition records the approved study and the remaining decisions. The earlier draft is retained in local history. Changes to a locked page require a new version. See [fingerprints](locked.txt) and the [decision record](../log/decisions.md).

## Goal
Review the evidence on factual errors, consistency under rewording and transfers to people in front-desk service. Use one fixed Qwen to compare Parlant 4, CUGA, fastWorkflow, Eclipse ADL and Dify against a plain prompt and one self-check on simulated Medicare, engineering, banking, online shopping and hotel desks. Select for stable correct outcomes, then compare Qwen and Gemini on the selected framework. Use recurring failures to decide whether to build an improved framework. Test any retained design once on previously sealed cases.

What this can and cannot give: it compares frameworks over all five desks together, for single typed messages, with handbooks of up to 12 pages. It does not name a winner for one industry, and does not prove an order among the five; their numbers stand side by side. What "better" means is fixed at [checkpoint 5](../checkpoints/5-main-test.md). The share of questions answered stands beside every number. All verdicts come from single messages; longer talks are only shown. If our own framework loses on the locked questions, the paper says so.

**Authority and limits.** Separate the approved study from stage funding. The original maximums are $20, $49 and $71. No transfer between limits. Reprice changes, including 5B and its validation, before affected work. The review-only alternative is $5. The fastWorkflow sorter requires its own exception. No model training. No Claude testing, judging or learning inputs. See [current authority](../HANDOFF.md).

## Historical design background, recorded before the 29 December approval

- 27 Dec 2026: it is a review paper, and it looks at all papers it can find, sorted by the designs people have proposed for front-desk agents. It covers more than one industry: five, with Medicare and engineering among them.
- 27 Dec 2026, late evening: it needs five frameworks, a data set, measures, an evaluation, and at the end a newer framework proposed from what we see. Two independent reviewers check each plan first.
- 28 Dec 2026, just after midnight: the five must be general and among the newest and most promising, from research or open source, not made for one kind of desk.
- **28 Dec 2026, 00:40: the plan looks good, but nothing may be launched yet.** The repository is to hold the plan, instructions, the design and the progress. This is not the yes that locks the goal.
- 28 Dec 2026, 01:06: every research repository gets the same layout, rules against drift, and a fresh agent after every checkpoint. The checkpoints must be real scientific ones, made for this paper; the ones here are a proposal.

The five industries other than the two named, and the five frameworks, were picked by Claude after a search.

## Pat's first aim (27 Dec 2026, first message; the points above come first where they differ)
A dated report for business readers on AI agents for the front desk: help centers, reception, customer support and similar desks.
It compares the agent frameworks a business could build such an agent with, and measures two things:

1. Hallucination: how often the agent tells a customer something that is not true or not in the company's own information.
2. Deterministic answers: how often it gives the same answer when the same question comes again, also when it is asked in other words.

## What the reader must know at the end
First message: "which framework to choose for which desk, what goes wrong and how often, what it costs, and when a person must take over". Proposed now: which of the five frameworks beat a plain prompt on false answers, and how steady each is, what goes wrong and how often, what it costs, when a person must take over; no verdict for a single industry. Every number carries its date.

## Audience
Business: a manager deciding whether to pay for this, and the person who must build and run the desk. Low novelty is no fault. Method and numbers must be sound.

## What the plan must settle
- A written rule for which frameworks are in, the full list the rule gives, the few tested in depth, and whether ready-made help desk products belong in.
- Framework or model: same model, same company information, same instructions in every framework; then change the model as a second step. Always a baseline with no framework: one plain prompt with the same information.
- Phone, chat or both, and which kind of business. One to start with.
- The test: a made-up company (rule book, prices, opening hours), questions with known right answers, questions it cannot answer and must pass on, trick questions, the same question in several wordings. Answers fixed before any run.
- How a hallucination is decided. A person or a program checks a sample of whatever an AI judge decides; the report shows how often they agree.
- Specific tests with specific targets. Pat's rough start: invented facts in at most 2% of 200 answerable questions; the same facts in at least 95% of repeats (50 questions, 5 wordings, 4 tries); at least 95% of 50 unanswerable ones passed to a person; four frameworks and a plain prompt, one model.
- The uncertainty beside every rate.
- Published numbers and own numbers in separate tables, each with source, version and date. No ranking across different tests.
- What would show that the framework hardly matters. That is a valid result.
- Form and length of the report, and how to rerun it cheaply.

## Limits
- Made-up or openly licensed company information only. Nothing from Pat's employer or its clients. No real company's help desk, no real customers.
- A vendor's claim is not a finding. Say who sells what.
- The candidate families are Qwen and Gemini. Claude remains deferred. The study does not use Claude for tests or judgments.
- No model training. The small sorter inside fastWorkflow is the one exception asked for; see "Money and yeses" above.
- Rented computers: Pat has one limit for all projects together. Name this project's share, smallest useful amount first, at the day's prices, and paid API costs apart. Machines are shut down when a job ends.
- Pat has little time and a small budget.
- Never move a threshold. Report failures.

## Needs Pat's yes each time
Renting or spending beyond the approved limit; publishing or making anything public; contacting or recruiting people; pushing to main or pull requests in existing repositories; accepting terms, accounts, logins; deleting what cannot be made again.

# Goal (DRAFT: not approved, not locked)

Written 27 and 28 December 2026 from Pat's messages. Pat locks it by saying yes in their own words to the goal, the checkpoints and the five frameworks. Then the date goes here, the fingerprint goes into [locked.txt](locked.txt), and only Pat changes it: a change is a new file, `goal-v2.md`, and this one stays.

**Open question to Pat:** is fastWorkflow instead of GEPA fine? See [decisions](../log/decisions.md).

## The goal in three sentences (proposed by Claude, for Pat to approve)
Write a review paper for business readers on AI agents for the front desk that covers all papers we can find, and says what has been measured about false answers, about the same answer again (also when the question is reworded) and about passing to a person. Test whether five general open frameworks (Parlant 4, CUGA, fastWorkflow, Eclipse ADL, and Dify as the yardstick, the most used builder) beat one plain prompt, with the same AI model, on made-up desks for Medicare, engineering, banking, online shopping and hotels. From what we see, propose a framework of our own, and test it once on questions that were locked away before.

What this can and cannot give: it compares frameworks over all five desks together, for single typed messages, with handbooks of up to 12 pages. It does not name a winner for one industry, and does not prove an order among the five; their numbers stand side by side. What "better" means is fixed at [checkpoint 5](../checkpoints/5-main-test.md). The share of questions answered stands beside every number. All verdicts come from single messages; longer talks are only shown. If our own framework loses on the locked questions, the paper says so.

**Money and yeses (proposed):** at most $140, in three steps that each need their own yes: $20, $49, $71. The first yes covers this goal, the full review and checkpoints 1 to 4. It also covers that a small sorter inside fastWorkflow learns from sentences written by Qwen (no AI model is trained, nothing by Claude goes in). "Review only" is possible: no test, at most $5. Version 9, which Pat said looks good, had $145 in two steps.

## How Pat shaped it (summary; the exact words are kept in Pat's private data set)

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
- The work is done by Claude. If Claude is tested or used as judge, say so and add a judge from another maker.
- No model training. The small sorter inside fastWorkflow is the one exception asked for; see "Money and yeses" above.
- Rented computers: Pat has one limit for all projects together. Name this project's share, smallest useful amount first, at the day's prices, and paid API costs apart. Machines are shut down when a job ends.
- Pat has little time and a small budget.
- Never move a threshold. Report failures.

## Needs Pat's yes each time
Renting or spending beyond the approved limit; publishing or making anything public; contacting or recruiting people; pushing to main or pull requests in existing repositories; accepting terms, accounts, logins; deleting what cannot be made again.

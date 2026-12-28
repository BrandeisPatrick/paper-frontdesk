# Goal (DRAFT, not approved, not locked)

Written 27 Dec 2026 from Pat's first message. It becomes GOAL.md only after Pat approves it in their own words. After that only Pat changes it.

## Aim
A dated report for business readers on AI agents for the front desk: help centers, reception, customer support and similar desks.
It compares the agent frameworks a business could build such an agent with, and measures two things:

1. Hallucination: how often the agent tells a customer something that is not true or not in the company's own information.
2. Deterministic answers: how often it gives the same answer when the same question comes again, also when it is asked in other words.

## What the reader must know at the end
Which framework to choose for which desk, what goes wrong and how often, what it costs, and when a person must take over. Every number carries its date.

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
- No model training.
- Runpod: one limit for all of Pat's projects together. Name this project's share, smallest useful amount first, at the day's prices, and paid API costs apart. Machines are shut down when a job ends.
- Pat has little time and a small budget.
- Never move a threshold. Report failures.

## Needs Pat's yes each time
Renting or spending beyond the approved limit; publishing or making anything public; contacting or recruiting people; pushing to main or pull requests in existing repositories; accepting terms, accounts, logins; deleting what cannot be made again.

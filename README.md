# AI agents for the front desk: a review, a test of five open frameworks, and a new one proposed

A paper for business readers about AI agents that answer customers: service desks, reception, help desks. It asks two things:

1. How often does the agent tell a customer something that is not true or not in the company's information?
2. Does it give the same answer when the same question comes again in other words?

It has three parts: a review of all papers we can find, a test of five open frameworks beside one plain prompt, and a framework of our own.

**Where it stands:** [HANDOFF.md](HANDOFF.md). **To work on it,** as a person or an AI agent: [AGENTS.md](AGENTS.md) first.

| Folder | What it holds |
|---|---|
| [plan/](plan/) | [goal](plan/goal.md), [design](plan/design.md): data, measures, cost. `archive/` holds version 9 as it was, with the full page (`plan-v9.html`, open it in a browser: all papers, sources, objections) |
| [checkpoints/](checkpoints/README.md) | one page per scientific question: prediction, pass rule, result, decision |
| [log/](log/) | [journal](log/journal.md), [runs](log/runs.csv), [decisions](log/decisions.md). Only added to, never edited |
| [work/](work/) | [BUILD.md](work/BUILD.md), calculations (`stats/`), search and screening of papers (`review/`), later the code |
| [paper/](paper/) | `sources/`: what existing work says, with dates and what was not checked. Later the draft |

Test questions and their answers stay hidden until the test is over, so that no model can learn them.
The work is done with Claude, an AI model made by Anthropic. Claims by vendors are marked as claims.

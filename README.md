# AI agents for the front desk

A review paper for business readers, with a test of five open frameworks and a new one proposed at the end.

## Question

Do the newest general open frameworks for AI agents that answer customers (service desks, reception, help desks) beat one plain prompt?

1. How often does the agent tell a customer something that is not true or not in the company's information?
2. Does it give the same answer when the same question comes again in other words?

## Status

**Plan only.** Nothing was run and nothing was spent. The goal and the checkpoints wait for Pat's review. Where we are, and what comes next: [HANDOFF.md](HANDOFF.md).

## Plan in short

1. Review all papers we can find: 1,905 are kept so far ([map](paper/32-map-of-papers.md), [list](paper/33-papers-kept.md)).
2. Test Parlant 4, CUGA, fastWorkflow, Eclipse ADL and Dify ([why these five](paper/31-why-these-five.md)) against one plain prompt, on made-up desks: same model, same handbook, same questions.
3. Find out what causes the mistakes that remain, and build our own framework from that.
4. Test it once, on questions nobody has seen.

The goal: [plan/GOAL.md](plan/GOAL.md). Data, measures and cost: [plan/DESIGN.md](plan/DESIGN.md).

## Checkpoints

Nine, one page per scientific question, each with a prediction, a pass rule and a decision: [checkpoints/](checkpoints/README.md).

## How to continue

As a person or an AI agent: read [AGENTS.md](AGENTS.md), then [HANDOFF.md](HANDOFF.md), the [goal](plan/GOAL.md) and the page of the current checkpoint.

## Layout

| Place | What it holds |
|---|---|
| [AGENTS.md](AGENTS.md) | rules for every agent, with the rules against drift |
| [HANDOFF.md](HANDOFF.md) | where we are, what comes next, traps, access |
| [plan/](plan/) | `GOAL.md`, `DESIGN.md`, `locked.txt` (fingerprints of locked pages) |
| [checkpoints/](checkpoints/README.md) | one page each |
| [log/](log/) | [journal](log/journal.md), [runs](log/runs.md), [decisions](log/decisions.md). Only added to, never edited |
| [work/](work/) | [BUILD.md](work/BUILD.md) (how to build the test), [DATA.md](work/DATA.md) (every data file, where it is), [DATA-CARD.md](work/DATA-CARD.md) (what the hand-over data set holds and lacks), calculations (`stats/`), search and screening of papers (`review/`), later the code |
| [paper/](paper/) | notes on what existing work says, with dates and what was not checked. Later the draft |
| [.claude/skills/research/](.claude/skills/research/SKILL.md) | the research skill that this project follows |

Test questions and their answers stay hidden until the test is over, so that no model can learn them.
The work is done with Claude, an AI model made by Anthropic. Claims by vendors are marked as claims.

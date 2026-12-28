# Checkpoints

**All nine are PROPOSED. Pat said yes during the night, but wants to review that again, so nothing is locked.** Each settles one scientific question and ends in a decision: go on, change or stop. The pass rules are locked at Pat's yes, together with the goal ([how](../AGENTS.md#how-one-checkpoint-runs)). Words used: "plain prompt" is one prompt with the whole handbook and the same tools, no framework; "false" is a false answer to a customer.

| | Question | Pat | State |
|---|---|---|---|
| | *Pat: a yes to goal and pages locks them; another yes starts the first step* | **decides** | **waiting** |
| [1](1-field.md) | What does the field already know, and did we find it? | checks numbers | not started |
| [2](2-scoring.md) | Can we trust our own scoring? | reads answers | not started |
| [3](3-problem.md) | Is there anything to fix? | | not started |
| [4](4-frameworks.md) | Does each framework really do its special thing? | **decides:** main test | not started |
| [5](5-main-test.md) | Who says fewer false things, and is it the framework or just a second look? | reads answers | not started |
| [6](6-causes.md) | What causes the mistakes that remain, and could a part stop them? | **decides:** own framework, locked questions | not started |
| [7](7-own-framework.md) | Does each part of our own framework do what we said? | | not started |
| [8](8-new-ground.md) | Does it hold somewhere new? | reads answers | not started |
| [9](9-release.md) | Does the evidence carry every claim? | **decides:** the text may go out | not started |

Pat is also asked when a page says "stop".

```mermaid
flowchart LR
  P0{{Pat}} --> C1[1 Field] & C2[2 Scoring]
  C2 --> C3[3 Problem] --> C4[4 Frameworks] --> P1{{Pat}} --> C5[5 Main test]
  C1 --> C5
  C5 --> C6[6 Causes] --> P2{{Pat}} --> C7[7 Own framework] --> C8[8 New ground] --> C9[9 Release] --> P3{{Pat}}
```

The chances behind the pass rules: `work/stats/checkpoints_chance.py`. Two independent critics, a manager and a lab lead, read the first draft; both asked for fixes, and those are in. What they changed is in the [journal](../log/journal.md).

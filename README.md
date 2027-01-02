# AI agents for the front desk

Do five general-purpose frameworks help a service desk give fewer false answers than one plain prompt? Does the answer stay consistent when a customer asks again in other words? This review and comparison is for people who pay for and operate a help desk.

**Phase 1 ended early on 1 January 2027.** [Reviewed calibration result](work/calibration/RESULT-02.md) · [Current handoff](HANDOFF.md) · [Business plan](plan/PHASES-20261230.md). The revised panel caught 199 of 200 planted errors but wrongly flagged 10 of 400 correct answers. The maximum was four. Even changing both disputed votes could leave no fewer than eight. The third judge passed its own check. Both had to pass. The second miss under the [limited amendment](plan/ELIGIBILITY-20270101.md) stops this study. No service framework was compared. Phase 2 did not start.

The [first miss](work/calibration/RESULT-01.md), [original format failure](work/calibration/HOLD-02.md) and [public arithmetic check](work/calibration/check_aggregate_02.py) are preserved. [Earlier working paper](https://github.com/BrandeisPatrick/manuscripts/blob/223c0ed963fd34e59be406bd5985c2423a7f220c/frontdesk/paper.pdf) predates the amendment. Its unscored status describes December only. The [initial literature screen](work/review/CP1-supplement.md) and [local instrumentation](work/tracecheck/RESULT.md) cannot answer which framework to buy.

**Separate methods work.** The [verification proposal](work/review/verification-design.md) distinguishes what a service actually did from what the customer was told. The [local check](work/verification/RESULT.md) matched 1,521 symbolic expectations in three separate components. It cannot qualify a scorer, reopen the study or select a product.

## Where to start

1. Read the [rules](AGENTS.md), [current handoff](HANDOFF.md), [goal](plan/GOAL.md) and [first checkpoint](checkpoints/1-field.md).
2. Use the [checkpoint and experiment index](checkpoints/README.md) for the order, controls, sample sizes, exact rules, outputs and spending limits.
3. Check [pending decisions](plan/PENDING.md) before interpreting a gap in the plan. The locked edition governs wherever it resolves an earlier suggestion.

## What the study would do

- Review the evidence. The [data card](work/DATA-CARD.md) reconciles the [original list](paper/33-papers-kept.md) with the deduplicated papers. Full-text checks are still due.
- Give [five frameworks](paper/31-why-these-five.md), a plain prompt and the prompt with one extra check the same model, tools and made-up desks. Compare false answers, consistency and handovers alongside cost.
- Investigate the remaining mistakes. If the evidence and owner support a new design, test its parts, then check it once on unseen companies. Report a loss too.

The [design](plan/DESIGN.md) covers single typed messages pooled across five industries. It cannot rank frameworks by industry or estimate error rates on a live desk.

## Layout

| Place | What it holds |
|---|---|
| [AGENTS.md](AGENTS.md) | rules for every agent, with the rules against drift |
| [HANDOFF.md](HANDOFF.md) | where we are, what comes next, traps, access |
| [plan/](plan/) | [goal](plan/GOAL.md), [design](plan/DESIGN.md), [pending decisions](plan/PENDING.md) and [lock list](plan/locked.txt) |
| [checkpoints/](checkpoints/README.md) | experiment index and nine source pages |
| [log/](log/) | [journal](log/journal.md), [runs](log/runs.md), [decisions](log/decisions.md). Only added to, never edited |
| [work/](work/) | [BUILD.md](work/BUILD.md) (how to build the test), [DATA.md](work/DATA.md) (every data file, where it is), [DATA-CARD.md](work/DATA-CARD.md) (what the hand-over data set holds and lacks), calculations (`stats/`), search and screening of papers (`review/`), later the code |
| [paper/](paper/) | dated source notes and evidence gaps. The manuscript stays private until release approval |
| [.claude/skills/research/](.claude/skills/research/SKILL.md) | the research skill that this project follows |

Test material stays private pending explicit release approval. The original planning work used Claude. Keep vendor claims separate from measured results.

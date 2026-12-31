# AI agents for the front desk

Do five general-purpose frameworks help a service desk give fewer false answers than one plain prompt? Does the answer stay consistent when a customer asks again in other words? This review and comparison is for people who pay for and operate a help desk.

**Phases 1 and 2 approved on 30 December 2026 for internal business use.** Start at the [current handoff](HANDOFF.md), [business addendum](plan/PHASES-20261230.md) and [evidence so far](work/review/CP1-supplement.md). Phase 2 depends on Phase 1 and the financial gates. No Phase 3 execution. The owner separately requested the [reviewed Frontdesk working paper](https://github.com/BrandeisPatrick/manuscripts/blob/223c0ed963fd34e59be406bd5985c2423a7f220c/frontdesk/paper.pdf) on a draft branch. [Source and reproduction](https://github.com/BrandeisPatrick/manuscripts/tree/223c0ed963fd34e59be406bd5985c2423a7f220c/frontdesk). The service comparison remains open.

[Anthropic is authorized for calibration only](plan/CALIBRATION-20261230.md). [All three Claude models passed a live format check](work/calibration/README.md). The owner [funded the calibration](plan/BUDGET-20261230.md) and [authorized 2(a) first](plan/ORDER-20261230.md). [Qwen preparation](work/practice/README.md) is complete for offline checks. Live practice is blocked on inference access. [First calibration result](work/calibration/RESULT-01.md) · The majority detected 178/200 planted errors and wrongly flagged 93/400 correct answers. The third judge alone scored 200/200 and 0/400. Both must qualify. [The sole repair is on hold](work/calibration/HOLD-02.md) because two required evidence fields were blank. No second score. No service framework has been evaluated. [Execution and recovery](work/calibration/ATTEMPT-01.md) · [Local instrumentation](work/tracecheck/RESULT.md) · [Cost and access](work/calibration/README.md).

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

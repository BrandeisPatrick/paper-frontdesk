# Handoff

Rewritten at every handover. Last: 28 December 2026, 15:57 New York time.

## Where we are

**Before checkpoint 1. Plan only: launch nothing, spend nothing.** Pat liked version 9 of the plan and said not to start yet. Since then the plan was turned into nine checkpoints; Pat said yes to the goal, the checkpoints and fastWorkflow during the night, then (01:24) wanted to look at these decisions again the next day. **So every yes is provisional and nothing is locked.**

Proof: [checkpoints](checkpoints/README.md), [decisions](log/decisions.md) (the lines marked "open"), [runs](log/runs.md) (empty: nothing was ever run). Money spent: $0.

## Do this next

Wait until Pat has looked at the decisions again. Then these need a clear answer:
1. Do the goal, the five frameworks (with fastWorkflow in place of GEPA) and the nine checkpoints stand, with the changes to version 9 marked "open" in [decisions](log/decisions.md)?
2. May it start? It needs its own yes (first step, see the money line in the [goal](plan/GOAL.md)).

If Pat only says "yes, start", ask about 1. After a no or a change: correct the pages, write it into the decisions, ask again. Only when both are a yes:
1. Add a line per answer to `log/decisions.md`.
2. Replace "DRAFT" and "PROPOSED" by the date of the yes in `plan/GOAL.md`, `plan/DESIGN.md` and the nine checkpoint pages. Update the first line and the table of `checkpoints/README.md`. Lock the eleven pages (not that README) with `python3 work/check_locks.py lock ...` and push.
3. Begin with the first line of [checkpoint 1](checkpoints/1-field.md). If it finds no paper that already answers our question, a second agent starts [checkpoint 2](checkpoints/2-scoring.md) beside it.

## You may do now

Read, search the web, check facts and links, correct errors, improve these files. Check that the versions named in [BUILD](work/BUILD.md) are still current.

## Do not do before Pat's yes

- Install or run a framework, call a model or a judge, write test questions, start the full reading of the papers or the draft.
- Rent a machine, use a paid service, open an account, accept terms, contact people.
- Anything on the list "Needs Pat's yes each time" in the [goal](plan/GOAL.md).

## Traps

- **fastWorkflow** learns while it is used and stores answers unless told not to; it reads only a bare "yes" as a yes. Settings in BUILD.
- **Eclipse ADL**'s server speaks only the Azure way and needs Java 24. Try it first.
- **Dify** blocks private addresses by default. **CUGA** runs code that the model writes.
- The machine here has 4 cores, 15 GB memory and little free disk: one framework at a time.
- The saved Runpod key was refused on 27 and 28 December (error 401).
- The search caught 56 of 64 known papers (62 when the journal first says so; two were added later). Do not check it again with the same 64: they gave us search words.
- One study that may come close (10.1109/prai67447.2025.11412852) is behind a paywall. Chinese journal databases were not searched.

## Still running

Nothing. No rented machine, no job, no cost.

## Access needed, after the yes

Names only; Pat adds them in the environment settings, never in chat:
- the Runpod key, saved again;
- `OPENROUTER_API_KEY` for the AI judges;
- Pat's Hugging Face access, for the private data set `front-desk-agents-private` (raw data, private log, critics' reports).

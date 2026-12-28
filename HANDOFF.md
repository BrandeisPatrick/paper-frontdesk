# Handoff

Rewritten at every handover. Last: 28 December 2026, 01:25 New York time.

## Where we are

**Before checkpoint 1. Plan only: launch nothing, spend nothing.** Pat liked version 9 of the plan and said not to start yet. Since then the plan was turned into nine checkpoints; Pat has not seen or approved them.

Proof: [checkpoints](checkpoints/README.md), [decisions](log/decisions.md) (the lines marked "open"), [runs](log/runs.csv) (empty: nothing was ever run). Money spent: $0.

## Do this next

Wait for Pat's answer to three questions:
1. Are these nine checkpoints right?
2. Is fastWorkflow instead of GEPA fine?
3. May it start (first step, see the money line in the [goal](plan/goal.md))?

Only after a yes to 3: write the date into `plan/goal.md`, lock it, `plan/design.md` and `checkpoints/1-field.md`, push, and begin with the first line of [checkpoint 1](checkpoints/1-field.md).

## You may do now

Read, search the web, check facts and links, correct errors, improve these files. Check that the versions named in [BUILD](work/BUILD.md) are still current.

## Do not do before Pat's yes

- Install or run a framework, call a model or a judge, write test questions, start the full reading of the papers or the draft.
- Rent a machine, use a paid service, open an account, accept terms, contact people.
- Anything on the list "Needs Pat's yes each time" in the [goal](plan/goal.md).

## Traps

- **fastWorkflow** learns while it is used and stores answers unless told not to; it reads only a bare "yes" as a yes. Settings in BUILD.
- **Eclipse ADL**'s server speaks only the Azure way and needs Java 24. Try it first.
- **Dify** blocks private addresses by default. **CUGA** runs code that the model writes.
- The machine here has 4 cores, 15 GB memory and little free disk: one framework at a time.
- The saved Runpod key was refused on 27 December (error 401).
- The search caught 56 of 64 known papers. Do not check it again with the same 64: they gave us search words.
- One study that may come close (10.1109/prai67447.2025.11412852) is behind a paywall. Chinese journal databases were not searched.

## Still running

Nothing. No rented machine, no job, no cost.

## Access needed, after the yes

Names only; Pat adds them in the environment settings, never in chat:
- the Runpod key, saved again;
- `OPENROUTER_API_KEY` for the AI judges;
- Pat's Hugging Face access, for the private data set `front-desk-agents-private` (raw data, private log, critics' reports).

# Handoff

Rewritten at every handover. Last: 28 December 2026, 18:04 New York time.

## Where we are

**Before checkpoint 1. Plan only: launch nothing, spend nothing.** The plan, the design and nine checkpoints are written. Two independent critics read the checkpoints in three rounds; no critical point is open, but the last three fixes for one of them were not read again. The search for papers is done but for one last round. Nothing was installed, run, rented or paid for: $0 spent.

In the night to 28 December Pat said yes to the goal, the checkpoints and fastWorkflow, without a start, and then (01:24) wanted to look at these decisions again. **So every yes is provisional and nothing is locked.** Pat reviews now, with a new agent.

**Take the data from one place:** the hand-over data set, seven clean tables with source, licence and allowed use in every row (see [data files](work/DATA.md)). It lies in Pat's private Hugging Face data set; the [data card](work/DATA-CARD.md) says what is in it and what is missing.

Proof: [checkpoints](checkpoints/README.md), [decisions](log/decisions.md), [runs](log/runs.md) (empty), [data files](work/DATA.md).

## Open decisions, for Pat

| | Question | Advice of the last agent | What happens |
|---|---|---|---|
| 1 | Do the goal, the five frameworks and the nine checkpoints stand? The changes since version 9 are the lines marked "open" in [decisions](log/decisions.md) | Yes, as they are. The biggest gain: checkpoint 3 shows for about $6 to $9 whether a plain prompt makes enough mistakes to compare anything | Yes: steps 3 and 4 below. A change: correct the pages, add a line to the decisions, ask again |
| 2 | May it start? The first step is checkpoints 1 to 4, at most $20 | Yes, once 1 is settled and the two keys below are there | Yes: step 5 below. No: wait |

A few points are not for a public page. They stand in `private/HANDOFF-PRIVATE.md` in Pat's private data set (see Access). Read it before you talk to Pat. If you cannot open it, ask Pat for access.

## First next step

1. Say back to Pat in a few lines: goal, state, next step, limits.
2. Go through question 1 with Pat, best along the [table of checkpoints](checkpoints/README.md). If Pat only says "yes, start", ask about 1 first.

**After a yes to question 1** (this starts nothing):

3. Add a line to `log/decisions.md`.
4. In `plan/GOAL.md`, `plan/DESIGN.md` and the nine checkpoint pages, replace every "DRAFT", "PROPOSED", "not approved", "not locked", "(proposed)" and "proposed by Claude, for Pat to approve" by "Approved by Pat on" and the date. Read the top of each page once more: what stands there stays forever. Update the first line and the table of `checkpoints/README.md` and the status in `README.md`. Lock the eleven pages (not that README) with `python3 work/check_locks.py lock ...` and push.

**After a yes to question 2:**

5. Add a line to `log/decisions.md`. Begin with the first line of [checkpoint 1](checkpoints/1-field.md). If it finds no paper that already answers our question, a second agent starts [checkpoint 2](checkpoints/2-scoring.md) beside it.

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
- The machine used so far had 4 cores, 15 GB memory and little free disk: one framework at a time.
- The search caught 56 of 64 known papers (62 when the journal first says so; two were added later). Do not check it again with the same 64: they gave us search words.
- One study that may come close (10.1109/prai67447.2025.11412852) is behind a paywall. Chinese journal databases were not searched.
- The first $20 has room for a harder mix at checkpoint 3 or for a repair at 2, not for both. At the limit: stop and ask.

## Still running

Nothing. No rented machine, no job, no scheduled task, no cost.

## Access

Names only; Pat adds keys in the environment settings, never in chat:

- **works:** GitHub (this repository, branch `main`), Pat's Hugging Face account for the private data set `BrandeisPatrick/front-desk-agents-private`. Load a table with `load_dataset("BrandeisPatrick/front-desk-agents-private", "papers", split="train")`;
- **missing, needed only after the yes:** the Runpod key, saved again (the saved one was refused on 27 and 28 December, error 401), and `OPENROUTER_API_KEY` for the AI judges.

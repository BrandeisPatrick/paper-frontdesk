# Progress

**Last update: 28 December 2026, 1 AM New York time. State: plan only, not launched.**

On 28 December Pat said that the plan looks good and that nothing may be launched yet. The goal is not locked. The first stage, the full reading of the papers and the test wait for Pat's yes.

Pat read a summary in which the fourth framework was still GEPA. It has since been replaced by fastWorkflow (see decisions, 28 December). Pat has been told, and can ask for GEPA back.

## Where each part stands

| Part | State |
|---|---|
| Goal | Draft, `GOAL-DRAFT.md`. Becomes `GOAL.md` after the first yes |
| Plan | Version 9. Two independent critics (a manager, a help desk builder) read it in three rounds. Both say that nothing critical is left in the plan. Their last corrections to the documents in this repository are made, but not read again by them |
| Paper search | Five searches done: 21,579 found, 5,412 read as abstracts, 1,905 kept, 1,469 with a measured result |
| Completeness of the search | 56 of 64 known papers caught, 88%. The line is 90%, so one more search is due |
| Full reading of the papers | Not started. Only the papers named in the plan were read closely |
| Choice of the five frameworks | Done, by reading papers and code. None was installed or run |
| Test questions and handbooks | Not written |
| Gate, tool server, runner, scorer | Designed in `DESIGN.md`, not built |
| Own framework | Not designed, on purpose. The rules for it are fixed |
| Paper | Not started |
| Money spent | $0 |

## Next steps, once Pat says yes

1. Turn `GOAL-DRAFT.md` into `GOAL.md` with the date of the yes.
2. Two keys are needed in the environment settings, never in chat: the Runpod key has to be saved again (it was refused on 27 December), and `OPENROUTER_API_KEY` for the paid AI judges.
3. One more paper search with the names of platforms (Dify, Coze, n8n, Botpress, Chatwoot, RAGFlow and others) and the words of the two papers that were missed. Then work out completeness again.
4. First 30 papers in full, to test the sorting rules. Then the order in `DESIGN.md`, section 8.
5. First stage of the test, in the order of `DESIGN.md`, section 6. Try Eclipse ADL first.
6. Two fresh critics check the first results. Then ask Pat for the second yes.

Useful without any yes: check that the versions named in `DESIGN.md` are still current, and that nothing newer closes the gap described in the plan.

## Decisions so far

| Date (New York) | Decision | Why |
|---|---|---|
| 27 Dec | The paper is a review, and it checks all papers it can find | Pat |
| 27 Dec | Five industries: Medicare, engineering, bank, web shop, hotel | Pat asked for five and named the first two; the others were our choice |
| 27 Dec | A test of five frameworks, a data set, measures, and an own framework at the end | Pat |
| 28 Dec | The five are general, new and promising, not made for one kind of desk | Pat. The five of version 8 were mostly research projects for one kind of desk |
| 28 Dec | Each desk also gets customer records and requests | Most new frameworks are built to guard actions; questions alone would never use that part |
| 28 Dec | fastWorkflow instead of GEPA | GEPA improves a prompt; one cannot run a desk on it. fastWorkflow is a framework with a conference paper on customer service tasks |
| 28 Dec | Stop line after the plain prompt: about 2.5 false answers in 100, not 4 | The old line was wrong; `stats/five_stop.py` |
| 28 Dec | Locked questions with four ways instead of seven, second model asks once | Saves $15 without changing a verdict |

## Known weak spots

- Whether Eclipse ADL and fastWorkflow run with our model is read from code, not tried.
- Speeds, calls per answer and length of texts in the cost sheet are assumptions.
- Small differences between a framework and the plain prompt will often end in "cannot tell".
- Claude writes both the open and the locked desks, so they may be alike in style. The public questions are the outside check.
- One study that may come close (10.1109/prai67447.2025.11412852) is behind a paywall. Chinese journal databases were not searched.

## Where the rest is kept

Pat's private Hugging Face data set `front-desk-agents-private` holds the daily log, the critics' reports, and in the folder `work/` the scripts and tables that produce `plan/index.html` and `review/`. An agent needs Pat's Hugging Face access for it.

# The plan, version 9 (28 December 2026)

The short form. The full one, with sources, all papers and every objection, is `plan/index.html`.

| | |
|---|---|
| **Question** | Do the newest general open frameworks for front-desk AI agents tell customers fewer false things than one plain prompt, and give the same answer when a question comes again in other words? Can we propose a better one? For typed messages and handbooks of up to 12 pages |
| **What we do** | 1. Review all papers we can find. 2. Test five frameworks. 3. Propose our own from what we see. 4. Test it once on locked questions |
| **Data** | Review: 1,905 papers kept of 21,579 found, 1,469 with a measured result. Test: 640 open questions on five made-up desks (Medicare, engineering, bank, web shop, hotel), 640 locked ones on five other desks, 145 public ones |
| **Methods** | Same AI model, handbook, customer records and questions for all. Right answers fixed first. A program, two AI judges and Pat check |
| **Budget** | First stage at most $20. Everything at most $145 ($100 rented computers, $45 paid AI). Pat's time: about 7 hours |
| **Target** | False facts in at most 2% of answers; same facts in 95% of reworded questions; 95% of questions for a person reach one, at most 5% needlessly; right and complete 90% |
| **Reviewers** | Two independent critics per version. State: see PROGRESS.md |
| **Pat's decision** | Open. Nothing starts before it |

## The five frameworks

All are general, open and can be run by oneself. **None is proven for a front desk.**

| Framework | How it works | Why promising | What is not proven |
|---|---|---|---|
| **Parlant 4** (Emcie, Nov 2026) | Picks the rules that fit each message; a second look can stop a bad reply | Made for customer service; checks replies before sending | No published result for that check |
| **CUGA** (IBM Research, last update Dec 2026) | Short written policies at five gates | With policies, solved tasks rose from 75 to 100% of 27, and from 49 to 82% of 26 | Small tests by IBM, policies written on the same tasks |
| **fastWorkflow** (Radiant Logic, paper May 2026, version 5 Dec 2026) | Fixed program checks around a small model; asks back when a detail is missing | 83% of web shop and 78% of airline tasks solved with a small open model | By the maker; right three times in a row in only 53 and 52%. With an older, smaller relative of our model only 43 and 54%. Needs a programmer |
| **Eclipse ADL** (started by Deutsche Telekom, early version) | One card per case; the agent picks one or says "no answer" | Made for customer service by a company with millions of service calls | No measured result found; the likeliest to fail to run |
| **Dify** (LangGenius, Dec 2026) | The usual click-together builder, closest open match to Kore.ai | The most used; its numbers stand beside the others, without a verdict | Can answer freely when it finds nothing |

Beside them run **one plain prompt** with the whole handbook and the same tools, and **a faulty agent** with 20 wrong facts that must score worse.

**Why not others:** the rule and the full list are in `plan/index.html`, section "The five frameworks". In short: general, open, new since July 2025, a reason to expect more, a different way of working, and one place for the most used builder.

## When is a framework "better"?

All four must hold against the plain prompt:

1. fewer false answers on all 640 questions, statistically proven (the calculation is fixed in DESIGN.md, section 5);
2. at most 3 points worse on needless calls for a person or questions back;
3. at most 3 points worse on right and complete answers;
4. at most 3 points worse on needed hand-overs.

Three other labels:

- **Fewer false answers, but at a price:** point 1 is proven, but one of the others is missed; we name it.
- **Not much better:** the range of doubt rules out that it halves the false answers.
- **Cannot tell:** everything else.

## What the test cannot show

A winner for one industry, an order among the five, phone calls, long handbooks, or long talks (these are only shown). If all are rarely wrong, the answer may be "cannot tell". That is a valid result.

## Cost

| Stage | At most (rented + paid AI) | Needs |
|---|---|---|
| First stage: do the five run, does the test work? | $11 + $9 | first yes |
| Open questions, short talks | $37 + $12 | second yes |
| Own framework: tuning, parts switched off | $15 + $11 | second yes |
| Locked questions, four ways | $20 + $6 | second yes |
| Second AI model, each question once | $14 + $5 | second yes |
| Public questions | $3 + $2 | second yes |
| **All** | **$100 + $45 = $145**, about $120 expected | |

Worked out in `stats/five_cost.py`. Speeds and calls per answer are assumptions; the first stage measures them.

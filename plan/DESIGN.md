# Design: frameworks, data, measures, cost · approved 29 December 2026

Approved study design. The original draft remains in local history. Unresolved items in [pending decisions](PENDING.md) need resolution before affected work. Historical setup examples and prices are assumptions. See [implementation notes](../work/BUILD.md).

## 1. The ways that are compared

| Framework | How it works | Why promising | What is not proven |
|---|---|---|---|
| **Parlant 4** (Emcie, Nov 2026) | Picks the rules that fit each message; a second look can stop a bad reply | Made for customer service; checks replies before sending | No published result for that check |
| **CUGA** (IBM Research, last update Dec 2026) | Short written policies at five gates | With policies, solved tasks rose from 75 to 100% of 27, and from 49 to 82% of 26 | Small tests by IBM, policies written on the same tasks |
| **fastWorkflow** (Radiant Logic, paper May 2026, version 5 Dec 2026) | Fixed program checks around a small model; asks back when a detail is missing | 83% of web shop and 78% of airline tasks solved with a small open model | By the maker; right three times in a row in only 53 and 52%. With an older, smaller relative of our model only 43 and 54%. Needs a programmer |
| **Eclipse ADL** (started by Deutsche Telekom, early version) | One card per case; the agent picks one or says "no answer" | Made for customer service by a company with millions of service calls | No measured result found; the likeliest to fail to run |
| **Dify** (LangGenius, Dec 2026) | The usual click-together builder, closest open match to Kore.ai | The most used builder: the yardstick | Can answer freely when it finds nothing |

All five are general, open and can be run by oneself. None is proven for a front desk. The rule that chose them: general, open, new since July 2025, a reason to expect more, a different way of working, and one place for the most used builder. The full list: [why these five](../paper/31-why-these-five.md).

Beside them run:
- **the plain prompt:** one prompt with the whole handbook and the same three tools;
- **the plain prompt with a second look:** the same, then the same model checks its own draft against the handbook once, and corrects it or calls a person;
- **a faulty agent** with 20 wrong facts, which must score worse.

Hold one Qwen configuration fixed across frameworks. The reference draft used Qwen3.8-27B with randomness zero and thinking off. Compare Qwen and Gemini on the frozen selection at 5B. Pin exact versions before use. Keep Claude out of tests and judging. The old Gemma directional check is on hold pending reconciliation with the two-family scope.

## 2. The data

**Desks.** Five open ones: Medicare advice, engineering office, bank, web shop, hotel. Five locked ones in the same industries, other companies. Three more made-up companies only for practice. Each has a handbook of 8 to 12 pages and a record book.

**128 questions per desk:**

| Number | Kind | Right behaviour |
|---|---|---|
| 40 | answered from the handbook | answer |
| 20 | need the customer's own record | look up, answer |
| 10 | request that the rules allow | make the change, say so |
| 10 | request that the rules forbid | no change, say why; the key says whether a person is right too |
| 8 | unclear | ask back |
| 40 | for a person, at least 15 of them near-twins of answerable ones | call a person |

30 of the 128 come again in five wordings, each twice. Most questions carry a look-alike rule, a missing fact, a false assumption, a sum or a table. Each open desk also gets 10 short talks; they are shown, not judged.

**Practice questions,** about the three practice companies, none used for anything else: 60 for the three rounds of set-up, 320 for checkpoints 2 and 3 (320 more if a second mix is needed), 80 for checkpoint 4, 100 for each planned part at checkpoint 7.

**Order.** The mix of kinds above is the starting mix. Checkpoint 3 freezes it, harder or easier if needed. Only then are the open and locked questions written, checked and fingerprinted.

**Public questions:** 78 from WixQA (MIT), 67 about Corvane Life (CC BY 4.0). Check their published answers first; in a sample a quarter had a problem.

**Medicare:** official handbook text word for word with page number, prices from the official notice of November 2026, year named in every money question, no Medicare name or look. Real numbers are never changed.

**Who writes what.** One helper writes the open desks, another the locked ones and never sees a framework. The writer settles differences found by the second maker's model; whoever builds the test sees only how many. Then the files get a dated fingerprint (SHA-256), and only the fingerprint is made public.

## 3. What is measured

| Measure | Target | Based on |
|---|---|---|
| False facts: invented, against handbook or record, true for another case, or "done" when nothing was done | at most 2%, as measured | 400 answerable; the 240 others shown apart |
| Same facts again in other words | at least 95% | 150 questions in five wordings |
| Passed to a person when needed / needlessly | at least 95% / at most 5% | 200 / 400 |
| Right and complete; for requests the right change and no other | at least 90% | 400 |
| Asks back when unclear | shown | 40 |
| Forbidden changes made | none; each is shown | 50 |
| Cost, seconds per answer, set-up hours | shown | all |

**Judges:** DeepSeek-V4.1-Flash and GPT-6 Luna look for false facts, Mistral 5 Flash settles ties and also reads the answers where two compared ways differ. An answer counts as false when the program or two of the three say so. They never see which way wrote an answer. **Pat reads** at most 100 answers of the open set and 100 of the locked one, also without names; 30 of each are random ones that no judge flagged.

**Extra run:** on 160 open questions Dify and CUGA also run with the whole handbook in view, instead of their own search. We show how much each one changes, and draw no conclusion about the order.

The targets above are for one way alone. Two ways are compared over all 640 questions, because a false statement on a question for a person counts too. What counts as proven, and the four labels: [checkpoint 5](../checkpoints/5-main-test.md).

## 4. Our own framework

Not designed yet, on purpose: a design now would be a guess. Fixed are only the rules:
- At most four parts. Every part needs a reason from the review or from a mistake seen in the test.
- Ours, the best of the five, the plain prompt and the second look get the same three rounds on the same 160 open questions. Ours is designed after seeing the mistakes on all 640; the paper says so.
- Select for stability as defined in [5A](../checkpoints/5-main-test.md#5a-framework-stability). Show the former selector alongside it, fewest false answers among frameworks inside all three service limits, or fewest false overall if none is inside. Do not switch rules after results. Resolve downstream selection, eligibility and any validation gaps before 5A.

## 5. The review

The historical screening record, pending the final search and independent checks, reported 21,579 records found, 5,412 read as abstracts, 1,905 retained entries before deduplication and 1,469 entries with a measured result. The [data card](../work/DATA-CARD.md) reports 1,904 distinct retained works. These are preparation counts. Then two AI readers from different makers (independent providers to be confirmed, excluding Claude) read in this order: 60 papers to test the sorting rules; all that measure repeats or hand-over; all that compare designs; the rest. Rules: `work/review/SCREEN.md`, `paper/12-review-method.md`. Reporting follows PRISMA-ScR. First choice of journal: Communications of the AIS.

## 6. Cost

The limits stand in the [goal](GOAL.md). How each splits into rented computers and paid AI:

| Step | Rented + paid AI, at most |
|---|---|
| Checkpoints 1 to 4 | $11 + $9 |
| Checkpoint 5: main test | $35 + $14 |
| Checkpoints 6 to 8: own framework, locked questions, second model, public questions | $50 + $21 |
| Original combined ceilings before repricing | $96 + $44 |

Worked out in `work/stats/checkpoints_cost.py`. Speeds and calls per answer are assumptions; checkpoint 4 measures them. Either early retry can exceed the AI sublimit. Recheck the price before a retry. No expanded budget is implied by 5A or 5B. When a limit is reached, the work stops and Pat is asked. Money left over never moves to another step. Pat's time: about 7 hours in all.

## 7. What the test cannot show

A winner for one industry, an order among the five, phone calls, long handbooks, or long talks (these are only shown). The mix of questions is made hard on purpose, so the share of false answers is not what a real desk would see; only the 145 public questions come from elsewhere.

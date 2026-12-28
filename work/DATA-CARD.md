# Data card: hand-over data set

For whoever takes over the review of AI agents for front desks (help centers, reception, customer support). State: 28 December 2026. **The data are private,** in Pat's Hugging Face data set `BrandeisPatrick/front-desk-agents-private`, folder `dataset/`: abstracts belong to publishers. This card is the public description. If the two cards differ, the one beside the data counts.

Start with [HANDOFF](../HANDOFF.md). It says what may be done. This page says only what the data are.

**There are no results here.** No framework was run, no question of our own was written.

## The seven tables

| Table | Rows | One row is | Use it for |
|---|---|---|---|
| `papers` | 1,904 | a paper we kept, with abstract, kind of design, industry, what it measured and its short result | the review: choose what to read in full, sort, count |
| `records` | 21,478 | any paper found, with what became of it and why | showing how papers were chosen; not reading the same ones again |
| `frameworks` | 147 | an agent framework, with licence, version and use; the five chosen ones have a `role` | the comparison |
| `outside_data` | 58 | a question set or official text made by others, with `allowed_use` | choosing test data and texts for handbooks |
| `public_questions` | 145 | a question from the two public sets in the plan | the outside check at checkpoint 8 |
| `public_documents` | 87 | a help page or section that those questions are about | the same |
| `known_papers` | 69 | a fitting paper known from elsewhere, and whether our search caught it | how the 88% was worked out. Not for testing the next search: these papers gave us search words |

```python
from datasets import load_dataset
papers = load_dataset("BrandeisPatrick/front-desk-agents-private", "papers", split="train")
```

## One format

JSON, one row per line, UTF-8. Every row has `id`, `source`, `licence` and `allowed_use`. `null` means unknown or none. Dates are `YYYY-MM-DD`, or `YYYY` when only the year is known; many journals give 1 January. `id` is the arXiv number, DOI or repository, so tables can be joined: every row of `papers` is in `records` with the outcome "kept", and `documents` in `public_questions` names rows of `public_documents`.

Columns that need a word:

- `kind`: "design, with a measured result" (1,170), "test of such agents" (299), "design, no result in the abstract" (435).
- `designs`: ways of building such an agent; the list is in [the map of papers](../paper/32-map-of-papers.md). `helps_staff_only`: it drafts for an employee.
- `result_short`: copied from the abstract by an AI reader. `result_checked` is `false` for all: **nobody has checked it against the paper.** `numbers_in_abstract`: a program found every number of it in the abstract (978 yes, 5 no, the rest has no number).
- `second_reader`: a second AI reader's decision, made for a sample only.
- `maybe_same_work_as`: two pairs that look like an early and a later version. Read both before counting them.
- `answer_check` and `known_problem` in `public_questions`: 20 published WixQA answers were compared with their article, 5 had a problem.

## How it was cleaned

- 21,579 titles became 21,478 works: the same arXiv number or DOI under two titles is now one row (`other_titles`). That makes 1,904 kept papers; the plan says 1,905, as it counts one of them twice. The 1,469 papers with a result are unchanged.
- Markup and broken letters are gone from titles and abstracts. Four customer names, web addresses or case numbers in WixQA are masked with [ ].
- `python3 dataset/check.py dataset` tests sizes, double rows, empty fields, links, dates, markup and the joins. Last run: 0 faults. 60 links of kept papers, taken at random, all opened.

## Licence and allowed use

- **Titles, dates, links:** free to share (OpenAlex, arXiv: CC0; ACL Anthology: CC BY 4.0; PubMed: free with its name). Semantic Scholar must be named; it gives its data under ODC-BY or CC BY-NC.
- **Abstracts:** belong to authors or publishers. Read and sort with them here, never publish them.
- **WixQA** is MIT, **Corvane Life** CC BY 4.0: may be shared with name and licence.
- **Decisions and short results were written by Claude.** Do not train a model on them; Anthropic's terms need permission for that.
- `outside_data` says for each set: in the plan, may be used, pattern only, ask Pat first, do not use. This is a plain reading of the licences, not legal advice.

## What is missing

1. **Our own test:** handbooks, customer records, practice questions, 640 open and 640 locked questions, right answers. They come after Pat's yes, at checkpoints 2 to 4.
2. **Any answer, verdict or result** of a framework or model.
3. **Full reading.** Only abstracts were sorted. Of the 1,904 papers, 1,158 have an open full text, 286 have none, for 460 it is not known.
4. **Some fields:** 69 papers have no abstract, 95 papers with a result have no short result, 174 records have no link, 1 paper has no date.
5. **Papers the search did not catch.** It found 56 of 64 known ones (88%, just under our line of 90%). One more search is planned at checkpoint 1.
6. **Unread titles:** 8,403 records were dropped by word rules and never read.
7. **Open disagreements:** 11 kept papers the second reader would drop, 7 dropped ones it would keep.
8. **Published answers of the public questions:** 58 of 78 in WixQA not compared with their article; all 67 of Corvane Life have no written answer, only the right section.
9. **Licences:** for 13 frameworks not read.
10. **Published numbers on false answers** stand as text in the notes [13](../paper/13-industries-care-money-state.md), [14](../paper/14-industries-technical.md) and [15](../paper/15-industries-consumer.md), not yet as a table.

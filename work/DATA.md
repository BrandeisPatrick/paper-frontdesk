# Data and result files

As of 28 December 2026, 16:07 New York time. A new file gets a line here when it is made.

**In short:** the only data so far come from the search for papers. There are no test questions, no answers of any framework and no results, because nothing was run.

## Public, in this repository: `work/review/`

Checksums (SHA-256) of all 55 files: [review/SHA256SUMS](review/SHA256SUMS). Check them with `cd work/review && sha256sum -c SHA256SUMS`. How records were sorted, and what the columns mean: [review/SCREEN.md](review/SCREEN.md).

| What | Files | Number | Size |
|---|---|---|---|
| Records read as abstracts or titles, in several rounds: title, date, venue, link. No abstracts, they belong to the publishers | `step1*_no_abstracts.csv`, `once_no_abstracts.csv` | 8 | 4.0 MB |
| First reader's decision for each record, with the short result copied from the abstract | `decisions*.csv`, `decisions/b*.csv` | 28 | 364 KB |
| Second reader's decisions, for the agreement | `second*.csv`, `decisions/second.csv` | 4 | 34 KB |
| Checks: known papers, reference lists, random samples, double entries | `known_fit.csv`, `refs_fit.csv`, `rule_sample.csv`, `sample_*.csv`, `same_work.csv`, `na_titles.csv` | 7 | 30 KB |
| 144 developer kits and frameworks looked at | `framework_census.csv` | 1 | 34 KB |
| Counts per step | `*.json` | 7 | 2 KB |
| **Together** | | **55** | **4.4 MB** |

The readable list of all 1,905 papers kept: [paper/33-papers-kept.md](../paper/33-papers-kept.md) (443 KB). The scripts that searched and sorted are beside the tables.

## Private: Hugging Face data set `BrandeisPatrick/front-desk-agents-private`

Holds what must not be public. The list of its files, with sizes and checksums, is inside it: `MANIFEST.csv`. The tables above can be made again from it. Access: only with Pat's Hugging Face account.

## Outside data the plan will use, not downloaded for use yet

Names, licences and sizes: [paper/07-datasets.md](../paper/07-datasets.md) and [plan/DESIGN.md](../plan/DESIGN.md).

## Does not exist yet

| What | Made at checkpoint | Goes to |
|---|---|---|
| Handbooks, customer records, practice questions | from 2 on | private until the test is over, then public |
| 640 open and 640 locked questions with right answers | after 3 | private; only the fingerprint is public before the run |
| Answers, verdicts, call logs | 2 to 8 | private first; tables in `log/runs.md` and on the checkpoint pages |

## Only on the temporary machine

Nothing that is needed. Downloaded copies of public papers and public code were left there on purpose; the notes in `paper/` hold the links.

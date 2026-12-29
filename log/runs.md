# Runs

One line per run, also for failed runs. Lines are only added.

| Date (New York) | Checkpoint | Run | What | Model and version | Set-up version | Settings and seed | Questions | Rented $ | Paid AI $ | Result | Where the output is |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 29 Dec 2026, 14:14 | 1 | CP1-A | Public overlap and methods check started | None | 5e2ad7e | Targeted evidence search, no random draw | 0 test items | 0 | 0 | In progress, separate from the pilot | Private search register |
| 29 Dec 2026, 14:15 | 1 | CP1-A1 | Public literature and metadata lookup | None | 5e2ad7e | DOI, title, authors and citation tracing | No test cases | 0 | 0 | IEEE methods inaccessible. Preserved inaccessible links. Citing article obtained through publisher viewer after direct link returned HTML | Private lookup register |
| 29 Dec 2026, 14:17 | 1 | CP1-A2 | OpenAlex metadata | None | 5e2ad7e | Five query groups, fixed dates. Initial rate errors on two counts resolved at lower request frequency | No test cases | 0 | 0 | Partial, 4,933 occurrences. HTTP 429 daily limit for three queries | Private search register |
| 29 Dec 2026, 14:21 | 1 | CP1-A3 | arXiv search | None | 5e2ad7e | Five title and abstract queries, no audit draw | No test cases | 0 | 0 | All pages of these queries retrieved, 3,093 occurrences | Private search register |
| 29 Dec 2026, 14:21 | 1 | CP1-A4 | Semantic Scholar discovery | None | 5e2ad7e | Search for missed terms | No test cases | 0 | 0 | Bulk query HTTP 429. No records added | Private search register |
| 29 Dec 2026, 14:25 | 1 | CP1-A5 | Semantic Scholar discovery retry | None | 5e2ad7e | Same query | No test cases | 0 | 0 | HTTP 429. No records added. Stopped these requests | Private search register |
| 29 Dec 2026, 14:25 | 1 | CP1-A6 | Supplemental Crossref lookup | None | 5e2ad7e | Five queries | No test cases | 0 | 0 | HTTP 400 due to unsupported language field. Diagnostic reproduced error | Private search register |
| 29 Dec 2026, 14:25 | 1 | CP1-A7 | Same Crossref queries | None | 5e2ad7e | Removed unsupported return field | No test cases | 0 | 0 | 250 ranked hits, 246 with titles | Private search register |
| 29 Dec 2026, 14:33 | 1 | CP1-A interim | Review and reconcile overlap | None | 5e2ad7e | No sampling or formal classifications | No test cases | 0 | 0 | Open, CP2 held. Incomplete evidence. No scored retry or pass | [Interim evidence](../work/review/CP1-overlap.md) |

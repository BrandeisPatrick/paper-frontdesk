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
| 30 Dec 2026, 01:04 | 1 | CP1-A8 | arXiv public access | None | f989a35 | 14 targeted queries and one control query, plus public sources | No test cases | 0 | 0 | PDF and HTML confirmed. Two control records recovered. No verified match for Li or BankOrch. | Private access note |
| 30 Dec 2026, 01:06 | 1 | CP1-A9 | Internet Archive metadata | None | f989a35 | Combined lookup, then individual titles and acronym | No test cases | 0 | 0 | Backend error on combined request. Separate queries returned zero matches. | Private access note |
| 30 Dec 2026, 01:07 | 1 | CP1-A10 | Resume OpenAlex discovery | None | f989a35 | Same cutoff and five queries. Verified 100 identifiers at boundary before continuing. | No test cases | 0 | 0 | All planned pages retrieved. 4,617 additional occurrences. | Private supplement |
| 30 Dec 2026, 01:08 | 1 | CP1-A11 | Semantic Scholar bulk availability | None | f989a35 | Prior terms query | No test cases | 0 | 0 | HTTP 429. Stopped. Zero added. | Private supplement |
| 30 Dec 2026, 01:09 | 1 | CP1-A12 | DataCite metadata | None | f989a35 | Titles and related DOI, one retry after Li timeout | No test cases | 0 | 0 | Both completed with zero matches. | Private access note |
| 30 Dec 2026, 01:10 | 1 | CP1-A13 | Reconcile supplemental identifiers | None | f989a35 | Previous merge procedure, no title merges | No test cases | 0 | 0 | Original replay identical. Updated register has 11,004 provisional groups and 82 priority groups. No screening or audit credit. | Private supplement |
| 30 Dec 2026, 17:33 | 1 | CP1-A14 | Check original and supplementary discovery queues | None | 9cfd4af | Existing cutoff, expanded title screen, no draw | No test cases | 0 | 0 | 82 flagged identifiers and 30 extra leads. Two title collisions in the first queue. No audit credit | Private phase records |
| 30 Dec 2026, 17:34 | 1 | CP1-A15 | OpenAlex source lookup | None | 9cfd4af | Public metadata | No test cases | 0 | 0 | HTTP 429 on first group. Stopped this endpoint | Private phase records |
| 30 Dec 2026, 17:34 | 1 | CP1-A16 | Crossref and DataCite metadata | None | 9cfd4af | Selected public DOIs | No test cases | 0 | 0 | 59 responses. One Crossref 404 recovered by visiting the publisher for its abstract. No eligibility decision | Private phase records |

# Data and result files

**January review copy.** See [draft and evidence recovery](../HANDOFF.md#draft-and-evidence-recovery) for the local PDF, source ZIP, checksums and public December edition. The new source bundle contains only the paper and public aggregate evidence. No raw captures or keys are required to reproduce the figures.

**1 January 2027 · amended analysis complete.** [Locked eligibility](../plan/ELIGIBILITY-20270101.md) and [separate readback](calibration/READBACK-02.md) govern the [reported totals](calibration/RESULT-02.md). In the private practice root, `amendment-20270101/` holds an exclusive start record at `206c571`, internal aggregates and a completion record binding their SHA-256. The public [arithmetic check](calibration/check_aggregate_02.py) needs none of those files. Original files and quarantined reply remain unchanged. Keep the private records local. Do not repeat, collect or transfer.

**30 December 2026 · current recovery scope.** Recent private evidence exists only in the authorized Frontdesk workspace. No public repository or previous private dataset contains it. Preserve the [first terminal archive](calibration/ATTEMPT-01.md), [second setup](calibration/ATTEMPT-02.md#commitments) and [second terminal archive](calibration/HOLD-02.md#private-recovery) separately. All were verified locally. The second attempt is held. Do not reissue requests, poll the closed jobs or open the answer key. The earlier inventories below describe their respective dates.

### Held repair integrity check · 30 December 2026, 22:01 New York

A [read-only check](calibration/verify_hold.py) verified the committed archive digest, the internal index, all 7,301 listed members in memory and the corresponding 7,301 working files. The fixed index covers the blind input and draw. The separate repair key and family file are outside this check. It reconstructs the three request bodies, checks original input counts individually against billed inputs, confirms the terminal records, validates response structure and enforces the previously published hashes, two anomalies and itemized costs. It never compares votes or processes a repair key. These checks cannot establish independent provider authenticity, the final invoice or whether anyone elsewhere viewed data.

For recovery on this machine only, use the original private execution directory with the approved checkout on the Python import path. Run `python3 -B -m work.calibration.verify_hold` there. A mismatch requires investigation. Do not create a meter, read out the votes or change any capture. This verifies a [hold](calibration/HOLD-02.md), with no scoring decision. [Unit tests](calibration/test_verify_hold.py) exercise failures in invented fixtures. Only the lead ran the integrated private check.

## Historical inventory · 28 December 2026, 17:05 New York time

The handover covers literature, frameworks and outside material, including the proposed 145-question public check. Our own test questions, model replies and study results do not exist. This inventory reports the previous handover. See [current access](../HANDOFF.md#limits-and-recovery) before relying on it.

## 30 December 2026 · calibration and setup

The private `../authorized-2a-20261230/` area contains isolated provider format results, invented practice handbooks, setup questions and synthetic judge examples. No open or sealed company is involved. [Preparation](calibration/PREPARATION.md) records earlier superseded drafts. The pre-run copy was `prep-save-03/private.tar.gz` with archive SHA-256 `d7be51ee50c145d2d00bcfc23c2fdbd8ba51ff47938c0db18476093c367f1886`. Its 699-file index has SHA-256 `fbbb94b1c2f140bc4e5b268bce30b3b62689bef9fd58721e22f494e37a864b6a`. All members were checked against their originals. A clean local recovery on 30 December verified all 699 files, the index, the two separate evidence checks and exact request fingerprint using `4e29662`. Local only. Use authorized private recovery if the machine is replaced. No uploads.

Use `pending/draft4/` with `rev4/` and `setup-01/` with `setup-src/`. On a private copy, after verifying the digests, put the approved checkout on the Python import path. From that private area, `python3 -B rev4/verify.py pending/draft4`, `python3 -B rev4/preflight.py pending/draft4` and `python3 -B setup-src/audit.py setup-01 pending/draft4` only read existing evidence and print aggregate checks. Do not invoke the authoring or provider scripts during recovery. No private file in Git.

## 30 December 2026 · local evidence only

These records are private siblings of the approved checkout, outside Git. They have not been uploaded to the data set. No real customer data, model output, study answer key or sealed case is needed for these checks.

- `../arxiv-20261230/supplement/`, `../evidence-cp1-20261229/` and `../phase12-20261230/` hold the register, earlier and additional leads, routes, notes and checksums for the [screening supplement](review/CP1-supplement.md). See `source-checks.sha256` in the last folder.
- Within `../phase12-20261230/`, the private `expected.json` and `controlled-inputs.json` have separately recorded fingerprints in the [journal](../log/journal.md). `controlled-run-01/` contains the original service stores, records, observations and run markers. `controlled-run-01.sha256` lists the files. Its hash is recorded in the [result](tracecheck/RESULT.md). Use the [readback](tracecheck/README.md), never an automatic rerun. If private artifacts are absent, recover authorized originals before making independent validation claims.

- A local, restricted recovery archive `../phase12-20261230/phase1-restricted-20261230.tar.gz` preserves the private inputs needed for the two offline replays, captures and supporting records. All 65 entries were verified against the originals. SHA-256 `4e4a38c0422865a102f02d53855f55ec113b7d34e8f9c31da0de8af2e5882244`. It is separate from Git and from the previous private data set. The archive is local only. No remote copy is implied. Never upload it to a public host.

### Read-only recovery check

On 30 December a clean local folder reproduced both checks using only the 65 archived files and the committed software at `a4d4129`. This verifies local recoverability. If the archive is unavailable, Git alone can recover the public work and disposition but cannot establish an independent replay.

Use a restricted, empty parent folder with the checkout as one child. Verify the archive fingerprint above. Restore only the verified archive outside the checkout, preserving its three sibling directories. In `phase12-20261230`, check the lists in `source-checks.sha256`, `preimplementation.sha256` and `controlled-run-01.sha256`. Then from the checkout, run these read-only commands. Never invoke the original runner to reconstruct missing measurements.

```sh
python3 -B -m work.tracecheck.readback
python3 -B work/review/replay_supplement.py \
  ../arxiv-20261230/supplement/joined/register.csv \
  ../evidence-cp1-20261229/priority-notes.csv \
  ../arxiv-20261230/supplement/additional-leads.csv \
  ../phase12-20261230/screen-signals.csv \
  ../phase12-20261230/triage.csv
```

Compare with the [local result](tracecheck/RESULT.md) and [supplement](review/CP1-supplement.md). A mismatch requires investigation. The archive covers the inputs to these two checks. It is not a complete index of the underlying literature or a copy of the earlier data set.

## Start here: the hand-over data set (private)

In the folder `dataset/` of Pat's private Hugging Face data set `BrandeisPatrick/front-desk-agents-private`: 14 MB, seven tables in one format (JSON, one row per line). Every row has its source, licence and allowed use. The [data card](DATA-CARD.md) explains the columns, the cleaning, the licences and what is missing.

| Table | Rows | What |
|---|---|---|
| `papers` | 1,904 | papers kept, with abstract, design, industry, what was measured, short result |
| `records` | 21,478 | every paper found, with what became of it and why |
| `frameworks` | 147 | agent frameworks, with licence and use; the five chosen ones are marked |
| `outside_data` | 58 | question sets and official texts by others: in the plan, may be used, pattern only, ask Pat first, do not use |
| `public_questions` | 145 | the public questions of the plan (78 WixQA, 67 Corvane Life) |
| `public_documents` | 87 | the pages those questions are about |
| `known_papers` | 69 | papers known from elsewhere, for the share the search caught |

Cleaning joined papers that stood under two titles. So it has 1,904 kept papers where the other pages here say 1,905, and 21,478 records found where they say 21,579. The 1,469 papers with a result are unchanged. It is private because abstracts belong to the publishers. `python3 dataset/check.py dataset` must end with "faults: 0".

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

Contains the earlier handover dataset described above. Its `MANIFEST.csv` lists the contents, sizes and checksums. It does not contain the new calibration archives or manuscript recovery package. The reviewed working paper and aggregate reproduction files are [on the manuscripts draft branch](https://github.com/BrandeisPatrick/manuscripts/tree/223c0ed963fd34e59be406bd5985c2423a7f220c/frontdesk). Use only authorized access.

## Outside data the plan will use

The 145 public questions and their pages are in the hand-over data set, not yet checked in full: 58 of the 78 WixQA answers were not compared with their page, and Corvane Life gives no written answers. All other sets are only listed there, in `outside_data`. Notes on names, licences and sizes: [paper/07-datasets.md](../paper/07-datasets.md) and [plan/DESIGN.md](../plan/DESIGN.md).

## Does not exist yet

| What | Made at checkpoint | Goes to |
|---|---|---|
| Handbooks, customer records, practice questions | from 2 on | private pending explicit release approval |
| 640 open and 640 locked questions with right answers | after 3 | private with only a dated fingerprint eligible for approved sharing before the run |
| Answers, verdicts, call logs | 2 to 8 | private with run metadata in [runs](../log/runs.md) and aggregate results on checkpoint pages |

See the [index](../checkpoints/README.md#shared-controls-and-outputs) for planned outputs at each step. Specific paths for future private artifacts remain unassigned. Add new files to this register and the private manifest when made. Only list safe identifiers and aggregate information here.

## Earlier temporary machine · 28 December only

Public papers and code could be retrieved again from links in `paper/`. This historical description does not apply to the new private evidence above.

## 29 December 2026 · CP1-A

The [interim report](review/CP1-overlap.md) is the aggregate evidence record. Private local files for CP1-A comprise the query and access registers, catalog metadata by query, a provisional identifier crosswalk, priority notes, selected lawful open texts and integrity checks. No upload. Search hits from different indexes may cover the same work. No new formal audit pool, model output or evaluation set exists.

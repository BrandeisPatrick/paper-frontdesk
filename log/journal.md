# Journal

What was done, what surprised us. Only add lines at the end, never edit. A mistake gets a new line that corrects it. Times are New York time. The raw log of 27 and 28 December is in the private data set; the entries down to the line "Layout" were condensed from it on 28 December.

## 27 December 2026
- 18:57 Start. Eleven helpers read what exists (`paper/sources/01` to `11`).
- 19:00 Surprise: 200 questions can show "at most 2% false" only with no error at all, and 50 questions for a person can never prove "at least 95%".
- 19:33 First plan: a comparison of four developer kits. Changed the same evening: it became a review paper with five industries.
- 21:04 Four helpers looked for proposed designs, one for review methods. Surprise: nearly all careful studies measure solved tasks, not false sentences, and none we found reports the same answer to a reworded customer question.
- 21:43 Fourth search done. The search now catches 56 of 62 known papers. Its words were chosen after seeing what was missing, so this figure flatters us.
- 21:49 Found late: one preprint of 30 October 2026 compares two designs on all three of our measures (`paper/sources/22`).
- 22:08 All 9,140 titles that word rules had dropped were read; 383 papers came back. Surprise: a study on Medicare had been dropped unread.
- 22:09 Two AI readers agree on whether a paper belongs in (88 to 98%), but on its exact designs for only 32 of 55 papers.
- 22:11 Critics: a checker can win by answering less. "Better" now needs four conditions.

## 28 December 2026
- 00:03 The five research frameworks of version 8 were too narrow for a business. New search for general, new, promising ones (`paper/sources/23` to `30`).
- 00:36 Version 9: Parlant 4, CUGA, GEPA, Eclipse ADL, Dify. Each desk also gets customer records and requests.
- 00:43 Critics: GEPA is no framework. fastWorkflow took its place; paper and code read.
- 00:47 Read in the code: fastWorkflow accepts only a bare "yes", learns while it is used and stores answers unless told not to; Eclipse ADL's server speaks only the Azure way. Both would have spoiled the test unseen.
- 00:51 Version 9 finished after three rounds with two critics. Nothing launched.
- 01:05 Nine checkpoints drafted. Surprise while working out the chances: the early check of version 9 would have stopped a good test in 23% of cases and let one with hardly any mistakes (2.5 in 100) through in 32%.
- 01:08 Pat has approved one layout for all research repositories. Moved here with git, nothing deleted: `notes/` to `paper/sources/`, `stats/` and `review/` into `work/`, version 9 to `plan/archive/`.
- 01:13 Two critics on the first draft: "back it after these fixes". Best points. Lab lead: the plain prompt must get the same three rounds of set-up as the frameworks, or a framework that merely matches a tuned prompt looks better; judges must be tested on each framework's own style. Manager: "not proven different" is not "equal"; our questions are made hard on purpose, and their rates will be read as real ones unless we say so.
- 01:13 Dropped from the draft: "the gain must hold when any one desk is left out" as a condition. By calculation it catches little; the number of desks is now shown beside the label.
- 01:15 A price list in `paper/sources/08` still showed a private budget figure; removed.
- 01:17 First handover test: a fresh agent read only these files. Goal, state, next step and limits came back right. It found that a page would have been locked with the words "not approved" inside, and that the search words for the last search stood only in the archive. Repaired.
- 01:19 Second round of both critics: "back it after these fixes". Taken over: "we propose it" now also needs the three limits, or passing everyone to a person could win; the second look gets the same rounds of set-up as its rivals; the third judge has the last word for every compared pair; the list of ten causes is fixed before the test; a clear table of when a framework's special part acts.
- 01:21 Third round. Both critics had one point on the same rule: a single judge must not overrule the two others where a comparison is decided. Now the program or two of three judges count everywhere, and the third judge must pass its own test alone. The lab lead backs the checkpoints with that; the manager's three points are taken over but not read again.
- 01:21 Second handover test: goal, state, next step and limits right again. Small gaps repaired: who starts checkpoint 2, the full reading was missing on page 1, "30 flagged answers" may not exist.
- 01:21 The entries since 01:02, here and in the decisions, were still corrected (mostly their times) before their first push. From this push on, nothing is edited.
- 01:24 Pat approved fastWorkflow in place of GEPA. The goal, the checkpoints and the start still wait for a yes.
- 01:28 Pat wants to review the research decisions again the next day. Goal, checkpoints and fastWorkflow are provisional until then. Nothing locked, started or spent.
- 15:57 Moved to the shared format: `GOAL.md`, `DESIGN.md`, `log/runs.md`, notes directly in `paper/`, research skill added. Out of the current files: version 9 of the plan and two instructions for helpers. The parts of version 9 that stand nowhere else are now `paper/31` (why these five), `paper/32` (map of the papers) and `paper/33` (all 1,905 papers kept).
- 16:07 Prepared for a new agent: HANDOFF rewritten with the open decisions and advice, list of all data files with checksums in `work/DATA.md`. Every private file was compared with its saved copy: nothing needed is only on the temporary machine.
- 16:09 Third handover test, a fresh agent with these files only: goal, status, next step and limits right. Repaired: when the pages are locked and when the work starts are now two separate yeses; the two readers of the papers are named; an outdated open line is closed.
- 17:05 Pat asked for a well-curated data set for the next agent. Made from what we had, no model called, nothing new collected but the 145 public questions and their pages: seven tables in one format, private on Hugging Face, described in `work/DATA.md`. Joining papers that stood under two titles gives 1,904 kept papers (one was counted twice) and 21,478 records. A checking program finds no fault. `recall.py` stopped at two papers added later; repaired, the figure is still 56 of 64.
- 17:07 Data card added here (`work/DATA-CARD.md`), with Pat's yes to put data card, handoff notes and logs on the default branch. The data set was loaded back from Hugging Face: seven tables, right sizes, no fault. The data stay private.
- 18:04 The only branch is now `main`.
- 18:08 Local documentation draft on a separate branch from `main`. Linked the [experiment index](../checkpoints/README.md), [pending decisions](../plan/PENDING.md) and access status so the next reader can resume from the files. No study activity, lock, spending or publication.
- 18:10 A fresh repository-only readback confirmed the route through all nine checkpoints. Clarified setup, data access boundaries, scoring checks and cost allocations. Earlier screening guidance is separated from the proposed rules. No change to scientific criteria.

## 29 December 2026
- 14:12 Owner approval and start received. Preserved the earlier verified draft separately. Current upstream matched 5976a25. Two independent critics checked the nine-checkpoint recap before approval. Pilot remains exploratory. No lock or action on main.
- 14:14 Locked the approved edition locally. Checked the original prediction and pass sections against the preserved draft. CP5 adds the separate stability selection and model comparison. Costs require repricing before the affected work.
- 14:14 Started the free overlap check after validating all 11 locks at 5e2ad7e. No independent audit sample was drawn. Previously screened examples are leads only.
- 14:15–14:33 Read method sections and retrieved public paper metadata. Checked the open thesis copy, two rephrasing studies and the paper citing Li. Used arXiv and Crossref when bulk indexing was incomplete. Recovery of HuixiangDou and YanXiaoZhi is diagnostic only. Query returns, source links, access failures, deduplication, preliminary triage and scripts remain private.
- 14:33 Two independent internal checks of the interim evidence and a separate goal check completed. Clarified that Pinheiro checked tools, Rizki includes a transfer tool, Kim provides a reviewer packet and Zhao reports a cohort rate. Confirmed metadata and count reconciliation. No advancement, training, study model, sealed access, account change, upload, publication or spending.

## 30 December 2026
- 01:04–01:11 Checked for public preprints and repository copies because methods in two IEEE papers were unavailable. Verified direct arXiv access. Neither target could be matched. Preserved the prior register and added a local supplement after free access to OpenAlex resumed. Original cutoff retained. See [runs A8–A13](runs.md). No change to the decision or permissions.

## 30 December 2026 · business phases
- 17:31 Owner approved Phases 1 and 2 following review. Verified the 11 existing fingerprints and the unchanged working branch. A separate addendum preserves the prior decision and records the overlap clarification. No paid authority inferred.
- 17:33 Two independent pre-work checks supported the business question and required separate outcome, service and cost evidence. An independent reference specification was obtained before writing the verifier. Prior pilot and discovery lists earn no audit credit.
- 17:36 Recorded continuity permission for safe branch updates. Added the recovery path, supplemental search status and unresolved holds. No private or sealed content included. Earlier open items remain listed.
- 17:45 Reviewed the supplemental sources, including closer inspection of the new telecom and omnichannel leads. A subscription preview and bibliographic entry leave methods unresolved. No waiver extended. Reproduced the 52 preliminary routes with an offline aggregate-only check. Keep case material, routes and review notes private.
- 17:45 Fixed the expected local effects and labels before implementing the instrument. The private specification SHA-256 is `464723b665491fb8308af0bc8a43b5fc55e31d7555b3ab9c229ea0f31ca69d02`. No randomness or model. This integrity marker identifies the file only, with no case published. Diagnosing a discrepancy takes precedence over rerunning.
- 17:46 Fresh readback identified a missing private filename. Added the path. Verified the independent expectation hash against the earlier entry before implementation.
- 17:47 Froze the separate private input manifest. SHA-256 `4898bebd36f52f9c99336175fe4d35092cf7398ca37d8386559c730488d6444e`. Fixed order, no sampling. Two independent design checks required durable receipts and independent reconciliation with the complete service record.
- 17:49 Prepared an offline, single-request service and verifier. A service seal predates export. Preserve the record of a failed attempt or inconsistent log. A simulated queue receipt cannot prove a live transfer. No changes to the pending scoring rules.
- 17:50 One controlled attempt with fresh stores and fixed inputs. A second read of the stores confirmed event counts and exact observations. Integrity checks used altered copies in memory only. No live setup or evidence about product quality.
- 17:52 Two independent reviews checked the raw controls and records. A separate alignment check upheld the limited scope. Confirmed the prerequisite initial evidence decision in cf8cb4f, before 4ed5194. Bound the post-run readback to the frozen hashes and manifest. A timestamp inside a transaction cannot measure precise durability. All original stores and initial runner code are unchanged.
- 17:55 Rechecked identity and dataset metadata with card on Hugging Face and the authorized v2 resource listing on RunPod. All succeeded. No resources or data files retrieved for use, no actions taken on the account and no identifiers retained in the report. No judge credentials available for the contemplated routes.
- 17:56 Reproduced the historical assumptions, separated direct and hosted prices and verified the earlier rental and call arithmetic. The standard price for direct Mistral exceeds the AI allowance under the existing volume. Low-price alternatives require access and data permission.
- 17:58 The older repair calculation omits the solo third judge if 2(a) needs repeating. Priced that test separately and replaced the review allowance in two illustrative reading scenarios. Kept the old formula for comparison. No protocol rule or approval changed.
- 18:00 Verified all 65 files in a local restricted recovery archive against their originals. Recorded the local recovery path in the file register. The remote branch contains only safe material. Two independent checks covered the corrected figures. Preserve the hold, current caps and outstanding decisions.
- 18:01 Verified the restricted archive in isolation with only the committed replay code. Matched 42 service artifacts, eight saved observations, rejection of 57 invalid copies and the 52 supplemental entries from the 11,004-group input. No additional service run, sampling or charge. A fresh handoff readback confirmed the pause and the risk of machine-local evidence. No off-machine upload.

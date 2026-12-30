# What earlier studies can tell a buyer

30 December 2026 · [Initial screen](../../checkpoints/1-field.md) · [Scope](../../plan/PHASES-20261230.md) · $0

There is substantial overlap. We found no verified direct answer in the sources inspected. That is a limited finding. Method sections remain unavailable for several relevant comparisons. Keep the full review open. Stop for the owner if a study already answers the question using one model in every framework. Matching every brand, industry and test count is unnecessary to trigger that stop.

For the buyer, the open question is whether a configured framework adds reliable service over a full handbook prompt and one self-check under the same model. A system must give the right facts and take the right actions across equivalent requests. Show how often it helped, when it transferred unnecessarily and what actually changed. Count the cost of repeated calls, failures and retries. This screen cannot identify a winner.

## Why uncertainty remains

| Public source | What is established | What to check next |
|---|---|---|
| [Porto thesis, Rizki, Kim and other close work](CP1-overlap.md) | Paraphrases, repeated trials, tool checks and handoffs already appear in closely related studies. The thesis tests several agent designs within each model. | A uniformly wrong family can be consistent. Look for joint correctness of facts and actions under repeated equivalent requests, plus coverage. Keep the earlier near matches. |
| [Li et al.](https://doi.org/10.1109/PRAI67447.2025.11412852) and [BankOrch](https://doi.org/10.1109/GAISS66401.2026.11779669) | The earlier report identifies a platform comparison and a support benchmark. Methods remain unavailable here. | Obtain the methods and results through permitted access. The 30 December decision changed the initial setup hold for these two papers only. |
| [Wang et al., telecom, publisher abstract](https://link.springer.com/chapter/10.1007/978-981-95-8420-8_19) | Four coordination patterns share specialist agents, tools and knowledge bases. This is a substantive new lead. | Common model, prompt controls, repeated factual tests, service coverage and transfers remain unverified. Retrieve the chapter. |
| [Kalra, omnichannel orchestration](https://doi.org/10.1109/ISMSIT70758.2026.11807183) | Bibliographic record and [conference program](https://www.set-science.com/org/ismsit2026/news/ISMSIT2026_news_3.pdf). | Obtain the paper. Its title cannot establish whether a comparison was run. |

The two new leads stay open in their own right. There is no inference about missing methods, full-text credit or blanket exception. Investigate any evidence of a direct match immediately, including work outside the five chosen products.

## Findings that affect measurement

| Source and inspected part | Implication and limit |
|---|---|
| [Rizki et al.](https://arxiv.org/abs/2612.30753), related DOI and §§III–IV | The preprint gives the [conference DOI](https://doi.org/10.1109/ICAICTA72237.2026.11811742). A common Qwen within LangGraph provides a strong workflow comparison. Avoid double counting. |
| [Beyond Prompts](https://arxiv.org/html/2609.05736v1), Table 2 and [Findings record](https://aclanthology.org/2026.findings-emnlp.1455/) | Changing prompts and middleware can change outcomes. Preserve both versions pending reconciliation and record what each setup changes. |
| [Service desk triage thesis](https://www.theseus.fi/bitstreams/162cdd58-88cc-4380-8474-b21b0dd6b221/download), PDF pp. 29–30 and [flowchart preprint](https://arxiv.org/html/2602.15377v1), Table 3 | Repeated routing tests and dialogue task success address components. Neither statistic by itself establishes that a promised action happened. |
| [Retail QA](https://www.ijirmps.org/papers/2025/6/232852.pdf), §4.1 and [Cascade Drift](https://doi.org/10.5281/zenodo.25208658), repository description | Rewording is already used in retail QA and in a pilot that varies quantization. Pin the serving configuration and distinguish rewriting an instruction from rewording a customer's request. |
| [Escalation study](https://ijesty.org/index.php/ijesty/article/download/2029/842), Tables 4–5 | Multiple adapters are described. Different production deployments compare escalation rules. A client cannot infer framework superiority from those differences. |
| [User-facing multi-agent study](https://arxiv.org/html/2610.27655v1), Table 7 and [linked materials](https://doi.org/10.5281/zenodo.23458285) | A single agent and a centralized team share a model. Budget exhaustion can replace one failure with inaction. Keep timeouts, wrong writes and service coverage visible. |
| [Pre-action authorization](https://pinnaclepubs.com/index.php/IJLPS/article/download/1107/1046/3201), pp. 6, 9 and 15, and [controller recovery](https://journal.jci.co.id/jitie/article/download/602/281/2516), Table 3 | Fixed trajectories isolate permission checks. Known action plans isolate recovery and duplicate handling. Successful replay cannot establish that a live agent will choose the right action. |
| [CRM-Agent-Bench](https://arxiv.org/html/2610.32004v1), §4.1, additional business context | Gemini 3.8 Flash leads overall in the cited comparison and another model leads on customer support. No transfer of those rankings to our desks or the proposed Gemini version. |

## Limits and reproducibility

- Discovery cutoff 29 December 2026. Late 2022 remains separate. See the [original search and limitations](CP1-overlap.md). Queries combined platforms, service, stability and design terms. A further check of named product combinations found directories and lists, with no verified result for this decision.
- Across indexes, exact identifier links yield 11,004 provisional groups. Of 82 flagged groups, 60 were in the earlier nonrandom queue and 22 were additions. A second title filter found 30 further signals outside that queue. These counts refer to records routed for inspection. They do not count unique eligible papers.
- The 52 supplemental leads all received a preliminary note. Ten use methods or results passages including linked or previously inspected versions. Six rely on abstracts, five on descriptions or repository cards and 31 on bibliographic information. These levels describe the evidence used for triage. No complete-paper, exclusion or random-audit credit. No study is dropped here.
- Normalizing one canonical title per group produced 622 collision sets. The earlier 623 used additional title variants. Only two canonical collision sets touched the 82 flags, Rizki and Beyond Prompts. Do not merge records on title alone. Related editions and datasets are evidence families to reconcile before counting.
- Rate limits affected Semantic Scholar and a further OpenAlex request. Selected DOI lookups returned 59 records and one Crossref miss recovered through the publisher. Public access to some IEEE materials was unsuccessful. Keep all access failures visible.
- [Replay the routing](replay_supplement.py) with Python 3.12 using private inputs in order `register.csv` (supplementary join), `priority-notes.csv` (earlier), `additional-leads.csv`, `screen-signals.csv` and `triage.csv`. Check the register SHA-256 `188a4cd20ae3922c79b8a1b3e642a6ce4576265949e43b79afd510fdcea6f65d`. This replay reproduced counts and membership, without validating each paper's underlying methods.
- The local private records include the source routes, input hashes, flags, notes and version candidates. See the [handoff](../../HANDOFF.md) for recovery. Use public links above to revisit priority claims. Reconstruct any missing input before attempting a formal result.

Both independent 60-paper tests and the owner's checks of 20 claims and 30 exclusions are outstanding. Earlier search-development papers cannot validate recall. Reconcile eligibility, missing methods and any short sample before a decision. No formal retry has been used.

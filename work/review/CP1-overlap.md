# Frontdesk | Initial overlap check

29 December 2026 · [Checkpoint 1](../../checkpoints/1-field.md) · $0

**Checkpoint 1 is open. Checkpoint 2 stays on hold.** The closest studies already examine competing agent architectures, different wordings, repeated trials and verification. I did not verify a single study that answers the complete question in the sources checked. The methods of a close IEEE study remain unavailable. This is an interim search result, with no formal pass or novelty claim.

## Where the proposed study could add evidence

For a service desk choosing a framework, how often does the system give the right facts and take the right action on every repeat and rewording, and what happens to answer coverage, simulated transfers, delay and cost? The proposed comparison holds one Qwen fixed and includes a full-handbook prompt and the same prompt with a self-check. Qwen versus Gemini on the chosen setup would be exploratory. It could show whether a failure persists when the model changes. It cannot identify the best framework for Gemini.

The stability rule requires logged transfers when appropriate. Define the actual completion event and retry handling before execution. A referral message, attempted transfer and confirmed simulated transfer are distinct. Show coverage and unnecessary referrals alongside accuracy. Use the evidence below to avoid broad priority claims. A different brand list, model or number of industries alone cannot establish a contribution.

| Study and locator | Established overlap | Limit for this question |
|---|---|---|
| [Pinheiro, University of Porto, 2026](https://hdl.handle.net/10216/176641), open thesis copy, §§4.9.1, 4.10.2, 5.3, 6.3 and Tables 4.1 and 5.9 | A simple tool agent, a planner with a critic and a specialist design share an e-commerce setting and are compared within each of two models. The author checked factual accuracy and tool execution, and tested 17 paraphrase families. | An important near match. One run per wording. The family test identifies mixed correctness scores, so a uniformly incorrect family need not be flagged as inconsistent. Human escalation is future work. This is the closest overlap for Patrick to consider before moving on. |
| [Kim, 2026](https://doi.org/10.5281/zenodo.23796302), preprint v1, Table III, §§II.F and VII | Compares verified answering with ordinary retrieval using the same writer. Studies repeat variation, paraphrases, errors, withholding and coverage. | Also tests a handoff packet with model reviewers. The matched-coverage analysis does not establish an accuracy advantage. There is no evidence here of a completed human transfer. |
| [Rizki et al., 2026](https://arxiv.org/html/2612.30753v1), preprint, §§III–IV and Table III | Four workflows and a proposed router, AURA, on fixed Qwen3.5-27B. Two trials on each of 87 service scenarios including ten handover tasks. The environment includes a simulated transfer tool. | Compares workflows within LangGraph. The reported test measures task success over two trials. A matched factual comparison over equivalent wordings against a plain handbook control was not located. |
| [Huyut, 2026](https://arxiv.org/html/2611.06116v1), preprint, Methods and Results | Five designs, four models, two wordings and two pressure levels in banking. Includes a same-model reviewer and checks actions against messages. | Reports compliance by case. I found no paired verdict on correct facts across the wording variants. The reported model-by-design interaction is inconclusive. |
| [Arena, 2026](https://www.alphaxiv.org/abs/2605.arena.pdf), §2 and §3.1 | One model, common tools and prompts, six frameworks. Consistency requires the scenario score to reach 0.75 on all three runs. | Scoring repeated scenarios this way does not establish correct facts under equivalent rewordings. |
| [ReliabilityBench](https://arxiv.org/html/2601.06112v1), §§3–5, and [BankGateBench](https://arxiv.org/html/2612.04538v1), Metrics | The former combines repeats, perturbations and final-state checks. The latter requires correct decisions for a whole group, including decisive fact changes. | Grouped correctness and action verification already have precedents. The reported outcomes differ from scoring the complete factual reply and action against matched desk controls. |
| [Same-model procedural comparison](https://arxiv.org/html/2604.27891v1), quality rubric, and [n8n study](https://doi.org/10.3390/engproc2026157049), §2 | Prompt versus LangGraph, and zero-shot versus retrieval on common questions, respectively. | The first measures coherence within a conversation. The second gives external context only to the retrieval method. |
| [Zhao et al., EMNLP Industry 2026](https://aclanthology.org/2026.emnlp-industry.153.pdf), §6.3 | Escalation wording changed while the cohort’s production handoff rate held roughly steady. | Shows why a promise of transfer should be distinguished from a logged transfer. Several system changes occurred together. |

## Evidence needed

[Li et al., IEEE PRAI 2025](https://doi.org/10.1109/PRAI67447.2025.11412852), pp. 867–871, reports evaluating OpenWebUI, AnythingLLM and RAGFlow. The accessible text does not settle whether they used a common model and equivalent tasks and tools, a plain baseline, or paired factual checks for reworded requests. [OpenAlex](https://openalex.org/W7133715678), Semantic Scholar and OpenAIRE returned closed status. The authors of a [citing paper](https://doi.org/10.5753/eniac.2026.30106), §4, credit Li as inspiration for their own black-box approach. That citation cannot establish the missing methods. Obtain a lawful copy of §§III–IV including tables or the full PDF. A direct match goes to Patrick immediately.

The [BankOrch abstract](https://doi.org/10.1109/gaiss66401.2026.11779669) also reports a support benchmark. Its controls and handling of equivalent wording remain unverified. [OpenAlex](https://openalex.org/W7234450046) and Semantic Scholar list this paper as closed. Obtain the methods and results for the support test. No absence of a test is inferred from a missing paper. Access to Li alone would not close the checkpoint.

## Search record

This pass used names of platforms, terms drawn from earlier missed studies, stability and framework terms, citation tracing and targeted English and Chinese searches. Candidate discovery covered November 2022 through 29 December 2026. Keep the late-2022 records separate until the formal date rule is settled. Searches are for finding candidates only.

| Source | What returned | Limits |
|---|---|---|
| arXiv | Five complete query result lists, 3,093 occurrences across 3,029 arXiv identifiers | Counts overlap across queries and indexes. |
| OpenAlex | 4,933 occurrences across 4,904 identifiers | Platform and wording queries complete. Framework query stopped at 3,900 of 6,116. Two further query lists were unavailable under the free daily limit. |
| Crossref | Five ranked samples of 50 results, including 246 records with titles | Four untitled hits omitted from title triage. These are supplemental samples. |
| Semantic Scholar | Li metadata and one citing work verified | Bulk discovery was rate-limited on two attempts. No bulk results counted. |

These are search hits, not counts of studies read, included or new to the field. Exact identifier merging yielded 7,016 provisional groups for title triage, with 274 normalized titles shared by multiple groups. No title-only merge was accepted automatically. A keyword-based priority queue yielded 60 records by coincidence. Eighteen have methods-level notes, four source descriptions, ten index or abstract notes and 28 title-only notes. No item was excluded solely by a keyword rule. These judgments are provisional and count toward neither independent 60-paper test. Both known misses, [HuixiangDou](https://arxiv.org/abs/2401.08772) and [YanXiaoZhi](https://doi.org/10.1109/DIS72268.2026.11725765), were recovered. They informed the search and earn no audit credit.

## Remaining gates

Before sampling, resolve dates, eligibility, language, independent draws, design categories and the treatment of short samples and inaccessible texts. The independent recall draw, two-provider design check, full reading of retained papers and owner checks remain outstanding. The fixed requirements remain ≥54/60 references found, ≥48/60 primary-design agreements, 20/20 headline figures verified and ≤1/30 wrongful exclusions. No scored draw or retry was used. Keep the original pilot separate. Consult [pending decisions](../../plan/PENDING.md#1-evidence) before sampling. Two fresh reviewers checked this interim finding. A separate reviewer checked that the goal had not changed. These checks do not count as formal paper classifications. No study model, rental or release was initiated.

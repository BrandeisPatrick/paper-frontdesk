# What an action receipt can establish

1 January 2027, New York · Public methods review only · $0

Both studies were already in the [evidence inventory](../../paper/33-papers-kept.md). This follow-up examines how they grade service. It adds no study cases, formal screening credit or new comparison. No external code was run or copied.

## CRM-Agent-Bench

Banerjee et al., [October preprint, §2.3 and Figure 6](https://arxiv.org/html/2610.32004v1). The authors require all applicable checks, including successful calls, arguments, ordering, reply content, final state and prohibited activity. The first version reports a 10.5–11.0 percentage point gap between reply-only and strict success for four systems on 555 tasks each. Missing or undeclared checks were neutral at intermediate steps.

Use the [December revision, Figure 6, Table 8 and Appendix I](https://arxiv.org/html/2610.32004v2) for the narrower question. Only 402 of the 555 tasks specify a reply criterion. Among those 402, each of four systems had 27–42 accepted replies that failed the full contract. This count uses a different denominator from the October figure. Across sixteen systems, 17 of 6,432 reply-eligible executions lacked a saved judgment. Keep missing judgments visible.

In a separate failure-enriched audit, two blinded readers agreed on 96 of 108 decisions. The judge matched 92 of those 96. This conditional count omits the disagreements and cannot estimate general accuracy. The readers did not see execution logs. A customer-facing claim about an actual change needs the underlying record.

**Code checked at [08d4746](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/README.md).** The [grader](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/src/harness/grading.py#L223-L305) rejects prohibited attempts and checks multiplicity of required calls. Required counts alone do not exclude extra writes. The [semantic validator](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/src/harness/semantic_grader.py#L293-L338) binds findings to criteria and checks quotations. [Forbidden-call examples](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/tests/test_forbidden_actions.py#L20-L61) and [malformed and fabricated evidence tests](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/tests/test_semantic_grader.py#L202-L327) illustrate both. A real quote can still be interpreted incorrectly. [Apache 2.0 code license](https://github.com/salesforce-misc/crm-agent-bench/blob/08d474628c2e4bd287b84bd7fb49f8d8e4ec316f/LICENSE.txt).

## CXBench

Yu et al., [October preprint, §§2.4 and 4, Appendices D and H](https://arxiv.org/html/2610.25954v1). Seven models handled 120 tasks each. Final state passed in 582 of 840 executions, but only 116 passed both final state and process. Of the other 466, the semantic judge alone rejected 329, hard rules alone rejected 38, and both rejected 99. Those are grader outcomes on simulated workflows. They establish neither legal violations nor a rate for Frontdesk.

On 720 common traces, hybrid verdicts agreed 92.22% across judge configurations. Shared rule failures can mask different readings of the reply. The separate 106/120 agreement with one expert used the same traces that helped refine the judge. Independent validation needs different cases and more than one reference reader.

**Code checked at [78d63be](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/README.md).** [Grade calculation](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/cxbench/grader.py#L130-L181) separates outcomes, hard process rules and language findings. [Normalization](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/cxbench/grader.py#L403-L444) can reverse a negative verdict when all returned findings pass. A new Frontdesk design should quarantine an inconsistent record for review. The [checklist tests](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/tests/test_judge_variant.py#L29-L78) and [permission example](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/tests/test_no_agent_direct_submit_ablation.py#L24-L82) illustrate how to preserve underlying tasks when changing checks. The [license note](https://github.com/CXBench/cxbench/blob/78d63be73c4cee91a4dcc2fc3df3158bd5f6036e/LICENSING.md) grants no open-source reuse rights. No adoption of code, tasks or policies.

## What carries over

A successful receipt, a permitted action and an accurate explanation answer distinct questions. Report their intersection and failures separately. Preserve unanswered cases and all scheduled denominators. Neither benchmark establishes a winner among the five Frontdesk frameworks using one Qwen and both controls, or validates a scoring panel for this business comparison.

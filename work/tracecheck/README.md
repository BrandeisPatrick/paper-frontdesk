# Local service instrumentation

The [approved implementation check](../../plan/PHASES-20261230.md) asks whether we can observe facts about service operations. The caller supplies a structured claim and an independent requirement. No language understanding, model, real account, network call, human recipient or framework is involved. A local receipt only confirms a simulated queue entry. The study-wide transfer, timing and retry definitions remain open.

## Operation

- [Service](service.py) creates a new SQLite database per request. Attempts commit before execution. Each successful operation and its receipt commit together. Reusing a key with different inputs produces a conflict. A replay of a committed operation returns its receipt. A simulated lost acknowledgement follows the commit. Multiple commits remain visible even with identical final values.
- [Evidence](evidence.py) uses a per-request seal over service-side tables, counts and ordered events. The application stores that seal separately from the post-close export. This detects inconsistent exports. It assumes the local service and seal are trusted and offers no protection against a compromised collector.
- [Verification](verify.py) checks the opening state, order, permissions, receipt origin, identity, destination, response, retry and all record values. Missing or contradictory evidence blocks a verdict. A captured negative outcome is distinct from a gap in evidence. The first diagnostic is the primary classification. The full flag list is retained. Local call durations include attempts and retries. They cannot estimate serving latency.
- [Runner](run.py) binds the two private input hashes, keeps each trace isolated and writes an exclusive local folder. Eight ordered vectors must exactly match the independent expectations, including types. Any discrepancy stops the check. This is setup only. The [six original tests](../../checkpoints/2-scoring.md) and their repair rule are separate.

## Recovery

The versioned files contain no fixture content. Use only the authorized Frontdesk checkout with its private sibling directory `../phase12-20261230/`. The frozen files are `controlled-inputs.json` and `expected.json`. Verify both against the [journal](../../log/journal.md) and the constants in the runner. If either is missing, restore the original from authorized storage. Do not recreate outcomes or use study data.

**The authorized attempt has occurred. Do not rerun it.** See [the result](RESULT.md). From the checkout, use `python3 -B -m work.tracecheck.readback` to verify the frozen files, 42-file manifest, saved databases and observations without invoking the service. It requires the original private files. Python 3.12.14 and SQLite 3.53.1 were used for preparation. The code requires only the standard library. The original run wrote private `controlled-run-01/` with the service stores, seals, observations and progress. If this directory exists, inspect the records. Never delete it to force a rerun. On a pause, preserve completed and failed items and diagnose before any decision.

No code here establishes semantic correctness, production failure rates, actual human acceptance, concurrency guarantees or a recommended purchase.

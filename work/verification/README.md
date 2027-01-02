# After closure · verification logic V1

**Software only.** The [study stop](../calibration/RESULT-02.md) is permanent. For current disposition and any completed execution see [handoff](../../HANDOFF.md) and [ledger](../../log/runs.md). There are no models, conversations, stored votes or private files in these checks.

## One prospective check

- The [question, limits and stopping rule](PROTOCOL.md) and [independent expectations](REFERENCE.md) were frozen at [5aa7bcc](https://github.com/BrandeisPatrick/paper-frontdesk/commit/5aa7bccb2ab404b305afbd76723047ca8d74a6cc) and verified before coding.
- [Decision logic](logic.py) sees symbolic inputs. [Input builder](controls.py) constructs both streams from abstract operation symbols with no expected flags as inputs. This construction cannot establish independent service recording in the field. It also generates the 24 deliberately broken variants.
- The [one-use checker](verify.py) reads the table, compares every specified field, records observed third-vote requests and tests every Boolean pattern specified in the protocol. Full control counts are frozen. A single discrepancy disallows success. A group already assumes someone established the consistency and correctness of its answers.
- [Source hashes](V1.sha256) cover the protocol, expectations and all three modules. Confirm the exact commit against the draft branch and check for prior dispatch before any operation. Source inspection, reading existing receipts and hash checks are sufficient for a handoff. Never rerun V1.

## Execution record requirements

The sole authorized invocation is `timeout 60s python3 -I -B -S work/verification/verify.py` from the project root, using a clean Python 3.12 environment after the verified software freeze. The receipt is created exclusively at `work/verification/V1.jsonl`. Keep even a partial file. An absent receipt cannot authorize a replacement if dispatch occurred. Record the process outcome separately.

Read-only integrity checks from the project root use `sha256sum -c work/verification/V1.sha256` and `python3 -B work/check_locks.py 5976a25`. Check the ledger and remote commit first. Neither command runs the software exercise.

Even complete agreement leaves these questions open. Can service records be trusted independently? Can blind readers and a calibrated panel tell whether a reply is true and complete? Is that judgment reliable across styles and groups of ten? The [prospective design](../review/verification-design.md) summarizes the evidence still needed.

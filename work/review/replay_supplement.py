"""Replay the 30 December title routing from authorized, private CSVs.

This offline check only validates queue membership and summary counts.
It never prints titles or IDs and makes no inclusion or pass decisions.
"""

import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

DESK = re.compile(
    r"(?:customer|service desk|help ?desk|support agent|agentic support|"
    r"front desk|call cent|contact cent|banking agent|service agent|客服|"
    r"commercial agent|enterprise agent|hotel chatbot|support chat|sales agent|"
    r"e commerce agent|customer facing|service chatbot|agentic service|"
    r"financial assistant|retail agent|virtual receptionist|policy compliance)"
)
COMPARISON = re.compile(
    r"\b(?:architectures|frameworks|configurations|comparative|comparison|"
    r"compare|comparing|architectural|paraphrases?|rewording|reliability|"
    r"repeatability|consistent|consistency|stability|determinism|handoffs?|"
    r"escalation|escalating|hallucinations?|orchestration)\b|对比|比较|一致性|"
    r"多框架|稳定|转人工"
)
FRAMEWORK = re.compile(
    r"frameworks|agentic platforms|chatbot platforms|agent orchestration|"
    r"orchestration systems|orchestration approaches|ai agent architectures"
)
STABILITY = re.compile(
    r"paraphras|fixed model|same model|matched model|consistent|consistency|"
    r"repeatability|reliability|stability|hallucination|determinism|escalation|"
    r"handoff"
)


def normalize(title):
    return " ".join(re.findall(r"\w+", unicodedata.normalize("NFKC", title).casefold()))


def signal(title):
    return (DESK.search(title) and COMPARISON.search(title)) or (
        FRAMEWORK.search(title) and STABILITY.search(title)
    )


def records(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def replay(register, old, additions, supplemental, notes):
    rows = records(register)
    earlier = [r["ID"] for r in records(old)]
    added = [r["id"] for r in records(additions)]
    queued = {r["id"] for r in rows if r["priority"]}
    require(len(rows) == len({r["id"] for r in rows}), "Duplicate register IDs")
    require(len(queued) == len(earlier) + len(added), "Flag totals changed")
    require(queued == set(earlier + added), "Flagged queue mismatch")
    versions = defaultdict(set)
    signals = []
    for row in rows:
        title = normalize(row["title"])
        if title:
            versions[title].add(row["id"])
        if not row["priority"] and signal(title):
            signals.append(row["id"])
    require(signals == [r["id"] for r in records(supplemental)], "Title screen mismatch")
    ledger = records(notes)
    require([r["id"] for r in ledger] == added + signals, "Ledger membership mismatch")
    counts = Counter()
    for row in ledger:
        require(row["decision"] == "none" and row["formal_credit"] == "0",
                "This screen cannot award credit or decide eligibility")
        require(row["route_note"].strip(), "Empty preliminary note")
        level = row["source"].removeprefix("OPEN-").split("-")[0]
        if level == "repository":
            level = "description"
        require(level in {"methods", "abstract", "metadata", "description"}, "Unknown level")
        counts[level] += 1
    collisions = [ids for ids in versions.values() if len(ids) > 1]
    return dict(register_sha256=hashlib.sha256(register.read_bytes()).hexdigest(),
                groups=len(rows), flagged=len(queued), prior=len(earlier), added=len(added),
                additional_signals=len(signals), records_with_notes=len(ledger),
                evidence=dict(counts), canonical_collisions=len(collisions),
                touching_flags=sum(bool(ids & queued) for ids in collisions))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("register", "old", "additions", "supplemental", "notes"):
        parser.add_argument(name, type=Path)
    print(json.dumps(replay(**vars(parser.parse_args())), indent=2, sort_keys=True))

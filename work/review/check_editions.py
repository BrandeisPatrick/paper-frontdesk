"""Verify the candidate-link warning against saved public metadata, offline.

No article content or votes. A link or a title match grants no study credit.
Run from the project root using the command in CP1-locations.md.
"""
import json
import sys
from collections import Counter
from pathlib import Path

from .check_locations import checked, normalize, require, verify

INDEX = "db7de06e39d7a01f68e4283606433841b98b1c4c4a5fabb209474765d3c43129"


def check(root, register):
    verify(root, register)
    for line in checked(root / "pair-files.sha256", INDEX).splitlines():
        digest, name = line.split("  ")
        checked(root / name, digest)

    def rows(name):
        return [json.loads(s) for s in (root / name).read_text().splitlines()]

    def data(name):
        for batch in rows(name):
            require(batch["status"] == 200 and len(batch["inputs"]) == len(batch["results"]))
            yield from batch["results"]

    candidates = {v["oa"] for b in rows("version-locations.jsonl") for v in b["results"]}
    records = {r["id"]: r for r in data("editions-openalex.jsonl")}
    papers = {r["ref"].split("v")[0]: r for r in data("editions-arxiv.jsonl")}
    require(candidates == records.keys() and len(records) == 182 and len(papers) == 183)
    require({v for r in records.values() for v in r["linked"]} == papers.keys())
    require(Counter(len(r["linked"]) for r in records.values()) == {0: 1, 1: 179, 2: 2})

    pair = {r["name"]: r for r in rows("ijecs-links.jsonl")}
    x, y = pair["earlier"], pair["alternative"]
    require(x["status"] == y["status"] == 200 and x["doi"] != y["doi"] and
            all(x[field] and x[field] == y[field] for field in ("title", "authors", "location")))

    snapshots = rows("primary-pairs.json")[0]
    require(snapshots["status"] == 200)
    digests = {d["ref"]: d["digest"] for d in snapshots["data"]}
    require(digests["2606.16914v2"] == digests["2606.15420v2"] and
            digests["2606.16914v1"] != digests["2606.15420v1"])
    totals, extra, recomputed = Counter(), Counter(), {}
    for item in rows("work-links.jsonl"):
        if item["oa"] not in candidates:
            require(not item["additional_groups"])
            continue
        meta = records[item["oa"]]
        ref = item["ref"]
        if ref.startswith("10.48550/arxiv."):
            base = ref.split("arxiv.")[1]
            require(base in meta["linked"])
            p = papers[base]
            same = normalize(meta["title"]) == normalize(p["title"])
            kind = "normalized_title_agrees" if same else "title_differs"
            if len(meta["linked"]) == 2:
                require(not same)
                other = (set(meta["linked"]) - {base}).pop()
                require(p["authors"] == papers[other]["authors"])
                if base == "2606.16914":
                    require(other == "2606.15420" and meta["doi"].endswith(other) and
                            item["additional_groups"] == ["arxiv:" + other])
                    kind = "wrong_target_keep_separate"
                else:
                    require(base == "2505.13668" and other == "2510.14184" and
                            meta["doi"].casefold().endswith(papers[other]["doi"].casefold()))
                    kind = "mafa_preserve_both"
        else:
            require(ref == x["doi"].lower() and meta["doi"].endswith(y["doi"].lower())
                    and not meta["linked"])
            kind = "two_dois_same_landing_page"
        totals[kind] += 1
        if item["additional_groups"]:
            require(len(item["additional_groups"]) == 1)
            extra[kind] += 1
        require(ref not in recomputed)
        recomputed[ref] = kind
    stored = checked(root / "edition-flags.json",
                     "eae988818a10042992d8737649b39abc8e63033a67a77e0383e072a2dada318f")
    require(recomputed == json.loads(stored))
    require(sum(totals.values()) == 182 and sum(extra.values()) == 27)
    require(extra["wrong_target_keep_separate"] == 1)
    return dict(all_alternate_links=dict(totals), supplemental_candidates=dict(extra),
                rejected_associations=1, remaining_unconfirmed=sum(extra.values()) - 1)


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1]), Path(sys.argv[2])), sort_keys=True))

"""Replay public-citation access counts offline, printing only aggregates.

Pass the directory with the saved index and snapshots. Do not infer access,
eligibility, equality of studies or sample independence from identifier links.
No requests, article text, model input, test material, scores or credentials.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit
import csv
import json
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
PAPER = "5a2aad8fa725a0fdbe766b9d945a219139b38b96fb8d104d245dc06ab1b0679c"
INDEX = "3026b2905727154417ca4bd63c2e140f200ade3754e216647d8b6607c2d27875"
REGISTER = "188a4cd20ae3922c79b8a1b3e642a6ce4576265949e43b79afd510fdcea6f65d"


def require(ok):
    if not ok:
        raise ValueError("metadata inventory mismatch")


def checked(path, digest):
    b = path.read_bytes()
    require(sha256(b).hexdigest() == digest)
    return b.decode()


def normalize(s):
    return "".join(c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum())


def links():
    paper = checked(HERE.parents[1] / "paper/33-papers-kept.md", PAPER)
    rows = re.findall(r"^- \[(.*?)\]\((https?://.*?)\) \(", paper, re.M)
    urls = defaultdict(list)
    for title, link in rows:
        urls[link].append(title)
    require(len(rows) == 1905 and len(urls) == 1904)
    names = urls["https://doi.org/10.1515/zwf-2025-0007"]
    require(len(names) == 2)
    ids, preprints, other = {}, {}, []
    for url, titles in urls.items():
        u = urlsplit(url)
        s = u.path.strip("/")
        if u.hostname == "arxiv.org":
            s = "10.48550/arxiv." + s.removeprefix("abs/")
        if u.hostname in ("doi.org", "arxiv.org"):
            s = s.casefold()
            if s.startswith("10.48550/arxiv."):
                a = s.split("arxiv.")[1]
                s = re.sub(r"v\d+$", "", s)
                preprints[s] = a
            route = "doi"
        elif u.hostname in ("openalex.org", "pubmed.ncbi.nlm.nih.gov"):
            route = "openalex" if u.hostname == "openalex.org" else "pmid"
        else:
            other.append(url)
            continue
        require(s not in ids)
        ids[s] = (route, titles[0])
    require(len(ids) == 1898 and len(preprints) == 686 and len(other) == 6)
    return ids, preprints, other, names


def direct(k, r):
    return {"openalex": r["oa"], "doi": (r["doi"] or "").split("doi.org/")[-1].lower(),
            "pmid": (r["pmid"] or "").rstrip("/").split("/")[-1]}[k]


def previous_sets():
    rows = []
    for name, digest in (
        ("known_fit.csv", "9fefd3cb17257e0ddc8d03e9caa27c5286e969db072d512d33c2416e08614c96"),
        ("refs_fit.csv", "dd0385931b672b26eed8a1a4fc9b45d2700136a7a3d7b6e10e79a7dfc76fe2d7"),
    ):
        rows.append(list(csv.reader(checked(HERE / name, digest).splitlines(keepends=True))))
    return [dict(screened=len(x), historically_kept=sum(
        r[1] in ("design", "design0", "test") for r in x)) for x in rows]


def verify(root, register, *, save_link=None):
    index = checked(root / "locations.sha256", INDEX).splitlines()
    require(len(index) == 20)
    for line in index:
        digest, filename = line.split("  ")
        checked(root / filename, digest)

    def read(name):
        return json.loads((root / name).read_text())

    def batches(name):
        for line in (root / name).read_text().splitlines():
            d = json.loads(line)
            require(d.get("status") == 200 and "error" not in d and
                    d.get("total", len(d["results"])) == len(d["results"]))
            yield d

    cross = "ba6c794d9029706a9338948f5e251a1d0512773629bd4f96708984ba16e7d7c8"
    for line in checked(root / "matched-editions.sha256", cross).splitlines():
        digest, filename = line.split("  ")
        checked(root / filename, digest)
    records = {
        r["name"]: r for r in map(json.loads, (root / "mismatch-links.jsonl").read_text().splitlines())}
    require(len(records) == 5 and all(r["status"] == 200 for r in records.values()))
    authors = {r["ref"]: r["authors"] for r in records["both"]["preprints"]}
    editions = {"2407.04721v2": records["agri"], "2410.10136v2": records["faq"]}

    require(read("acl-check.jsonl")["status"] == 404 and
            read("other-locations.jsonl")["status"] == 429)
    ids, preprints, other, names = links()
    pair = read("zwf-title.json")
    require(pair["doi"].casefold() == "10.1515/zwf-2025-0007")
    require(set(names) == {pair["title"][0], pair["title"][0] + ": " + pair["subtitle"][0]})
    require(read("acl-alternate.json")["data"]["citation_pdf_url"] ==
            "https://aclanthology.org/2025.mtsummit-2.5.pdf")
    require("https://aclanthology.org/2025.mtsummit-2.5/" in other and
            sum(urlsplit(x).hostname == "www.semanticscholar.org" for x in other) == 5)
    oa, matched = {}, {}
    seen = []
    for b in batches("oa-inventory.jsonl"):
        seen.extend((b["route"], i) for i in b["inputs"])
        for r in b["results"]:
            require(r["oa"] not in oa)
            oa[r["oa"]] = r
            key = direct(b["route"], r)
            if key in b["inputs"]:
                require(key not in matched)
                matched[key] = r["oa"]
    require(Counter(seen) == Counter((z[0], k) for k, z in ids.items()))
    missing = set(ids) - matched.keys()
    seen = []
    for b in batches("version-locations.jsonl"):
        seen.extend(b["inputs"])
        for r in b["results"]:
            ident = r["oa"]
            require(ident in oa and r["doi"] == oa[ident]["doi"])
            hits = set(r["locations"]).intersection(b["inputs"])
            require(len(hits) == 1)
            key = hits.pop()
            require(key not in matched)
            matched[key] = ident
    require(Counter(seen) == Counter(missing) and
            Counter(matched.values()) == Counter(oa.keys()))
    require(set(ids).difference(matched) <= preprints.keys())

    old = read("arxiv-earlier.json")
    require(old["status"] == 200)
    earlier = {r["ref"]: r["title"] for r in old["results"]}
    changed = Counter()
    seen = []
    arxiv_dois = {}
    for b in batches("arxiv-locations.jsonl"):
        for r in b["results"]:
            key = "10.48550/arxiv." + re.sub(r"v\d+$", "", r["ref"])
            request = preprints[key]
            require(request in b["inputs"] and ("v" not in request or r["ref"] == request))
            require("https://arxiv.org/pdf/" + r["ref"] in r["pdfs"])
            seen.append(request)
            title = ids[key][1]
            if normalize(r["title"]) != normalize(title):
                if normalize(r["title"]) == normalize(title.replace(r"\tau", "τ")):
                    changed["notation"] += 1
                elif normalize(earlier.get(request + "v1", "")) == normalize(title):
                    changed["earlier_title"] += 1
                else:
                    issue = editions[r["ref"]]
                    require(authors[r["ref"]] == issue["authors"] and
                            normalize(issue["title"]) == normalize(title))
                    changed["publisher_title_same_authors"] += 1
            if r.get("doi"):
                arxiv_dois[key] = r["doi"].casefold()
    require(Counter(seen) == Counter(preprints.values()))
    require(len(seen) == len(set(seen)) == 686)

    # Reconcile stable identifiers to the supplemental register without
    # converting probable alternative editions into confirmed duplicate works.
    groups = {}
    for row in csv.DictReader(checked(register, REGISTER).splitlines(keepends=True)):
        for item in row["identifiers"].split():
            require(item not in groups)
            groups[item] = row["id"]
    prior, expanded = set(), set()
    mapped = {}
    for k in ids:
        raw = {"doi": "doi:", "openalex": "oa:", "pmid": "pmid:"}[ids[k][0]] + k
        terms = {raw}
        if k in preprints:
            terms.add("arxiv:" + k.split("arxiv.")[1])
        prior.update(groups[t] for t in terms if t in groups)
        if k in matched:
            terms.add("oa:" + matched[k])
            terms.add("doi:" + direct("doi", oa[matched[k]]))
        if k in arxiv_dois:
            terms.add("doi:" + arxiv_dois[k])
        mapped[k] = {groups[t] for t in terms if t in groups}
        expanded.update(mapped[k])
    digest = sha256()
    for k in sorted(mapped):
        row = dict(ref=k, oa=matched.get(k), groups=sorted(mapped[k]),
                   additional_groups=sorted(mapped[k] - prior))
        digest.update((json.dumps(row, sort_keys=True) + "\n").encode())
        if save_link is not None:
            save_link(k, row["oa"], row["groups"], row["additional_groups"])
    require(digest.hexdigest() ==
            "a80b8c7db06a85716e164ed3432b81ee40d3752b2359dc8eb5d28dba211521a3")
    nonarxiv = [oa[i] for k, i in matched.items() if k not in preprints]
    require(all(bool(r["oa_url"]) == (r["access_status"] != "closed") for r in nonarxiv))
    require(len(nonarxiv) == 1212)
    return dict(preexisting_checks=previous_sets(), rows=1905, distinct_links=1904, indexed=len(oa),
                matched_direct=len(ids)-len(missing), matched_by_location=len(matched) - (len(ids) - len(missing)),
                arxiv=len(seen), openalex_unmatched_resolved_by_arxiv=len(set(ids) - matched.keys()),
                explicit_versions=sum("v" in s for s in seen), title_checks=dict(changed),
                other_openalex_link=sum(bool(r["oa_url"]) for r in nonarxiv),
                other_openalex_closed=sum(not r["oa_url"] for r in nonarxiv),
                anthology=1, title_only_candidates=5,
                multiple_groups=sum(len(related) > 1 for related in mapped.values()),
                supplemental_original_groups=len(prior),
                supplemental_additional_candidates=len(expanded-prior))


if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1]), Path(sys.argv[2])), sort_keys=True))

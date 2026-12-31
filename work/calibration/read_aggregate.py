"""Read-only arithmetic check. Aggregate vote table only. No network or case data."""
from decimal import Decimal
from itertools import product
import json
from pathlib import Path
import sys


def summarize(record):
    votes = record["counts"]
    assert set(votes) == {"".join(v) for v in product("01", repeat=3)}
    assert all(len(pair) == 2 and all(type(n) is int and n >= 0 for n in pair)
               for pair in votes.values())
    assert record["n_families"] == 20
    assert len(set(record["judges"])) == 3

    def count(test):
        return [sum(n[i] for vote, n in votes.items() if test(vote)) for i in range(2)]

    assert count(lambda _: True) == [200, 400]
    single = [count(lambda v: v[i] == "1") for i in range(3)]
    panel = count(lambda v: v.count("1") >= 2)
    for name, pair in [("majority", panel), ("third", single[2])]:
        for metric, group, total in [("missed", 10, 200 - pair[0]),
                                      ("false_flags", 20, pair[1])]:
            counts = record[name + "_" + metric]
            assert len(counts) == 20 and sum(counts) == total
            assert all(type(n) is int and 0 <= n <= group for n in counts)

    def qualifies(pair):
        return pair[0] >= 186 and pair[1] <= 4

    charges = [sum(record[side + "_tokens"][i] *
                   Decimal(record["batch_usd_per_million_" + side][i])
                   for side in ("input", "output")) / 1000000 for i in range(3)]
    total = sum(charges) + Decimal(record["prior_usd"])
    assert total <= Decimal(record["ceiling_usd"])
    return dict(single=single, majority=panel, third=single[2],
                pair_disagreements=sum(count(lambda v: v[0] != v[1])),
                any_split=sum(count(lambda v: len(set(v)) > 1)),
                shared_pair_errors=[sum(n[i] for v, n in votes.items()
                                        if v[:2] == str(i) * 2) for i in range(2)],
                threshold_met=qualifies(panel) and qualifies(single[2]),
                charges=list(map(str, charges)), run_usd=str(sum(charges)),
                cumulative_usd=str(total), remaining_usd=str(Decimal(record["ceiling_usd"]) - total))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use ordinary Python so assertions run.")
    filename = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("aggregate-01.json")
    print(json.dumps(summarize(json.loads(Path(filename).read_text())), indent=2))

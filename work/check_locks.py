"""Flags quiet changes. Two rules:
1. A page listed in plan/locked.txt never changes. On a checkpoint page only the part above "## Result" is locked.
2. Lines in log/ and in plan/locked.txt are only added, never edited or removed.
A change that Pat agrees to is a NEW file (GOAL-v2.md), so the old one stays. This check cannot stop anyone; it makes an edit visible.

python3 work/check_locks.py [commit to compare with]     check (commit your work first)
python3 work/check_locks.py lock plan/GOAL.md            lock a page (only after Pat's yes)"""
import hashlib,pathlib,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parent.parent; LIST=ROOT/"plan/locked.txt"
git=lambda *a: subprocess.run(["git","-C",str(ROOT),*a],capture_output=True,text=True)
def fingerprint(path):
    t=(ROOT/path).read_text()
    if path.startswith("checkpoints/"): t=t.split("\n## Result")[0]
    return hashlib.sha256(t.encode()).hexdigest()
def main(a):
    if a[:1]==["lock"]:
        for p in a[1:]:
            if any(l.split()[1:]==[p] for l in LIST.read_text().splitlines()): sys.exit(p+" is already locked; write a new version as a new file")
            with open(LIST,"a") as o: o.write(fingerprint(p)+"  "+p+"\n")
        return print("locked:",*a[1:])
    bad=[]; n=0
    for l in LIST.read_text().splitlines():
        if not l.strip() or l.startswith("#"): continue
        h,p=l.split(None,1); n+=1
        if not (ROOT/p).exists(): bad.append("locked page is gone: "+p)
        elif fingerprint(p)!=h: bad.append("locked page was changed: "+p)
    base=a[0] if a else git("rev-parse","@{u}").stdout.strip()      # without a commit: compare with what is on GitHub
    if base and set(base)!={"0"}:
        d=git("diff","--unified=0","--no-renames",base,"HEAD","--","log","plan/locked.txt",":(exclude)log/runs.csv")   # runs.csv became runs.md on 28 Dec, before any run
        if d.returncode: bad.append("the earlier state "+base[:12]+" is gone: was the history rewritten?")
        else:
            f=""
            for l in d.stdout.splitlines():
                if l.startswith("--- "): f=l[6:]
                elif l.startswith("-"): bad.append(f"line edited or removed in {f}: {l[1:90]}")
    print(*("PROBLEM: "+b for b in bad),sep="\n") if bad else print(f"fine: {n} locked pages unchanged"+(f", nothing removed from the log since {base[:7]}" if base.strip("0") else ", log not compared"))
    sys.exit(1 if bad else 0)
if __name__=="__main__": main(sys.argv[1:])

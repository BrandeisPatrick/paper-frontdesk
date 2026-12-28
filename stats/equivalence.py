"""Chance of the verdict 'the framework hardly matters' when it truly makes no difference.
Paired questions; margin 3 points; no AI calls. Two-sided 95% range, and the 90% range usual in equivalence tests."""
import numpy as np
rng=np.random.default_rng(27)
R=4000
def sim(p,shared,n=400,k=4,z=1.96,m=.03):
    # share `shared` of a question's error chance is common to all ways (hard questions)
    ok1=ok4=0
    a,b=p*(1/shared-1),(1-p)*(1/shared-1)
    for _ in range(R):
        q=rng.beta(a,b,n)
        x=rng.random((k+1,n))<q
        d=x[1:].astype(float)-x[0]
        mean=d.mean(1); se=np.sqrt((d.var(1,ddof=1)*n+1)/n/n)  # small add-on so zero gaps do not give zero width
        good=np.abs(mean)+z*se<m
        ok1+=good[0]; ok4+=good.all()
    return ok1/R,ok4/R
for p in (.005,.01,.02,.03,.05):
    for s in (.2,.5):
        a,b=sim(p,s),sim(p,s,z=1.645)
        print(f"true rate {p:.1%} shared {s}: 95% range one {a[0]:.2f} all four {a[1]:.2f} | 90% range one {b[0]:.2f} all four {b[1]:.2f}")

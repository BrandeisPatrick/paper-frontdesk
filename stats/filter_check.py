"""The check "better, or only quieter": the design that answers more is cut by its own sureness until both answer the same share of the 400 answerable questions.
Then false answers per question are compared (95% range, paired). Three verdicts: proven better than the filter; proven less than 3 points better; cannot tell. No AI call."""
import numpy as np
from scipy.stats import norm
rng=np.random.default_rng(9); R=3000; N=400; same=.5
def run(a,b,less,auc,quiet=False):
    """a: false share of the simple design; b: of the new one; less: how much smaller the share is that the new one answers; auc: how well sureness separates false from right"""
    base=.94; mu=norm.ppf(auc)*2**.5
    u=rng.random((R,N)); false=u<a; ans=(u<base)                       # simple design: answers 94%, a of all are false
    sure=rng.normal(size=(R,N))+np.where(false,0,mu); sure[~ans]=-99
    keep=int(round((base-less)*N)); cut=np.sort(sure,1)[:,N-keep][:,None]; ff=false&(sure>=cut)
    if quiet:                                                          # the new design IS such a filter, with its own luck
        v=np.where(rng.random((R,N))<same,u,rng.random((R,N))); f2=v<a; s2=rng.normal(size=(R,N))+np.where(f2,0,mu); s2[v>=base]=-99
        g=f2&(s2>=np.sort(s2,1)[:,N-keep][:,None])
    else: v=np.where(rng.random((R,N))<same,u,rng.random((R,N))); g=v<b
    d=ff*1.-g; m=d.mean(1); se=np.sqrt(d.var(1,ddof=1)/N+1/N**2); lo=m-1.96*se>0; hi=m+1.96*se<.03
    return ff.mean(),g.mean(),lo.mean(),(hi&~lo).mean(),1-(lo|hi).mean()
print("case | false after filter, false new | proven better | proven not much better | cannot tell")
for a,b in ((.10,.03),(.05,.01),(.10,.05),(.05,.02),(.10,None),(.05,None)):
    for less in (.03,.06):
        for auc in (.65,.80):
            r=run(a,b or 0,less,auc,b is None); t=f"{a:.0%} to {b:.0%}" if b else f"only quieter, {a:.0%} false"
            print(f"  {t}, {less:.0%} fewer answered, sureness {auc}: {r[0]:.1%}, {r[1]:.1%} | {r[2]:.0%} | {r[3]:.0%} | {r[4]:.0%}")

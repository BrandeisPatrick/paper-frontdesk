"""What 400 answerable questions show when DESIGNS are compared with one prompt (six comparisons), and toolkits with their hand-built twin (four). No AI call."""
import numpy as np
from scipy.stats import norm
rng=np.random.default_rng(11); R=4000; N=400
zh=norm.ppf(1-.05/6/2)
def pair(p0,p1,shared=.35):
    """same questions, error chance per question partly shared"""
    c=1/shared-1; u=rng.random((R,N)); 
    q0=rng.beta(p0*c,(1-p0)*c,(R,N)); f=p1/p0; q1=np.clip(q0*f,0,1) if f<=1 else 1-(1-q0)*(1-p1)/(1-p0)
    return (rng.random((R,N))<q0).astype(float),(rng.random((R,N))<q1).astype(float)
print("Design cuts invented facts from a to b: found at 95% alone / with correction for six")
for a,b in ((.10,.05),(.10,.03),(.08,.03),(.05,.02),(.05,.01),(.03,.01)):
    x,y=pair(a,b); d=x-y; m=d.mean(1); s=np.sqrt(d.var(1,ddof=1)/N+1/N**2)
    print(f"  {a:.0%} -> {b:.0%}: {np.mean(m-1.96*s>0):.0%} / {np.mean(m-zh*s>0):.0%}")
print("Same, one desk only (80 questions)")
N=80
for a,b in ((.10,.02),(.20,.05)):
    x,y=pair(a,b); d=x-y; m=d.mean(1); s=np.sqrt(d.var(1,ddof=1)/N+1/N**2); print(f"  {a:.0%} -> {b:.0%}: {np.mean(m-1.96*s>0):.0%} / {np.mean(m-zh*s>0):.0%}")

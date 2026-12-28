"""Chance that the main test calls a really better design "better" (seven comparisons, corrected). False answers count on all 640 questions:
400 answerable, 240 unclear or for a person. The design is truly EQUAL on the other three points; answers that are no longer false become incomplete ones.
No AI call. Second version, 27 Dec 2026, 22:20: the first one made the better design also better on the other points (a critic's finding)."""
import numpy as np
from scipy.stats import norm
rng=np.random.default_rng(5); R=6000; K=7; zh=norm.ppf(1-.05/K/2)
def two(p,q,n,same=.5):
    u=rng.random((R,n)); v=np.where(rng.random((R,n))<same,u,rng.random((R,n)))
    return np.searchsorted(np.cumsum(p)[:-1],u),np.searchsorted(np.cumsum(q)[:-1],v)
def low(d,n,z): m=d.mean(1); return m-z*np.sqrt(d.var(1,ddof=1)/n+1/n**2)
def run(a,b,hand,worse=0.):
    """hand: share of the false rate that also holds for the 240 other questions; worse: true loss in right and complete answers"""
    p=[a,.10,.06,1-a-.16]; q=[b,.10+a-b+worse,.06,1-a-.16-worse]      # 0 false, 1 incomplete, 2 needless call or ask-back, 3 right and complete
    x,y=two(p,q,400); s,t=two([a*hand,.05+a-a*hand,.95-a],[b*hand,.05+a-b*hand,.95-a],240)   # 0 false, 1 other miss, 2 passed on or asked back
    f4=(x==0)*1.-(y==0); f=np.concatenate([f4,(s==0)*1.-(t==0)],1)
    c=[(x==2)*1.-(y==2),(y==3)*1.-(x==3),(t==2)*1.-(s==2)]; seen=np.all([d.mean(1)>=-.03 for d in c],0)
    fw=low(f,640,zh)>0; return (low(f4,400,zh)>0).mean(),fw.mean(),(fw&seen).mean(),(c[1].mean(1)>=-.03).mean()
if __name__=="__main__":
    print("from -> to | 400 alone | 640 alone | all four, as measured | all four if questions for a person draw no false answers")
    for a,b in ((.10,.03),(.05,.01),(.10,.05),(.05,.02)):
        r=run(a,b,1); z=run(a,b,0); print(f"  {a:.0%} -> {b:.0%}: {r[0]:.0%} | {r[1]:.0%} | {r[2]:.0%} | {z[2]:.0%}")
    for w in (.03,.05): print(f"  a design truly {w:.0%} worse on right and complete answers passes that limit in {run(.10,.05,1,w)[3]:.0%} of tests")

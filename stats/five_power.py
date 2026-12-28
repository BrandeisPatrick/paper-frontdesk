"""Version 8: chance to call a really better framework "better", with the errors of the AI judges.
Open questions: five comparisons, locked questions: two. 640 questions, 400 of them answerable; equal on the other three points. No AI call."""
import numpy as np
from scipy.stats import norm
rng=np.random.default_rng(8); R=6000
def pair(p,q,n,same=.5):
    u=rng.random((R,n)); v=np.where(rng.random((R,n))<same,u,rng.random((R,n)))
    return np.searchsorted(np.cumsum(p)[:-1],u),np.searchsorted(np.cumsum(q)[:-1],v)
def seen(x,miss,alarm): r=rng.random(x.shape); return np.where(x==0,r>=miss,r<alarm)*1.
def low(d,z): n=d.shape[1]; m=d.mean(1); return m-z*np.sqrt(d.var(1,ddof=1)/n+1/n**2)
def run(a,b,K,hand,miss=.05,alarm=.005):
    z=norm.ppf(1-.05/K/2)
    x,y=pair([a,.10,.06,1-a-.16],[b,.10+a-b,.06,1-a-.16],400); s,t=pair([a*hand,.05+a-a*hand,.95-a],[b*hand,.05+a-b*hand,.95-a],240)
    f=np.concatenate([seen(x,miss,alarm)-seen(y,miss,alarm),seen(s,miss,alarm)-seen(t,miss,alarm)],1); fw=low(f,z)>0
    c=[(x==2)*1.-(y==2),(y==3)*1.-(x==3),(t==2)*1.-(s==2)]; ok=np.all([d.mean(1)>=-.03 for d in c],0)
    return fw.mean(),(fw&ok).mean()
if __name__=="__main__":
    for K,n in ((5,"open"),(2,"locked")):
        print(n)
        for a,b in ((.10,.03),(.05,.01),(.10,.05),(.05,.02),(.03,.01),(.03,.015)):
            r=[run(a,b,K,h) for h in (0,1)]; w=[run(a,b,K,h,.05,.02) for h in (0,1)]
            print(f"  {a:.1%} -> {b:.1%}: proven {r[0][0]:.0%} to {r[1][0]:.0%}, all four {r[0][1]:.0%} to {r[1][1]:.0%} | with 2% false alarms proven {w[0][0]:.0%} to {w[1][0]:.0%}")
    for w in (.03,.05):
        x,y=pair([.10,.10,.06,.74],[.05,.15+w,.06,.74-w],400); print(f"truly {w:.0%} worse on right and complete answers passes that limit in {(((y==3)*1.-(x==3)).mean(1)>=-.03).mean():.0%} of tests")

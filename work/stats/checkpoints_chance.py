"""Chances behind the pass rules of the proposed checkpoints (version 10). No AI call."""
import numpy as np
from scipy.stats import binom,norm
from five_power import low,run
rng=np.random.default_rng(11); atl=lambda k,n,p: 1-binom.cdf(k-1,n,p)
print("1  54 of 60 found:",{p:f"{atl(54,60,p):.0%}" for p in (.8,.85,.9,.95)}," 48 of 60 same design:",{p:f"{atl(48,60,p):.0%}" for p in (.6,.7,.8,.9)})
print("2a judges that miss m and wrongly flag f pass: old rule 190 of 200 and 1 of 200, new rule 186 of 200 and 4 of 400")
for m,f in ((.05,.005),(.03,.005),(.05,.01),(.10,.005),(.05,.02)): print(f"   misses {m:.0%}, wrong flags {f:.1%}: {atl(190,200,1-m)*binom.cdf(1,200,f):.0%} -> {atl(186,200,1-m)*binom.cdf(4,400,f):.0%}")
print("2b 16 of 20 wrong facts noticed:",{p:f"{atl(16,20,p):.0%}" for p in (.6,.8,.9,.95)})
print("3  go from 13 false of 320:",{p:f"{atl(13,320,p):.0%}" for p in (.015,.02,.025,.03,.04,.05,.06)})
print("   old early check, fewer than 3 false in 80 stops:",{p:f"{binom.cdf(2,80,p):.0%}" for p in (.01,.025,.05,.08)})
print("4  acts in 16 of 20 and quiet in 16 of 20:",{p:f"{atl(16,20,p)**2:.0%}" for p in (.7,.8,.9,.95)}," judges find 34 of 40 in framework answers:",{p:f"{atl(34,40,p):.0%}" for p in (.7,.8,.9,.95)})
print("5  chance of 'better' for a framework that removes 80, 65, 50% of the false answers, six comparisons:")
for o in (.025,.04,.05,.06,.08):
    print(f"   plain prompt {o:.1%}:",[f"{min(run(a,a*(1-c),6,h)[1] for a,h in ((o*1.6,0),(o,1))):.0%}" for c in (.8,.65,.5)])
def paired(a,b,n,K,R=8000,same=.5):
    u=rng.random((R,n)); q=rng.random((R,n))<same; v=np.where(q,u,rng.random((R,n))); return np.mean(low((u<a)*1.-(v<b),norm.ppf(1-.05/K/2))>0)
print("5  framework proven less often false than the second look (640, five comparisons):",{f"{a:.1%} -> {b:.1%}":f"{paired(a,b,640,5):.0%}" for a,b in ((.03,.015),(.04,.01),(.05,.02),(.03,.03))})
print("7  a part proven on 100 new questions about its cause:",{f"{a:.0%} -> {b:.0%}":f"{paired(a,b,100,1):.0%}" for a,b in ((.25,.10),(.25,.15),(.25,.25),(.15,.05))})
print("8  ours proven less often false, 640 locked, four comparisons:",{f"{a:.1%} -> {b:.1%}":f"{paired(a,b,640,4):.0%}" for a,b in ((.05,.015),(.05,.025),(.03,.015),(.02,.015))})

"""Chance that an agent is called 'met' (at most 2 counted errors in 400) when some right answers are flagged by mistake.
Ten agents, all at the same true rate. The owner reads `read` flags (random order) on the 400 answerable questions; a read wrong flag is dropped, an unread flag counts as an error.
Cautious: every flag rests on the judges alone (in practice the program settles many). No AI call."""
import numpy as np
rng=np.random.default_rng(29); R=20000; N=400; K=10
print("true rate, wrong flags -> chance of met when reading 60 / 160; flags in total")
for t in (.005,.01):
    for w in (0,.005,.01,.02):
        true=rng.binomial(N,t,(R,K)); wrong=rng.binomial(N-true,w); tot=(true+wrong).sum(1); out=[]
        for read in (60,160):
            share=np.minimum(1,read/np.maximum(tot,1))[:,None]
            left=rng.binomial(wrong,1-share)          # wrong flags nobody read
            out.append(((true+left)<=2).mean())
        print(f"  {t:.1%}, {w:.1%}: {out[0]:.0%} / {out[1]:.0%}; about {tot.mean():.0f} flags")
print("control: gap of at least 3 points with range above 0")
for p in (.01,.02,.04):
    q=rng.beta(p*1.5,(1-p)*1.5,(4000,400)); a=(rng.random(q.shape)<q)*1.; b=(rng.random(q.shape)<q)*1.; b[:,:20]=np.maximum(b[:,:20],rng.random((4000,20))<.9)
    d=b-a; m=d.mean(1); se=np.sqrt((d.var(1,ddof=1)*400+1)/400/400); print(f"  20 planted, base {p:.0%}: {np.mean((m>=.03)&(m-1.96*se>0)):.0%}, range above 0 only: {np.mean(m-1.96*se>0):.0%}")

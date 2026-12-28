"""Arithmetic behind notes/04-consistency.md section 3 (27 Dec 2026). Simulated numbers only: no AI model is called.
Part 1: Wilson and bootstrap widths. Part 2: chance of confirming 95% and of seeing a gap between two set-ups."""
import numpy as np, math
rng=np.random.default_rng(20261227)
def wilson(k,n,z=1.959964):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return c-h,c+h
print("Wilson, question level (each question = all tries same or not)")
for n in (50,100,150,200):
    for p in (1.0,.98,.95,.90,.80):
        k=round(p*n); lo,hi=wilson(k,n); print(n,k,f"{100*k/n:.1f}% [{100*lo:.1f},{100*hi:.1f}] width {100*(hi-lo):.1f}")
print("zero-failure n needed: wilson2s", math.ceil(19*1.959964**2), "wilson1s",math.ceil(19*1.644854**2),"exact1s",math.ceil(math.log(.05)/math.log(.95)),"exact2s",math.ceil(math.log(.025)/math.log(.95)))
for n in (100,150,200,300,400):
    for k in range(n,0,-1):
        if wilson(k,n)[0]<.95: print("n",n,"max failures with Wilson 2-sided lower>=95%:",n-k-1); break
print("naive Wilson 950/1000", wilson(950,1000), "950/1000 widths")
for p in (.001,.0026,.005,.01,.02,.05): print("per-answer slip",p,"P(all 20 same)",round((1-p)**20,3),"all 10",round((1-p)**10,3))
# simulation: question types
def gen(Q,W,R,share_unst,a,b,conc,rng):
    """slip matrix: returns labels QxWxR, 0 usual, 1.. alternative"""
    unst=rng.random(Q)<share_unst
    u=np.where(unst,rng.beta(a,b,Q),0.002)
    if conc is None: pw=np.repeat(u[:,None],W,1)
    else: pw=rng.beta(np.maximum(u[:,None]*conc,1e-6),np.maximum((1-u[:,None])*conc,1e-6),(Q,W))
    slip=rng.random((Q,W,R))<pw[:,:,None]
    alt=1+(rng.random((Q,W,R))<.3)  # 2 alternative answers
    return np.where(slip,alt,0)
def modal(l):
    x=l.reshape(l.shape[0],-1); c=np.stack([(x==v).sum(1) for v in (0,1,2)],1); return c.max(1)/x.shape[1]
def strict(l):
    x=l.reshape(l.shape[0],-1); return (x==x[:,:1]).all(1).astype(float)
def pairs(l):
    Q,W,R=l.shape; x=l.reshape(Q,-1); w=np.repeat(np.arange(W),R)
    same=(x[:,:,None]==x[:,None,:]); iu=np.triu_indices(W*R,1); s=same[:,iu[0],iu[1]]; sw=w[iu[0]]==w[iu[1]]
    return (s[:,sw].mean(1) if sw.any() else np.full(Q,np.nan)), s[:,~sw].mean(1)
def boot(s,B=2000):
    n=len(s); m=s[rng.integers(0,n,(B,n))].mean(1); return np.quantile(m,[.025,.975])
scen={"~95% usual":(.20,1.5,4.0,3),"~98% usual":(.08,1.5,4.0,3),"~90% usual":(.38,1.5,4.0,3)}
for name,(su,a,b,c) in scen.items():
    big=gen(60000,5,4,su,a,b,c,rng); t=modal(big).mean(); ts=strict(big).mean(); pw,pb=pairs(big[:20000])
    sd=modal(big).std(); p=t; icc=(sd**2-p*(1-p)/20)/(p*(1-p)-p*(1-p)/20)
    print(f"\n{name}: true usual-answer {100*t:.1f}, all-20-same {100*ts:.1f}, same-wording pair {100*pw.mean():.1f}, reworded pair {100*pb.mean():.1f}, question SD {sd:.3f}, ICC~{icc:.2f}, deff {1+19*icc:.1f}")
    for W,R in ((5,4),(5,2),(5,1)):
        tt=modal(gen(60000,W,R,su,a,b,c,rng)).mean()
        for Q in (50,100,150,200):
            w=[];cov=0;wt=0;covt=0;N=400
            for _ in range(N):
                s=modal(gen(Q,W,R,su,a,b,c,rng)); lo,hi=boot(s,1000); w.append(hi-lo); cov+=lo<=tt<=hi
            print(f"  {Q}q x{W}w x{R}t = {Q*W*R} answers: mean width {100*np.mean(w):.1f} pts (+/-{50*np.mean(w):.1f}), coverage {100*cov/N:.0f}%")

# ---------------- Part 2 ----------------
import numpy as np, math
rng=np.random.default_rng(7)
def beta(m,c,size): return rng.beta(np.maximum(m*c,1e-6),np.maximum((1-m)*c,1e-6),size)
def scores(u,W,R):
    pw=rng.beta(np.maximum(u[:,None]*3,1e-6),np.maximum((1-u[:,None])*3,1e-6),(len(u),W))
    s=(rng.random((len(u),W,R))<pw[:,:,None]).reshape(len(u),-1).mean(1); return np.maximum(s,1-s)
def cib(d,B=1000):
    m=d[rng.integers(0,len(d),(B,len(d)))].mean(1); return np.quantile(m,[.025,.975])
base=lambda Q,sh: np.where(rng.random(Q)<sh,rng.beta(1.5,4,Q),.002)
print("P(lower bound of 95% bootstrap interval >=95%) by true rate, 5 wordings x 2 tries")
for sh in (.02,.04,.08,.12,.16):
    t=scores(base(80000,sh),5,2).mean()
    print(f" true {100*t:.1f}%:",{Q:round(np.mean([cib(scores(base(Q,sh),5,2))[0]>=.95 for _ in range(300)]),2) for Q in (50,100,150,200)}, " P(point>=95%):",{Q:round(np.mean([scores(base(Q,sh),5,2).mean()>=.95 for _ in range(600)]),2) for Q in (50,100,150,200)})
print("paired difference between two set-ups: A share unstable .12, B adds instability; half the unstable questions shared")
for add in (.08,.12,.20):
    d=[]
    for Q in (50,100,150,200):
        det=0;w=[];N=300;dt=[]
        for _ in range(N):
            hard=rng.random(Q)<.08; ea=rng.random(Q)<.04; eb=rng.random(Q)<.04+add
            u0=rng.beta(1.5,4,Q); ua=np.where(hard|ea,u0,.002); ub=np.where(hard|eb,rng.beta(1.5,4,Q)*.5+u0*.5,.002)
            x=scores(ua,5,2)-scores(ub,5,2); lo,hi=cib(x); det+=lo>0; w.append(hi-lo); dt.append(x.mean())
        d.append((Q,f"diff {100*np.mean(dt):.1f}",f"+/-{50*np.mean(w):.1f}",f"detected {100*det/N:.0f}%"))
    print(d)

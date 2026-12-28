"""Numbers for the plan after critic round 1. No network, no AI call."""
import numpy as np
from scipy.stats import beta
def ci(k,n): return (0 if k==0 else beta.ppf(.025,k,n-k+1)),(1 if k==n else beta.ppf(.975,k+1,n-k))
print("1. 'Met' after allowing for missed errors: upper limit of k/400 divided by lower limit of the catch rate on 200 known-wrong answers")
for c in (200,198,196,194,192,190,188,186,180):
    lo=ci(c,200)[0]; print(f"  caught {c}/200 (at least {100*lo:.1f}%):", " ".join(f"{k}/400->{100*ci(k,400)[1]/lo:.2f}%" for k in (0,1,2,3)))
rng=np.random.default_rng(28); R=4000
def paired(p,shared,extra=0,n=400,k=4,z=1.96):
    a,b=p*(1/shared-1),(1-p)*(1/shared-1); out=[]
    q=rng.beta(a,b,(R,n)); base=rng.random((R,n))<q
    d=np.stack([(rng.random((R,n))<q).astype(float)-base for _ in range(k)])
    return d
def inside(d,m,z=1.96):
    n=d.shape[-1]; mean=d.mean(-1); se=np.sqrt((d.var(-1,ddof=1)*n+1)/n/n) if set(np.unique(d))<= {-1,0,1} else np.sqrt(d.var(-1,ddof=1)/n)
    return (np.abs(mean)+z*se<m).all(0)
def same(level,n,k=4,share=.5):
    """usual-answer rate: a question is unsteady with chance u; an unsteady one gives its usual answer about 70% of the time, 10 answers each"""
    u=(1-level)/.28; common=rng.random((R,1,n))
    own=rng.random((R,k+1,n)); pick=rng.random((R,k+1,n))<share
    unsteady=np.where(pick,common,own)<u
    x=np.where(unsteady,np.maximum(rng.binomial(10,.7,(R,k+1,n)),5)/10,1.0)
    return np.moveaxis(x[:,1:]-x[:,:1],1,0)
print("2. Chance that all four frameworks are shown to lie within the margin when nothing differs")
F={p:[inside(paired(p,s),.03).mean() for s in (.2,.5)] for p in (.01,.02,.03,.05)}
for p,v in F.items(): print(f"  invented facts {p:.0%}, 3 points: {v[0]:.0%} to {v[1]:.0%}")
for n in (150,200):
    for l in (.99,.98,.97,.95,.93):
        d=[same(l,n,share=s) for s in (.3,.7)]
        print(f"  same facts {l:.0%}, {n} questions: 3 points {inside(d[0],.03).mean():.0%} to {inside(d[1],.03).mean():.0%}; 5 points {inside(d[0],.05).mean():.0%} to {inside(d[1],.05).mean():.0%}")
print("3. Control with 32 of 400 questions touched by a planted wrong fact, 90% of them answered wrongly")
for p in (.01,.02,.04):
    for touched in (24,32):
        q=rng.beta(p*1.5,(1-p)*1.5,(R,400)); a=(rng.random((R,400))<q).astype(float); b=(rng.random((R,400))<q).astype(float)
        b[:,:touched]=np.maximum(b[:,:touched],rng.random((R,touched))<.9)
        d=b-a; m=d.mean(1); se=np.sqrt((d.var(1,ddof=1)*400+1)/400/400)
        print(f"  base {p:.0%}, {touched} touched: gap at least 3 points and range above 0 in {np.mean((m>=.03)&(m-1.96*se>0)):.0%}")
print("4. Sizes and cost")
PER=640+1500; CALL_IN,CALL_OUT,CALLS=6000,200,2.5; JIN,JOUT=7500,300; JUDGED=640+100
api=lambda n,i,o,pi,po: n*(i*pi+o*po)/1e6
P={"luna":(.10,.50),"terra":(1.0,5.0),"ds":(.098,.294),"hyd":(1.5,7.5),"mistral":(.084,.24)}
def gpu(n,tps,rate,setup): h=n*CALLS*CALL_OUT/tps/3600+setup; return f"{h:.1f} h ${h*rate:.0f}"
j=lambda n,*m: sum(api(n,JIN,JOUT,*P[x]) for x in m)
n=11*214; print(f" pilot 11 ways {n:,} answers: PRO {gpu(n,525,2.69,1.5)}, Ada {gpu(n,264,1.09,1.5)}; judges cheap {j(11*74+400+318,'ds','luna'):.1f}, terra {j(11*74+400+318,'ds','terra'):.1f}")
n=11*PER; nj=11*JUDGED; print(f" main 11 ways {n:,} answers, {nj:,} judged: PRO {gpu(n,525,2.69,3)}, Ada {gpu(n,264,1.09,3)}; judges cheap {j(nj,'ds','luna'):.0f}, terra {j(nj,'ds','terra'):.0f}, third judge on 15% {j(nj*.15,'mistral'):.1f}")
n=6*PER; nj=6*JUDGED; print(f" model 2, 6 ways {n:,}: PRO at Gemma speed {gpu(n,230,2.69,3)}; judges cheap {j(nj,'ds','luna'):.0f}, terra {j(nj,'ds','terra'):.0f}")
print(f" closed, 6 ways {n:,}: agent list {api(n*CALLS,CALL_IN,CALL_OUT,*P['luna']):.0f}; judges cheap {j(nj,'ds','mistral'):.0f}, hydrogen {j(nj,'ds','hyd'):.0f}")

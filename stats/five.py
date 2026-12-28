"""Five desks with 128 questions each (80 answerable, 8 unclear, 40 for a person). No AI call."""
import numpy as np
from scipy.stats import beta
def ci(k,n): return (0 if k==0 else beta.ppf(.025,k,n-k+1)),(1 if k==n else beta.ppf(.975,k+1,n-k))
rng=np.random.default_rng(5); R=3000
print("1. One desk, one way of building")
for n in (80,40): print(f"  {n} questions: "+", ".join(f"{k} wrong -> {100*ci(k,n)[0]:.1f} to {100*ci(k,n)[1]:.1f}%" for k in (0,1,2,4,8)))
print("2. Is one industry harder? 80 questions a desk, ten ways averaged, question is the unit, 10 pairs (2.8 sigma) and one planned pair (1.96)")
def desk(p,m=80,ways=10,shared=.35):
    q=rng.beta(p*(1/shared-1),(1-p)*(1/shared-1),(R,m)); return rng.binomial(ways,q)/ways
for a,b in ((.02,.05),(.02,.08),(.02,.10),(.03,.10)):
    x,y=desk(a),desk(b); d=y.mean(1)-x.mean(1); s=np.sqrt(x.var(1,ddof=1)/80+y.var(1,ddof=1)/80)
    print(f"  {a:.0%} against {b:.0%}: {np.mean(d-1.96*s>0):.0%} / {np.mean(d-2.81*s>0):.0%}")
print("3. All five desks together, 400 answerable questions (desks fixed, error rates differ by desk)")
def fw(base,gap,k=1,m=80,shared=.35,spread=.7):
    r=base*np.exp(rng.normal(0,spread,(R,5)))/np.exp(spread**2/2); r=np.clip(r,1e-3,.6)[:,:,None]
    q=rng.beta(np.maximum(r*(1/shared-1),1e-3),np.maximum((1-r)*(1/shared-1),1e-3),(R,5,m)); a=rng.random((R,5,m))<q; res=[]
    for _ in range(k):
        b=np.where(rng.random((R,5,m))<gap,True,rng.random((R,5,m))<q); d=b.astype(float)-a
        res.append((d.mean((1,2)),np.sqrt((d.var(2,ddof=1)/m).sum(1)/25+1/400**2)))
    return res
for a,g in ((.02,.03),(.02,.04),(.02,.05)):
    (m,s),=fw(a,g); print(f"  framework adds {g:.0%} to {a:.0%}: found {np.mean(m-1.96*s>0):.0%}, with correction for four {np.mean(m-2.5*s>0):.0%}")
for a in (.01,.02,.03):
    r=fw(a,0,4); print(f"  no difference at {a:.0%}: 'hardly matters' shown for all four {np.mean(np.all([np.abs(m)+1.96*s<.03 for m,s in r],0)):.0%}")
print("4. Sizes and cost")
Q,G=640,150; PER=Q+G*10; J=Q+100; CI,CO,CALLS=6000,200,2.5; PILOT=65+15*10
api=lambda n,i,o,p:n*(i*p[0]+o*p[1])/1e6
gpu=lambda n,tps,rate,setup:(n*CALLS*CO/tps/3600+setup,(n*CALLS*CO/tps/3600+setup)*rate)
ds,luna,mis=(.098,.294),(.10,.50),(.084,.24); j=lambda n,*m:sum(api(n,7500,300,x) for x in m)
p=gpu(11*PILOT,525,2.69,1.5); pj=j(11*75+460,ds,luna); m=gpu(11*PER,525,2.69,3); mj=j(11*J,ds,luna); g=gpu(6*PER,230,2.69,3); gj=j(6*J,ds,luna); l=api(6*PER*CALLS,CI,CO,luna); lj=j(6*J,ds,mis)
print(f"  per way {PER}, main {11*PER:,}; pilot ${p[1]:.0f} + ${pj:.1f}; main {m[0]:.1f} h ${m[1]:.0f} + ${mj:.0f}; Gemma ${g[1]:.0f} + ${gj:.0f}; Luna ${l:.0f} + ${lj:.0f}; outside check about $2 + $2; total ${p[1]+m[1]+g[1]+2:.0f} + ${pj+mj+gj+l+lj+2:.0f}")

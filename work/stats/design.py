import numpy as np
from scipy.stats import beta, binom, norm
def cp(k,n,a=0.05):
    lo=0 if k==0 else beta.ppf(a/2,k,n-k+1); hi=1 if k==n else beta.ppf(1-a/2,k+1,n-k); return lo,hi
def up1(k,n,a=0.05): return beta.ppf(1-a,k+1,n-k)
def lo1(k,n,a=0.05): return 0 if k==0 else beta.ppf(a,k,n-k+1)
print("At most 2%: largest number of errors k with one-sided 95% upper bound <=2%, and observed target k<=2%")
for n in (150,200,300,400,500,600,800):
    ks=[k for k in range(n) if up1(k,n)<=0.02]
    kmax=max(ks) if ks else None
    obs=int(0.02*n)
    p_pass={p:(binom.cdf(kmax,n,p) if kmax is not None else 0) for p in (0.002,0.005,0.01)}
    print(n,"proof needs k<=",kmax,"| observed rule k<=",obs,"CI",[round(100*x,1) for x in cp(obs,n)],"| pass prob if true .2/.5/1%:",{k:round(float(v),2) for k,v in p_pass.items()})
print("0 errors of n, two-sided:",{n:round(100*cp(0,n)[1],2) for n in(50,100,150,200,300,400)})
print("At least 95% handed over")
for n in (50,100,150,200,300):
    ks=[k for k in range(n+1) if lo1(k,n)>=0.95]
    print(n,"proof needs >=",min(ks) if ks else None,"of",n,"| observed rule",int(np.ceil(.95*n)),"CI",[round(100*x,1) for x in cp(int(np.ceil(.95*n)),n)], "| pass if true 98/99%:",[round(float(binom.sf(min(ks)-1,n,p)),2) if ks else 0 for p in(.98,.99)])
# paired comparison power: McNemar exact, discordant probabilities b (framework worse), c
rng=np.random.default_rng(1)
from scipy.stats import binomtest
def power(n,pb,pc,a,R=4000):
    out=0
    x=rng.multinomial(n,[pb,pc,1-pb-pc],size=R)
    for b,c,_ in x:
        if b+c and binomtest(int(b),int(b+c),.5).pvalue<a: out+=1
    return out/R
print("Paired power: plain prompt errs p0, framework errs p0+d, half of p0 shared")
for n in (200,300,400,600):
    for p0,d in ((.02,.03),(.02,.05),(.05,.05),(.05,.07),(.10,.07)):
        pc=p0/2; pb=p0/2+d
        print(n,p0,d,"alpha .05:",power(n,pb,pc,.05),"alpha .05/4:",power(n,pb,pc,.0125))
# equivalence: CI half-width for a paired difference
print("Paired difference 90% CI half-width (points)")
for n in (200,300,400,600,800):
    for disc in (.02,.04,.08):
        print(n,disc, round(100*1.645*np.sqrt(disc/n),2),end=" | ")
    print()

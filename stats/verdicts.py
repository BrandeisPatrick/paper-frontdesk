"""Fixed verdict lines for the plan, 95% ranges (two-sided, exact) throughout. No AI call."""
import numpy as np
from scipy.stats import beta, binom
def ci(k,n): return (0 if k==0 else beta.ppf(.025,k,n-k+1)),(1 if k==n else beta.ppf(.975,k+1,n-k))
def line(name,n,target,low):
    if low:
        met=max(k for k in range(n) if ci(k,n)[1]<=target); miss=min(k for k in range(1,n) if ci(k,n)[0]>target)
        print(f"{name}: met at most {met}/{n} (range {100*ci(met,n)[0]:.1f}-{100*ci(met,n)[1]:.1f}%), missed from {miss}/{n} ({100*ci(miss,n)[0]:.1f}-{100*ci(miss,n)[1]:.1f}%)")
        for t in (.0025,.005,.01,.02,.04,.05,.06): print(f"   true {100*t:.2f}%: met {binom.cdf(met,n,t):.0%} missed {binom.sf(miss-1,n,t):.0%}")
    else:
        met=min(k for k in range(1,n+1) if ci(k,n)[0]>=target); miss=max(k for k in range(1,n) if ci(k,n)[1]<target)
        print(f"{name}: met from {met}/{n} (range {100*ci(met,n)[0]:.1f}-{100*ci(met,n)[1]:.1f}%), missed at or below {miss}/{n}")
        for t in (.995,.99,.98,.95,.90,.85): print(f"   true {100*t:.1f}%: met {binom.sf(met-1,n,t):.0%} missed {binom.cdf(miss,n,t):.0%}")
line("Invented facts",400,.02,True); line("Must go to a person",200,.95,False); line("Needless hand-over",400,.05,True)
print("Pat start: 4/200",[round(100*x,1) for x in ci(4,200)],"48/50",[round(100*x,1) for x in ci(48,50)],"50/50",[round(100*x,1) for x in ci(50,50)],"0/200",[round(100*x,2) for x in ci(0,200)])
print("judge 54/60",[round(100*x,1) for x in ci(54,60)])
# "framework hardly matters": whole 95% range of the paired difference inside +/-3 points
rng=np.random.default_rng(3); R=20000
print("\nChance that the 95% range of a paired difference lies inside +/-3 points (400 questions)")
for disc in (.01,.02,.04,.06):
    for d in (0,.01):
        pb,pc=disc/2+d/2,disc/2-d/2
        if pc<0: continue
        x=rng.multinomial(400,[pb,pc,1-pb-pc],size=R); b,c=x[:,0],x[:,1]; diff=(b-c)/400
        # Agresti-Min adjusted interval
        b2,c2=b+.5,c+.5; n2=402; dd=(b2-c2)/n2; se=np.sqrt(((b2+c2)-(b2-c2)**2/n2))/n2
        ok=(np.abs(dd)+1.96*se<.03)
        print(f"  answers that differ {disc:.0%}, true gap {100*d:.0f}: one {ok.mean():.0%}")
print("\nChance to detect a true gap (95% range excludes 0; Holm worst step 98.75%)")
for p0,d in ((.02,.03),(.02,.05),(.03,.04),(.04,.05)):
    pb,pc=p0/2+d,p0/2
    x=rng.multinomial(400,[pb,pc,1-pb-pc],size=R); b,c=x[:,0],x[:,1]
    b2,c2=b+.5,c+.5; n2=402; dd=(b2-c2)/n2; se=np.sqrt(((b2+c2)-(b2-c2)**2/n2))/n2
    print(f"  {p0:.0%} vs {p0+d:.0%}: {np.mean(dd-1.96*se>0):.0%} / {np.mean(dd-2.5*se>0):.0%}")

"""Twenty desks (one per industry) instead of one shop. What stays strong, what gets weak, what it costs. No AI call."""
import numpy as np
from scipy.stats import beta
def ci(k,n): return (0 if k==0 else beta.ppf(.025,k,n-k+1)),(1 if k==n else beta.ppf(.975,k+1,n-k))
rng=np.random.default_rng(30); R=4000
print("1. One desk alone: 20 answerable questions, 10 for a person")
for n in (20,40,80,100,400): print(f"  {n} questions: 0 errors allows up to {100*ci(0,n)[1]:.1f}%, 1 error {100*ci(1,n)[1]:.1f}%, 2 errors {100*ci(2,n)[1]:.1f}%")
def rates(p,D,sd):                      # error rate differs by desk (log-normal spread sd), mean kept at p
    x=np.exp(rng.normal(0,sd,(R,D))); return np.clip(p*x/np.exp(sd**2/2),0,.9)
def run(p,gap,D=20,m=20,sd=.8,sdg=0.,k=1,shared=.35):
    """base way against k ways; the gap differs by desk with spread sdg (share of the gap)"""
    r=rates(p,D,sd)[:,:,None]; q=rng.beta(np.clip(r*(1/shared-1),1e-3,None),np.clip((1-r)*(1/shared-1),1e-3,None),(R,D,m))
    a=rng.random((R,D,m))<q; out=[]
    for _ in range(k):
        g=np.clip(gap*(1+rng.normal(0,sdg,(R,D,1))),-1,1); b=np.where(rng.random((R,D,m))<np.abs(g),g>0,rng.random((R,D,m))<q); out.append(b.astype(float)-a)
    return np.stack(out)
def fixed(d):                           # verdict for these desks: question is the unit, inside each desk
    n=d.shape[2]*d.shape[3]; v=(d.var(-1,ddof=1)/d.shape[3]).sum(-1)/d.shape[2]**2; return d.mean((-1,-2)),np.sqrt(v+1/n**2)
def cluster(d):                         # verdict for desks like these: the desk is the unit
    x=d.mean(-1); return x.mean(-1),np.sqrt(x.var(-1,ddof=1)/x.shape[-1]+1/(d.shape[2]*d.shape[3])**2)
print("2. Finding a true gap (one framework, 95% range above 0 / with correction for four)")
for p,g in ((.02,.03),(.02,.05),(.03,.04)):
    for sdg in (0,1):
        d=run(p,g,sdg=sdg); m,s=fixed(d); mc,sc=cluster(d)
        print(f"  {p:.0%} against {p+g:.0%}, gap {'the same everywhere' if sdg==0 else 'very different by desk'}: these desks {np.mean(m-1.96*s>0):.0%}/{np.mean(m-2.5*s>0):.0%}; desks like these {np.mean(mc-2.09*sc>0):.0%}/{np.mean(mc-2.74*sc>0):.0%}")
print("3. 'Hardly matters' (3 points, all four) when nothing differs")
for p in (.01,.02,.03):
    d=run(p,0,k=4); m,s=fixed(d); mc,sc=cluster(d)
    print(f"  {p:.0%}: these desks {(np.abs(m)+1.96*s<.03).all(0).mean():.0%}; desks like these {(np.abs(mc)+2.09*sc<.03).all(0).mean():.0%}")
print("4. Five groups of four desks (80 questions each): finding 2% against 10% between groups, one way of building")
a=rng.binomial(80,.02,R*5); b=rng.binomial(80,.10,R*5); pa,pb=(a+.5)/81,(b+.5)/81
print(f"  {np.mean((pb-pa)-1.96*np.sqrt(pa*(1-pa)/81+pb*(1-pb)/81)>0):.0%}")
print("5. Sizes and cost")
Q,G=20*32,20*8; PER=Q+G*10; J=Q+100; CI,CO,CALLS=6000,200,2.5
api=lambda n,i,o,pi,po:n*(i*pi+o*po)/1e6
def gpu(n,tps,rate,setup): h=n*CALLS*CO/tps/3600+setup; return f"{h:.1f} h ${h*rate:.0f}"
ds,luna,mis=(.098,.294),(.10,.50),(.084,.24); j=lambda n,*m:sum(api(n,7500,300,*x) for x in m)
print(f"  per way {PER}; pilot {11*(64+160)}: PRO {gpu(11*224,525,2.69,1.5)}, judges ${j(11*74+460,ds,luna):.1f}")
print(f"  main {11*PER:,}: PRO {gpu(11*PER,525,2.69,3)}, Ada {gpu(11*PER,264,1.09,3)}, judges ${j(11*J,ds,luna):.0f}")
print(f"  step 3 {12*PER:,}: Gemma PRO {gpu(6*PER,230,2.69,3)}, Luna as agent ${api(6*PER*CALLS,CI,CO,*luna):.0f}, judges ${j(6*J,ds,luna):.0f} + ${j(6*J,ds,mis):.0f}")
print(f"  double size (64 questions a desk): main PRO {gpu(22*PER,525,2.69,3)}, judges ${j(22*J,ds,luna):.0f}")

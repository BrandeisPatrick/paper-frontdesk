import numpy as np
from scipy.stats import beta
rng=np.random.default_rng(1)
def kap(prev,se,sp):
    a=prev*se;b=prev*(1-se);c=(1-prev)*(1-sp);d=(1-prev)*sp
    po=a+d;pj=a+c;pe=prev*pj+(1-prev)*(1-pj);k=(po-pe)/(1-pe)
    pi=(prev+pj)/2;peg=2*pi*(1-pi);ac=(po-peg)/(1-peg)
    return po,k,ac
for prev in(.02,.05,.2,.5):
    for se,sp in((.9,.97),(.74,.95),(0.0,1.0)):
        print('prev',prev,'se',se,'sp',sp,'raw %.3f kappa %.2f AC1 %.2f'%kap(prev,se,sp))
# estimator comparison: N answers, all flags read, m unflagged sampled
def two_phase(N,prev,se,sp,m,R=20000):
    bad=rng.binomial(N,prev,R); tp=rng.binomial(bad,se); fn=bad-tp; fp=rng.binomial(N-bad,1-sp)
    unf=N-tp-fp; miss=rng.hypergeometric(fn,unf-fn,np.minimum(m,unf))
    est=(tp+unf*miss/np.minimum(m,unf))/N
    return est.mean(),est.std(),np.percentile(est,[2.5,97.5]),(tp+fp).mean()
for N,m in((200,0+100),(1000,150),(1000,300),(3000,200),(3000,300)):
    for prev in(.02,.05):
        e=two_phase(N,prev,.9,.97,m); print('N',N,'m',m,'prev',prev,'mean %.4f sd %.4f 95%%[%.4f %.4f] flags read %.0f'%(e[0],e[1],e[2][0],e[2][1],e[3]))
# Rogan-Gladen from calibration 200 with 50 pos/150 neg, or random 200
def rg(N,prev,se,sp,m1,m0,R=20000):
    p=rng.binomial(N,prev*se+(1-prev)*(1-sp),R)/N
    s=rng.binomial(m1,se,R)/m1; c=rng.binomial(m0,sp,R)/m0
    t=(p+c-1)/(s+c-1); return t.mean(),t.std(),np.percentile(t,[2.5,97.5])
for m1,m0 in((50,150),(4,196)):
  for prev in(.02,.05): print('RG N1000 calib',m1,m0,prev,rg(1000,prev,.9,.97,m1,m0))
def up(k,n,a=.05): return beta.ppf(1-a,k+1,n-k)
print('0 misses in m unflagged, upper95:',{m:round(100*up(0,m),2) for m in(50,100,150,200,300)})
print('judge recall on 60 planted errors: 57/60 CP',beta.ppf(.025,57,4),beta.ppf(.975,58,3),' 54/60',beta.ppf(.025,54,7),beta.ppf(.975,55,6))

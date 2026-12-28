"""Cost of the proposed plan. No network, no AI call. Prices: official pages read 27 Dec 2026 (notes/08-prices-models.md)."""
MAIN, GROUPS, WORDINGS, TRIES = 600, 150, 5, 2          # per set-up
CALL_IN, CALL_OUT, CALLS = 6000, 200, 2.5                # tokens per model call, calls per answer (assumed)
JIN, JOUT = 7500, 300                                    # tokens per judged answer
per_setup = MAIN + GROUPS*WORDINGS*TRIES
API = {"luna":(.10,.50,.01),"terra":(1.0,5.0,.05),"deepseek":(.098,.294,.0029),"flashlite":(.30,2.5,.03),"hydrogen":(1.5,7.5,.075)}
def api(n,tin,tout,m,hit=0): i,o,c=API[m]; return n*(tin*((1-hit)*i+hit*c)+tout*o)/1e6
def gpu(n,tps,rate,setup=3): h=n*CALLS*CALL_OUT/tps/3600+setup; return h,h*rate
stages={"Pilot (10%), 10 set-ups":(10,.1),"Main, open model 1, 10 set-ups":(10,1),"Open model 2, 6 set-ups":(6,1),"Closed model, 6 set-ups":(6,1)}
print("answers per set-up",per_setup)
for s,(k,f) in stages.items():
    n=int(k*per_setup*f); j=int(k*MAIN*f)
    print(f"\n{s}: {n:,} answers, {j:,} judged")
    if "Closed" in s:
        print("  agent luna list/cached %.0f / %.0f"%(api(n*CALLS,CALL_IN,CALL_OUT,"luna"),api(n*CALLS,CALL_IN,CALL_OUT,"luna",.9)))
        print("  judges deepseek+flashlite %.1f, deepseek+hydrogen %.1f"%(api(j,JIN,JOUT,"deepseek")+api(j,JIN,JOUT,"flashlite"),api(j,JIN,JOUT,"deepseek")+api(j,JIN,JOUT,"hydrogen")))
    else:
        if "model 2" in s: opts={"RTX PRO 6000 (Gemma speed)":(230,2.69)}
        else: opts={"RTX 6000 Ada 48GB":(264,1.09),"RTX PRO 6000 96GB":(525,2.69)}
        for g,(tps,rate) in opts.items():
            h,c=gpu(n,tps,rate, 1.5 if f<1 else 3); print(f"  {g}: {h:.1f} h, ${c:.0f}")
        print("  judges list: deepseek+luna %.1f, deepseek+terra %.1f (terra 75%% cached: %.1f)"%(api(j,JIN,JOUT,"deepseek")+api(j,JIN,JOUT,"luna"),api(j,JIN,JOUT,"deepseek")+api(j,JIN,JOUT,"terra"),api(j,JIN,JOUT,"deepseek")+api(j,JIN,JOUT,"terra",.75)))
# hallucination verdict: confirmed errors k of 400, corrected for missed ones
from scipy.stats import beta
up=lambda k,n:beta.ppf(.95,k+1,n-k); lo=lambda k,n:beta.ppf(.05,k,n-k+1)
c=lo(54,60); print("\ncaught 54/60: one-sided lower",round(c,3))
for k in range(0,6): print(k,"of 400: upper %.2f%%, allowing for missed %.2f%%"%(100*up(k,400),100*up(k,400)/c))
print("fails (lower bound >2%) from k =",min(k for k in range(400) if k and lo(k,400)>.02),"of 400")
print("handover 200: met from",min(k for k in range(1,201) if lo(k,200)>=.95),"fails at or below",max(k for k in range(1,201) if up(k,200)<.95))
print("needless handover <=5% of 400: met up to",max(k for k in range(400) if up(k,400)<=.05),"fails from",min(k for k in range(1,400) if lo(k,400)>.05))

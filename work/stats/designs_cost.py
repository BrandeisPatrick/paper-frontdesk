"""Cost of testing eight designs (one of them the usual mix) and four toolkits on five desks. Calls and speeds are my assumptions; the first stage measures them. No AI call."""
WAYS={"1 one prompt":1.4,"2 search once":1.4,"3 free search":2.6,"4 guided steps":2.4,"5 approved text":2.4,"6 checker":2.8,"7 usual mix":3.0,"8 team":3.4,
      "9 LangGraph":2.6,"10 OpenAI Agents SDK":2.6,"11 CrewAI":3.2,"12 Parlant":3.6,"13 faulty control":1.4}
Q,REP=640,150; TALK=50; TA=TALK*2*4   # 50 short procedures, each talk twice, about 4 agent turns
PER=Q+REP*10+TA; CO=200; J=Q+100+TALK   # one judged text per talk
gpu=lambda calls,tps,rate,setup:(calls*CO/tps/3600+setup,(calls*CO/tps/3600+setup)*rate)
api=lambda n,i,o,p:n*(i*p[0]+o*p[1])/1e6
ds,luna,mis=(.098,.294),(.10,.50),(.084,.24); jd=lambda n,*m:sum(api(n,7500,300,x) for x in m)
S=sum(WAYS.values()); n=len(WAYS); sel=[k for k in WAYS if k.split()[0] in "1 2 4 5 7".split()]; s=sum(WAYS[k] for k in sel)
print("answers per way",PER,"main",n*PER,"calls",round(S*PER))
pn=65+15*10+10*4; p=gpu(S*pn,525,2.69,1.5); pj=jd(n*90+460,ds,luna); print(f"pilot {n*pn} answers: ${p[1]:.0f} + ${pj:.1f}")
m=gpu(S*PER,525,2.69,3); mj=jd(n*J,ds,luna); print(f"main: {m[0]:.1f} h ${m[1]:.0f} + ${mj:.0f}")
big=160*1.4*70000; print(f"Medicare with the full handbook (160 answers, 70,000 tokens each, mostly cached): about {big/9000/3600*.35:.1f} h more")
g=gpu(s*PER,230,2.69,3); gj=jd(len(sel)*J,ds,luna); l=api(s*PER,5000,CO,luna); lj=jd(len(sel)*J,ds,mis)
print(f"two more models, {len(sel)} designs each, {2*len(sel)*PER} answers: Gemma {g[0]:.1f} h ${g[1]:.0f} + ${gj:.0f}; Luna ${l:.0f} + ${lj:.0f}")
rv=api(4200,450,60,ds)+api(1160,16000,700,ds); print(f"second reader for the review (another maker's model): ${rv:.1f}")
print(f"total ${p[1]+m[1]+1+g[1]+2:.0f} Runpod + ${pj+mj+gj+l+lj+2+rv:.0f} paid AI")

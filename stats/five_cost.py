"""Version 8: cost. (calls per answer, written tokens per call) are my assumptions from papers and code; the first stage measures them. No AI call."""
OLD={"one prompt":(1.2,200),"look up first":(1.2,200),"Parlant":(4.2,350),"MICA":(3.4,200),"Genie Worksheets":(3.2,300),"Marcel":(2,130),"HuixiangDou":(6,60),"faulty":(1.2,200)}
OURS=(4,250); BEST=(4.2,350)
LOCK={k:v for k,v in OLD.items() if k!="faulty"}; LOCK["ours"]=OURS
FOUR={"ours":OURS,"best of five":BEST,"one prompt":(1.2,200),"look up first":(1.2,200)}
ds,luna,mis=(.098,.294),(.10,.50),(.084,.24)
tok=lambda D:sum(c*t for c,t in D.values())
gpu=lambda tokens,tps,setup:(tokens/tps/3600+setup)*2.69
api=lambda n,i,o,p:n*(i*p[0]+o*p[1])/1e6; jd=lambda n:sum(api(n,7500,300,x) for x in (ds,luna))
A=640+150*9; JA=640            # per way: answers (150 questions in 5 wordings, twice), answers for the AI judges
T=[]
def show(name,n,g,p,cap): T.append((n,g,p)+cap); print(f"{name}: {n:,} answers, expected ${g:.0f} + ${p:.0f}, at most ${cap[0]} + ${cap[1]}")
pn=65+15*9+10*4
show("first stage",len(OLD)*(pn+3*40),gpu(tok(OLD)*(pn+3*40),525,2),jd(len(OLD)*(90+3*40)+460)+2.3+api(1280,14000,300,mis),(10,10))
show("open questions, and 50 talks for six ways",len(OLD)*A+6*200,gpu(tok(OLD)*A+6*200*4*250,525,3),jd(len(OLD)*JA+6*50),(32,13))
show("equal tuning of three, and our parts switched off",3*3*160+640+4*640,gpu(3*480*4*300+5*640*4*250,525,2),jd(3*480+5*640),(14,10))
show("locked questions",len(LOCK)*A,gpu(tok(LOCK)*A,525,2),jd(len(LOCK)*JA),(25,11))
show("second model, four ways, locked questions",4*A,gpu(tok(FOUR)*A,230,1.5),jd(4*JA),(26,5))
show("145 public questions, four ways",4*145,gpu(tok(FOUR)*145,525,.5),jd(4*145),(3,1))
print("all: %d answers, expected $%.0f + $%.0f, at most $%d + $%d"%tuple(sum(t[i] for t in T) for i in range(5)))
print("open stage if every call wrote 1,000 tokens: $%.0f"%gpu(sum(c*1000 for c,_ in OLD.values())*A,525,3))

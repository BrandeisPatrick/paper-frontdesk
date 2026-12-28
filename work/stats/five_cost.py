"""Version 9: cost. (calls per answer, written tokens per call) are my assumptions from papers and code; the first stage measures them. No AI call."""
# a third of the questions needs one or two tool calls, so even the plain prompt needs more than one call
PLAIN=(1.6,200)
OLD={"one prompt":PLAIN,"Parlant 4":(12,200),"CUGA":(5,400),"Eclipse ADL":(3,200),"fastWorkflow":(5,250),"Dify":(2.2,200),"faulty":PLAIN}
OURS=(4,250); BEST=(12,200)   # best of five: the dearest, to be safe
FOUR={"ours":OURS,"best of five":BEST,"one prompt":PLAIN,"Dify":(2.2,200)}; THREE={k:v for k,v in FOUR.items() if k!="Dify"}
ds,luna,mis=(.098,.294),(.10,.50),(.084,.24)
tok=lambda D:sum(c*t for c,t in D.values())
gpu=lambda tokens,tps,setup:(tokens/tps/3600+setup)*2.69
api=lambda n,i,o,p:n*(i*p[0]+o*p[1])/1e6; jd=lambda n:sum(api(n,8500,300,x) for x in (ds,luna))
A=640+150*9; JA=640            # per way: answers (150 questions in 5 wordings, twice), answers for the AI judges
T=[]
def show(name,n,g,p,cap): T.append((n,g,p)+cap); print(f"{name}: {n:,} answers, expected ${g:.0f} + ${p:.0f}, at most ${cap[0]} + ${cap[1]}")
pn=65+15*9+10*4
SORT=400*2                         # fastWorkflow: calls that write example sentences for its sorter, all desks together
show("first stage",len(OLD)*(pn+120),gpu(tok(OLD)*(pn+120)+SORT*300,525,2.2),jd(len(OLD)*(90+120)+460)+2.3+api(1280,14000,300,mis),(11,9))
show("open questions, 50 talks for six ways, whole handbook for two",len(OLD)*A+6*200+2*160,gpu(tok(OLD)*A+6*200*5*250+2*160*4*300,525,3),jd(len(OLD)*JA+6*50+2*160),(37,12))
show("equal tuning of three, and our parts switched off",3*3*160+640+4*640,gpu(480*(tok({0:OURS})+tok({0:BEST})+tok({0:PLAIN}))+5*640*4*250,525,2),jd(3*480+5*640),(15,11))
show("locked questions, four ways",len(FOUR)*A,gpu(tok(FOUR)*A,525,2),jd(len(FOUR)*JA),(20,6))
show("second model, three ways, locked questions once",3*640,gpu(tok(THREE)*640,230,1.5),jd(3*JA),(14,5))
show("145 public questions, four ways",4*145,gpu(tok(FOUR)*145,525,.5),jd(4*145),(3,2))
print("all: %d answers, expected $%.0f + $%.0f, at most $%d + $%d"%tuple(sum(t[i] for t in T) for i in range(5)))
print("open stage if every call wrote 1,000 tokens: $%.0f"%gpu(sum(c*1000 for c,_ in OLD.values())*A,525,3))

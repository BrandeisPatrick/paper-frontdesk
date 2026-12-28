"""Cost of the proposed checkpoints (version 10). Calls per answer and written tokens per call are assumptions from papers and code; checkpoint 4 measures them. No AI call."""
PLAIN=(1.6,200); LOOK=(3.2,200)
FIVE={"Parlant 4":(12,200),"CUGA":(5,400),"Eclipse ADL":(3,200),"fastWorkflow":(5,250),"Dify":(2.2,200)}
OURS=(4,250); BEST=(12,200)                                   # best of the five: the dearest, to be safe
ds,luna,mis=(.098,.294),(.10,.50),(.084,.24)                  # $ per million tokens in, out (28 Dec 2026)
w=lambda c:c[0]*c[1]; five=sum(map(w,FIVE.values()))
gpu=lambda tokens,tps,setup:(tokens/tps/3600+setup)*2.69
api=lambda n,i,o,p:n*(i*p[0]+o*p[1])/1e6
two=lambda n:api(n,8500,300,ds)+api(n,8500,300,luna); one=lambda n:api(n,8500,300,ds); third=lambda n:api(n,14000,300,mis)
A=640+150*9                                                   # 640 questions, 150 of them in five wordings, twice
T=[]
def show(n,g,p,cap): T.append((g,p)+cap); print(f"{n}: expected ${g:.1f} + ${p:.1f}, at most ${cap[0]} + ${cap[1]}")
g=gpu(w(PLAIN)*(120+640+160)+w(LOOK)*120,525,.7); p=one(240)+two(600+800)+third(700)
gh,ph=gpu(w(PLAIN)*320,525,.4),two(320)+third(320)
g4=gpu(five*(120+80+45+20)+400*2*300,525,1.6); p4=one(5*120)+two(5*80+200)+third(200)
print(f"2 and 3: ${g:.1f} + ${p:.1f}; harder mix ${gh:.1f} + ${ph:.1f}; one repair of 2: $0 + ${two(600):.1f}; 4: ${g4:.1f} + ${p4:.1f}; second reader of the review $2.3")
show("first step, checkpoints 1 to 4, nothing repaired",g+g4,p+p4+2.3,(11,9)); print(f"   with harder mix and one repair: ${g+gh+g4:.1f} + ${p+ph+p4+2.3+two(600):.1f}")
show("main test, checkpoint 5",gpu((five+w(PLAIN)+w(LOOK))*A+w(PLAIN)*160+6*200*5*250+2*160*4*300,525,3),two(7*640+160+6*50+2*160)+third(1280+300),(35,14))
show("causes and own framework, checkpoints 6 and 7",gpu(480*(w(OURS)+w(BEST)+w(PLAIN)+w(LOOK))+640*w(OURS)+800*w(OURS),525,2),two(4*480+640+800),(12,7))
show("locked questions, four ways, checkpoint 8",gpu((w(OURS)+w(BEST)+w(PLAIN)+w(LOOK))*A,525,2),two(4*640)+third(200),(20,6))
show("second model, four ways, once",gpu((w(OURS)+w(BEST)+w(PLAIN)+w(LOOK))*640,230,1.5),two(4*640),(15,6))
show("145 public questions, four ways",gpu((w(OURS)+w(BEST)+w(PLAIN)+w(LOOK))*145,525,.5),two(4*145),(3,2))
print("all: expected $%.0f + $%.0f, at most $%d + $%d"%tuple(sum(t[i] for t in T) for i in range(4)))

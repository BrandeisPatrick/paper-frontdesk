"""Step 1 of screening, by fixed word rules (no AI): keeps records whose title or abstract names a desk, a language model, and a design or test word."""
import csv,re,collections,json
R=list(csv.DictReader(open('found.csv')))
desk=re.compile(r"customer[- ](service|support|care|facing|inquir|enquir|quer|interaction|assistan|help)|(contact|call)[- ]cent(er|re)s?|help[- ]?desk|service desk|front[- ]desk|reception(ist)?\b|(technical|tech|it|user|product) support|service (agent|bot|chatbot|assistant|representative)s?|policy[- ]adheren|(τ|tau|\\tau)\$?\^?[23²³]?\$?-?bench|support (agent|ticket|bot|chatbot)s?",re.I)
model=re.compile(r"\b(LLMs?|(large )?language models?|generative (AI|artificial)|ChatGPT|GPT|retrieval[- ]augmented|RAG|language agents?|foundation models?|agentic)\b",re.I)
agent=re.compile(r"agent|chatbot|assistant|bot\b|dialog|conversation|question answering|\bQA\b|respon|answer",re.I)
design=re.compile(r"we (propose|present|introduce|develop|design|describe|build|built|deploy|implement|evaluate|benchmark|compare|study|investigate|show|release)|this (paper|work|study|article|research) (propos|present|introduc|develop|design|describ|evaluat|compar|investigat|explor|examin)|framework|architecture|pipeline|system|workflow|multi-agent|benchmark|guardrail",re.I)
num=re.compile(r"\d")
out=[];why=collections.Counter()
for r in R:
    t=r['title']+' . '+r['abstract']
    if not r['abstract']: 
        if desk.search(r['title']) and (model.search(r['title']) or agent.search(r['title'])): r['note']='no abstract'; out.append(r); why['kept, no abstract']+=1
        else: why['dropped: no abstract, title does not fit']+=1
        continue
    if not desk.search(t): why['dropped: no desk word']+=1; continue
    if not model.search(t): why['dropped: no language model']+=1; continue
    if not agent.search(t): why['dropped: nothing that answers']+=1; continue
    if not design.search(t): why['dropped: no design or test word']+=1; continue
    h=len(desk.findall(t)); intitle=bool(desk.search(r['title'])); r['note']=''
    if not intitle and h<2 and not re.search(r'bench',t): why['dropped: desk named only once, in passing']+=1; continue
    out.append(r)
for k,v in why.most_common(): print(v,k)
print('left',len(out),'median length',sorted(len(x['abstract']) for x in out)[len(out)//2])
print(collections.Counter(x['date'][:4] for x in out))
json.dump(dict(why,left=len(out)),open('narrow_counts.json','w'),indent=1)
w=csv.DictWriter(open('step1.csv','w',newline=''),['id','title','date','venue','doi','url','db','note','abstract']); w.writeheader()
for i,r in enumerate(sorted(out,key=lambda r:r['date'],reverse=True)): w.writerow(dict(r,id=i))

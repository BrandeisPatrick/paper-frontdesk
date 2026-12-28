"""Word rules for the fourth wave. Softer than before: any customer or organization setting counts as a possible desk; a reader then picks by title and key sentence."""
import csv,re,collections,json
from narrow2 import wide,model,agent,design
org=re.compile(r"customers?\b|consumers?\b|e-commerce|shopping|merchant|guests?\b|passengers?\b|citizens?\b|residents?\b|tenants?\b|members?\b (services|support)|public service|government|municipal|enterprise|compan(y|ies)|organi[sz]ation|corporate|bank|insur|telecom|hotel|airline|utilit(y|ies)|employees?\b|clients?\b|deployed|in production|service",re.I)
ans=re.compile(r"chatbots?|conversational|virtual (assistant|agent)|assistants?\b|question[- ]answering|\bQA\b|dialog|help ?desk|customer (service|support)|call cent|contact cent|\bagents?\b|\bRAG\b|retrieval[- ]augmented",re.I)
R=list(csv.DictReader(open('found4.csv'))); why=collections.Counter(); A=[];B=[]
for r in R:
    t=r['title']+' . '+r['abstract']
    if not r['abstract']: why['no abstract']+=1; (B.append(dict(r,note='no abstract')) if (wide.search(r['title']) and ans.search(r['title'])) else None); continue
    if not model.search(t): why['no language model']+=1; continue
    if not ans.search(t): why['nothing that answers']+=1; continue
    if not design.search(t): why['no design or test word']+=1; continue
    if wide.search(r['title']) or len(wide.findall(t))>=2: A.append(dict(r,note='')); continue
    if wide.search(t) or org.search(t): B.append(dict(r,note='setting')); continue
    why['no customer or organization']+=1
print(why,'read abstract at once',len(A),'title and key sentence first',len(B)); json.dump(dict(why,new=len(R),A=len(A),B=len(B)),open('narrow4_counts.json','w'),indent=1)
w=csv.DictWriter(open('step1x.csv','w',newline=''),['id','title','date','venue','doi','url','db','note','abstract'],extrasaction='ignore'); w.writeheader(); ALL=A+B
for i,r in enumerate(ALL): w.writerow(dict(r,id=i))
def key(r):
    s=[x for x in re.split(r'(?<=[.!?])\s+',r['abstract']) if wide.search(x)] or [x for x in re.split(r'(?<=[.!?])\s+',r['abstract']) if org.search(x)]; return ' / '.join(s[:2])[:330]
json.dump(len(A),open('x_split.json','w'))
open('batches/x_key.md','w').write(''.join(f"{i} | {r['title'][:160]} | {key(r)}\n" for i,r in enumerate(ALL) if i>=len(A)))

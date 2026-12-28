"""Second word rule for the fourth wave: customer or organization word and an answering word in the SAME sentence, or a desk word anywhere. Leaves the rest unread; a sample of it is checked by a reader."""
import csv,re,json,random
from narrow2 import wide
R=list(csv.DictReader(open('step1x.csv'))); n=json.load(open('x_split.json')); A,B=R[:n],R[n:]
org2=re.compile(r"customers?\b|consumers?\b|e-commerce|online (shop|stor|retail)|merchants?\b|guests?\b|passengers?\b|citizens?\b|residents?\b|tenants?\b|public service|government service|municipal|enterprise|compan(y|ies)|organi[sz]ations?\b|corporate|\bbanks?\b|banking|insur|telecom|hotel|airline|utilit(y|ies) compan|employees?\b|visitors?\b|policyholders?|applicants?",re.I)
ans2=re.compile(r"chatbots?|conversational|virtual (assistant|agent)|assistants?\b|question[- ]answering|\bQA\b|dialog|help ?desk|customer (service|support)|call cent|contact cent|(service|support|AI|LLM|language) agents?\b|\bRAG\b|retrieval[- ]augmented|escalat|inquir|enquir",re.I)
sents=lambda r:re.split(r'(?<=[.!?])\s+',r['title']+'. '+r['abstract'])
K=[];L=[]
for r in B:
    t=r['title']+' . '+r['abstract']
    if r['note']=='no abstract' or wide.search(t) or any(org2.search(s) and ans2.search(s) for s in sents(r)): K.append(r)
    else: L.append(r)
def key(r):
    s=[x for x in re.split(r'(?<=[.!?])\s+',r['abstract']) if wide.search(x)] or [x for x in re.split(r'(?<=[.!?])\s+',r['abstract']) if org2.search(x) and ans2.search(x)]; return ' / '.join(s[:2])[:300]
random.seed(20261228); S=random.sample(L,100)
half=lambda P:[P[i::3] for i in range(3)]
for b,P in enumerate(half(K),1): open(f'batches/x{b}.md','w').write(''.join(f"{r['id']} | {r['title'][:160]} | {key(r)}\n" for r in P)); print(b,len(P))
rec=lambda r:f"## {r['id']} | {r['date'][:7]} | {r['venue']}\n{r['title']}\n{r['abstract'][:2000]}\n\n"
open('batches/x4.md','w').write(''.join(rec(r) for r in A)); open('batches/x5.md','w').write(''.join(rec(r) for r in S))
json.dump(dict(direct=len(A),title_first=len(K),unread=len(L),sample=[r['id'] for r in S]),open('narrow4b_counts.json','w')); print(len(A),len(K),len(L))
T=json.load(open('known_titles.json')); norm=lambda t:re.sub(r'[^a-z0-9]+',' ',(t or '').lower()).strip(); fit={norm(T[l[0]]['title']) for l in csv.reader(open('known_fit.csv')) if l[1] in('design','design0','test')}
print('fitting known: direct',sum(norm(r['title']) in fit for r in A),'title first',sum(norm(r['title']) in fit for r in K),'left unread',[r['title'][:80] for r in L if norm(r['title']) in fit])

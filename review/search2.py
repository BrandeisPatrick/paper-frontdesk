"""Second wave: (a) more search words on arXiv and OpenAlex, (b) papers that cite, or are cited by, the core papers (Semantic Scholar). No AI model."""
import json,re,csv,time,urllib.parse,sys
sys.argv=['x']; from search import get,rec,norm,SINCE
import xml.etree.ElementTree as ET
ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
A=['abs:"tau-bench"','abs:"tau2-bench"','abs:"tau bench"','abs:"$\\tau$-bench"','(abs:"standard operating procedures" OR abs:"standard operating procedure") AND (abs:LLM OR abs:"language model" OR abs:"language models" OR abs:agents)',
 '(abs:"policy adherence" OR abs:"policy compliance" OR abs:"policy violations" OR abs:"business rules" OR abs:"domain policies") AND (abs:LLM OR abs:"language model" OR abs:"language agents") AND abs:agent',
 '(abs:"task-oriented dialogue" OR abs:"task-oriented dialog" OR abs:"task oriented dialogue") AND (abs:LLM OR abs:"large language models" OR abs:"large language model")',
 '(abs:"FAQ" OR abs:"frequently asked questions" OR abs:"semantic cache" OR abs:"semantic caching") AND (abs:LLM OR abs:"language model" OR abs:"language models" OR abs:"retrieval-augmented")',
 '(abs:"support tickets" OR abs:"user support" OR abs:"support chatbot" OR abs:"support bot" OR abs:"customer-service" OR abs:"service agent" OR abs:"conversational AI agents" OR abs:"voice agents") AND (abs:LLM OR abs:"language model" OR abs:"language models")',
 '(abs:"workflow-guided" OR abs:"flowchart" OR abs:"procedural" OR abs:"conversation routines" OR abs:"dialogue flow") AND abs:conversational AND (abs:LLM OR abs:"language models")',
 '(abs:"enterprise question answering" OR abs:"enterprise RAG" OR abs:"enterprise chatbot" OR abs:"banking chatbot" OR abs:"e-commerce assistant" OR abs:"hotel" OR abs:"Medicare" OR abs:"citizen services" OR abs:"public services") AND (abs:LLM OR abs:"language model" OR abs:"language models") AND (abs:chatbot OR abs:assistant OR abs:agent OR abs:agents)']
import os
os.makedirs('raw/w2',exist_ok=True); ALL=[]
def save(name,rows):
    json.dump(rows,open(f'raw/w2/{name}.json','w')); ALL.extend(rows)
for qi,q in enumerate(A):
    if os.path.exists(f'raw/w2/a{qi}.json'): ALL.extend(json.load(open(f'raw/w2/a{qi}.json'))); continue
    s=0;n=0;out=[];full=True
    while True:
        b=get('https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,start=s,max_results=200,sortBy='submittedDate',sortOrder='descending')))
        if not b: full=False; break
        r=ET.fromstring(b); tot=int(r.find('o:totalResults',ns).text); es=r.findall('a:entry',ns)
        for e in es:
            d=e.find('a:published',ns).text[:10]
            if d>=SINCE: out.append(rec('arxiv2',e.find('a:title',ns).text,e.find('a:summary',ns).text,d,'',e.find('a:id',ns).text,'arXiv')); n+=1
        s+=200
        if s>=tot or not es: break
        time.sleep(3)
    print(tot,n,'complete' if full else 'NOT COMPLETE',q[:80],flush=True); time.sleep(3)
    save(f'a{qi}' if full else f'part_a{qi}',out)
CORE=dict(taubench='2406.12045',tau2='2506.07982',policyguard='2606.29225',policyguide='2608.19861',agents='2503.15520',linkedin='2404.17723',arq='2503.03669',journey='2601.00596',icp='2604.27891',stage='2608.22538',single='2610.27655',flowbench='2406.14884',stateflow='2403.11322',nemo='2310.10501',wixqa='2505.08643',v15859='2602.15859')
for k,i in CORE.items():
    for kind,key in (('citations','citingPaper'),('references','citedPaper')):
        nm=f'{k}_{kind}'
        if os.path.exists(f'raw/w2/{nm}.json'): ALL.extend(json.load(open(f'raw/w2/{nm}.json'))); continue
        off=0;n=0;out=[];full=True
        while True:
            b=get(f'https://api.semanticscholar.org/graph/v1/paper/arXiv:{i}/{kind}?fields=title,abstract,publicationDate,year,venue,externalIds,url&limit=500&offset={off}',7)
            if not b: full=False; break
            d=json.loads(b)
            for c in d.get('data') or []:
                w=c.get(key) or {}
                if not w.get('title'): continue
                x=w.get('externalIds') or {}; dt=w.get('publicationDate') or str(w.get('year') or '')
                if dt and dt[:7]<SINCE[:7]: continue
                out.append(rec('chase',w['title'],w.get('abstract'),dt,x.get('DOI'),('https://arxiv.org/abs/'+x['ArXiv']) if x.get('ArXiv') else w.get('url'),w.get('venue'))); n+=1
            if d.get('next') is None: break
            off=d['next']; time.sleep(1.5)
        print(k,kind,n,'complete' if full else 'NOT COMPLETE',flush=True); save(nm if full else 'part_'+nm,out); time.sleep(1.5)
out=ALL
old={norm(r['title']) for r in csv.DictReader(open('found.csv'))}; new={}
for r in out:
    k=norm(r['title'])
    if k in old: continue
    if k in new:
        if len(r['abstract'])>len(new[k]['abstract']): new[k]['abstract']=r['abstract']
    else: new[k]=r
w=csv.DictWriter(open('found2.csv','w',newline=''),['db','title','date','venue','doi','url','abstract']); w.writeheader(); w.writerows(new.values())
print('records',len(out),'new',len(new))

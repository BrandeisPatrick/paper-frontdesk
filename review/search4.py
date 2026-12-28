"""Fourth wave: broader words. An answering system with a language model AND an organization's setting. arXiv and OpenAlex. No AI model."""
import json,csv,time,urllib.parse,sys,os
import xml.etree.ElementTree as ET
sys.argv=['x']; from search import get,rec,norm,SINCE
ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
os.makedirs('raw/w4',exist_ok=True)
o=lambda *w:'('+' OR '.join(f'abs:"{x}"' if ' ' in x or '-' in x else f'abs:{x}' for x in w)+')'
LM=o('LLM','LLMs','language model','language models','generative AI','retrieval-augmented')
AN=o('chatbot','chatbots','conversational agent','conversational agents','conversational AI','virtual assistant','AI assistant','question answering','dialogue system','dialogue systems','multi-turn','RAG','AI agent','AI agents')
A=[' AND '.join((LM,AN,o('customer','customers','consumer','consumers','shopping','e-commerce','merchant','call center','contact center','helpdesk','help desk'))),
 ' AND '.join((LM,AN,o('enterprise','enterprises','company','companies','organization','organizations','organizational','corporate'))),
 ' AND '.join((LM,AN,o('government','citizen','citizens','public service','public services','municipal','passenger','passengers','airline','tenant','tenants','patients scheduling'))),
 ' AND '.join((LM,AN,o('bank','banks','banking','insurance','insurer','telecom','telecommunications','hotel','hospitality','utility company','real estate'))),
 ' AND '.join((LM,o('agent','agents','chatbot'),o('escalation','escalate','human handoff','human-in-the-loop','abstain','abstention','deployed in production','in production','production deployment'))),
 ' AND '.join((LM,o('agent','agents','chatbot'),o('policy violations','policy adherence','business rules','workflow graph','workflow graphs','conversation flow','conversation flows','dialog flow','procedures','SOP','SOPs'))) ]
out=[]
for i,q in enumerate(A):
    f=f'raw/w4/a{i}.json'
    if os.path.exists(f): out+=json.load(open(f)); continue
    s=0;L=[];tot=0;full=True
    while True:
        b=get('https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,start=s,max_results=200,sortBy='submittedDate',sortOrder='descending')),7)
        if not b: full=False; break
        r=ET.fromstring(b); tot=int(r.find('o:totalResults',ns).text); es=r.findall('a:entry',ns); old=0
        for e in es:
            d=e.find('a:published',ns).text[:10]
            if d>=SINCE: L.append(rec('arxiv4',e.find('a:title',ns).text,e.find('a:summary',ns).text,d,'',e.find('a:id',ns).text,'arXiv'))
            else: old+=1
        s+=200
        if s>=tot or not es or old==len(es): break
        time.sleep(3)
    print(i,tot,len(L),'complete' if full else 'NOT COMPLETE',flush=True)
    if full: json.dump(L,open(f,'w'))
    out+=L; time.sleep(3)
M='("large language model" OR "large language models" OR LLM OR ChatGPT OR "generative AI" OR "retrieval-augmented")'
O=dict(cust=f'(customer OR customers OR e-commerce OR shopping OR passenger OR citizen OR "public services" OR telecom OR insurance) AND (chatbot OR "conversational agent" OR "conversational AI" OR "virtual assistant" OR "question answering") AND {M}',
 ent=f'(enterprise OR "enterprise knowledge" OR organizational OR corporate) AND (chatbot OR "conversational AI" OR "virtual assistant" OR "question answering" OR "multi-agent") AND {M}')
def inv(ix): return ' '.join(t for _,t in sorted((p,t) for t,ps in (ix or {}).items() for p in ps))
for k,q in O.items():
    f=f'raw/w4/o_{k}.json'
    if os.path.exists(f): out+=json.load(open(f)); continue
    L=[];cur='*';tot=0;page=1;full=True
    while page<=100:
        b=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':f'title_and_abstract.search:{q},from_publication_date:{SINCE}','per_page':100,'page':page,'sort':'publication_date:desc'}))
        if not b: full=False; break
        d=json.loads(b); tot=d['meta']['count']
        for w in d['results']: L.append(rec('openalex4',w.get('title') or '',inv(w.get('abstract_inverted_index')),w.get('publication_date') or '',w.get('doi') or '',w['id'],((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''))
        if page*100>=tot: break
        page+=1; time.sleep(.6)
    print(k,tot,len(L),'complete' if full else 'NOT COMPLETE',flush=True)
    if full: json.dump(L,open(f,'w'))
    out+=L
old={norm(r['title']) for g in ('found.csv','found2.csv','found3.csv') for r in csv.DictReader(open(g))}; new={}
for r in out:
    k=norm(r['title'])
    if not k or k in old: continue
    if k in new:
        if len(r['abstract'])>len(new[k]['abstract']): new[k]['abstract']=r['abstract']
    else: new[k]=r
w=csv.DictWriter(open('found4.csv','w',newline=''),['db','title','date','venue','doi','url','abstract']); w.writeheader(); w.writerows(new.values()); print('records',len(out),'new',len(new))

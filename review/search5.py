"""Fifth, small search for thin industries: names of assistants and chatbots instead of 'agent'. OpenAlex and PubMed. No AI model."""
import csv,json,time,urllib.parse,sys,os
sys.argv=['x']; from search import get,rec,norm,SINCE
M='("virtual assistant" OR "virtual assistants" OR "digital assistant" OR "digital assistants" OR "voice assistant" OR ChatGPT OR Bard OR Gemini OR Copilot OR chatbot OR chatbots OR "language models" OR "conversational agent")'
Q=dict(medicare=f'(Medicare OR Medicaid OR "health insurance" OR "insurance literacy" OR "insurance navigation" OR "Social Security benefits") AND {M}',
 engineering=f'("construction site" OR "construction project" OR "building code" OR "building codes" OR "engineering office" OR "field service" OR "technical documentation" OR "maintenance manual") AND {M}',
 hotel=f'(hotel OR hotels OR concierge OR "guest service" OR "guest services" OR "front office") AND {M}')
def inv(ix): return ' '.join(t for _,t in sorted((p,t) for t,ps in (ix or {}).items() for p in ps))
out=[]
for k,q in Q.items():
    page=1;tot=0;L=[]
    while page<=30:
        b=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':f'title_and_abstract.search:{q},from_publication_date:{SINCE}','per_page':100,'page':page,'sort':'publication_date:desc'}))
        if not b: print(k,'NOT COMPLETE'); break
        d=json.loads(b); tot=d['meta']['count']
        for w in d['results']: L.append(rec('openalex5',w.get('title') or '',inv(w.get('abstract_inverted_index')),w.get('publication_date') or '',w.get('doi') or '',w['id'],((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''))
        if page*100>=tot: break
        page+=1; time.sleep(.5)
    print(k,tot,len(L),flush=True); out+=L
old={norm(r['title']) for g in ('found.csv','found2.csv','found3.csv','found4.csv') for r in csv.DictReader(open(g))}; new={}
for r in out:
    k=norm(r['title'])
    if k and k not in old and k not in new: new[k]=r
w=csv.DictWriter(open('found5.csv','w',newline=''),['db','title','date','venue','doi','url','abstract']); w.writeheader(); w.writerows(new.values()); print('records',len(out),'new',len(new))

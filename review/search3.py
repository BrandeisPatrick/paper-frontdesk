"""Third wave: the thin industries (Medicare and health insurance, engineering and construction, hotels, banking) on OpenAlex and PubMed. No AI model."""
import json,csv,time,urllib.parse,sys,re
sys.argv=['x']; from search import get,rec,norm,SINCE
M='("large language model" OR "large language models" OR ChatGPT OR "generative AI" OR "retrieval-augmented" OR "AI chatbot" OR "AI agent")'
Q=dict(
 medicare='(Medicare OR Medicaid OR "health insurance" OR "health plan" OR "insurance benefits" OR "patient portal" OR "medical receptionist" OR "appointment scheduling") AND (chatbot OR assistant OR "question answering" OR agent OR questions) AND '+M,
 engineering='("construction industry" OR "building code" OR "building codes" OR "construction project" OR "civil engineering" OR "engineering firm" OR "building regulations" OR "engineering documents" OR "field service") AND (chatbot OR assistant OR "question answering" OR agent) AND '+M,
 hotel='(hotel OR hospitality OR concierge OR "guest service") AND (chatbot OR assistant OR "question answering" OR agent) AND '+M,
 banking='(bank OR banking OR "financial services") AND (chatbot OR "virtual assistant" OR "customer inquiries" OR "customer queries") AND '+M)
out=[]
def inv(ix):
    if not ix: return ''
    w=[(p,t) for t,ps in ix.items() for p in ps]; return ' '.join(t for _,t in sorted(w))
for k,q in Q.items():
    n=0;tot=0
    for page in range(1,9):
        b=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':f'title_and_abstract.search:{q},from_publication_date:{SINCE}','per_page':100,'page':page,'sort':'publication_date:desc'}))
        if not b: break
        d=json.loads(b); tot=d['meta']['count']
        for w in d['results']:
            out.append(dict(rec('openalex3',w.get('title') or '',inv(w.get('abstract_inverted_index')),w.get('publication_date') or '',(w.get('doi') or '').replace('https://doi.org/',''),w['id'],((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''),wave=k)); n+=1
        if page*100>=tot: break
        time.sleep(1)
    print(k,tot,n,flush=True)
json.dump(out,open('raw/wave3.json','w'))
old={norm(r['title']) for r in csv.DictReader(open('found.csv'))}; new={}
for r in out:
    k=norm(r['title'])
    if k and k not in old and k not in new: new[k]=r
w=csv.DictWriter(open('found3.csv','w',newline=''),['db','title','date','venue','doi','url','abstract','wave'],extrasaction='ignore'); w.writeheader(); w.writerows(new.values()); print('records',len(out),'new',len(new))

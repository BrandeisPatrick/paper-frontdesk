"""Trial search for the review: papers on AI agents for customer service / help desks. Free databases only, no AI model.
Run: python3 search.py   -> raw/*.json, found.csv, counts.json"""
import json,re,time,urllib.parse,urllib.request,gzip,os,csv,datetime,xml.etree.ElementTree as ET
os.makedirs('raw',exist_ok=True); SINCE='2022-11-01'; TODAY=datetime.datetime.utcnow().strftime('%Y-%m-%d')
DESK=["customer service","customer support","customer care","contact center","contact centre","contact centers","call center","call centre","call centers","help desk","helpdesk","service desk","front desk","receptionist","technical support","customer-facing","service agents","customer inquiries","customer queries","policy adherence","policy-adherent","tau-bench","customer interactions"]
MODEL=["large language model","large language models","language model","language models","LLM","LLMs","generative AI","ChatGPT","GPT-4","retrieval-augmented","language agent","language agents"]
def get(u,n=4):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'literature-search/1.0'}),timeout=60).read()
        except Exception as e: err=e; time.sleep(4*(i+1))
    print('FAILED',u[:120],err); return None
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',(t or '').lower()).strip()
def rec(db,title,abstract,date,doi='',url='',venue=''): return dict(db=db,title=re.sub(r'\s+',' ',title or '').strip(),abstract=re.sub(r'\s+',' ',abstract or '').strip(),date=date or '',doi=(doi or '').lower().replace('https://doi.org/',''),url=url or '',venue=venue or '')
def openalex():
    q='('+' OR '.join(f'"{x}"' for x in DESK)+') AND ('+' OR '.join(f'"{x}"' for x in MODEL)+')'; out=[]; page=1; total=None
    while True:
        b=get(f'https://api.openalex.org/works?per-page=100&page={page}&filter=title_and_abstract.search:'+urllib.parse.quote(q)+',from_publication_date:'+SINCE)
        if not b: break
        d=json.loads(b); total=d['meta']['count']
        for w in d['results']:
            inv=w.get('abstract_inverted_index') or {}; words=sorted((p,k) for k,v in inv.items() for p in v)
            out.append(rec('openalex',w.get('title'),' '.join(k for _,k in words),w.get('publication_date'),w.get('doi'),w.get('id'),((w.get('primary_location') or {}).get('source') or {}).get('display_name')))
        page+=1
        if not d['results'] or len(out)>=total: break
        time.sleep(.3)
    print('openalex',total,len(out)); return out
def arxiv():
    q='('+' OR '.join(f'abs:"{x}"' for x in DESK)+') AND ('+' OR '.join(f'abs:"{x}"' for x in MODEL[:9]+MODEL[9:])+')'; out=[]; s=0; ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
    while True:
        b=get('https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,start=s,max_results=200,sortBy='submittedDate',sortOrder='descending')))
        if not b: break
        r=ET.fromstring(b); tot=int(r.find('o:totalResults',ns).text); es=r.findall('a:entry',ns)
        for e in es: out.append(rec('arxiv',e.find('a:title',ns).text,e.find('a:summary',ns).text,e.find('a:published',ns).text[:10],'',e.find('a:id',ns).text,'arXiv'))
        s+=200
        if s>=tot or not es or out[-1]['date']<SINCE: break
        time.sleep(3)
    out=[o for o in out if o['date']>=SINCE]; print('arxiv',tot,len(out)); return out
def s2():
    q='('+' | '.join(f'"{x}"' for x in DESK)+') + ('+' | '.join(f'"{x}"' for x in MODEL)+')'; out=[]; tok=None
    while True:
        b=get('https://api.semanticscholar.org/graph/v1/paper/search/bulk?'+urllib.parse.urlencode(dict(query=q,fields='title,abstract,publicationDate,year,venue,externalIds,url',publicationDateOrYear=SINCE+':',**({'token':tok} if tok else {}))),6)
        if not b: break
        d=json.loads(b); 
        for w in d.get('data',[]):
            x=w.get('externalIds') or {}; out.append(rec('s2',w['title'],w.get('abstract'),w.get('publicationDate') or str(w.get('year') or ''),x.get('DOI'),('https://arxiv.org/abs/'+x['ArXiv']) if x.get('ArXiv') else w.get('url'),w.get('venue')))
        tok=d.get('token')
        if not tok: break
        time.sleep(2)
    print('s2',d.get('total') if b else None,len(out)); return out
def acl():
    b=get('https://aclanthology.org/anthology+abstracts.bib.gz')
    if not b: return []
    try: t=gzip.decompress(b).decode()
    except OSError: t=b.decode(errors='ignore')
    a=re.compile('|'.join(re.escape(x) for x in DESK),re.I); m=re.compile(r'\b(LLMs?|language models?|generative AI|ChatGPT|GPT-4|retrieval-augmented|language agents?)\b',re.I); out=[]
    for e in t.split('\n@')[0:]:
        f=lambda k:(re.search(r'\b'+k+r'\s*=\s*"(.*?)"\s*,?\s*\n',e,re.S) or [None,''])[1].replace('{','').replace('}','')
        y=f('year'); 
        if y<'2022': continue
        ti,ab=f('title'),f('abstract')
        if a.search(ti+' '+ab) and m.search(ti+' '+ab): out.append(rec('acl',ti,ab,y,f('doi'),f('url'),f('booktitle')[:80]))
    print('acl',len(out)); return out
def pubmed():
    q='('+' OR '.join(f'"{x}"[tiab]' for x in DESK+['Medicare'])+') AND ('+' OR '.join(f'"{x}"[tiab]' for x in MODEL+['chatbot','chatbots'])+') AND 2022/11:3000[dp]'
    d=json.loads(get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'+urllib.parse.urlencode(dict(db='pubmed',term=q,retmax=2000,retmode='json')))); ids=d['esearchresult']['idlist']; out=[]
    for i in range(0,len(ids),150):
        r=ET.fromstring(get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'+urllib.parse.urlencode(dict(db='pubmed',id=','.join(ids[i:i+150]),retmode='xml'))))
        for p in r.iter('PubmedArticle'):
            g=lambda path:' '.join(''.join(x.itertext()) for x in p.findall(path)); out.append(rec('pubmed',g('.//ArticleTitle'),g('.//AbstractText'),g('.//PubDate/Year')[:4],'','https://pubmed.ncbi.nlm.nih.gov/'+p.find('.//PMID').text,g('.//Journal/Title')))
    print('pubmed',len(ids),len(out)); return out
if __name__=='__main__':
    allr=[]; counts={'date':TODAY,'since':SINCE}
    for f in (openalex,arxiv,s2,acl,pubmed):
        p=f'raw/{f.__name__}.json'
        try: r=json.load(open(p)) if os.path.exists(p) and '--keep' in __import__('sys').argv else f()
        except Exception as e: print(f.__name__,'ERROR',repr(e)[:200]); r=[]
        json.dump(r,open(f'raw/{f.__name__}.json','w')); counts[f.__name__]=len(r); allr+=r
    seen={}
    for r in allr:
        k=norm(r['title'])
        if not k: continue
        if k in seen:
            o=seen[k]; o['db']=o['db']+'+'+r['db'] if r['db'] not in o['db'] else o['db']
            if len(r['abstract'])>len(o['abstract']): o['abstract']=r['abstract']
            if 'arxiv' in r['url'] and 'arxiv' not in o['url']: o['url']=r['url']
        else: seen[k]=dict(r)
    counts['all']=len(allr); counts['unique']=len(seen); json.dump(counts,open('counts.json','w'),indent=1)
    w=csv.DictWriter(open('found.csv','w',newline=''),['db','title','date','venue','doi','url','abstract']); w.writeheader(); w.writerows(seen.values()); print(counts)

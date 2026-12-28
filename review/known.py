"""How many of the papers we already knew were caught? Compares by arXiv number and by title. No AI model."""
import json,csv,re,urllib.request,time,os,sys
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',(t or '').lower()).strip()
core='2406.12045 2506.07982 2606.29225 2608.19861 2503.15520 2404.17723 2503.03669 2601.00596 2604.27891 2608.22538 2610.27655 2406.14884 2403.11322 2310.10501 2505.08643 2602.15859'.split()
k=sorted(set().union(*[re.findall(r'\d{4}\.\d{4,5}',open(f'known_{n}.json').read()) for n in (16,17,18,19)]))
T=json.load(open('known_titles.json')) if os.path.exists('known_titles.json') else {}
todo=[i for i in k if i not in T]
for a in range(0,len(todo),40):
    for t in range(6):
        try: x=urllib.request.urlopen(urllib.request.Request('https://export.arxiv.org/api/query?max_results=60&id_list='+','.join(todo[a:a+40]),headers={'User-Agent':'literature-search/1.0'}),timeout=60).read().decode(); break
        except Exception as e: x=''; time.sleep(8*(t+1))
    for e in x.split('<entry>')[1:]:
        i=re.search(r'abs/(\d{4}\.\d{4,5})',e); g=lambda n:re.sub(r'\s+',' ',re.search(f'<{n}>(.*?)</{n}>',e,re.S)[1]).strip()
        if i: T[i[1]]=dict(title=g('title'),abstract=g('summary'),date=g('published')[:10])
    time.sleep(3)
json.dump(T,open('known_titles.json','w'),indent=0)
F={}
for f in ('found.csv','found2.csv','found3.csv'):
    for r in csv.DictReader(open(f)):
        F.setdefault(norm(r['title']),f)
        for i in re.findall(r'\d{4}\.\d{4,5}',r['url']+' '+r['doi']): F.setdefault(i,f)
hit={i:F.get(i) or F.get(norm(T.get(i,{}).get('title'))) for i in k}
print('known',len(k),'titles',len(T),'caught',sum(bool(v) for v in hit.values()),'| first search',sum(v=='found.csv' for v in hit.values()))
rest=[i for i in k if i not in core]; print('not starting points',len(rest),'caught',sum(bool(hit[i]) for i in rest))
json.dump({i:hit[i] for i in k},open('known_hits.json','w'),indent=0)
for i in rest:
    if not hit[i]: print(i,T.get(i,{}).get('date'),T.get(i,{}).get('title','?')[:120])

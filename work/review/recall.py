"""How complete is the search? Share of fitting papers from two outside lists that the search caught. No AI model; which papers fit was decided by readers who did not know what the search had caught."""
import json,csv,re,os
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',(t or '').lower()).strip()
F={}
for f in ('found.csv','found2.csv','found3.csv','found4.csv','found5.csv'):
    if os.path.exists(f):
        for r in csv.DictReader(open(f)):
            for k in [norm(r['title'])]+re.findall(r'\d{4}\.\d{4,5}',r['url']+' '+r['doi'])+[r['url'].split('/')[-1]]: F.setdefault(k,f)
inn=lambda d:d in('design','design0','test')
def show(name,items):
    n=len(items); by={}
    for i,t in items: by[F.get(i) or F.get(norm(t)) or 'missing']=by.get(F.get(i) or F.get(norm(t)) or 'missing',0)+1
    c=0; print(name,'fitting',n,by)
    for f in ('found.csv','found2.csv','found3.csv','found4.csv','found5.csv'): c+=by.get(f,0); print('   after',f,f'{c} of {n} = {c/n:.0%}')
    for i,t in items:
        if not(F.get(i) or F.get(norm(t))): print('   missing',i,t[:110])
T=json.load(open('known_titles.json'))
T|={x['id']:{'title':x['title']} for x in csv.DictReader(open('step1k.csv' if os.path.exists('step1k.csv') else 'step1k_no_abstracts.csv')) if x['id'] not in T}   # two known papers that came later
show('papers we knew from reading (no starting points)',[(l[0],T[l[0]]['title']) for l in csv.reader(open('known_fit.csv')) if inn(l[1])])
if os.path.exists('refs_fit.csv'):
    X={o[0]:o[1] for o in json.load(open('refs_reviews.json'))}; show('papers cited by other reviews',[(l[0],X[l[0]]) for l in csv.reader(open('refs_fit.csv')) if inn(l[1])])

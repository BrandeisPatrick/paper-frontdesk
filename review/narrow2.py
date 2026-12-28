"""Second wave: word rules as in narrow.py, with a wider desk list, on found2.csv AND on the first-wave records that had 'no desk word' or 'named once'.
Also reports how many of the papers named in notes 16-19 the two waves caught."""
import csv,re,collections,json,sys
src=open('narrow.py').read(); ns={}
exec(src[src.index('desk=re'):src.index('out=[]')],{'re':re},ns); desk,model,agent,design=ns['desk'],ns['model'],ns['agent'],ns['design']
wide=re.compile(desk.pattern+r"|standard operating procedure|\bSOPs?\b|task[- ]oriented dialog|frequently asked questions|\bFAQs?\b|semantic cach|support tickets?|user support|policy (compliance|violation)|enterprise (question answering|RAG|chatbot|knowledge)|(banking|hotel|e-commerce|insurance|telecom|public service|government)[- ](chatbot|assistant|agent)s?|citizen|medicare|voice agents?|concierge|procedural (task|graph|knowledge)",re.I)
if __name__=='__main__':
    R=list(csv.DictReader(open('found2.csv'))); why=collections.Counter(); out=[]
    for r in R:
        t=r['title']+' . '+r['abstract']
        if not r['abstract']:
            ok=wide.search(r['title']) and (model.search(r['title']) or agent.search(r['title'])); why['kept, no abstract' if ok else 'dropped: no abstract, title does not fit']+=1
            if ok: r['note']='no abstract'; out.append(r)
            continue
        for k,rx in (('no desk word',wide),('no language model',model),('nothing that answers',agent),('no design or test word',design)):
            if not rx.search(t): why['dropped: '+k]+=1; break
        else:
            if not wide.search(r['title']) and len(wide.findall(t))<2 and not re.search(r'bench',t): why['kept for a second look: desk named only once']+=1; r['note']='once'; out.append(r)
            else: r['note']=''; out.append(r)
    for k,v in why.most_common(): print(v,k)
    print('new',len(R),'left',len(out)); json.dump(dict(why,new=len(R),left=len(out)),open('narrow2_counts.json','w'),indent=1)
    w=csv.DictWriter(open('step1b.csv','w',newline=''),['id','title','date','venue','doi','url','db','note','abstract'],extrasaction='ignore'); w.writeheader()
    for i,r in enumerate(sorted(out,key=lambda r:r['date'],reverse=True)): w.writerow(dict(r,id=i))
    arx=lambda s:set(re.findall(r'(\d{4}\.\d{4,5})',s)); f1=set();f2=set();k1=set()
    for r in csv.DictReader(open('found.csv')): f1|=arx(r['url']+' '+r['doi'])
    for r in R: f2|=arx(r['url']+' '+r['doi'])
    for r in csv.DictReader(open('step1.csv')): k1|=arx(r['url']+' '+r['doi'])
    allk=set()
    for n in (16,17,18,19):
        k=json.load(open(f'known_{n}.json')); k=set(k) if isinstance(k,list) else set(k.keys()); k=set().union(*[arx(x) for x in k]) ; allk|=k
        print('note',n,'known',len(k),'in wave 1',len(k&f1),'in wave 1 or 2',len(k&(f1|f2)))
    print('all',len(allk),len(allk&f1),len(allk&(f1|f2))); json.dump(sorted(allk-f1-f2),open('missing.json','w'))

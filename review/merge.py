"""Joins the screening decisions, checks them, and counts. No AI."""
import csv,json,collections,re,sys
R={x['id']:x for x in csv.DictReader(open('step1.csv'))}; D={}; bad=[]
for b in '123456':
    ids=set(re.findall(r'^## (\d+) \| \d{4}',open(f'batches/b{b}.md').read(),re.M))
    for l in csv.reader(open(f'decisions/b{b}.csv')):
        if l[0] not in ids: bad.append((b,l[0]))
        if l[0] in D: bad.append(('dup',l[0]))
        D[l[0]]=(l+['']*7)[:7]
print('records',len(D),'of',len(R),'problems',bad[:5])
S={l[0]:(l+['']*7)[:7] for l in csv.reader(open('decisions/second.csv'))}
inc=lambda d:d in('design','design0','test'); a=[(D[i][1],S[i][1]) for i in S]
po=sum(inc(x)==inc(y) for x,y in a)/len(a); p1=sum(inc(x) for x,_ in a)/len(a); p2=sum(inc(y) for _,y in a)/len(a); pe=p1*p2+(1-p1)*(1-p2)
print(f'second reader, {len(a)} records: same in/out {po:.0%}, kappa {(po-pe)/(1-pe):.2f}; first kept {p1:.0%}, second kept {p2:.0%}')
print('first out, second in:',[(i,S[i][1]) for i in S if inc(S[i][1]) and not inc(D[i][1])]); print('first in, second out:',[(i,D[i][1]) for i in S if inc(D[i][1]) and not inc(S[i][1])])
c=collections.Counter(d[1] for d in D.values()); print(c); print(collections.Counter(d[2] for d in D.values() if d[1]=='out'))
I=[d for d in D.values() if d[1] in('design','test')]; al=lambda s:[x for x in re.split(r'[;, ]+',s) if x]
fam=collections.Counter(f for d in D.values() if inc(d[1]) for f in set(re.findall(r'[A-JTX]',re.sub(r'\(.*?\)','',d[3])))); print('families, all kept',fam.most_common())
print('industry',collections.Counter(x for d in D.values() if inc(d[1]) for x in al(d[4].lower())).most_common())
print('measured, with result',collections.Counter(x for d in I for x in al(d[5].lower())).most_common(12))
json.dump(dict(counts=c,out=collections.Counter(d[2] for d in D.values() if d[1]=='out'),families=fam),open('screen_counts.json','w'),indent=1)

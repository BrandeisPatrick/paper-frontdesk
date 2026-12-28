"""Agreement of the second reader on 100 random records of searches 2 and 4."""
import csv
inn=lambda d:d in('design','design0','test'); D={}
for p,fs in (('x','1234'),('w','123')):
    for f in fs:
        for l in csv.reader(open(f'decisions_{p}{f}.csv')): D[p+l[0]]=l
T={}
for p,s in (('x','step1x.csv'),('w','step1w.csv')):
    for x in csv.DictReader(open(s)): T[p+x['id']]=x['title']
S=[l for l in csv.reader(open('second3.csv'))]; P=[(inn(D[l[0]][1]),inn(l[1])) for l in S]; n=len(P)
po=sum(a==b for a,b in P)/n; a=sum(x for x,_ in P)/n; b=sum(y for _,y in P)/n
print(n,'same',po,'kappa',round((po-a*b-(1-a)*(1-b))/(1-a*b-(1-a)*(1-b)),2),'first keeps',a,'second keeps',b)
if __name__=='__main__':
    for l in S:
        if inn(D[l[0]][1])!=inn(l[1]): print(l[0],'first',D[l[0]][1:3],'second',l[1:3],T[l[0]][:120])

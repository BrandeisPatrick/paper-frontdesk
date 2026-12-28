"""Word rules for the third wave (thin industries). The industry word stands in for the desk word, so an answering word is asked for more strictly."""
import csv,re,collections,json
from narrow2 import model,design,wide
ans=re.compile(r"chatbots?|virtual (assistant|agent)|conversational (AI|agent|assistant)|question[- ]answering|\bQ ?& ?A\b|\bQA\b|help ?desk|customer (service|support|inquir|quer)|call cent|contact cent|reception|concierge|navigator|assistant (for|that|to)|AI assistant",re.I)
ind=dict(medicare=r"medicare|medicaid|health insurance|health plan|insurance (benefit|coverage|plan)|patient portal|reception|appointment|enrol",engineering=r"construction|building (code|regulation|information)|engineering (firm|document|office|practice|project)|field service|contractor",hotel=r"hotel|hospitality|concierge|guest",banking=r"bank|financial service")
out=[];why=collections.Counter();by=collections.Counter()
for r in csv.DictReader(open('found3.csv')):
    t=r['title']+' . '+r['abstract']; k=None
    if not r['abstract']: k='no abstract'
    elif not re.search(ind[r['wave']],t,re.I): k='no industry word'
    elif not model.search(t): k='no language model'
    elif not ans.search(t): k='nothing that answers'
    elif not design.search(t): k='no design or test word'
    elif not (ans.search(r['title']) or len(ans.findall(t))>=2): k='answering named only once, in passing'
    if k: why['dropped: '+k]+=1
    else: r['note']=r['wave']; out.append(r); by[r['wave']]+=1
print(why,len(out),by); json.dump(dict(why,left=len(out),by=by),open('narrow3_counts.json','w'),indent=1)
w=csv.DictWriter(open('step1c.csv','w',newline=''),['id','title','date','venue','doi','url','db','note','abstract'],extrasaction='ignore'); w.writeheader()
for i,r in enumerate(sorted(out,key=lambda r:r['date'],reverse=True)): w.writerow(dict(r,id=i))

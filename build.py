"""Validate bank/*.txt and write questions.json. Line: level|question|right|wrong|wrong|wrong[|note]"""
import json,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
out=[];seen={};bad=0
for c in "his geo sci tec art ent spo biz cul log".split():
    n=0
    for i,l in enumerate(open(f'bank/{c}.txt').read().strip().split('\n'),1):
        p=l.split('|')
        ok=len(p) in(6,7) and p[0] in'EMH' and len(set(x.lower() for x in p[2:6]))==4 and all(p)
        if p[1].lower() in seen: ok=False
        if not ok: print('BAD',c,i,l);bad+=1;continue
        seen[p[1].lower()]=1;n+=1
        d=dict(id=f'{c}{i:03}',c=c,d=p[0],q=p[1],a=p[2:6])
        if len(p)==7:d['n']=p[6]
        out.append(d)
    print(c,n)
open('questions.json','w').write('[\n'+',\n'.join(json.dumps(d,ensure_ascii=False) for d in out)+'\n]\n')
print(len(out),'questions,',bad,'bad')
long=[d['id'] for d in out if d['c']!='log' and len(d['a'][0])>1.6*max(map(len,d['a'][1:])) and len(d['a'][0])>25]
print('answer much longer than others:',long)
# answers leaked in the question
print('leaks:',[(d['id'],d['q'],d['a'][0]) for d in out if len(d['a'][0])>3 and d['a'][0].lower() in d['q'].lower()])

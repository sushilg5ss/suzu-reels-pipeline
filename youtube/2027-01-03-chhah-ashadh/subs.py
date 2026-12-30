import json,re,tl
from tl import *
W={f:json.load(open(f'vo/{f}.json')) for f in 'abcdefghz'};out=[]
def cl(s):return re.sub(r'\s+',' ',s.replace('...',' ').replace('…',' ')).strip().replace(' ।','।')
for q in S:
    for n,o in q['say']:
        f,a,b=L[n];k=TEMPO.get(n,1);w=[x for x in W[f] if x[1]>=a-.03 and x[1]<b-.02];g=[[]]
        for x in w:
            g[-1].append(x)
            if x[0][-1] in '।?!' or (x[0].endswith('...') and len(cl(' '.join(y[0] for y in g[-1])))>16) or (x[0][-1]==',' and len(cl(' '.join(y[0] for y in g[-1])))>18) or len(cl(' '.join(y[0] for y in g[-1])))>46:g.append([])
        g=[y for y in g if y]
        # join very short neighbours
        m=[]
        for y in g:
            if m and len(cl(' '.join(z[0] for z in m[-1]+y)))<=44 and y[0][1]-m[-1][-1][2]<.75:m[-1]+=y
            else:m.append(list(y))
        for y in m:out.append([q['t']+o+(y[0][1]-a)/k-.05,q['t']+o+(y[-1][2]-a)/k+.35,cl(' '.join(z[0] for z in y))])
for i,a,b,s in(('mdial',.5,1.7,'मत जा बेटा।'),('mdial',2.25,3.95,'और जाना ही है,'),('mdial',4.2,6.5,'तो चोटी पर बाँसुरी मत बजाना।'),('talk',3.1,4.0,'कौन हो तुम?'),('p1',.55,3.3,'मुझे जाने दो। मेरे खेत में रोपाई है।'),('p3',.65,2.9,'छह गते आषाढ़। उस दिन आ जाना।')):out.append([AT[i]+a,AT[i]+b,s])
for x in out:x[2]=x[2].replace('एक लड़के ने बात नहीं मानी','एक लड़के ने यह बात नहीं मानी')
out.sort()
for a,b in zip(out,out[1:]):a[1]=min(a[1],b[0]-.02)
json.dump(out,open('subs.json','w'),ensure_ascii=False,indent=0)
def ts(t):return f'{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}'
open('6-ashadh-hindi.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n' for i,(a,b,s) in enumerate(out)))
for a,b,s in out:print(f'{a:.2f} {b-a:.2f} {s}')
print(round(DUR,2))

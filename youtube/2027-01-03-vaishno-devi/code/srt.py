import json,re
from tl import *
P='/home/claude/rp/youtube/2027-01-03-vaishno-devi/parts';Q=[]
for n in range(1,20):
    w=[x for x in json.load(open(f'{P}/{n}.json'))['words'] if not x['text'].startswith('[') and x['text'].strip()];cur=[]
    def flush():
        global cur
        if cur:Q.append((A(n,cur[0]['start']),A(n,cur[-1]['end']),' '.join(x['text'].strip() for x in cur)))
        cur=[]
    for i,x in enumerate(w):
        cur.append(x);s=' '.join(y['text'] for y in cur);end=x['text'].rstrip()[-1:] in '।!?'
        rest=w[i+1:];k=next((j for j,y in enumerate(rest) if y['text'].rstrip()[-1:] in ',।!?'),0);nx=' '.join(y['text'] for y in rest[:k+1])
        if end and len(s)>=14 or end and not rest or (x['text'].endswith(',') and len(s)+len(nx)>62) or len(s)>66 or (rest and rest[0]['start']-x['end']>1.0):flush()
    flush()
f=lambda x:f"{int(x//3600):02d}:{int(x//60)%60:02d}:{int(x)%60:02d},{int(x*1000)%1000:03d}"
with open('vaishno-devi-hindi.srt','w') as o:
    for i,(a,b,t) in enumerate(Q):
        b=max(b+.25,a+1.0);b=min(b,Q[i+1][0]-.03) if i+1<len(Q) else b
        if len(t)>40:
            m=min((j for j,c in enumerate(t) if c==' '),key=lambda j:abs(j-len(t)/2)-(6 if t[j-1]==',' else 0));t=t[:m]+'\n'+t[m+1:]
        o.write(f"{i+1}\n{f(a)} --> {f(b)}\n{t}\n\n")
print(len(Q),max(len(q[2]) for q in Q))
CH=[(1,'वैष्णो देवी का वो दरवाज़ा'),(2,'पुरानी गुफा कब खुलती है?'),(4,'गुफा के अंदर क्या है'),(6,'10 लाख साल पुरानी गुफा'),(7,'श्रीधर, कन्या और भैरवनाथ'),(8,'बाणगंगा, चरण पादुका, अर्धकुंवारी'),(9,'गर्भजून की पर्ची और भैरव की कथा'),(11,'कटरा से भवन: कौन सा रास्ता?'),(12,'हेलिकॉप्टर, बैटरी कार, रोपवे'),(14,'कैसे पहुँचें और यात्रा कार्ड'),(15,'ठंड, बर्फ़ और सामान'),(16,'सबसे ज़्यादा पूछे गए सवाल'),(17,'जो कम लोग जानते हैं'),(18,'राजा जो नंगे पाँव आता था')]
open('chapters.txt','w').write('\n'.join(f"{int(ST[n]//60)}:{int(ST[n]%60):02d} {t}" for n,t in CH))

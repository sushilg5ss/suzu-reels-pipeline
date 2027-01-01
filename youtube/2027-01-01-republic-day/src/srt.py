import json,re
from tl import *
P='/home/claude/rp/youtube/2027-01-01-republic-day/parts';Q=[]
for n in range(1,21):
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
with open('republic-day-hindi.srt','w') as o:
    for i,(a,b,t) in enumerate(Q):
        b=max(b+.25,a+1.0);b=min(b,Q[i+1][0]-.03) if i+1<len(Q) else b
        if len(t)>40:
            m=min((j for j,c in enumerate(t) if c==' '),key=lambda j:abs(j-len(t)/2)-(6 if t[j-1]==',' else 0));t=t[:m]+'\n'+t[m+1:]
        o.write(f"{i+1}\n{f(a)} --> {f(b)}\n{t}\n\n")
print(len(Q),max(len(q[2]) for q in Q))
CH=[(1,'26 जनवरी की परेड, सामने से'),(2,'26 जनवरी ही क्यों?'),(3,'10:18, जब भारत गणराज्य बना'),(4,'पहली परेड कहाँ हुई थी?'),(5,'2027 में क्या ख़ास'),(6,'टिकट कब मिलेंगे?'),(7,'8:55 वाला नियम'),(8,'दाम, 6 काउंटर और ठगी'),(9,'बिना टिकट, 2 मुफ़्त तरीक़े'),(10,'कौन सा मेट्रो स्टेशन?'),(11,'गेट का समय, क्या मना है'),(12,'ठंड और बच्चे'),(13,'जवानों की तैयारी'),(14,'21 तोपें, 52 सेकंड'),(15,'मार्च और झाँकियाँ'),(16,'आसमान में 29 विमान'),(17,'बीटिंग रिट्रीट'),(18,'4 दिन का दिल्ली प्लान'),(19,'ये 5 ग़लतियाँ मत करना')]
open('chapters.txt','w').write('\n'.join(f"{int(ST[n]//60)}:{int(ST[n]%60):02d} {t}" for n,t in CH))

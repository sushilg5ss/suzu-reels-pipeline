import json,re
from tl import *
P='/home/claude/rp/youtube/2027-01-01-naga-sadhu/parts';Q=[]
for n in range(1,12):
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
with open('naga-sadhu-hindi.srt','w') as o:
    for i,(a,b,t) in enumerate(Q):
        b=max(b+.25,a+1.0);b=min(b,Q[i+1][0]-.03) if i+1<len(Q) else b
        if len(t)>40:
            m=min((j for j,c in enumerate(t) if c==' '),key=lambda j:abs(j-len(t)/2)-(6 if t[j-1]==',' else 0));t=t[:m]+'\n'+t[m+1:]
        o.write(f"{i+1}\n{f(a)} --> {f(b)}\n{t}\n\n")
print(len(Q),max(len(q[2]) for q in Q))
CH=[(1,'कुंभ ख़त्म, और हज़ारों साधु ग़ायब'),(2,'एक रस्सी ढीली होती है'),(3,'ये घर क्यों नहीं जाते'),(4,'पहला रास्ता: आश्रम, नोएडा में भी'),(5,'दूसरा रास्ता: रमता पंच'),(6,'गोकुल 1757: हाथ में त्रिशूल क्यों'),(7,'तीसरा रास्ता: गिरनार और मृगी कुंड'),(8,'चौथा रास्ता: बर्फ़ में बदरीनाथ'),(9,'सब एक दिन पहुँचते कैसे हैं'),(10,'जवाब, और 2027 में कब दिखेंगे'),(11,'शायद सवाल ही उल्टा है')]
open('chapters.txt','w').write('\n'.join(f"{int(ST[n]//60)}:{int(ST[n]%60):02d} {t}" for n,t in CH))

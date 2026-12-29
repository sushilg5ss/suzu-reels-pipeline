import json,re
from tl import *
P='/home/claude/rp/youtube/2026-12-30-char-dham/parts';Q=[]
for n in range(1,19):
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
with open('char-dham-hindi.srt','w') as o:
    for i,(a,b,t) in enumerate(Q):
        b=max(b+.25,a+1.0);b=min(b,Q[i+1][0]-.03) if i+1<len(Q) else b
        if len(t)>40:
            m=min((j for j,c in enumerate(t) if c==' '),key=lambda j:abs(j-len(t)/2)-(6 if t[j-1]==',' else 0));t=t[:m]+'\n'+t[m+1:]
        o.write(f"{i+1}\n{f(a)} --> {f(b)}\n{t}\n\n")
print(len(Q),max(len(q[2]) for q in Q))
CH=[(1,'चार धाम कर आए? बुज़ुर्ग का सवाल'),(2,'एक नाम, 2 यात्राएँ'),(3,'मूल चार धाम कौन से हैं'),(4,'नक्शे की सीधी लकीर'),(5,'बदरीनाथ: नदी से निकली मूर्ति'),(6,'द्वारका: समुद्र में डूबा शहर'),(7,'जगन्नाथ पुरी: अधूरी मूर्ति'),(8,'पुरी की वो रात: ब्रह्म पदार्थ'),(9,'रामेश्वरम: रेत का शिवलिंग'),(10,'भगवान विष्णु का एक दिन'),(11,'केदारनाथ मूल चार धाम में क्यों नहीं'),(12,'गंगोत्री और यमुनोत्री'),(13,'ग़ायब हुआ शब्द'),(14,'"छोटा" कब हटा'),(15,'दोनों यात्राएँ आमने-सामने'),(16,'2027 की तैयारी: 3 तारीख़ें'),(17,'दोनों को जोड़ने वाला धागा'),(18,'आपके कितने धाम हुए?')]
open('chapters.txt','w').write('\n'.join(f"{int(ST[n]//60)}:{int(ST[n]%60):02d} {t}" for n,t in CH))

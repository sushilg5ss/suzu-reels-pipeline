"""timeline: A(n,t) = film time of second t of part n's voice"""
import json
DU={int(k):v for k,v in json.load(open('/home/claude/rday/du.json')).items()};FPS=25
LEAD=.35;TAILS={1:.7,3:1.0,5:.6,6:.6,9:.6,13:.7,14:2.0,15:.9,16:.7,17:2.4,18:.6,19:1.0,20:17.,21:0.}
DU[21]=12.0
def lead(n):return .8 if n==1 else 0. if n in(0,21) else LEAD
def frames(n):return int(round((lead(n)+DU[n]+TAILS.get(n,.45))*FPS)) if n else int(DU[0]*FPS)
ORDER=[1,0]+list(range(2,14))+[21]+list(range(14,21));ST={};_t=0
for n in ORDER:ST[n]=_t/25;_t+=frames(n)
DUR=_t/25
A=lambda n,t=0:ST[n]+lead(n)+t
END=lambda n:ST[n]+frames(n)/25
if __name__=='__main__':
    for n in ORDER:print(n,round(ST[n],2),frames(n))
    print(DUR,DUR/60)

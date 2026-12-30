"""timeline: A(n,t) = film time of second t of part n's voice"""
import json
from parts import D,frames,lead,tail
ORDER=[1,0]+list(range(2,12));ST={};_t=0
for n in ORDER:ST[n]=_t/25;_t+=frames(n)
DUR=_t/25
A=lambda n,t=0:ST[n]+lead(n)+t
END=lambda n:ST[n]+frames(n)/25
if __name__=='__main__':
    for n in ORDER:print(n,round(ST[n],2),frames(n))
    print(DUR)

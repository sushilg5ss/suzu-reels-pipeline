import json,numpy as np,math
d=json.load(open('/home/claude/vd/osm.json'))['elements'];W_={e['id']:e for e in d if e['type']=='way'}
g=lambda i:np.array([(p['lon'],p['lat']) for p in W_[i]['geometry']])
A0=np.vstack([g(102769575),g(864300417),g(419064290)]);HK=g(419064289);HT=g(419064291);TK=g(166322201);RP=g(832372417)
OLD=np.vstack([A0,HT,TK]);NEW=np.vstack([A0,HK,TK])
def cum(a):x=a[:,0]*math.cos(math.radians(33))*111320;y=a[:,1]*110950;return np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]
def at(a,m):c=cum(a);return float(np.interp(m,c,a[:,0])),float(np.interp(m,c,a[:,1]))
J=json.load(open('/home/claude/vd/geo/trik.json'));Hh=np.fromfile('/home/claude/vd/geo/trik_h.f32',np.float32).reshape(J['hh'],J['hw'])
mm=lambda q:math.asinh(math.tan(math.radians(q)));b=J['b']
def alt(lo,la):
    i=int((lo-b[0])/(b[2]-b[0])*(J['hw']-1));j=int((mm(b[3])-mm(la))/(mm(b[3])-mm(b[1]))*(J['hh']-1));return float(Hh[j,i])
P={'katra':(74.9318,32.9925),'ban':at(A0,1165+250),'charan':at(A0,1165+1823+500),'adh':tuple(HK[0]),'himk':at(HK,2750),'bhawan':(74.9490,33.0311),'bhairon':(74.94477,33.02492)}
h=[alt(*p) for p in HT];k=int(np.argmax(h));P['sanji']=tuple(HT[k])
if __name__=='__main__':
    for n,p in P.items():print(n,np.round(p,4),round(alt(*p)),'m',round(alt(*p)*3.281),'ft')
    print('hathi max',max(h)*3.281,'himk max',max(alt(*p) for p in HK)*3.281, 'len old',cum(OLD)[-1],'new',cum(NEW)[-1])

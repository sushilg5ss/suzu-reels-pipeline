import json,numpy as np,math
g=json.load(open('geo/trek.json'));h=np.fromfile('geo/trek_h.f32',np.float32).reshape(g['hh'],g['hw']);b=g['b'];m=lambda q:math.asinh(math.tan(math.radians(q)))
R=json.load(open('geo/route.json'));a=np.array(R['R']['trek'])
la=np.radians(a[:,1]);x=np.radians(a[:,0])*np.cos(la.mean());d=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(la))*6371)]
P=dict(R['P']);P['nain']=(77.6573,31.6371);P['seedhi']=(77.6510,31.6555);P['bahi']=(77.6516,31.6551);P['top']=(77.64700,31.65931)
# dense polyline
n=1200;q=np.linspace(0,d[-1],n);L=np.c_[np.interp(q,d,a[:,0]),np.interp(q,d,a[:,1])]
o=['jaon','singhgad','barati','thachru','kalighati','bhimtalai','kunsha','bhimdwar','parvati','nain','bahi','top']
at=lambda p:int(np.hypot((L[:,0]-p[0])*.852,L[:,1]-p[1]).argmin())
P['kunsha']=tuple(L[int(10.65/d[-1]*n)])
idx={k:at(P[k]) for k in o};idx['jaon']=0;idx['top']=n-1;print(idx)
seg={f"{u}>{v}":L[idx[u]:idx[v]+1].tolist() for u,v in zip(o,o[1:])}
P.update(nirmand=(77.5786,31.4338),rampur=(77.6300,31.4490),shimla=(77.1734,31.1048),bagipul=(77.5620,31.5135),samej=(77.7005,31.5495))
json.dump({"P":P,"R":seg},open('geo/route.json.new','w'))
def alt(lo,la):
    x=(lo-b[0])/(b[2]-b[0])*(g['hw']-1);y=(m(b[3])-m(la))/(m(b[3])-m(b[1]))*(g['hh']-1);return x,y,h[int(y)-1:int(y)+2,int(x)-1:int(x)+2].mean()
for k in o: print(k,[round(float(v)) for v in alt(*P[k])])

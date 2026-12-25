import json,numpy as np,math
N,NT,WY=json.load(open('geo/osm.json'))
t,n=WY['819894224'];a=np.array([N[k] for k in n if k in N]);R=6371.0
def km(a):
    la=np.radians(a[:,1]);x=np.radians(a[:,0])*np.cos(la.mean());return np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(la))*R)]
d=km(a);print("trail map km",d[-1],len(a))
P={"jaon":(77.5690,31.5613),"singhgad":(77.5798,31.5711),"barati":(77.5874,31.5832),"thachru":(77.5955,31.6083),"kalighati":(77.5978,31.6185),"bhimtalai":(77.6046,31.6279),"bhimdwar":(77.6339,31.6299),"parvati":(77.6426,31.6359),"seedhi":(77.6510,31.6555),"top":(77.6466,31.6589)}
for k,p in P.items():
    q=np.hypot((a[:,0]-p[0])*.852,a[:,1]-p[1])*111;i=q.argmin();print(k,"off km",round(q[i],2),"at km",round(d[i],1))
json.dump({"P":P,"R":{"trek":a.tolist()}},open("geo/route.json","w"))

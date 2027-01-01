"""central Delhi from OSM: ground texture, occupancy, building polygons. units 100 m, origin India Gate"""
import json,numpy as np,cv2,math,os,re
LO0,LA0=77.2295,28.6129;KX=math.cos(math.radians(28.63))*1113.2;KY=1108.0
def xy(lon,lat):return (lon-LO0)*KX,(lat-LA0)*KY
X0,X1,Y0,Y1=-46,34,-20,60;N=8000;S=N/(X1-X0)
def px(x,y):return (x-X0)*S,(Y1-y)*S
E=json.load(open('/home/claude/rday/osm.json'))['elements']
def geom(e):return [xy(p['lon'],p['lat']) for p in e.get('geometry',[]) if p]
def nm(e):t=e.get('tags',{});return t.get('name:en') or t.get('name','')
def rels():
    out=[]
    for e in E:
        if e['type']=='relation' and 'building' in e['tags']:
            if 'members' not in e:
                g=geom(e)
                if len(g)>3:out.append((g,e['tags'],nm(e)))
                continue
            for m in e['members']:
                if m.get('role')=='outer' and m.get('geometry') and len(m['geometry'])>3:
                    g=[xy(p['lon'],p['lat']) for p in m['geometry'] if p]
                    if g[0]==g[-1]:out.append((g[:-1],e['tags'],nm(e)))
    return out
def blds():
    o=[]
    for e in E:
        if e['type']=='way' and 'building' in e.get('tags',{}) and len(e.get('geometry',[]))>3:
            g=geom(e);o.append((g[:-1] if g[0]==g[-1] else g,e['tags'],nm(e)))
    return o+rels()
KP=[xy(77.20576,28.61407),xy(77.2150,28.61362),xy(77.2285,28.61296)]
W_={'motorway':.28,'trunk':.28,'primary':.24,'secondary':.20,'tertiary':.14,'residential':.08,'unclassified':.08,'pedestrian':.06,'living_street':.06}
def ground():
    im=np.zeros((N,N,3),np.uint8);im[:]=(112,122,98);r=np.random.default_rng(1)
    n=cv2.resize(r.normal(0,1,(500,500)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
    south=np.zeros((N,N),np.uint8);p=[px(*q) for q in((X0,10),(-22,12),(-10,17),(8,14),(12,2),(14,-20),(X0,-20))];cv2.fillPoly(south,[np.array(p,np.int32)],255);south=cv2.GaussianBlur(south,(0,0),60)[...,None]/255.
    im=(im*(1-south)+np.array((84,106,62))*south+n[...,None]*7).clip(0,255).astype(np.uint8)
    park=np.zeros((N,N),np.uint8);occ=np.zeros((N,N),np.uint8);emi=np.zeros((N,N),np.uint8)
    poly=lambda m,g,c:cv2.fillPoly(m,[np.array([px(*q) for q in g],np.float32).__mul__(8).astype(np.int32)],c,cv2.LINE_AA,3)
    for e in E:
        t=e.get('tags',{});g=geom(e)
        if len(g)<3:continue
        if t.get('leisure') in('park','garden','golf_course','pitch','common') or t.get('landuse') in('grass','forest') or t.get('natural') in('wood','grassland'):poly(im,g,(86,110,62));poly(park,g,255)
    # lawns of Kartavya Path
    a,b=np.array(KP[1]),np.array(KP[2]);u=(b-a)/np.hypot(*(b-a));v=np.array([-u[1],u[0]])
    for s in(-1,1):poly(im,[a+v*s*.20,b-u*1.5+v*s*.20,b-u*1.5+v*s*1.35,a+v*s*1.35],(96,124,66));poly(park,[a+v*s*.9,b+v*s*.9,b+v*s*1.45,a+v*s*1.45],255)
    for e in E:
        t=e.get('tags',{});g=geom(e)
        if t.get('natural')=='water' and len(g)>3:poly(im,g,(58,92,104));poly(occ,g,255)
        if t.get('waterway') in('river','canal') and len(g)>1:cv2.polylines(im,[np.array([px(*q) for q in g],np.int32)],False,(58,92,104),int(1.2*S if t['waterway']=='river' else .1*S),cv2.LINE_AA)
    for e in E:
        t=e.get('tags',{});h=t.get('highway')
        if h in W_ and len(e.get('geometry',[]))>1:
            g=np.array([px(*q) for q in geom(e)],np.float32);w=max(2,int(W_[h]*S));q=[(g*8).astype(np.int32)];cv2.polylines(im,q,False,(122,120,116) if W_[h]>.1 else (136,132,122),w,cv2.LINE_AA,3);cv2.polylines(occ,q,False,255,w+4,cv2.LINE_AA,3)
            if W_[h]>.1:cv2.polylines(emi,q,False,255,w,cv2.LINE_AA,3)
    k=[(np.array([px(*q) for q in KP],np.float32)*8).astype(np.int32)];cv2.polylines(im,k,False,(176,122,92),int(.40*S),cv2.LINE_AA,3);cv2.polylines(im,k,False,(150,142,134),int(.24*S),cv2.LINE_AA,3);cv2.polylines(occ,k,False,255,int(.5*S),cv2.LINE_AA,3)
    for g,t,n_ in blds():poly(occ,g,255)
    return im,park,occ,emi,south[...,0]
if __name__=='__main__':
    im,park,occ,emi,so=ground();cv2.imwrite('r/ground.png',im[...,::-1]);cv2.imwrite('r/emi.png',cv2.GaussianBlur(emi,(0,0),3));r=np.random.default_rng(3);T=[]
    for i in range(150000):
        x,y=r.uniform(X0+1,X1-1),r.uniform(Y0+1,Y1-1);a,b=map(int,px(x,y))
        if occ[b,a]:continue
        pr=.55 if park[b,a] else .05+.42*so[b,a]
        if abs(y-np.interp(x,[q[0] for q in KP],[q[1] for q in KP]))<.9 and -24<x<0:continue
        if x*x+y*y<4:continue
        if r.random()<pr:T.append((x,y,r.uniform(.045,.095)))
    a,b=np.array(KP[1]),np.array(KP[2])
    for s in(-1,1):
        for o in(1.0,1.22):
            for w in np.linspace(0,1,70):p=a+(b-a)*w*.93;T.append((p[0]+r.normal(0,.02),p[1]+s*o,r.uniform(.07,.09)))
    np.save('r/trees.npy',np.array(T,np.float32));print(len(T),len(blds()));cv2.imwrite('t.jpg',cv2.resize(im[...,::-1],(1600,1600),interpolation=cv2.INTER_AREA))

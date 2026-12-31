from lib3 import *
def shoe(m,mg,loc,rot,mir=1):
    """embroidered jutti with a curled toe, about 28 cm"""
    nu,nv=90,40;u=np.linspace(0,1,nu);v=np.linspace(0,2*np.pi,nv,endpoint=False);U,V=np.meshgrid(u,v,indexing='ij');wd=.048*(np.sin(np.pi*np.clip(U*.92+.06,0,1))**.45)*(1-.55*np.clip((U-.62)/.38,0,1)**1.3)+.002;bend=.010*np.sin(U*np.pi)*mir;wd=wd*np.sqrt(np.clip(U/.075,0,1))
    h=np.interp(U,[0,.08,.35,.5,.62,.8,.93,1],[.062,.070,.056,.060,.056,.040,.022,.004]);x=np.cos(V)*wd+bend;up=np.sin(V);z=np.where(up>0,up**.8 if 0 else np.abs(up)**.8*h,-np.abs(up)*.008)+.010;y=U*.29
    c=np.clip((U-.80)/.20,0,1);z=z+.040*c**2;y=y-.018*c**3
    # opening at the heel half
    op=(U>.05)&(U<.50)&(up>.30);z=np.where(op,np.minimum(z,.018+.030*np.abs(np.cos(V))*1.2),z)
    vv=np.stack([x,y,z],-1).reshape(-1,3);I=np.arange(nu*nv).reshape(nu,nv);J=np.roll(I,-1,1);f=np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4);o=big('shoe',vv,f,m);o.location=loc;o.rotation_euler[2]=math.radians(rot)
    for w_ in(.55,.62,.70,.78):
        P=[]
        for a in np.linspace(.15,math.pi-.15,26):
            i=int(w_*(nu-1));j=int(a/(2*math.pi)*nv)%nv;P.append(vv[i*nv+j])
        for p in P:
            q=lathe([(0,-.0028),(.0032,0),(0,.0032)],8,mg,tuple(p),'bead');q.parent=o
    for e in np.linspace(.06,.50,40):
        for sg in(.17*math.pi,.83*math.pi):
            i=int(e*(nu-1));j=int(sg/(2*math.pi)*nv);q=lathe([(0,-.003),(.0034,0),(0,.0034)],8,mg,tuple(vv[i*nv+j]),'bead');q.parent=o
    return o
def foot(x,y,z,rot,m,mir=1):
    r=math.radians(rot);P=[(0,0,.030,.036),(.004*mir,.075,.024,.055),(.0,.145,.040,.036)]+[(mir*(-.034+.018*i),.205-.010*abs(i-.6)-.006*i,.0115-.0011*i,.0135-.0012*i) for i in range(5)]
    for a,b,ra,rb in P:
        o=lathe([(0,.0012),(.8,.0011),(1,0)],28,m,(x+a*math.cos(r)-b*math.sin(r),y+a*math.sin(r)+b*math.cos(r),z),'ft');o.scale=(ra,rb,1);o.rotation_euler[2]=r
def build(s):
    world('kiara_1_dawn',.5,rot=200);st=pbr('old_stone_wall',1.5,tint=(.74,.70,.66));fl=pbr('granite_tile_03',1.6,rough=.40,tint=(.70,.60,.46));wall=wetrock((.66,.64,.62),2.,.75)
    for i in range(12):box(-2.6,2.6,.36*i,.36*i+3.5 if i==11 else .36*i+.40,-.4,.16*i,fl if i%1==0 else st,.012)
    grid(6,3.4,160,100,lambda X,Y:.006*noise(X,Y,2,4,3),fl,(0,-1.7,0))
    for sg in(-1,1):
        q=grid(9,4.5,260,140,lambda X,Y:.32*noise(X+4,Y+7,.9,6,5+sg),wall,(sg*2.7,2.2,1.9));q.rotation_euler=(math.pi/2,0,sg*math.pi/2) if 0 else (0,math.radians(-90*sg),0)
    v=mat('velvet',(.30,.008,.02),.8);v.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.15;g=mat('zari',(.98,.70,.22),.25,1)
    shoe(v,g,(-.62,-.62,.002),8,1);shoe(v,g,(-.47,-.66,.002),-6,-1)
    b=brass(.3)
    for i in(1,4,7):
        for sg in(-1,1):diya((sg*1.35,.36*i+.2,.16*i),b,5,r=.05)
    A,B=fmats();scatter(26,lambda r:(r.uniform(-1.2,1.2),r.uniform(-1.4,-.1),.01),(A,B),5,(.014,.024))
    light('AREA',(.4,6.5,4.2),260,(1,.74,.44),1.6,to=(0,0,.3));light('AREA',(-2.2,-3,2.6),34,(.7,.82,1),1.4,to=(0,0,0))
    cams=[((-.10,-1.30,.30),(-.50,-.50,.05),38),((.06,-1.50,.42),(-.38,-.36,.08),40),((.20,-1.75,.56),(-.22,-.10,.14),42),((.24,-1.95,.72),(-.05,.35,.26),44),((.14,-2.1,.90),(.0,.85,.42),46)]
    return dict(cams=cams,passes={'a':lambda:None},spp=24,ex=1.5,pk=[0,2,4],dof=None)

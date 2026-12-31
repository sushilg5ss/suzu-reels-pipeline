from lib3 import *
FT=.3048
def path(s):return .42*np.sin(s*.33)+.22*np.sin(s*.71+1),.95+.16*np.sin(s*.27+.6)
def rad(s):
    w=.80+.16*np.sin(s*.9+.4)+.10*np.sin(s*2.1);k=np.clip((s-26.2)/2.4,0,1);k=k*k*(3-2*k);m=np.clip((1.2-s)/2.4,0,1);return w+.9*k+.35*m,.92+.14*np.sin(s*.8)+.95*k+.25*m,.98+.0*s
def feat(S,A,X,Z):
    o=np.zeros_like(S)
    # roof like a many hooded serpent: ridges that fan out toward the pilgrim
    g=np.exp(-((S-12.2)/2.3)**4);th=A-np.pi/2;top=np.clip(1-(np.abs(th)/1.25)**4,0,1);fan=np.clip((15.0-S)/5.5,.18,1);rib=np.cos(th/fan*6.2)**2;o-=g*top*(.17*rib-.05)
    hood=np.zeros_like(S)
    for i,t0 in enumerate((-.86,-.43,0,.43,.86)):
        hood=np.maximum(hood,np.exp(-(((th-t0*1.0)/.19)**2+((S-10.0-.35*abs(t0))/.52)**2)))
    o-=top*.20*hood
    # paw on right wall at 59 ft
    y0,z0=18.0,.42;sd=(np.cos(A)>0)
    P=[(0,-.05,.105,.075)]+[(d,.10-abs(d)*.45,.036,.05) for d in(-.125,-.043,.043,.125)]
    for a,b,ra,rb in P:o+=sd*.075*np.clip(1.25*np.exp(-(((S-y0-a)/ra)**2+((Z-z0-b)/rb)**2)**1.6),0,1)
    return o
def build(s):
    world(None,.02,col=(.55,.68,1));m=wetrock((.70,.70,.70),1.35,.52);C=cavetube(30.6,path,rad,1500,330,m,3,.20,.02,feat,1.,lambda S,A,X,Z:np.exp(-(((S-18)/.36)**2+((Z-.45)/.34)**2)**2)*(np.cos(A)>0))
    cx=lambda y:float(path(np.array(y*1.))[0]);b=brass(.3)
    # end wall
    rock((cx(30.4),32.0,1.1),(3.4,1.6,3.2),21,m,.34)
    # Bhairon's torso: long rock on the floor, 14 ft
    rk=wetrock((.80,.66,.56),1.1,.30,'coast_sand_rocks_02' if 0 else 'rock_face');o=rock((cx(2.6)+.05,2.75,.10),(.46,2.14,.30),33,rk,.16,220);o.rotation_euler[2]=math.radians(-6)
    w=watermat();q=grid(5,25.5,60,300,lambda X,Y:.006*noise(X+9,Y+9,3.,3,4),w,(0,18.0,.17));
    Ls=[]
    for i,(y,sd,z) in enumerate(((.9,-1,.62),(3.9,1,.66),(6.8,-1,.70),(9.4,1,.62),(12.6,-1,.60),(15.4,1,.74),(17.2,-1,.66),(20.4,1,.66),(23.2,-1,.70),(25.6,1,.62))):
        x=cx(y)+sd*(float(rad(np.array(y))[0])*.80);rock((x+sd*.10,y,z-.13),(.20,.20,.10),50+i,m,.2,40);Ls.append(diya((x-sd*.03,y,z),b,24))
    # darshan place: light, red cloth, marigolds. No form is drawn.
    ex=cx(29.);A,B=fmats();red=mat('red',(.55,.012,.02),.55);gold=mat('gold',(.95,.62,.18),.3,1)
    def cl(X,Y):return .26*np.exp(-((X/.8)**2+(Y/.5)**2)*1.1)+.02*np.sin(X*26)+.012*np.sin(Y*31+X*9)
    c=grid(1.9,1.1,220,120,cl,red,(ex,29.2,.30));grid(2.36,.06,220,6,lambda X,Y:cl(X,Y-.0)*0+.02*np.sin(X*26)+.05,gold,(ex,28.58,.34))
    r=np.random.default_rng(2);garland([(ex+1.0*math.cos(t),29.15+.52*math.sin(t),.55+.12*math.sin(t*2)) for t in np.linspace(math.pi,2*math.pi,40)],(A,B),.05)
    scatter(60,lambda r:(ex+r.uniform(-1,1),28.4+r.uniform(-.12,.12),.36),(A,B),5,(.03,.045))
    for sd in(-1,1):Ls.append(diya((ex+sd*1.05,28.35,.42),b,10,r=.07))
    gl=light('AREA',(ex,29.5,2.3),60,(1,.72,.40),.9,to=(ex,27.4,.2));g2=light('POINT',(ex,29.7,.75),36,(1,.70,.38),.25)
    lathe([(0,0),(.05,.0),(.30,-.05),(.44,-.16),(.46,-.17),(.45,-.15),(.31,-.03),(.05,.03),(.03,.10),(.0,.14)],72,mat('ch',(.95,.70,.28),.22,1),(ex,29.2,2.05),'chhatra',lambda a,z,i:1+.02*math.cos(a*18) if i in(3,4,5) else 1)
    for i in range(40):
        t=2*math.pi*i/40;lathe([(0,-.05),(.012,-.03),(.004,0),(0,0)],8,mat('ch2',(.95,.70,.28),.2,1) if i==0 else bpy.data.materials['ch2'],(ex+.45*math.cos(t),29.2+.45*math.sin(t),1.885),'bell')
    box(ex-1.15,ex+1.15,28.42,30.4,-.1,.33,pbr('old_stone_wall',1.2,tint=(.6,.56,.52)),.03)
    pw=light('POINT',(cx(18)+.42,17.35,1.75),34,(1,.66,.34),.03)
    # daylight at the mouth
    dl=light('AREA',(cx(-1)+.2,-2.6,1.7),75,(.55,.72,1),1.3,to=(0,3,.8))
    K=[.1,1.9,3.8,5.6,7.4,8.9,10.2,11.6,13.4,15.2,16.7,17.6,19.6,21.6,23.6,25.2,26.5]
    cams=[]
    for i,y in enumerate(K):
        la=y+3.4;z=1.12;tz=.72
        if i in(6,7):la,tz=y+2.6,1.75;z=.92
        if i in(10,11):la,tz=y+1.8,.80
        if i>=15:la,tz=29.2,.85
        tx=cx(la)
        if i in(10,11):tx=cx(18.0)+float(rad(np.array(18.0))[0]);la=18.05;tz=1.35
        cams.append(((cx(y),y,z),(tx,la,tz),66 if i not in(10,11) else 58))
    def warm():
        for l in Ls+[gl,g2,pw]:l.hide_render=False
        dl.hide_render=False
    return dict(cams=cams,passes={'a':warm},spp=20,ex=1.8,pk=[1,4,8,11,16])

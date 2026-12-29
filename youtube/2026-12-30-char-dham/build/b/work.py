from lib2 import *
def draped(loc,s,m,m2,seed):
    """a tall form fully covered by cloth: never shows a figure"""
    r=np.random.default_rng(seed);ph_=r.uniform(0,6,4)
    def md(a,z,i):
        u=z/1.9;return 1+(.11*math.sin(a*7+ph_[0])+.06*math.sin(a*13+ph_[1]+z*2))*(1-u)**.8+.03*math.sin(a*3+ph_[2])
    p=[(.62,0),(.60,.05),(.55,.3),(.51,.6),(.48,.9),(.47,1.15),(.47,1.35),(.45,1.5),(.40,1.62),(.31,1.71),(.18,1.77),(.06,1.79),(0,1.79)];o=lathe(p,200,m,loc,'d',md);o.scale=(s,)*3
    P=[]
    for k in range(58):
        a=2*math.pi*k/58;P.append((loc[0]+.55*s*math.cos(a),loc[1]+.52*s*math.sin(a),loc[2]+s*(1.36-.42*max(0,-math.sin(a))**1.5)))
    garland(P,m2,.046*s,seed)
def build(s):
    bg=world('kloppenheim_02_puresky',.05);st=pbr('old_sandstone_02',2.2,tint=(.62,.55,.50));bl=pbr('large_sandstone_blocks',2.6,tint=(.58,.52,.48));fl=pbr('granite_tile_03',1.9,rough=.42,tint=(.55,.5,.46));w=pbr('medieval_wood',1.5,obj=True,tint=(.78,.60,.46));b=brass(.32);cl=pbr('rough_linen',.4,obj=True,tint=(1,.66,.20),bump=.8);wl=pbr('bark_brown_02',.9,obj=True,tint=(1.1,.8,.55));cut=pbr('worn_planks',.9,obj=True,tint=(1.0,.72,.42))
    box(-5,5,-1,11,-.2,0,fl);box(-5.4,-4.6,-1,11,0,6.4,bl);box(4.6,5.4,-1,11,0,6.4,bl);box(-5,-1.62,10.6,11.2,0,6.4,bl);box(1.62,5,10.6,11.2,0,6.4,bl);box(-1.62,1.62,10.6,11.2,4.3,6.4,bl);box(-5.4,5.4,-1,11.2,6.4,6.8,st)
    for y in(2.2,6.2):
        for sg in(-1,1):pillar(sg*3.55,y,0,6.4,.72,st,bl)
    for sg in(-1,1):box(min(sg*1.62,sg*2.0),max(sg*1.62,sg*2.0),10.35,10.7,0,4.6,st,.04)
    box(-2.0,2.0,10.35,10.7,4.3,4.7,st,.04)
    A=door(1.6,4.28,w,b,6);A.location=(-1.61,10.75,.02);B_=door(1.6,4.28,w,b,6);B_.location=(1.61,10.75,.02);B_.scale=(-1,1,1)
    go=mat('mg',(.95,.38,.02),.8);gy=mat('mg2',(1,.62,.05),.8);fmats_=fmats()
    n0=len(bpy.data.objects)
    for i,(x,y,q) in enumerate(((-1.55,5.6,1.08),(0,6.1,.92),(1.55,5.6,1.10))):draped((x,y,.18),q,cl,fmats_,i);box(x-.85,x+.85,y-.75,y+.75,0,.18,st,.03)
    # work floor: log, shavings, tools
    r=np.random.default_rng(3);LG=lathe([(0,-1.3),(.30,-1.3),(.33,-1.2),(.31,0),(.34,1.1),(.30,1.3),(0,1.3)],40,wl,(-2.35,2.5,.34),'log',lambda a,z,i:1+.05*math.sin(a*3+z*2));LG.rotation_euler=(math.pi/2,0,math.radians(64))
    for sg in(-1,1):
        q=lathe([(0,0),(.30,0),(.30,.004),(0,.006)],40,cut,(0,0,0),'c');q.parent=LG;q.location=(0,0,sg*1.302);q.rotation_euler=(0 if sg>0 else math.pi,0,0)
    T=[('wooden_hammer_01',(.55,1.7,.03),(90,0,25),1.5),('cross_pein_hammer',(-.6,1.35,.03),(90,0,-60),1.3),('hand_plane_no4',(1.35,2.2,0),(0,0,130),1.2),('handsaw_wood',(.2,2.6,.03),(90,0,10),1.2)]
    for i,l,a,k in T:
        for o in proto(i).values():
            put(o,l,[math.radians(v) for v in a],k)
    sh=pbr('worn_planks',.3,obj=True,tint=(1.15,.85,.52))
    for i in range(420):
        x,y=r.normal(-.2,1.5),r.normal(2.3,1.1);R0=r.uniform(.02,.055);t=r.uniform(2,8);v=[];wd=r.uniform(.02,.045);an=r.uniform(0,6)
        for k in range(15):
            u=k/14;a=u*t;q=R0*(1+.35*u);px,pz=q*math.sin(a),R0*1.3-q*math.cos(a);
            for d in(-wd/2,wd/2):v.append((px*math.cos(an)-(d+u*.03)*math.sin(an),px*math.sin(an)+(d+u*.03)*math.cos(an),pz+.004))
        mesh('sh',v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(14)],sh,True,(x,y,0))
    lamp((2.35,3.1,0),b,.75);wk=wicks((2.35,3.1,0),.75);LL=[light('POINT',(q[0],q[1],q[2]+.03),4,(1,.5,.16),.02) for q in wk[::2]]+[light('POINT',(2.35,3.1,1.1),34,(1,.52,.18),.06),light('POINT',(-1.9,1.2,2.2),70,(1,.55,.22),.4)]
    sky=mat('day',(1,.8,.5),1,0,(1,.74,.40),18);pl=mesh('day',[(-6,16,-.5),(6,16,-.5),(6,16,9),(-6,16,9)],[(0,1,2,3)],sky);box(-5,5,11,30,-.25,-.02,fl);su=light('SPOT',(1.0,26,9.5),52000,(1,.76,.42),.35,to=(0,4.6,0),spot=34)
    def day():
        pl.hide_render=su.hide_render=False;bg.inputs[1].default_value=0
        for q in LL:q.hide_render=True
    def lmp():
        pl.hide_render=su.hide_render=True;bg.inputs[1].default_value=.05
        for q in LL:q.hide_render=False
    def at(k):
        an=.6 if k<2 else (97 if k>13 else 97*(1-(1-(k-1)/13)**2.2));A.rotation_euler[2]=math.radians(an);B_.rotation_euler[2]=math.radians(-an)
    cp=lambda u:((.9-.9*u,-.55+1.1*u,1.45+.2*u),(-.05,8,1.75),50)
    cams=[cp(0),cp(.45)]+[cp(.45)]*12+[cp(.45),cp(1)]
    return dict(cams=cams,passes={'day':day,'lmp':lmp},at=at,ex=1.2,spp=18,pk=[0,6,15],skip=lambda k,p:p=='lmp' and 1<k<14)

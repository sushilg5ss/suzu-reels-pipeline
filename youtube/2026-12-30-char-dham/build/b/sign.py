from lib2 import *
def build(s):
    bg=world(None,.9,col=(.42,.50,.58));w=pbr('old_planks_02',1.6,obj=True,tint=(.75,.66,.58),rz=90);w2=pbr('medieval_wood',1.0,obj=True,tint=(.6,.5,.42));g=pbr('brown_mud_leaves_01',2.2);R=proto('rock_moss_set_01')
    grid(30,30,260,260,lambda X,Y:.14*noise(X,Y,.35,6,4)-.10*np.exp(-((X+2.2+.35*Y*.3)**2)/1.2),g)
    for i in range(4):
        o=box(-1.75+.02*i,1.75-.03*(i%2),-.035,.035,1.02+i*.292,1.02+i*.292+.284,w,.012);o.rotation_euler[1]=math.radians((-.5,.35,-.2,.5)[i])
    for x in(-1.35,1.35):box(x-.075,x+.075,.04,.17,-.2,2.5,w2,.02)
    ir=mat('nail',(.05,.04,.035),.6,.8)
    for x in(-1.35,1.35):
        for i in range(4):
            q=lathe([(.03,0),(.026,.012),(0,.018)],12,ir,(0,0,0));q.rotation_euler=(math.pi/2,0,0);q.location=(x,-.037,1.16+i*.292)
    K=list(R.values());r=np.random.default_rng(4)
    for i in range(16):
        a=r.uniform(-9,9);y=r.uniform(-1.5,11);
        if abs(a+2.2)<1.1 or (abs(a)<2 and y<.4):a=3.2+r.uniform(0,4)
        put(K[i%len(K)],(a,y,-.1),(0,0,r.uniform(0,6)),r.uniform(.12,.42))
    T=proto('fir_tree_01','LOD1')
    tk=pbr('bark_brown_02',1.2);nd=mat('needle',(.018,.045,.022),.9)
    for i in range(26):   # simple layered conifers fading in fog
        a=r.uniform(-16,16);y=r.uniform(5,26);h=r.uniform(6,11)
        if abs(a+2.2-.0*y)<1.8:continue
        lathe([(.16,0),(.03,h)],10,tk,(a,y,-.2))
        for k in range(11):
            z=h*(.16+.80*k/11);R0=(1-k/11.5)*h*.20;m=28;v=[(0,0,z+R0*.55)];
            for q in range(m):an=2*math.pi*q/m;rr=R0*(1 if q%2 else .55)*r.uniform(.8,1.1);v.append((rr*math.cos(an),rr*math.sin(an),z-R0*.35*r.uniform(.6,1.2)))
            mesh('n',v,[(0,q+1,(q+1)%m+1) for q in range(m)],nd,False,(a,y,-.2))
    l=app('wooden_lantern_01',(1.72,-.12,1.35),20,1.0)
    lt=light('POINT',(1.72,-.2,1.5),26,(1,.55,.2),.05);k=light('AREA',(-4,-5,5),90,(.75,.85,1),4,to=(0,0,1.5))
    def amb():bg.inputs[1].default_value=.9;lt.hide_render=True;k.hide_render=False
    def warm():bg.inputs[1].default_value=0;lt.hide_render=False;k.hide_render=True
    cams=[((-.95+.30*k,-4.9+.42*k,1.45+.02*k),(-.25+.07*k,0,1.52),36) for k in range(5)]
    return dict(cams=cams,passes={'amb':amb,'warm':warm},ex=1.1,full=[0,2,4])

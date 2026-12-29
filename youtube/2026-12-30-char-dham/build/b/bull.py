from lib2 import *
def build(s):
    """a colossal stone bull sinks into the snow below real Kedarnath peaks"""
    bg=world('kloppenheim_02_puresky',.10,rot=60);sn=pbr('snow_02',3.2,tint=(.86,.93,1.06));rk=pbr('marble_cliff_01',2.2,obj=True,tint=(.32,.33,.38),bump=1.6);snowmix(rk,.5,.62);K=list(proto('rock_moss_set_01').values());r=np.random.default_rng(6)
    H=None
    def f(X,Y):
        z=.35*noise(X,Y,.16,6,3)+.10*noise(X,Y,.6,5,8);R=np.hypot((X-.2)/2.6,(Y-.6)/2.0);return z+.75*np.exp(-((R-1.05)/.30)**2)-.9*np.exp(-(R/.75)**4)
    grid(70,70,560,560,f,sn,(0,20,0));q=list(proto('bull_head').values())[0]
    o=put(q,(0,0,-.75),(math.radians(-14),0,math.radians(18)),8.6,rk);b=o.modifiers.new('s','SUBSURF');b.levels=b.render_levels=1;t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=.05;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.010
    # the great hump behind the head
    v=grid(1,1,2,2,lambda X,Y:0*X);v.hide_render=True
    u=[];n=90;m_=50
    for j in range(m_+1):
        for i in range(n):
            a=2*math.pi*i/n;p_=math.pi/2*j/m_;q2=math.cos(p_)**.75;nx=.10*math.sin(a*3+p_*4)+.07*math.sin(a*7+p_*9)+.05*math.sin(a*13+p_*17)+.04*math.sin(p_*23+a*2);u.append((2.5*q2*math.cos(a)*(1+nx*.4),2.9*q2*math.sin(a)*(1+nx*.4),2.75*math.sin(p_)**.9*(1+.25*math.exp(-((a-4.7)**2)))))
    mesh('hump',u,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m_) for i in range(n)],rk,True,(1.3,4.4,-.75))
    for i in range(60):
        a=r.uniform(0,6.28);d=r.uniform(2.2,4.4);put(K[i%len(K)],(d*math.cos(a)*1.15,.8+d*math.sin(a)*.9,r.uniform(-.1,.45)),(r.uniform(-.7,.7),r.uniform(-.7,.7),r.uniform(0,6)),r.uniform(.12,.42),rk)
    dem('ked',79.0669,30.775,15,2,(-4,52,-5.0),.0042,peakmat(.002),0,1.4)
    ey=[];mo=light('SUN',(0,0,30),.8,(.55,.70,1),.02,to=(7,5,4));go=light('SPOT',(-7,-3,.7),9000,(1,.60,.22),.4,to=(0,.6,2.2),spot=50);g2=light('POINT',(1.0,1.0,.0),1700,(1,.58,.2),.5);fl=light('SUN',(0,0,30),7,(.72,.82,1),.01,to=(-6,9,5))
    def sel(*on):
        def fn():
            for q in(mo,go,g2,fl):q.hide_render=q not in on
            bg.inputs[1].default_value=.10 if mo in on else 0
        return fn
    cams=[((-2.9+.55*k,-9.4+.55*k,1.35+.10*k),(.2,.8,2.35-.02*k),42) for k in range(6)]
    return dict(cams=cams,passes={'amb':sel(mo),'gold':sel(go,g2),'flash':sel(fl)},ex=1.2,full=[0,2,5])

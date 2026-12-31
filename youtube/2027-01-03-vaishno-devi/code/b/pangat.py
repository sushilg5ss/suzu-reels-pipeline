from lib3 import *
def build(s):
    world('qwantani_moonrise_puresky',.05,rot=30);g=pbr('brown_mud_leaves_01',2.2,tint=(.85,.72,.6));mud=pbr('clay_plaster',1.6,tint=(.62,.42,.28));th=pbr('forrest_ground_01',.7,tint=(1.1,.85,.5));w=pbr('bark_brown_01',1.,tint=(.9,.8,.7));b=brass(.3)
    grid(30,30,300,300,lambda X,Y:.05*noise(X,Y,.5,5,2),g,(0,6,-.02))
    dem('tri2',74.945,33.015,13,8,(0,64,-5.5),.0085,mat('hl',(.02,.026,.036),1),0,1.5)
    # hut
    box(-2.6,-.55,7.2,10.5,-.1,2.5,mud,.06);box(.55,2.6,7.2,10.5,-.1,2.5,mud,.06);box(-.7,.7,7.2,7.6,1.95,2.5,mud,.04);box(-2.6,2.6,10.2,10.5,0,2.5,mud);light('POINT',(.2,9.2,1.7),60,(1,.66,.32),.2)
    for sg in(-1,1):
        q=grid(7.0,3.2,220,90,lambda X,Y:.05*noise(X*3,Y*.6,2,4,4)+.02*np.sin(X*40),th,(0,8.8+sg*1.25,3.0));q.rotation_euler=(-sg*math.radians(35),0,0)
    for x in(-.62,.62):lathe([(.07,0),(.06,2.0)],12,w,(x,7.05,0))
    light('AREA',(0,8.8,1.3),190,(1,.66,.32),1.2,to=(0,4,.3))
    # leaf plates in two facing rows
    lf=mat('leaf',(.10,.24,.05),.5);lf2=mat('leaf2',(.16,.28,.06),.55);rc=mat('rice',(.92,.88,.80),.8);dl=mat('dal',(.85,.50,.06),.25);kh=mat('kheer',(.95,.90,.80),.3);clay=mat('clay',(.50,.22,.11),.8);pu=mat('puri',(.86,.52,.16),.55);F=[];r=np.random.default_rng(4)
    def plate(x,y):
        n=9;v=[];f=[]
        for k in range(n):
            a=2*math.pi*k/n+r.uniform(-.1,.1);c,s_=math.cos(a),math.sin(a);b0=len(v)
            for i in range(7):
                u=i/6;wd=.075*math.sin(math.pi*min(1,u*.93+.05))**.7;zz=.012+.05*u**3+.004*(k%2)
                for q in(-1,0,1):v.append((x+c*.21*u-s_*q*wd,y+s_*.21*u+c*q*wd,zz+(.008 if q else 0)))
            for i in range(6):
                for q in(0,1):j=b0+i*3+q;f.append((j,j+3,j+4,j+1))
        mesh('plate',v,f,lf if r.random()<.5 else lf2,True)
        F.append(grid(.2,.2,36,36,lambda X,Y:.075*np.exp(-(X**2+Y**2)/.0032)+.006*noise(X*9,Y*9,3,3,int(x*7+y*3)%50+60),rc,(x,y+.02,.012)))
        for dx,m in((-.10,dl),(.10,kh)):
            lathe([(0,0),(.034,0),(.046,.035),(.043,.036),(.032,.006)],20,clay,(x+dx,y+.12,.03));F.append(lathe([(.041,.030),(0,.031)],20,m,(x+dx,y+.12,.03)))
        for k in range(2):F.append(lathe([(0,.012),(.04,.016),(.052,.006),(.04,-.002),(0,-.002)],24,pu,(x-.05+.045*k,y-.10,.03+.012*k)))
    for i in range(11):
        for x in(-1.05,1.05):plate(x+r.uniform(-.03,.03),-1.2+.66*i)
    for i in range(11):
        for x in(-1.75,1.75):box(x-.28,x+.28,-1.42+.66*i,-.98+.66*i,.0,.035,pbr('rough_linen',.6,tint=(.55,.32,.2)) if i==0 else bpy.data.materials['rough_linen'],.012)
    try:
        e,L=app('brass_pot_01',(0,4.6,.02),20,2.0)
    except Exception as x:print('pot',x)
    for y in(.2,2.6,5.4):
        for x in(-.32,.32):diya((x,y,.02),b,7,r=.05)
    light('AREA',(-4,-3,5),36,(.5,.65,1),3,to=(0,2,0))
    def food(v):
        for o in F:o.hide_render=not v
    cams=[((.0-.05*k,-3.0+.55*k,.95-.03*k),(.0,2.2+.55*k,.30),46) for k in range(5)]
    return dict(skip=lambda k,p:(p=='empty' and k>3) or (p=='full' and k<1),cams=cams,passes={'full':lambda:food(True),'empty':lambda:food(False)},spp=20,ex=1.7,pk=[0,4])

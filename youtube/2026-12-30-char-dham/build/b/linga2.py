from lib2 import *
def build(s):
    bg=world(None,0);st=pbr('old_sandstone_02',1.7,tint=(.55,.5,.47));bl=pbr('large_sandstone_blocks',2.2,tint=(.5,.46,.44));fl=pbr('granite_tile_03',1.8,rough=.25,tint=(.5,.47,.45));dk=mat('dkst',(.012,.012,.014),.16);sn=pbr('damp_beach_sand',.7,obj=True,tint=(1.1,.82,.50),rough=.6);b=brass(.25)
    box(-5,5,-5,5,-.2,0,fl);box(-5,5,2.8,3.2,0,6,bl);box(-5,-4.2,-5,3,0,6,bl);box(4.2,5,-5,3,0,6,bl)
    for x in(-3.1,0,3.1):pillar(x,2.45,0,5,.52,st,bl)
    box(-5,5,1.8,3,5,5.5,st)
    for x,m in((-1.15,dk),(1.15,sn)):box(x-.95,x+.95,-.6,1.2,0,.2,st,.04);lingam((x,.25,.2),1.25,m,dk if m is dk else sn)
    F=fmats();lf=mat('lf',(.04,.14,.03),.6)
    for x in(-1.15,1.15):
        garland([(x+.335*math.cos(a),.25+.335*math.sin(a),.2+1.25*(.93-.30*max(0,-math.sin(a))**1.3)) for a in np.linspace(0,2*math.pi,46)[:-1]],F,.046,3)
        def sp(r,x=x):
            a=r.uniform(0,6.28);d=r.uniform(.46,.60)*1.25;return x+d*math.cos(a),.25+d*math.sin(a),.2+1.25*.395
        scatter(16,sp,F+(mat('wh',(.9,.86,.8),.7),lf),5,(.035,.055))
    LL=[];wk=[]
    for i,(x,y) in enumerate(((-2.5,-.5),(2.5,-.5),(0,-.9),(-3.3,.9),(3.3,.9))):
        h=.62 if i==2 else .85;lamp((x,y,0),b,h);w=wicks((x,y,0),h);wk.append(w);LL+=[light('POINT',(q[0],q[1],q[2]+.03),1.6,(1,.5,.16),.02) for q in w[::2]]+[light('POINT',(x,y,h+.3),7,(1,.52,.18),.05)]
    for x in(-1.9,-.4,.4,1.9):
        o=lathe([(0,0),(.05,0),(.075,.03),(.07,.032),(.045,.012),(0,.01)],24,mat('clay',(.35,.12,.05),.8),(x,-1.15,0),'diya');LL.append(light('POINT',(x,-1.15,.07),1.4,(1,.5,.16),.015))
    sp=light('SPOT',(0,.6,5.4),700,(1,.84,.58),.12,to=(0,.25,0),spot=52);rm=light('AREA',(3.4,-3.8,4),30,(.4,.55,1),2,to=(0,0,.8))
    def lm():
        for q in LL:q.hide_render=False
        sp.hide_render=rm.hide_render=True
    def sk():
        for q in LL:q.hide_render=True
        sp.hide_render=rm.hide_render=False
    cams=[((-.9+.45*k,-4.5+.22*k,1.55-.03*k),(0,.3,.95),34) for k in range(5)]
    return dict(cams=cams,passes={'lamp':lm,'sky':sk},ex=1.3,spp=18,full=[0,2,4])

from lib3 import *
import json
AN=0.
def build(s,anim=False):
    bg=world('kloppenheim_02_puresky',.22,rot=60)
    m=wetrock((.62,.63,.66),2.4,.75);snowmix(m,.55,.30)
    # cliff with an arch cut out of it
    ny,nx=420,620;X,Z=np.meshgrid(np.linspace(-9,9,nx),np.linspace(-.6,9.5,ny));N=sum(g*tri(X*f+3,Z*f*1.15,X*0+2.5,70+i) for i,(f,g) in enumerate(((.35,1.5),(.8,.9),(1.8,.5),(4,.24),(9,.11),(20,.05))))-.55*np.abs(tri(X*.9,Z*2.2,X*0,80));Y=-N*1.05-.12*(Z-2)+.5
    r=np.hypot(X/1.25,np.maximum(Z-1.05,0)/1.45);r=np.where(Z<1.05,np.abs(X)/1.25,r);hole=np.clip((1.05-r)/.16,0,1);Y=Y*np.clip((r-.85)/.8,0,1)+hole*2.6
    v=np.stack([X,Y,Z],-1).reshape(-1,3);I=np.arange(nx*ny).reshape(ny,nx);f=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);big('cliff',v,f,m)
    st=pbr('old_sandstone_02',1.6,tint=(.55,.54,.56));s2=pbr('large_sandstone_blocks',2,tint=(.52,.50,.52));w=pbr('medieval_wood',1.1,obj=True,tint=(.62,.44,.32));b=brass(.32)
    frame(0,.02,1.5,2.05,st,s2,.35)
    a=door(.75,2.03,w,b,4);a.location=(-.75,.06,.02);c=door(.75,2.03,w,b,4);c.location=(.75,.06,.02);c.scale=(-1,1,1)
    ins=box(-1.2,1.2,2.4,2.5,-.2,2.6,mat('gl',(1,.75,.4),1,0,(1,.50,.13),1.7));gl=light('AREA',(0,1.9,1.2),420,(1,.66,.28),1.3,to=(0,-6,.4))
    for i in range(4):box(-1.7-.35*i,1.7+.35*i,-1.0-.42*i,-.45-.42*i if i else .3,-.02-.17*(i+1),-.02-.17*i,st,.025)
    sn=pbr('snow_03',2.2,tint=(1.5,1.55,1.65),rough=.7,bump=.5);G=lambda X,Y:.09*noise(X,Y,.8,5,2)-.62+.55*np.clip((np.abs(X)-1.8)/1.6,0,1);grid(26,12,380,200,G,sn,(0,-5.4,0))
    A,B=fmats();garland([(-1.02+2.04*i/36,-.52,2.42-.26*math.sin(math.pi*(i%12)/12)) for i in range(37)],(A,B),.05);[garland([(sx,-.52,2.4-.055*i) for i in range(20)],(A,B),.05,3) for sx in(-1.05,1.05)]
    # bells on chains
    for sx,z in((-1.9,2.15),(1.9,2.3)):
        lathe([(0,.30),(.05,.29),(.09,.22),(.11,.10),(.17,.0),(.155,.0),(.10,.10),(.0,.2)],40,b,(sx,-1.0,z));lathe([(.012,.3),(.012,2.2)],8,b,(sx,-1.0,z))
    for sx in(-1.45,1.45):diya((sx,-.75,.0),b,9,r=.07)
    red=mat('red',(.6,.012,.02),.6);
    for sx in(-1.28,1.28):
        q=grid(.16,1.1,12,60,lambda X,Y:.02*np.sin(Y*9+sx*3)+.01*np.sin(X*40),red,(sx,-.56,1.35));q.rotation_euler=(math.pi/2,0,0)
    key=light('AREA',(5,-7,7),300,(.66,.78,1),4,to=(0,0,1.5));warm_=light('AREA',(-3.5,-5,2.2),70,(1,.72,.42),1.2,to=(0,0,1.2))
    def ang(d):a.rotation_euler[2]=math.radians(d);c.rotation_euler[2]=math.radians(-d)
    def amb():bg.inputs[1].default_value=.22;ins.hide_render=True;gl.hide_render=True;key.hide_render=False;warm_.hide_render=False
    def gold():bg.inputs[1].default_value=0;ins.hide_render=False;gl.hide_render=False;key.hide_render=True;warm_.hide_render=True
    def both():amb();ins.hide_render=False;gl.hide_render=False
    ang(0)
    if anim:return ang,both,ins,gl
    cams=[((-1.5+.45*k,-8.6+1.05*k,1.15+.05*k),(-.1+.03*k,0,1.32),40) for k in range(5)]
    return dict(cams=cams,passes={'amb':amb},spp=20,ex=1.5,pk=[0,4])

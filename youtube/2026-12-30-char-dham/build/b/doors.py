from lib2 import *
def build(s,openk=0):
    bg=world('kloppenheim_02_puresky',.16,rot=30);st=pbr('old_sandstone_02',2.4,tint=(.62,.60,.66));s2=pbr('large_sandstone_blocks',3,tint=(.6,.58,.62));fl=pbr('granite_tile_03',2.4,rough=.30,tint=(.5,.52,.58));w=pbr('medieval_wood',1.6,obj=True,tint=(.75,.62,.52));b=brass(.35)
    X=[-4.8,-1.6,1.6,4.8];box(-16,16,.3,1.4,-1,7.2,s2);box(-14,14,-12,14,-.3,0,fl)
    # openings cut by dark recesses
    for x in X:box(x-1.0,x+1.0,.28,.31,0,3.4,mat('dk',(.002,.002,.003),1))
    for i,x in enumerate(X):
        frame(x,.12,2.0,3.4,st,s2,.4)
    for x in(-12.8,-9.6,-6.4,-3.2,0,3.2,6.4,9.6,12.8):pillar(x,-.62,0,5.6,.52,st,s2)
    box(-16,16,-1.3,.4,5.6,6.2,st,.05);box(-16,16,-1.55,.4,6.2,6.45,s2,.04)
    LV=[]
    for i,x in enumerate(X):
        a=door(1.0,3.35,w,b);a.location=(x-1,.05,.03);c=door(1.0,3.35,w,b);c.location=(x+1,.05,.03);c.scale=(-1,1,1);LV.append((a,c))
    # door 1 open with golden light behind
    gl=mat('gl',(1,.7,.3),1,0,(1,.62,.22),14);g=mesh('glow',[(-5.8,.27,.02),(-3.8,.27,.02),(-3.8,.27,3.4),(-5.8,.27,3.4)],[(0,1,2,3)],gl)
    a1=light('AREA',(-4.8,.1,1.8),520,(1,.62,.24),1.8,to=(-4.6,-6,0));snow=pbr('snow_03',1.2);grid(26,10,300,120,lambda X,Y:.05*noise(X,Y,.7,5,2)-.05+.10*np.clip((-Y-1)/4,0,1),snow,(0,-7,0))
    m=light('AREA',(6,-9,8),160,(.45,.6,1),5,to=(0,0,2))
    def amb():
        bg.inputs[1].default_value=.16;g.hide_render=True;a1.hide_render=True;m.hide_render=False
    def gold():
        bg.inputs[1].default_value=0;g.hide_render=False;a1.hide_render=False;m.hide_render=True
    N=6
    def at(k):
        an=100
        LV[0][0].rotation_euler[2]=math.radians(-an);LV[0][1].rotation_euler[2]=math.radians(an)
    cams=[((-3.6+1.1*k,-11.6+.2*k,1.9),(-1.9+.75*k,0,2.45),37) for k in range(5)]
    return dict(cams=cams,passes={'amb':amb,'gold':gold},at=at,ex=1.4,pk=[0,4])

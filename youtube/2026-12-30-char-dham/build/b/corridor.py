from lib2 import *
def build(s):
    bg=world(None,.0);p1=pbr('plastered_wall',2.5,tint=(1.0,.80,.52));p2=pbr('plastered_wall',1.6,tint=(.75,.22,.14));p3=pbr('plastered_wall',1.6,tint=(.25,.48,.62));fl=pbr('granite_tile_03',2.4,rough=.16,tint=(.75,.72,.70));pl=pbr('granite_wall',2,tint=(.8,.72,.62))
    D0=2.9;n=30
    box(-1.75,1.75,-6,D0*n,-.2,0,fl)
    for sg in(-1,1):
        x0,x1=sorted((sg*1.75,sg*4.2));box(x0,x1,-6,D0*n,-.2,1.05,pl,.03);x0,x1=sorted((sg*1.70,sg*1.95));box(x0,x1,-6,D0*n,.95,1.10,p2,.02);x0,x1=sorted((sg*4.2,sg*4.4));box(x0,x1,-6,D0*n,0,7,p1)
    # one pillar set as linked instances
    L=pillar(0,0,0,4.6,.62,p1,p2)
    L+= [box(-.36,.36,-.36,.36,1.5,1.62,p3,.02),box(-.40,.40,-.40,.40,2.2,2.3,p2,.02)]
    for o in L:o.location.z+=0
    B=[]
    for i in range(-2,n):
        for sg in(-1,1):inst(L,(sg*2.35,i*D0,1.05),(0,0,0),1.)
        box(-2.7,2.7,i*D0-.30,i*D0+.30,5.65,6.05,p2,.03);box(-1.9,1.9,i*D0-.22,i*D0+.22,5.45,5.66,p3,.03)
    for o in L:o.hide_render=True;o.location.z=-60
    for sg in(-1,1):x0,x1=sorted((sg*1.95,sg*2.75));box(x0,x1,-6,D0*n,5.62,6.1,p1,.03)
    box(-4.4,4.4,-6,D0*n,6.05,6.3,p1)
    # painted ceiling lotus discs
    for i in range(-2,n):
        lathe([(0,0),(.9,0),(.95,-.03),(.8,-.05),(.55,-.03),(.5,-.07),(.2,-.05),(0,-.08)],36,p2 if i%2 else p3,(0,(i+.5)*D0,6.05),'lotus',lambda a,z,k:1+.05*math.cos(12*a))
    for i in range(0,n,2):light('POINT',(0,(i+.5)*D0,5.2),120,(1,.72,.42),.18)
    e=mat('end',(1,.8,.5),1,0,(1,.82,.55),30);mesh('e',[(-1.7,D0*n-.1,0),(1.7,D0*n-.1,0),(1.7,D0*n-.1,5.4),(-1.7,D0*n-.1,5.4)],[(0,1,2,3)],e)
    for i in range(1,n,3):
        for sg in(-1,1):light('AREA',(sg*4.0,(i+.5)*D0,3.6),90,(.75,.85,1),1.6,to=(0,(i+.5)*D0,1))
    cams=[((.0+.10*math.sin(k*.5),-2+k*1.45,1.75),(0,30+k,2.55),52) for k in range(10)]
    return dict(cams=cams,passes={'a':lambda:None},ex=1.0,pk=[0,6])

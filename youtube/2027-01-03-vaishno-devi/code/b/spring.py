from lib3 import *
def build(s):
    world('kloppenheim_06_puresky',.55,rot=120);m=wetrock((.50,.56,.46),2.2,.6);moss=pbr('mossy_sandstone',1.6,tint=(.5,.62,.40))
    ny,nx=360,560;X,Z=np.meshgrid(np.linspace(-6,6,nx),np.linspace(-.8,5.5,ny));N=sum(g*tri(X*f+3,Z*f*1.1,X*0+1.5,170+i) for i,(f,g) in enumerate(((.4,1.4),(.9,.8),(2,.45),(4.5,.22),(10,.1),(22,.05))))-.5*np.abs(tri(X*1.0,Z*2.0,X*0,190));Y=-N*.95-.15*Z+.2;g=np.exp(-(X**2+(Z-1.75)**2)/.5);Y=Y*(1-.7*g)
    v=np.stack([X,Y,Z],-1).reshape(-1,3);I=np.arange(nx*ny).reshape(ny,nx);f=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);big('cliff',v,f,m)
    for i,(x,y,sz) in enumerate(((-2.6,-1.6,.7),(2.4,-1.5,.8),(-1.5,-2.4,.35),(1.5,-2.6,.4),(-3.6,-3,.6),(3.5,-3.1,.5),(-.9,-1.3,.3),(.95,-1.25,.33))):rock((x,y,-.25),(sz,sz*.8,sz*.6),200+i,moss if i%2 else m,.25,100,i*40)
    w=watermat((.012,.035,.03),5.,.5);grid(9,5,200,120,lambda X,Y:.012*noise(X+9,Y+9,2.5,3,4),w,(0,-2.6,-.18));grid(20,10,80,50,lambda X,Y:.1*noise(X,Y,.9,4,8)-.35+.5*np.clip((np.abs(X)-3.2)/2,0,1),pbr('forrest_ground_01',1.5),(0,-4,0))
    # golden arrow set in the rock
    go=mat('gold',(.95,.66,.2),.25,1);e=[lathe([(.0,0),(.016,.0),(.016,1.15),(.0,1.15)],16,go,(0,0,0)),lathe([(0,1.05),(.05,1.05),(.0,1.32)],4,go,(0,0,0))]
    for k in range(3):
        a=2*math.pi*k/3;e.append(mesh('fl',[(0,0,.02),(.0,0,.30),(.09*math.cos(a),.09*math.sin(a),.20),(.09*math.cos(a),.09*math.sin(a),-.05)],[(0,1,2,3)],mat('fea',(.8,.1,.06),.7)))
    P=bpy.data.objects.new('arrow',None);bpy.context.scene.collection.objects.link(P)
    for o in e:o.parent=P
    P.scale=(1.9,)*3;P.location=(-1.15,-2.35,3.05);P.rotation_euler=(Vector((.55,1.25,-.55))).to_track_quat('Z','Y').to_euler();P.hide_render=False
    light('AREA',(-4,-6,5),240,(1,.86,.66),2.5,to=(0,0,1.4));light('AREA',(4,-3,4),60,(.6,.78,1),2,to=(0,0,1))
    def on(v):
        for o in e:o.hide_render=not v
    cams=[((-1.6+.5*k,-6.6+.35*k,1.35),(0,0,1.25),40) for k in range(5)]
    return dict(skip=lambda k,p:(p=='n' and k>2) or (p=='a' and k<1),cams=cams,passes={'a':lambda:on(True),'n':lambda:on(False)},spp=20,ex=1.35,pk=[0,4])

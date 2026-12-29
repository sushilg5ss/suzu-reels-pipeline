from lib2 import *
def build(s):
    bg=world('belfast_sunset_puresky',.34,rot=160);st=pbr('old_sandstone_02',1.2,tint=(.85,.75,.65));cu=mat('cu',(.86,.36,.16),.20,1);b=brass(.2);sd=pbr('coast_sand_01',.45,tint=(1.05,.86,.60),bump=1.2);wa=mat('wt',(.55,.75,.82),.02,0,None,1);lf=mat('leaf',(.045,.17,.03),.35);F=fmats();r=np.random.default_rng(9)
    box(-3,3,-1.2,1.2,-.3,0,st,.03);box(-3.2,3.2,-1.5,1.4,-.7,-.3,st,.03)
    for i,x in enumerate((-.34,)):
        lathe([(0,0),(.075,0),(.085,.012),(.06,.03),(.12,.06),(.172,.12),(.185,.18),(.168,.245),(.115,.30),(.078,.325),(.074,.35),(.10,.372),(.122,.378),(.118,.384),(.09,.378),(.066,.352),(.064,.33),(0,.33)],96,cu,(x,0,0),'kal')
        for z in(.20,.215,.245):bpy.ops.mesh.primitive_torus_add(major_radius=.186-(z-.2)*.45,minor_radius=.0035,major_segments=96,location=(x,0,z));bpy.context.object.data.materials.append(b)
        for k in range(7):
            a=2*math.pi*k/7+.2;v=[];n=14
            for q in range(n+1):
                u=q/n;w=.036*math.sin(math.pi*min(1,u*.96+.04))**.8;R0=.055+.17*u;z=.372+.12*math.sin(u*2.1)-.05*u;v+=[(R0*math.cos(a)-w*math.sin(a),R0*math.sin(a)+w*math.cos(a),z+.012),(R0*math.cos(a),R0*math.sin(a),z),(R0*math.cos(a)+w*math.sin(a),R0*math.sin(a)-w*math.cos(a),z+.012)]
            mesh('lf',v,[(3*q+j,3*q+j+1,3*q+j+4,3*q+j+3) for q in range(n) for j in(0,1)],lf,True,(x,0,0))
        coir=pbr('bark_brown_02',.12,obj=True,tint=(1.2,.72,.36));lathe([(0,.36)]+[(.078*math.sin(t),.445-.088*math.cos(t)) for t in np.linspace(.2,math.pi-.02,22)]+[(0,.55)],48,coir,(x,0,0),'coco',lambda a,z,i:1+.03*math.cos(3*a)+.02*math.sin(a*40))
        garland([(x+.178*math.cos(a),.178*math.sin(a),.275-.09*max(0,-math.sin(a))**1.4) for a in np.linspace(0,2*math.pi,40)[:-1]],F,.022,4)
    # brass bowl heaped with sand
    B=.42;lathe([(0,0),(.07,0),(.075,.012),(.06,.022),(.13,.05),(.185,.10),(.20,.145),(.208,.148),(.204,.154),(.192,.148),(.178,.10),(0,.06)],96,b,(B,-.05,0),'bowl')
    g=grid(.38,.38,120,120,lambda X,Y:np.where(np.hypot(X,Y)<.19,.142+.085*np.exp(-(np.hypot(X,Y)/.10)**2)+.004*noise(X,Y,40,4,3),.12),sd,(B,-.05,0));import bmesh;bm=bmesh.new();bm.from_mesh(g.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if math.hypot(v.co.x,v.co.y)>.185],context='VERTS');bm.to_mesh(g.data);bm.free()
    scatter(9,lambda r:((lambda a,d:(d*math.cos(a)*1.5,-.36+.5*d*math.sin(a),.0))(r.uniform(0,6.28),r.uniform(.1,.42))),F,6,(.022,.034))
    # red sacred thread between the two
    P=[]
    for u in np.linspace(0,1,90):P.append((-.17+.44*u,-.10-.10*math.sin(u*math.pi)+.03*math.sin(u*19),.006+.13*abs(1-2*u)**5))
    c=bpy.data.curves.new('th','CURVE');c.dimensions='3D';c.bevel_depth=.0042;sp=c.splines.new('POLY');sp.points.add(len(P)-1)
    for q,p in zip(sp.points,P):q.co=(*p,1)
    o=bpy.data.objects.new('th',c);bpy.context.scene.collection.objects.link(o);c.materials.append(mat('thr',(.75,.02,.015),.6))
    su=light('SUN',(0,0,5),3.0,(1,.62,.32),.02,to=(3.4,-4.2,3.2));f=light('AREA',(-1.4,-1.8,1.3),10,(.75,.85,1),1,to=(0,0,.2))
    cams=[((-.42+.21*k,-1.62+.05*k,.50+.01*k),(.02,0,.215),30) for k in range(5)]
    return dict(cams=cams,passes={'a':lambda:None},ex=.95,spp=24,dof=1.62,f=5.6,full=[0,2,4])

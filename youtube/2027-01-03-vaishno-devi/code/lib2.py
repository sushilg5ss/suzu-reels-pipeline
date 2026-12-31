from bl import *
def lamp(loc,m,h=.62):
    """south Indian standing brass lamp, wick tips returned"""
    p=[(0,0),(.155,0),(.16,.012),(.15,.03),(.12,.045),(.075,.06),(.045,.085),(.034,.11),(.045,.125),(.034,.14),(.026,.17),(.024,.25),(.036,.27),(.05,.285),(.036,.30),(.024,.32),(.022,.40),(.03,.415),(.045,.43),(.03,.445),(.028,.46),(.06,.475),(.115,.50),(.128,.53),(.13,.537),(.122,.537),(.10,.512),(.03,.50),(.018,.51),(.016,.545),(.026,.56),(.014,.585),(.004,.62),(0,.625)]
    k=h/.625
    def md(a,z,i):return 1+(.10*max(0,math.cos(a*5))**6 if .49<z<.54 and p[i][0]>.09 else 0)
    o=lathe([(r*k,z*k) for r,z in p],120,m,loc,'lamp',md);return o
def wicks(loc,h=.62,n=5):k=h/.625;return [(loc[0]+.132*k*math.cos(2*math.pi*i/n),loc[1]+.132*k*math.sin(2*math.pi*i/n),loc[2]+.55*k) for i in range(n)]
def brass(r=.28):return mat('brass',(.78,.46,.13),r,1)
def pillar(x,y,z,h,w,m,m2=None,side=0):
    """square base, octagon shaft, bands, bracket capital"""
    m2=m2 or m;o=[box(x-w*.62,x+w*.62,y-w*.62,y+w*.62,z,z+h*.10,m,.02),box(x-w*.5,x+w*.5,y-w*.5,y+w*.5,z+h*.10,z+h*.22,m2,.02)]
    s=w*.46;pr=[(s,z+h*.22),(s,z+h*.40),(s*1.14,z+h*.405),(s*1.14,z+h*.43),(s,z+h*.435),(s,z+h*.60),(s*1.14,z+h*.605),(s*1.14,z+h*.63),(s,z+h*.635),(s,z+h*.74),(s*1.25,z+h*.76),(s*1.45,z+h*.78),(s*1.25,z+h*.80)]
    q=lathe(pr,8,m,(x,y,0),'sh');q.data.polygons.foreach_set('use_smooth',[False]*len(q.data.polygons));q.rotation_euler[2]=math.pi/8;o.append(q)
    o.append(box(x-w*.55,x+w*.55,y-w*.55,y+w*.55,z+h*.80,z+h*.86,m2,.02));o.append(box(x-w*1.3,x+w*1.3,y-w*.42,y+w*.42,z+h*.86,z+h*.93,m,.04));o.append(box(x-w*.42,x+w*.42,y-w*1.3,y+w*1.3,z+h*.86,z+h*.93,m,.04));o.append(box(x-w*.8,x+w*.8,y-w*.8,y+w*.8,z+h*.93,z+h,m2,.02));return o
def door(w,h,mw,mb,n=5):
    """one leaf hinged at x=0, width w to +x, front face -y. returns empty"""
    e=bpy.data.objects.new('leaf',None);bpy.context.scene.collection.objects.link(e);L=[]
    pw=w/n
    for i in range(n):L.append(box(i*pw+.004,(i+1)*pw-.004,-.05,.05,0,h,mw,.008))
    L.append(box(.004,w-.002,.035,.052,.004,h-.004,mw))
    for f in(.12,.38,.62,.88):L.append(box(.0,w,-.085,-.05,h*f-.07,h*f+.07,mb,.012))
    for f in(.12,.38,.62,.88):
        for i in range(n):
            s=lathe([(.045,0),(.042,.018),(.028,.036),(.0,.044)],16,mb,(0,0,0));s.rotation_euler=(math.pi/2,0,0);s.location=((i+.5)*pw,-.085,h*f);L.append(s)
    bpy.ops.mesh.primitive_torus_add(major_radius=.11,minor_radius=.017,location=(w-.2,-.12,h*.5),rotation=(math.pi/2,0,0));t=bpy.context.object;t.data.materials.append(mb);L.append(t)
    for o in L:o.parent=e
    return e
def frame(x,y,w,h,m,m2,d=.5):
    """stepped stone jambs with lintel; opening w x h"""
    for i,(a,b,f) in enumerate(((0,.16,.0),(.16,.34,.10),(.34,.60,.2))):
        for sg in(-1,1):
            xa,xb=sorted((x+sg*(w/2+a),x+sg*(w/2+b)));box(xa,xb,y-f-.1,y+d,0,h+a+.02,m if i%2 else m2,.015)
        box(x-w/2-b,x+w/2+b,y-f-.1,y+d,h+a,h+b,m if i%2 else m2,.015)
    box(x-w/2-.85,x+w/2+.85,y-.5,y+d,h+.60,h+.78,m2,.03);box(x-w/2-.7,x+w/2+.7,y-.38,y+d,h+.78,h+.90,m,.02)
    n=int((w+1.5)/.17)
    for i in range(n):box(x-w/2-.72+i*.17,x-w/2-.72+i*.17+.09,y-.42,y-.2,h+.50,h+.60,m,.006)
    box(x-w/2-.7,x+w/2+.7,y-.55,y+d,-.02,.14,m2,.03)
def spire(loc,r,h,m,mk,ribs=4,n=96):
    """nagara shikhara with amalaka and kalash"""
    pr=[]
    for i in range(61):
        u=i/60;w=1-.72*u**1.9;w*=1+.035*(1 if int(u*30)%2 else -1);pr.append((r*w,h*(.0+.78*u)))
    def md(a,z,i):
        c=abs(((a/(math.pi/2))+.5)%1-.5)*2;sq=1/max(abs(math.cos(a)),abs(math.sin(a)));q=.55+.45*min(1.28,sq)/1.0*.80;return q*(1+.07*(1 if c<.24 else 0)+.035*(1 if .24<=c<.52 else 0))
    lathe(pr,n,m,loc,'spire',md);z=h*.78;rr=r*.28
    lathe([(rr*.8,z),(rr*.8,z+h*.02),(rr*1.5,z+h*.035),(rr*1.75,z+h*.06),(rr*1.5,z+h*.085),(rr*.6,z+h*.10),(rr*.6,z+h*.115)],96,m,loc,'amalaka',lambda a,q,i:1+.06*math.cos(a*24) if 1<i<5 else 1)
    lathe([(0,z+h*.115),(rr*.5,z+h*.12),(rr*.85,z+h*.145),(rr*.5,z+h*.17),(rr*.25,z+h*.18),(rr*.4,z+h*.19),(rr*.1,z+h*.205),(0,z+h*.22)],32,mk,loc,'kalash')
def lingam(loc,s,m,m2=None,yoni=True):
    m2=m2 or m;x,y,z=loc
    if yoni:
        lathe([(0,0),(.52,0),(.55,.03),(.55,.08),(.44,.12),(.36,.17),(.36,.23),(.44,.28),(.56,.32),(.57,.37),(.53,.40),(.47,.39),(.42,.365),(0,.36)][::1],64,m2,loc,'yoni').scale=(s,)*3
        b=box(.35,.98,-.11,.11,.30,.40,m2,.03,'spout');b.location=loc;b.scale=(s,)*3
    p=[(.23,.34)]+[(.23,.34+.55*i/6) for i in range(1,7)]+[(.23*math.cos(a),.89+.21*math.sin(a)) for a in np.linspace(0,math.pi/2,14)[1:]]
    o=lathe(p,64,m,loc,'linga');o.scale=(s,)*3;return o
def pile(objs_fn,n,seed=0):
    r=np.random.default_rng(seed)
    for i in range(n):objs_fn(i,r)
def inst(L,loc,rot,sc,name='i'):
    """linked copies of a list of objects"""
    e=bpy.data.objects.new(name,None);bpy.context.scene.collection.objects.link(e)
    for o in L:
        q=o.copy();bpy.context.scene.collection.objects.link(q);q.parent=e
    e.location=loc;e.rotation_euler=rot;e.scale=(sc,)*3;return e
def proto(i,pat=''):
    """load a model, hide originals far below, return dict name->object"""
    f=ph.model(i,'2k')
    with bpy.data.libraries.load(f,link=False) as (a,b):b.objects=[n for n in a.objects if pat in n]
    return {o.name:o for o in b.objects if o and o.type=='MESH'}
def put(o,loc,rot=(0,0,0),sc=1.,m=None):
    q=o.copy()
    if m:
        q.data=o.data.copy();q.data.materials.clear();q.data.materials.append(m)
    q.parent=None;bpy.context.scene.collection.objects.link(q);q.location=loc;q.rotation_euler=rot;q.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc;return q
def snowmix(m,amt=.55,th=.35):
    """white snow on faces that look up"""
    t=m.node_tree;p=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeNewGeometry');s=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Normal'],s.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=th;r.inputs[2].default_value=th+.35
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.3;a=t.nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;a.inputs[2].default_value=-.25;t.links.new(n.outputs[0],a.inputs[0]);b=t.nodes.new('ShaderNodeMath');t.links.new(a.outputs[0],b.inputs[0]);t.links.new(s.outputs[2],b.inputs[1]);t.links.new(b.outputs[0],r.inputs[0])
    x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';L=p.inputs['Base Color'].links
    if L:t.links.new(L[0].from_socket,x.inputs[6])
    else:x.inputs[6].default_value=p.inputs['Base Color'].default_value
    x.inputs[7].default_value=(.82,.88,.97,1);k=t.nodes.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=amt/.55 if amt<.55 else 1;t.links.new(r.outputs[0],k.inputs[0]);t.links.new(k.outputs[0],x.inputs[0]);t.links.new(x.outputs[2],p.inputs['Base Color']);return m
def dem(geo,lon,lat,km,step,loc,sc,m,rot=0,zex=1.2):
    """real mountains: km wide window around lon,lat, scaled by sc (scene metres per real metre)"""
    import json
    G='/home/claude/vd/geo';g=json.load(open(f'{G}/{geo}.json'));H=np.fromfile(f'{G}/{geo}_h.f32',np.float32).reshape(g['hh'],g['hw']);b=g['b'];mm=lambda q:math.asinh(math.tan(math.radians(q)))
    i=(lon-b[0])/(b[2]-b[0])*g['hw'];j=(mm(b[3])-mm(lat))/(mm(b[3])-mm(b[1]))*g['hh'];r=km*500/(g['wm']/g['hw']);i0,i1,j0,j1=[int(max(0,v)) for v in(i-r,i+r,j-r,j+r)];h=H[j0:j1:step,i0:i1:step];c=H[int(j),int(i)];px=g['wm']/g['hw']*step*sc
    ny,nx=h.shape;X,Y=np.meshgrid((np.arange(nx)-nx/2)*px,-(np.arange(ny)-ny/2)*px);v=np.stack([X,Y,(h-c)*sc*zex],-1).reshape(-1,3).tolist();f=[(a*nx+k,(a+1)*nx+k,(a+1)*nx+k+1,a*nx+k+1) for a in range(ny-1) for k in range(nx-1)];o=mesh('dem',v,f,m,True,loc);o.rotation_euler[2]=math.radians(rot);return o
def peakmat(sc,snow=.0):
    m=bpy.data.materials.new('peak');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.10,.095,.10,1);p.inputs['Roughness'].default_value=.9;return snowmix(m,.55,.50)
def ell(i,m,loc,r):  # draped cloth lump
    pass
_MG={}
def marigold(loc,r0,m,rot=(0,0,0),pet=11):
    """ruffled flower head, linked mesh"""
    k=(m.name,pet)
    if k not in _MG:
        r=np.random.default_rng(pet);v=[];f=[]
        for t in range(6):
            R=(1-t*.155);z=.16+.115*t;n=pet*8;ph0=r.uniform(0,6);b=len(v)
            for j in range(3):
                q=(.12,.62,1.0)[j]
                for i in range(n):
                    a=2*math.pi*i/n;w=abs(math.cos(a*pet/2+ph0));e=(.80+.20*w**.6) if j==2 else 1;v.append((R*q*e*math.cos(a),R*q*e*math.sin(a),z+(.10,.12,.02)[j]+(.10*w*math.sin(a*3+t) if j==2 else 0)-(.06 if j==2 else 0)*(1-w)))
            for j in range(2):
                for i in range(n):f.append((b+j*n+i,b+j*n+(i+1)%n,b+(j+1)*n+(i+1)%n,b+(j+1)*n+i))
        o=mesh('mg',v,f,m,True,(0,0,-90));o.hide_render=True;_MG[k]=o
    q=_MG[k].copy();q.hide_render=False;bpy.context.scene.collection.objects.link(q);q.location=loc;q.rotation_euler=rot;q.scale=(r0,)*3;return q
def scatter(n,fn,mats,seed=1,r0=(.03,.05)):
    r=np.random.default_rng(seed)
    for i in range(n):x,y,z=fn(r);marigold((x,y,z),r.uniform(*r0),mats[int(r.integers(len(mats)))],(r.uniform(-.35,.35),r.uniform(-.35,.35),r.uniform(0,6)))
def garland(P,mats,r0=.04,seed=1):
    r=np.random.default_rng(seed)
    for i,p in enumerate(P):marigold(p,r0,mats[i%len(mats)],(r.uniform(-1.6,1.6),r.uniform(-1.6,1.6),r.uniform(0,6)),9)
def fmats():return mat('mgA',(.95,.27,.01),.75),mat('mgB',(1.0,.56,.02),.75)

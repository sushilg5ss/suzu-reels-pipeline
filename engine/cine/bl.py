import bpy,math,os,sys,numpy as np
from mathutils import Vector,Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import ph
C=bpy.context;D=bpy.data
def reset(w=1920,h=1080,spp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.volume_bounces=0;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.use_persistent_data=True;s.render.threads_mode='AUTO'
    s.view_layers[0].use_pass_z=True;f=s.render.image_settings
    try:f.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    f.file_format='OPEN_EXR_MULTILAYER';f.color_depth='16'
    w_=D.worlds.new('w') if False else bpy.data.worlds.new('w');s.world=w_
    try:w_.use_nodes=True
    except Exception:pass
    return s
def world(hdr=None,strength=1.,rot=0,col=(0,0,0)):
    w=bpy.context.scene.world;t=w.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputWorld');b=t.nodes.new('ShaderNodeBackground');t.links.new(b.outputs[0],o.inputs[0]);b.inputs[1].default_value=strength
    if hdr:
        e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(ph.hdri(hdr));m=t.nodes.new('ShaderNodeMapping');c=t.nodes.new('ShaderNodeTexCoord');m.inputs['Rotation'].default_value[2]=math.radians(rot);t.links.new(c.outputs['Generated'],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0])
    else:b.inputs[0].default_value=(*col,1)
    return b
def pbr(name,scale=1.,res='2k',tint=None,rough=None,disp=0,bump=1.,metal=0,obj=False,emis=None,rz=0):
    """texture material, box projected in object or generated-world coordinates (metres/scale)"""
    d=ph.tex(name,res);m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/scale,)*3;mp.inputs['Rotation'].default_value=(0,math.radians(rz),0)
    if obj:tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],mp.inputs[0])
    else:t.links.new(g.outputs['Position'],mp.inputs[0])
    def im(f,cs):
        n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(f"{d}/{f}.jpg",check_existing=True);n.image.colorspace_settings.name=cs;n.projection='BOX';n.projection_blend=.25;t.links.new(mp.outputs[0],n.inputs[0]);return n
    c=im('diff','sRGB').outputs[0]
    if tint:
        x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;t.links.new(c,x.inputs[6]);x.inputs[7].default_value=(*tint,1);c=x.outputs[2]
    t.links.new(c,p.inputs['Base Color'])
    if rough is None:t.links.new(im('rough','Non-Color').outputs[0],p.inputs['Roughness'])
    else:p.inputs['Roughness'].default_value=rough
    if os.path.isfile(f"{d}/disp.jpg"):
        b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=min(1,bump);b.inputs['Distance'].default_value=.03*scale*bump;t.links.new(im('disp','Non-Color').outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
    p.inputs['Metallic'].default_value=metal;return m
def mat(n,col,rough=.5,metal=0,emis=None,es=1,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if emis:p.inputs['Emission Color'].default_value=(*emis,1);p.inputs['Emission Strength'].default_value=es
    for a,b in k.items():p.inputs[a.replace('_',' ')].default_value=b
    return m
def app(i,loc=(0,0,0),rot=0,s=1.,res='2k'):
    f=ph.model(i,res)
    with bpy.data.libraries.load(f,link=False) as (a,b):b.objects=list(a.objects)
    e=bpy.data.objects.new(i,None);bpy.context.scene.collection.objects.link(e);L=[]
    for o in b.objects:
        if o is None:continue
        bpy.context.scene.collection.objects.link(o);L.append(o)
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,math.radians(rot));e.scale=(s,)*3;return e,L
def mesh(n,v,f,m=None,smooth=False,loc=(0,0,0)):
    q=bpy.data.meshes.new(n);q.from_pydata(v,[],f);q.update();o=bpy.data.objects.new(n,q);bpy.context.scene.collection.objects.link(o);o.location=loc
    if m:q.materials.append(m)
    if smooth:q.polygons.foreach_set('use_smooth',[True]*len(q.polygons))
    return o
def box(x0,x1,y0,y1,z0,z1,m=None,bev=0,n='box'):
    v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];o=mesh(n,v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def lathe(prof,n=48,m=None,loc=(0,0,0),name='lathe',mod=None):
    v=[];f=[]
    for i,(r,z) in enumerate(prof):
        for k in range(n):
            a=2*math.pi*k/n;q=r*(mod(a,z,i) if mod else 1);v.append((q*math.cos(a),q*math.sin(a),z))
    for i in range(len(prof)-1):
        for k in range(n):f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    return mesh(name,v,f,m,True,loc)
def grid(w,h,nx,ny,fn,m=None,loc=(0,0,0),name='grid'):
    X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-h/2,h/2,ny));Z=fn(X,Y);v=np.stack([X,Y,Z],-1).reshape(-1,3).tolist();f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)];return mesh(name,v,f,m,True,loc)
def noise(X,Y,sc=1.,oc=5,seed=0):
    r=np.random.default_rng(seed);o=np.zeros_like(X);a=1
    for k in range(oc):
        T=r.random((64,64));x=X*sc*2**k+seed*3.1;y=Y*sc*2**k;i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);g=lambda p,q:T[q%64,p%64]
        o+=a*((g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v-.5);a*=.5
    return o
def light(kind,loc,e,col=(1,1,1),size=.1,to=None,spot=None,n='L'):
    l=bpy.data.lights.new(n,kind);l.energy=e;l.color=col
    if kind=='AREA':l.size=size
    elif kind=='SUN':l.angle=size
    else:l.shadow_soft_size=size
    if spot:l.spot_size=math.radians(spot);l.spot_blend=.6
    o=bpy.data.objects.new(n,l);bpy.context.scene.collection.objects.link(o);o.location=loc
    if to is not None:o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def cam(pos,to,fov=40,dof=None,f=2.8):
    s=bpy.context.scene;c=s.camera
    if c is None:
        q=bpy.data.cameras.new('c');c=bpy.data.objects.new('c',q);s.collection.objects.link(c);s.camera=c;q.clip_start=.02;q.clip_end=5000;q.sensor_fit='VERTICAL';q.sensor_height=24
    c.location=pos;c.rotation_euler=(Vector(to)-Vector(pos)).to_track_quat('-Z','Y').to_euler();c.data.angle_y=math.radians(fov)
    if dof:c.data.dof.use_dof=True;c.data.dof.focus_distance=dof;c.data.dof.aperture_fstop=f
    return c
def render(path):
    s=bpy.context.scene;s.render.filepath=path;bpy.ops.render.render(write_still=True)
def rd(path):
    import OpenEXR
    with OpenEXR.File(path) as f:
        o={}
        for p in f.parts:
            for k,c in p.channels.items():o[k]=c.pixels
    rgb=next(v for k,v in o.items() if 'Combined' in k);z=next((v for k,v in o.items() if 'Depth' in k or k.endswith('.Z') or k=='Z'),None);return np.asarray(rgb)[...,:3].astype(np.float32),None if z is None else np.asarray(z).astype(np.float32).squeeze()
def tone(x,ex=1.):
    x=np.clip(x*ex,0,None);x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);return (np.clip(x,0,1)**(1/2.2)*255).astype(np.uint8)

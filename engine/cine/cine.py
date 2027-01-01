"""Cinematic look kit: the owner's 8 points (1 Jan 2027) as functions. Read LOOK.md first.
Scene is in metres, z up. Everything from Poly Haven is CC0. Setup: pip install bpy==5.3.1 openexr opencv-python-headless --break-system-packages"""
from bl import *
import cv2
# 1 detail: nothing perfectly sharp, straight or equal
def block(x0,x1,y0,y1,z0,z1,m,r=None,bev=.02,jit=.012):
    """bevelled block with small random size, place and turn"""
    r=r or np.random.default_rng(int(abs(x0*971+y0*131+z0*17)*100)%2**31);j=lambda:r.uniform(-jit,jit)
    cx,cy,cz=(x0+x1)/2,(y0+y1)/2,(z0+z1)/2;o=box(x0-cx+j(),x1-cx+j(),y0-cy+j(),y1-cy+j(),z0-cz,z1-cz,m,bev);o.location=(cx,cy,cz);o.rotation_euler=(0,0,r.uniform(-jit,jit)*.5);return o
def course(x0,x1,y0,y1,z0,z1,m,r,w=(.25,.6),**k):
    """a row of stones along x"""
    x=x0
    while x<x1-.02:
        q=min(x1,x+r.uniform(*w));q=x1 if x1-q<.12 else q;block(x+.004,q-.004,y0,y1,z0+.003,z1-.003,m,r,**k);x=q
# 2 PBR textures: bl.pbr(name,scale) = colour + roughness + relief from a real scanned surface
# 3 sky light
def night(hdr='moonless_golf',s=.35,tint=(.45,.62,1.),rot=0):
    """a real night sky lights the whole scene; tint keeps it cool against the warm lamps"""
    b=world(hdr,s,rot);t=bpy.context.scene.world.node_tree;l=b.inputs[0].links[0];a=l.from_socket;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;t.links.new(a,x.inputs[6]);x.inputs[7].default_value=(*tint,1);t.links.new(x.outputs[2],b.inputs[0]);return b
# 4 practical lights: the lamp is visible in the picture and really lights the scene
WARM=(1.,.50,.18);TUNG=(1.,.62,.32);COOL=(.55,.72,1.)
def practical(loc,w=60,col=WARM,r=.045,glow=40):
    m=mat('bulb',col,.4,emis=col,es=glow);o=lathe([(0,-r)]+[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(-1.4,1.4,11)]+[(0,r)],20,m,loc,'bulb')
    o.visible_shadow=False;light('POINT',loc,w,col,r);return o
# 5 wet ground with puddles that mirror the lamps
def wet(m,amount=.5,scale=.5,dark=.45):
    """amount 0 dry .. 1 flooded. Changes a pbr() material: puddles are smooth and dark, the rest is damp"""
    t=m.node_tree;p=t.nodes['Principled BSDF'];N=t.nodes.new;L=t.links.new
    g=N('ShaderNodeNewGeometry');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=5;L(g.outputs['Position'],n.inputs['Vector'])
    k=N('ShaderNodeMapRange');k.inputs[1].default_value=.64-.30*amount;k.inputs[2].default_value=.72-.30*amount;L(n.outputs[0],k.inputs[0]);k=k.outputs[0]
    def mix(sock,val,f):
        a=p.inputs[sock];x=N('ShaderNodeMix');col=sock=='Base Color';x.data_type='RGBA' if col else 'FLOAT';i,j,o=(6,7,2) if col else (2,3,0)
        if a.links:L(a.links[0].from_socket,x.inputs[i])
        else:x.inputs[i].default_value=a.default_value
        x.inputs[j].default_value=val;f(x);L(x.outputs[o],a);return x
    def byk(x):L(k,x.inputs[0])
    b=p.inputs['Base Color'];h=N('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs[0].default_value=1;h.inputs[7].default_value=(dark,)*3+(1,)
    if b.links:L(b.links[0].from_socket,h.inputs[6])
    else:h.inputs[6].default_value=b.default_value
    L(h.outputs[2],b)
    q=N('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=.45;r=p.inputs['Roughness']
    if r.links:L(r.links[0].from_socket,q.inputs[0])
    else:q.inputs[0].default_value=r.default_value
    L(q.outputs[0],r);mix('Roughness',.02,byk)
    w=p.inputs['Normal']
    if w.links:
        f=w.links[0].from_node;s=f.inputs['Strength'];v=N('ShaderNodeMapRange');v.inputs[3].default_value=s.default_value;v.inputs[4].default_value=.02;L(k,v.inputs[0]);L(v.outputs[0],s)
    return m
# 6 steam, mist, smoke: a real volume that catches the lamp light
def steam(x,y,z,w=.5,h=1.6,dens=6,seed=0,lean=.25,sc=3.2):
    """plume: narrow at the bottom, wider and thinner on top"""
    bpy.context.scene.cycles.volume_bounces=1;m=bpy.data.materials.new('steam');m.use_nodes=True;t=m.node_tree;N=t.nodes.new;L=t.links.new
    for n in list(t.nodes):
        if n.type!='OUTPUT_MATERIAL':t.nodes.remove(n)
    out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');v=N('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(.9,.93,1,1);v.inputs['Anisotropy'].default_value=.35;L(v.outputs[0],out.inputs['Volume'])
    c=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');L(c.outputs['Object'],s.inputs[0]);M=lambda op,a,b=None,cc=None:_m(t,op,a,b,cc)
    u=M('DIVIDE',s.outputs[2],h);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc/w*.5;n.inputs['Detail'].default_value=4;n.inputs['Distortion'].default_value=1.2;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.45);mp.inputs['Location'].default_value=(seed*3.1,seed*1.7,0);L(c.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector'])
    dx=M('SUBTRACT',s.outputs[0],M('MULTIPLY',M('MULTIPLY',u,u),lean*w*2));rr=M('SQRT',M('ADD',M('MULTIPLY',dx,dx),M('MULTIPLY',s.outputs[1],s.outputs[1])));wd=M('MULTIPLY_ADD',u,w*.42,w*.10)
    f=M('SUBTRACT',1,M('DIVIDE',rr,wd));f=M('MULTIPLY_ADD',M('SUBTRACT',n.outputs[0],.5),2.6,f);f=M('MAXIMUM',f,0);f=M('MULTIPLY',f,M('MAXIMUM',M('SUBTRACT',1,u),0));L(M('MULTIPLY',f,dens),v.inputs['Density'])
    return box_at(x,y,z,w*1.6,h,m)
def mist(x0,x1,y0,y1,z0,z1,dens=.03):
    bpy.context.scene.cycles.volume_bounces=1;m=bpy.data.materials.new('mist');m.use_nodes=True;t=m.node_tree
    for n in list(t.nodes):
        if n.type!='OUTPUT_MATERIAL':t.nodes.remove(n)
    v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=dens;v.inputs['Anisotropy'].default_value=.5;t.links.new(v.outputs[0],next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL').inputs['Volume']);return box(x0,x1,y0,y1,z0,z1,m)
def _m(t,op,a,b,c):
    n=t.nodes.new('ShaderNodeMath');n.operation=op
    for i,q in enumerate((a,b,c)):
        if q is None:continue
        if hasattr(q,'links'):t.links.new(q,n.inputs[i])
        else:n.inputs[i].default_value=q
    return n.outputs[0]
def box_at(x,y,z,w,h,m):o=box(-w,w,-w,w,0,h,m);o.location=(x,y,z);return o
# 7 rain or snow with depth: far drops hide behind walls, and drops near a lamp light up
def rain(rgb,z,t,n=900,seed=3,g=1.,fov=40,wind=.06,snow=False):
    """linear rgb + depth (metres) -> rgb. t in seconds; call once per frame"""
    H,W=rgb.shape[:2];r=np.random.default_rng(seed);d=2.2*(18/2.2)**r.random(n);ph=r.random(n);px=r.random(n)*1.3-.15;v=(1.1 if snow else 8.5)*r.uniform(.85,1.15,n);f=H/2/math.tan(math.radians(fov)/2)
    span=H*1.25;y=(ph*span+t*v*f/d)%span-.12*H;x=px*W+(y-H/2)*wind+(np.sin(t*1.3+ph*40)*f*.05/d if snow else 0);lum=cv2.GaussianBlur(cv2.resize(rgb,(W//8,H//8),interpolation=cv2.INTER_AREA).clip(0,6),(0,0),W/8*.035);o=np.zeros_like(rgb)
    for i in range(n):
        a,b=int(x[i]),int(y[i])
        if not(0<=a<W and 0<=b<H) or z[b,a]<d[i]:continue
        c=lum[min(b//8,H//8-1),min(a//8,W//8-1)];q=(c*.9+.012)*(.35 if d[i]>6 else .6)
        if snow:cv2.circle(o,(a,b),max(1,int(f*.007/d[i])),[float(k)*1.6 for k in q],-1,cv2.LINE_AA)
        else:
            l=f*v[i]/60/d[i];cv2.line(o,(a,b),(int(a+wind*l),int(b+l)),[float(k) for k in q],max(1,int(f*.0016/d[i])),cv2.LINE_AA)
    return rgb+cv2.GaussianBlur(o,(0,0),.8)*g
# 8 bloom, colour grade, vignette, grain
def finish(rgb,ex=1.,bloom=.35,th=1.,teal=.5,sat=1.06,vig=.30,grain=2.4,i=0):
    """linear rgb -> uint8 rgb. teal: 0 neutral .. 1 strong teal shadows with warm lights"""
    H,W=rgb.shape[:2];x=np.nan_to_num(rgb*ex).astype(np.float32);s=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.clip(s-th,0,8);k=W/1080
    x=x+cv2.resize(cv2.GaussianBlur(b,(0,0),3*k)*.6+cv2.GaussianBlur(b,(0,0),12*k)*.5+cv2.GaussianBlur(b,(0,0),40*k)*.4,(W,H))*bloom
    x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=np.clip(x,0,1)**(1/2.2);l=x.mean(-1,keepdims=True);sh=(1-l)**2*(1-np.abs(2*l-.35).clip(0,1)*.5)*teal
    x=x+sh*np.array([-.035,.012,.030],np.float32)+l**1.5*teal*np.array([.030,.008,-.028],np.float32);l=x.mean(-1,keepdims=True);x=l+(x-l)*sat;x=x+(x-.5)*.06
    X=np.linspace(-1,1,W)[None]**2*.9+np.linspace(-1,1,H)[:,None]**2*.75;x=x*(1-vig*np.clip(np.sqrt(X)-.35,0,None)**1.8*1.6).clip(0,1)[...,None]
    g=np.random.default_rng(i).normal(0,1,(H//2,W//2)).astype(np.float32);return np.clip(x*255+cv2.resize(g,(W,H))[...,None]*grain,0,255).astype(np.uint8)
def shoot(path,samples=48,**k):
    """render now and return linear rgb, depth"""
    bpy.context.scene.cycles.samples=samples;render(path);return rd(path)
# ---- beyond the 8 points (LOOK.md, points 9 to 16) ----
def wear(m,amt=.5,sc=1.7):
    """9 dirt, damp and worn patches: breaks up colour and shine so no surface is uniform"""
    t=m.node_tree;p=t.nodes['Principled BSDF'];N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.65;L(g.outputs['Position'],n.inputs['Vector'])
    k=N('ShaderNodeMapRange');k.inputs[1].default_value=.38;k.inputs[2].default_value=.68;k.inputs[3].default_value=1-.55*amt;k.inputs[4].default_value=1+.12*amt;L(n.outputs[0],k.inputs[0]);b=p.inputs['Base Color'];x=N('ShaderNodeVectorMath');x.operation='SCALE'
    if b.links:L(b.links[0].from_socket,x.inputs[0])
    else:x.inputs[0].default_value=b.default_value[:3]
    L(k.outputs[0],x.inputs['Scale']);L(x.outputs[0],b);return m
def ease(u):u=min(1,max(0,u));return u**3*(u*(6*u-15)+10)
def move(a,b,t,dur,hand=.012,seed=1):
    """10 camera: eased move from a=(pos,to,fov) to b, with a little hand-held life. returns pos,to,fov"""
    u=ease(t/dur);w=lambda f,s:math.sin(t*f+s+seed)*.6+math.sin(t*f*2.3+s*2.1+seed)*.4;l=lambda p,q:tuple(i+(j-i)*u for i,j in zip(p,q))
    h=(hand*w(1.1,0),hand*.5*w(.9,2),hand*w(1.3,4));return tuple(i+j for i,j in zip(l(a[0],b[0]),h)),tuple(i+j*.6 for i,j in zip(l(a[1],b[1]),h)),a[2]+(b[2]-a[2])*u
def shutter(frame,t,fps=30,n=4,angle=180):
    """11 motion blur: frame(t) -> linear rgb, averaged over the time a film shutter is open"""
    d=angle/360/fps;return sum(frame(t+d*i/n) for i in range(n))/n
def haze(rgb,z,near=12,far=140,col=(.10,.14,.20),g=.8):
    """12 aerial depth: far things lose contrast and take the sky colour"""
    z=cv2.medianBlur(np.ascontiguousarray(z,np.float32),5);k=(np.clip((z-near)/(far-near),0,1)**.7*g*(z<1e5)).astype(np.float32);k=cv2.GaussianBlur(k,(0,0),1.5)[...,None];return rgb*(1-k)+np.array(col,np.float32)*k
def rays(rgb,x,y,g=.5,th=1.2,n=24,length=.45):
    """12 light shafts from a bright spot at x,y (0..1 of the picture)"""
    H,W=rgb.shape[:2];s=np.clip(cv2.resize(rgb,(W//4,H//4),interpolation=cv2.INTER_AREA)-th,0,4).astype(np.float32);o=np.zeros_like(s);h,w=s.shape[:2]
    for i in range(n):
        k=1+length*i/n;M=np.float32([[k,0,(1-k)*x*w],[0,k,(1-k)*y*h]]);o+=cv2.warpAffine(s,M,(w,h))*(1-i/n)
    return rgb+cv2.resize(cv2.GaussianBlur(o/n*2,(0,0),3),(W,H))*g
def lens(rgb,halo=.10,streak=.05,ca=.0012,th=1.4):
    """13 real lens: red-orange halation round lamps, a faint blue streak, slight colour shift at the edges. Keep it subtle"""
    H,W=rgb.shape[:2];s=np.clip(cv2.resize(rgb,(W//4,H//4),interpolation=cv2.INTER_AREA)-th,0,6).astype(np.float32);l=s.mean(-1);k=W/1080
    a=cv2.GaussianBlur(l,(0,0),9*k)[...,None]*np.array([1,.32,.10],np.float32)*halo*3+cv2.GaussianBlur(l,(0,0),sigmaX=70*k,sigmaY=.9*k)[...,None]*np.array([.35,.6,1],np.float32)*streak*3
    o=(rgb+cv2.resize(a,(W,H))).astype(np.float32)
    for c,q in((0,1+ca),(2,1-ca)):o[...,c]=cv2.warpAffine(o[...,c],np.float32([[q,0,(1-q)*W/2],[0,q,(1-q)*H/2]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return o

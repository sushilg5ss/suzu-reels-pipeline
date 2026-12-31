from lib2 import *
def vn(n,seed,oc=5):
    """periodic-free 2D value noise on index grids"""
    pass
def cavetube(L,path,rad,ny,na,m,seed=0,amp=.16,floor=.05,feat=None,sc=1.,calm=None):
    """natural cave: path(s)->(x,z centre), rad(s)->(half width, up, down)"""
    s=np.linspace(-1.2,L,ny);a=np.linspace(0,2*np.pi,na,endpoint=False);S,A=np.meshgrid(s,a,indexing='ij')
    cx,cz=path(S);w,u,d=rad(S);ca,sa=np.cos(A),np.sin(A)
    # 3D-ish noise sampled on the undisplaced surface
    X=ca*w;Z=np.where(sa>0,sa*u,sa*d);N=np.zeros_like(X);r=np.random.default_rng(seed)
    for k,(f,g) in enumerate(((.8,1.),(1.7,.6),(3.6,.34),(7.5,.17),(15,.08),(31,.035))):
        f=f/sc;N+=g*(tri(X*f,S*f*.8,Z*f,seed+k))
    N=N-N.mean();rid=np.abs(tri(X*2.4/sc,S*1.3/sc,Z*3.4/sc,seed+40))*.6
    N2=np.abs(tri(X*1.9/sc,S*1.7/sc,Z*2.6/sc,seed+61))+.55*np.abs(tri(X*4.6/sc,S*4.1/sc,Z*6/sc,seed+62))+.3*np.abs(tri(X*11/sc,S*10/sc,Z*13/sc,seed+63));N2-=N2.mean()
    disp=amp*(N*1.1-rid*.55+N2*1.05)
    if calm:disp=disp*(1-.92*calm(S,A,X,Z))
    if feat:disp=disp+feat(S,A,X,Z)
    nx=ca/np.maximum(w,.05);nz=sa/np.maximum(np.where(sa>0,u,d),.05);q=np.hypot(nx,nz);nx/=q;nz/=q
    X=X+nx*disp+cx;Z=Z+nz*disp+cz
    lo=floor+.05*tri(X*2.,S*2.,X*0,seed+9);Z=np.where((sa<0)&(Z<lo),lo+(Z-lo)*.12,Z)
    v=np.stack([X,S,Z],-1).reshape(-1,3);I=np.arange(ny*na).reshape(ny,na);J=np.roll(I,-1,1);f=np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4)
    return big('cave',v,f,m)
def big(n,v,f,m):
    q=bpy.data.meshes.new(n);v=np.asarray(v,np.float32);f=np.asarray(f,np.int32);k=len(f);q.vertices.add(len(v));q.vertices.foreach_set('co',v.ravel());q.loops.add(k*4);q.loops.foreach_set('vertex_index',f.ravel());q.polygons.add(k);q.polygons.foreach_set('loop_start',np.arange(0,k*4,4,dtype=np.int32));q.polygons.foreach_set('use_smooth',np.ones(k,bool));q.update();q.validate()
    o=bpy.data.objects.new(n,q);bpy.context.scene.collection.objects.link(o)
    if m:q.materials.append(m)
    return o
_T={}
def tri(x,y,z,seed):
    """value noise 3D, -.5.. .5"""
    if seed not in _T:_T[seed]=np.random.default_rng(1000+seed).random((32,32,32)).astype(np.float32)
    T=_T[seed];i,j,k=[np.floor(q).astype(int) for q in(x,y,z)];u,v,w=x-i,y-j,z-k;u,v,w=[q*q*(3-2*q) for q in(u,v,w)];g=lambda a,b,c:T[a%32,b%32,c%32]
    l=lambda a,b,t:a+(b-a)*t
    return l(l(l(g(i,j,k),g(i+1,j,k),u),l(g(i,j+1,k),g(i+1,j+1,k),u),v),l(l(g(i,j,k+1),g(i+1,j,k+1),u),l(g(i,j+1,k+1),g(i+1,j+1,k+1),u),v),w)-.5
def rock(loc,size,seed,m,amp=.22,n=160,rot=0):
    """boulder from a displaced ellipsoid"""
    a=np.linspace(0,2*np.pi,n*2,endpoint=False);b=np.linspace(-np.pi/2,np.pi/2,n);B,A=np.meshgrid(b,a,indexing='ij');x,y,z=np.cos(B)*np.cos(A),np.cos(B)*np.sin(A),np.sin(B);N=sum(g*tri(x*f+5,y*f+5,z*f+5,seed+i) for i,(f,g) in enumerate(((1.3,1.),(2.7,.55),(5.5,.28),(11,.13),(23,.06))));r=1+amp*N*2
    v=np.stack([x*r*size[0],y*r*size[1],z*r*size[2]],-1).reshape(-1,3);I=np.arange(n*2*n).reshape(n,n*2);J=np.roll(I,-1,1);f=np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4);o=big('rock',v,f,m);o.location=loc;o.rotation_euler[2]=math.radians(rot);return o
def wetrock(tint=(.62,.55,.48),scale=1.6,rough=.38,name='rock_face',bump=1.):
    m=pbr(name,scale,tint=tint,bump=bump);p=m.node_tree.nodes['Principled BSDF'];t=m.node_tree
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.40;r.inputs[2].default_value=.62;r.inputs[3].default_value=rough*.45;r.inputs[4].default_value=min(1,rough*2.1);t.links.new(n.outputs[0],r.inputs[0])
    for l in list(p.inputs['Roughness'].links):t.links.remove(l)
    t.links.new(r.outputs[0],p.inputs['Roughness']);p.inputs['Specular IOR Level'].default_value=.6;return m
def watermat(col=(.02,.045,.045),wave=7.,bump=.35):
    m=bpy.data.materials.new('water');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=.05;p.inputs['Specular IOR Level'].default_value=.9;p.inputs['Alpha'].default_value=.72
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=wave;n.inputs['Detail'].default_value=4;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.03;t.links.new(n.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal']);return m
def diya(loc,mb,e=9,col=(1,.64,.34),r=.05):
    x,y,z=loc;lathe([(0,0),(r*.6,0),(r,r*.45),(r*1.1,r*.62),(r*.9,r*.55),(r*.3,r*.28),(0,r*.26)],24,mb,loc,'diya');fl=mat('fl',(1,.6,.2),1,0,(1,.55,.16),60);lathe([(0,0),(r*.16,r*.25),(r*.13,r*.55),(0,r*1.15)],10,fl,(x,y+r*.0,z+r*.5),'flame')
    return light('POINT',(x,y,z+r*2.6),e,col,.05)

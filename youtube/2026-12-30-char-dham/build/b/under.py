from lib2 import *
def anchor(loc,rot,sc,m):
    """triangular stone anchor with three holes"""
    bpy.ops.mesh.primitive_cylinder_add(vertices=3,radius=1,depth=.34);o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.22;b.segments=5
    for(x,y,r) in((0,.52,.15),(-.36,-.22,.13),(.36,-.22,.13)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=1.5,location=(x,y,0));c=bpy.context.object;c.hide_render=True;c.hide_viewport=False;q=o.modifiers.new('h','BOOLEAN');q.object=c;q.operation='DIFFERENCE';c.parent=o
    o.data.materials.append(m);d=o.modifiers.new('r','REMESH');d.mode='VOXEL';d.voxel_size=.022;t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=.22;e=o.modifiers.new('d','DISPLACE');e.texture=t;e.strength=.07
    o.location=loc;o.rotation_euler=[math.radians(v) for v in rot];o.scale=(sc,sc,sc);return o
def build(s):
    bg=world(None,.55,col=(.10,.42,.50));sd=pbr('coast_sand_01',2.6,tint=(.9,.95,.85));m=pbr('coral_fort_wall_01',1.8,obj=True,tint=(.75,.85,.72));m2=pbr('coral_stone_wall',2.2,obj=True,tint=(.7,.8,.7));r=np.random.default_rng(5)
    grid(46,60,340,440,lambda X,Y:.10*noise(X,Y,.3,5,7)+.035*np.sin(Y*3.2+1.6*np.sin(X*.7)),sd,(0,20,0))
    anchor((.15,.2,.62),(64,12,-18),1.15,m);anchor((2.6,3.0,.18),(8,-6,40),.85,m2);anchor((-3.1,5.2,.35),(40,8,70),.8,m)
    for i in range(26):   # broken wall line running into the blue
        y=5+i*1.25;x=-1.0+.10*y+r.uniform(-.2,.2)
        for c in range(int(r.integers(1,4))):
            if r.random()<.16:continue
            w,d,h=r.uniform(.9,1.35),r.uniform(.6,.85),r.uniform(.42,.55);o=box(-w/2,w/2,-d/2,d/2,0,h,(m,m2)[int(r.integers(2))],.07);o.location=(x+r.uniform(-.12,.12),y,-.12+c*.47);o.rotation_euler=(r.uniform(-.07,.07),r.uniform(-.07,.07),math.pi/2+r.uniform(-.14,.14))
    for i in range(34):
        w,d,h=r.uniform(.5,1.3),r.uniform(.4,.9),r.uniform(.3,.55);o=box(-w/2,w/2,-d/2,d/2,0,h,m2,.08);a=r.uniform(-9,9);y=r.uniform(2,30)
        if abs(a-.1)<1.5 and y<4:a+=3.5
        o.location=(a,y,r.uniform(-.25,.0));o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6))
    K=list(proto('rock_moss_set_01').values())
    for i in range(22):
        a=r.uniform(-12,12);put(K[i%len(K)],(a if abs(a)>2.2 else a+4,r.uniform(1,34),-.25),(0,0,r.uniform(0,6)),r.uniform(.15,.5))
    gr=mat('weed',(.02,.10,.03),.6)
    for i in range(130):
        x=r.uniform(-10,10);y=r.uniform(.5,30);h=r.uniform(.3,1.1)
        if abs(x)<1.2 and y<2:continue
        v=[];q=r.uniform(0,6);
        for k in range(9):u=k/8;bx=.22*h*math.sin(u*3+q)*u;v+=[(x+bx-.025*(1-u),y+.1*u,h*u-.05),(x+bx+.025*(1-u)+.002,y+.1*u,h*u-.05)]
        mesh('g',v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(8)],gr)
    su=light('SUN',(0,0,20),2.6,(.75,1,.92),.05,to=(4,7,0));f=light('SPOT',(-2.6,-2.6,2.1),420,(1,.95,.8),.05,to=(.1,.4,.5),spot=30)
    def sea():bg.inputs[1].default_value=.55;su.hide_render=False;f.hide_render=True
    def torch():bg.inputs[1].default_value=0;su.hide_render=True;f.hide_render=False
    cams=[((-2.3+.42*k,-5.2+.42*k,1.75-.06*k),(.25,1.2,.72),44) for k in range(6)]+[((1.2-.25*k,3.2+1.1*k,2.2),(1.6,16+k,.5),48) for k in range(6)]
    return dict(cams=cams,passes={'sea':sea,'torch':torch},ex=1.1,pk=[0,5,8],full=[0,2,5,6,8,11])

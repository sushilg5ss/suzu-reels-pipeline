from lib2 import *
def build(s):
    """icy river pool; the water itself is added later. A dark round stone shape stands in the bed."""
    bg=world('kloppenheim_06_puresky',.5,rot=10);sn=pbr('snow_02',1.3,tint=(.88,.94,1.04));bed=pbr('ganges_river_pebbles',2.4,tint=(.55,.62,.62));dk=mat('sh',(.012,.012,.014),.22);r=np.random.default_rng(12)
    def f(X,Y):
        w=2.3+.5*np.sin(Y*.35+1)+.35*noise(X,Y,.3,3,2);d=np.abs(X-.9*np.sin(Y*.16))-w;return np.where(d<0,-.75+.10*noise(X,Y,.9,4,5),-.75+1.25*(1-np.exp(-np.clip(d,0,None)*1.1))+.22*noise(X,Y,.35,5,9)*np.clip(d,0,1))
    g=grid(40,46,520,600,f,None,(0,14,0));m=pbr('ganges_river_pebbles',2.4,tint=(.55,.62,.62))
    t=m.node_tree;p=t.nodes['Principled BSDF'];ge=t.nodes.new('ShaderNodeNewGeometry');se=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(ge.outputs['Position'],se.inputs[0]);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.02;mr.inputs[2].default_value=.16;t.links.new(se.outputs[2],mr.inputs[0]);x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';t.links.new(p.inputs['Base Color'].links[0].from_socket,x.inputs[6]);x.inputs[7].default_value=(.86,.92,1,1);t.links.new(mr.outputs[0],x.inputs[0]);t.links.new(x.outputs[2],p.inputs['Base Color']);g.data.materials.append(m)
    K=list(proto('rock_moss_set_01').values())+[o for k,o in proto('namaqualand_boulder_05','LOD1').items()]
    for o in K:
        for q in o.data.materials:
            if q and q.name not in _D:snowmix(q,.55,.55);_D.add(q.name)
    for i in range(70):
        y=r.uniform(-2,30);sg=r.choice([-1,1]);x=.9*math.sin(y*.16)+sg*(r.uniform(1.7,4.6));q=r.uniform(.25,.75)
        if y<1.5 and abs(x)<2.0:x*=1.6
        put(K[i%len(K)],(x,y,-.72 if abs(x-.9*math.sin(y*.16))<2.4 else -.15),(r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(0,6)),q)
    for a in((-.95,4.6,.42),(1.15,5.2,.5),(-1.4,2.6,.34),(1.6,3.0,.32)):put(K[int(r.integers(6))],(a[0],a[1],-.72),(0,0,r.uniform(0,6)),a[2])
    p=[(.0,-.8),(.30,-.8),(.33,-.6)]+[(.325*math.cos(a),-.05+.42*math.sin(a)) for a in np.linspace(-.6,math.pi/2,24)];L=lathe(p,72,dk,(.05,3.3,-.12),'stone',lambda a,z,i:1+.03*math.sin(a*2+z*3)+.02*math.sin(a*5))
    garland([(.05+.345*math.cos(a),3.3+.345*math.sin(a),-.07-.12*max(0,-math.sin(a))**1.4) for a in np.linspace(0,2*math.pi,52)[:-1]],fmats(),.040,4)
    sc=.0011;dem('gang',79.02,30.98,16,3,(0,34,-2.4),.0016,peakmat(sc),0,1.35)
    su=light('SUN',(0,0,9),2.4,(1,.86,.70),.02,to=(6,4,5));gl=light('POINT',(.05,3.0,-.30),60,(1,.68,.25),.25);g2=light('POINT',(.05,3.55,.45),16,(1,.72,.32),.2)
    def day():bg.inputs[1].default_value=.5;su.hide_render=False;gl.hide_render=g2.hide_render=True
    def glow():bg.inputs[1].default_value=0;su.hide_render=True;gl.hide_render=g2.hide_render=False
    cams=[((-.55+.14*k,-2.0+.42*k,1.05-.06*k),(.03,3.4,.05),42) for k in range(5)]
    return dict(cams=cams,passes={'day':day,'glow':glow},ex=.9,full=[0,2,4])
_D=set()

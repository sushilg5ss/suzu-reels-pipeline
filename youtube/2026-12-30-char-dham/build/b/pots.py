from lib2 import *
def build(s):
    bg=world(None,0);cl=pbr('clay_plaster',.6,obj=True,tint=(.72,.30,.16));so=pbr('burned_ground_01',1.2);wl=pbr('mossy_sandstone',2.6,tint=(.45,.36,.30));fl=pbr('burned_ground_01',2.2,tint=(.8,.65,.55));wd=pbr('bark_brown_01',.7,obj=True);r=np.random.default_rng(8)
    box(-9,9,-4,12,-.2,0,fl);box(-9,9,8,8.6,0,7,wl);box(-9,-6.5,-4,9,0,7,wl);box(6.5,9,-4,9,0,7,wl)
    for x in(-4.6,-1.4,1.8,5.0):pillar(x,6.6,0,5.6,.6,wl,wl)
    def pot(loc,q):
        p=[(0,0),(.10,.005),(.20,.05),(.262,.13),(.275,.20),(.25,.27),(.185,.32),(.165,.335),(.17,.36),(.205,.385),(.20,.395),(.16,.37),(.14,.33),(0,.30)];o=lathe(p,56,cl,loc,'pot',lambda a,z,i:1+.012*math.sin(a*2+loc[0]*9));o.scale=(q,q,q*r.uniform(.94,1.05));o.rotation_euler=(r.uniform(-.03,.03),r.uniform(-.03,.03),0);return o
    F_=[];emb=mat('emb',(.02,.01,.01),.9,0,(1,.20,.02),6);S=[]
    for j,(y,n) in enumerate(((1.4,4),(3.6,5),(5.6,6))):
        for i in range(n):
            x=(i-(n-1)/2)*1.75+.5*(j%2)-.2
            for k in range(3):a=k*2.094+.5;box(x+.30*math.cos(a)-.09,x+.30*math.cos(a)+.09,y+.30*math.sin(a)-.09,y+.30*math.sin(a)+.09,0,.30,so,.04)
            z=.27;q=1.35
            for k in range(6):pot((x+r.uniform(-.015,.015),y+r.uniform(-.015,.015),z),q);z+=.385*q*.86;q*=.90
            S.append((x,y,z))
            for k in range(6):
                a=r.uniform(0,6.28);o=lathe([(0,0),(.045,0),(.04,.75),(0,.75)],9,wd,(x+.62*math.cos(a),y+.62*math.sin(a),.06),'wd');o.rotation_euler=(0,math.radians(-86),a)
            for k in range(14):a=r.uniform(0,6.28);d=r.uniform(0,.24);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r.uniform(.025,.055),location=(x+d*math.cos(a),y+d*math.sin(a),.05));bpy.context.object.data.materials.append(emb)
            F_.append(light('POINT',(x,y-.05,.20),26,(1,.38,.09),.14))
    sh=light('SPOT',(-7,1,10),30000,(1,.86,.66),.25,to=(1.5,4.2,0),spot=26);s2=light('SPOT',(-2,-2,10.5),16000,(1,.86,.66),.25,to=(3.4,3.2,0),spot=17);rm=light('AREA',(3,-4,4),120,(.55,.68,1),3,to=(0,3,1))
    def fire():
        for q in F_:q.hide_render=False
        sh.hide_render=s2.hide_render=rm.hide_render=True
    def day():
        for q in F_:q.hide_render=True
        sh.hide_render=s2.hide_render=rm.hide_render=False
    cams=[((-2.2+.55*k,-3.2+.16*k,1.75),(.2,3.2,1.35),42) for k in range(5)]
    return dict(cams=cams,passes={'fire':fire,'day':day},ex=1.1,full=[0,2,4])

from lib2 import *
def bundle(loc,s,m,m2):
    """cloth wrapped bundle tied with thread"""
    def md(a,z,i):return 1+.035*math.sin(a*9+z*20)+.02*math.sin(a*17+3)+.018*math.sin(a*31+z*40)
    o=lathe([(0,0),(.17,0),(.23,.05),(.25,.13),(.23,.21),(.15,.28),(.062,.32),(.055,.345),(.09,.38),(.13,.43),(.12,.45),(.05,.42),(0,.40)],160,m,loc,'b',md);o.scale=(s,)*3
    for k in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=.066*s,minor_radius=.008*s,location=(loc[0],loc[1],loc[2]+(.325+.014*k)*s));bpy.context.object.data.materials.append(m2)
    return o
def build(s):
    bg=world(None,0);st=pbr('old_sandstone_02',1.6,tint=(.5,.45,.42));bl=pbr('large_sandstone_blocks',2.2,tint=(.5,.46,.44));cl=pbr('rough_linen',.35,tint=(1,.90,.74),bump=.6);th=mat('th',(.7,.03,.02),.6);b=brass(.25)
    box(-4,4,-4,4,-.2,0,bl);box(-4,4,2.6,3,0,5,bl);box(-4,-3.6,-4,3,0,5,bl);box(3.6,4,-4,3,0,5,bl);box(-1.3,1.3,.9,2.2,0,.42,st,.04);box(-1.05,1.05,1.05,2.05,.42,.62,st,.04)
    for x in(-1.9,1.9):pillar(x,2.0,0,4.4,.5,st,bl)
    cloth=grid(1.5,.9,160,100,lambda X,Y:.012*np.sin(X*9+2*np.sin(Y*5))+.01*noise(X,Y,3,4,2)-.16*np.clip((np.abs(Y)-.36)/.09,0,1)**1.5,pbr('rough_linen',.3,tint=(1.0,.62,.12),bump=.5),(0,1.5,.645))
    bundle((0,1.5,.65),1.35,cl,th);lamp((-1.0,.35,0),b,.62);W=wicks((-1.0,.35,0))
    # fold of blindfold cloth lying by the lamp
    r=np.random.default_rng(2);X=np.linspace(0,1.1,90);v=[];f=[]
    for i,x in enumerate(X):
        cx=-.45+x*.85;cy=.28+.10*math.sin(x*5);
        for k in range(7):v.append((cx,cy+(k-3)*.022,.012+.02*math.sin(x*14+k*.6)**2+.012*math.sin(k*1.1)))
    for i in range(89):
        for k in range(6):f.append((i*7+k,(i+1)*7+k,(i+1)*7+k+1,i*7+k+1))
    mesh('fold',v,f,cl,True)
    L=[light('POINT',(w[0],w[1],w[2]+.03),1.6,(1,.5,.16),.02) for w in W[::2]]+[light('POINT',(-1.0,.35,.9),3.2,(1,.52,.18),.05)]
    g=light('POINT',(0,1.38,1.0),7,(1,.75,.35),.22);g2=light('POINT',(0,1.0,1.05),5,(1,.7,.3),.1);gm=light('SPOT',(0,1.5,3.8),60,(1,.8,.45),.1,to=(0,1.5,0),spot=26);ro=light('AREA',(2.8,-2.8,3.6),18,(.35,.5,1),2,to=(0,1,.5))
    def sel(*on):
        def fn():
            for q in L+[g,g2,gm,ro]:q.hide_render=q not in on
        return fn
    cams=[((.55-.13*k,-3.1+.38*k,1.15-.02*k),(-.22+.04*k,1.1,.78),33) for k in range(5)]
    return dict(cams=cams,passes={'amb':sel(ro),'lamp':sel(*L),'glow':sel(g,g2,gm)},ex=1.6,spp=22,full=[0,2,4])

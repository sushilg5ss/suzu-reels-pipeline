from lib2 import *
def build(s):
    bg=world('kiara_1_dawn',.10,rot=40);w=pbr('dark_wood',1.2,tint=(.7,.55,.45));cv=pbr('rough_linen',.16,obj=True,tint=(.42,.055,.045),bump=.7);pg=pbr('rough_linen',.5,obj=True,tint=(.95,.80,.55),bump=.2);b=brass(.3);bk=mat('ink',(.01,.01,.012),.2)
    box(-1.2,1.2,-.6,.7,-.06,0,w,.012);box(-3,3,1.6,1.8,-1,3,pbr('plastered_wall',2,tint=(.5,.42,.34)))
    # the old book: spine left, page block, two covers (a cover is a plane for lettering)
    e=[box(-.17,.17,-.235,.235,.006,.060,pg,.004),box(-.185,.18,-.25,.25,0,.007,cv,.003),box(-.185,.18,-.25,.25,.059,.067,cv,.003)]
    q=lathe([(.034,-.25),(.034,.25)],24,cv,(-.172,0,.0335),'sp');q.rotation_euler=(math.pi/2,0,0);e.append(q)
    E_=bpy.data.objects.new('bk',None);bpy.context.scene.collection.objects.link(E_)
    for o in e:o.parent=E_
    E_.rotation_euler=(0,0,math.radians(-8))
    gm=mat('gl',(.75,.50,.14),.35,1)
    for(x0,x1,y0,y1) in((-.13,.155,.222,.226),(-.13,.155,-.226,-.222),(-.13,-.126,-.226,.226),(.151,.155,-.226,.226)):o=box(x0,x1,y0,y1,.0668,.0676,gm);o.parent=E_
    app('vintage_oil_lamp',(-.50,.24,0),0,1.0);app('round_spectacles',(.33,-.18,0),-155,1.0);app('vintage_pocket_watch',(-.33,-.24,.006),0,1.3)[0].rotation_euler=(math.radians(-90),0,math.radians(25))
    lathe([(0,0),(.034,0),(.040,.01),(.040,.035),(.030,.05),(.016,.055),(.018,.066),(.013,.066),(.012,.05),(0,.05)],40,b,(.36,.17,0),'inkpot')
    pn=lathe([(0,0),(.0012,.012),(.0045,.05),(.0048,.20),(.003,.24),(0,.241)],16,pbr('bamboo_wall',.3,obj=True,tint=(.7,.45,.2)),(.31,-.02,.006),'pen');pn.rotation_euler=(math.radians(88),0,math.radians(-62))
    # loose old papers
    r=np.random.default_rng(3)
    for i in range(7):
        o=grid(.21,.30,22,30,lambda X,Y:.004*noise(X,Y,9,3,i)+.012*np.clip(X/.1,0,1)**2*(i%3==0),pg,(0,0,0));o.location=((-.62,.62,.58,.66,-.70,.05,.74)[i],(-.20,.30,.24,-.30,-.12,.47,.02)[i],.003+.0015*i);o.rotation_euler=(0,0,r.uniform(-.7,.7))
    lt=light('POINT',(-.50,.24,.62),7,(1,.55,.20),.05);f2=light('POINT',(-.30,-.35,.60),5,(1,.60,.26),.10);wn=light('AREA',(1.8,1.2,1.5),16,(.50,.66,1),.8,to=(0,0,0))
    def lm():bg.inputs[1].default_value=0;lt.hide_render=f2.hide_render=False;wn.hide_render=True
    def day():bg.inputs[1].default_value=.10;lt.hide_render=f2.hide_render=True;wn.hide_render=False
    cams=[((.36-.09*k,-1.10+.07*k,.80-.02*k),(-.06,.05,.07),33) for k in range(5)]
    return dict(cams=cams,passes={'lamp':lm,'day':day},ex=1.3,spp=20,dof=.95,f=5.6,full=[0,2,4])

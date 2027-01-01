"""python3 demo.py OUT.jpg [flat] : a kathkuni temple house in night rain. 'flat' = the same scene without the 8 points"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from cine import *
out=sys.argv[1];flat='flat' in sys.argv;q=float(os.environ.get('Q','1'));s=reset(int(1080*q),int(1920*q),48);R=np.random.default_rng(5)
if flat:
    st=mat('st',(.42,.41,.39),.8);wd=mat('wd',(.30,.17,.09),.8);sl=mat('sl',(.22,.23,.25),.8);gr=mat('gr',(.33,.32,.30),.8);br=mat('br',(.75,.5,.15),.8);bk=lambda *a,**k:box(*a[:7])
else:
    st=pbr('castle_wall_slates',1.1);wd=pbr('dark_wood',.9,tint=(1.,.80,.62));sl=wet(pbr('slate_floor_02',1.4,tint=(.75,.8,.9)),.35,2.,.6);gr=wet(pbr('cobblestone_floor_08',2.0),.62,.55);br=mat('brass',(.78,.46,.13),.25,1);bk=block
# tower: stone courses between deodar beams
W=1.5
def tower(z0,n,w):
    z=z0
    for k in range(n):
        for y0,y1 in((-w,-w+.22),(w-.22,w)):
            if k%2:
                bk(-w-.10,w+.10,y0-.03,y1+.03,z,z+.13,wd,R)
            elif flat:box(-w,w,y0,y1,z,z+.27,st)
            else:course(-w,w,y0,y1,z,z+.27,st,R)
        for x0,x1 in((-w,-w+.22),(w-.22,w)):
            if k%2:bk(x0-.03,x1+.03,-w-.10,w+.10,z+.02,z+.15,wd,R)
            else:bk(x0,x1,-w+.2,w-.2,z,z+.27,st,R)
        z+=.13 if k%2 else .27
    return z
def roof(z,w,h,ov):
    a=w+ov;n=1 if flat else 9
    if flat:mesh('rf',[(-a,-a,z),(a,-a,z),(a,a,z),(-a,a,z),(0,0,z+h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],sl);return
    for side in range(4):
        e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e);e.rotation_euler[2]=side*math.pi/2
        for i in range(n):
            u0,u1=i/n,(i+1.35)/n;c=a*(1-(i+.62)/n);x=-c
            while x<c-.02:
                d=min(c,x+R.uniform(.28,.55));y0,y1=-a*(1-u0),-a*(1-min(1,u1));o=box(x+.006,d-.006,0,math.hypot(y1-y0,h*(u1-u0)),-.018,.022,sl,.006);o.location=(0,y0+R.uniform(-.03,.02),z+h*u0+.02);o.rotation_euler=(math.atan2(h*(min(1,u1)-u0),y1-y0)-R.uniform(0,.03),R.uniform(-.015,.015),0);o.parent=e;x=d
        bk(-a+.05,a-.05,-a+.05,-a+.17,z-.14,z-.02,wd,R).parent=e
        for i in range(n*2):
            u=(i+.5)/n/2;q=a*(1-u);o=box(-.11,.11,-.17,.17,-.03,.03,sl,.008);o.location=(-q,-q,z+h*u+.07);o.rotation_euler=(math.atan2(h,a*1.414)+R.uniform(-.03,.03),0,-math.pi/4);o.parent=e
# plinth, steps
for i,(w,z) in enumerate(((2.5,.0),(2.15,.22),(1.85,.44))):
    if flat:box(-w,w,-w,w,z,z+.22,st)
    else:
        course(-w,w,-w,-w+.5,z,z+.22,st,R,(.35,.8));box(-w+.02,w-.02,-w+.3,w,z,z+.215,st)
for i in range(3):bk(-.75,.75,-3.05+.28*i,-2.4+.28*i,0,.15*(i+1),st,R)
z=tower(.66,9,W);roof(z+.05,W,.62,.75);z2=tower(z+.5,5,1.15);bk(-1.5,1.5,-1.5,1.5,z2,z2+.1,wd,R);roof(z2+.12,1.15,1.25,.85);lathe([(0,0),(.10,.02),(.16,.12),(.07,.22),(.11,.30),(.02,.46),(0,.6)],32,br,(0,0,z2+1.35))
# door, glowing inside
F=-W-.13
for x in(-.62,.62):bk(x-.09,x+.09,F-.10,F+.12,.66,2.2,wd,R)
bk(-.84,.84,F-.15,F+.12,2.2,2.40,wd,R);bk(-.6,.6,F-.12,F+.1,.60,.70,wd,R);box(-.54,.54,F-.004,F,.68,2.2,mat('in',(.5,.2,.06),.9,emis=(1,.40,.10),es=.5 if flat else .10))
if not flat:
    lathe([(0,0),(.15,0),(.16,.02),(.06,.06),(.03,.12),(.045,.3),(.025,.34),(.025,.62),(.05,.66),(.13,.70),(.14,.74),(.03,.72),(.02,.9),(0,.98)],40,br,(0,F-.22,.70));[practical((.12*math.cos(a),F-.22+.12*math.sin(a),1.47),5,(1,.45,.12),.016,18) for a in(-2.6,-1.57,-.5)]
for sg in(-1,1):
    e=bpy.data.objects.new('leaf',None);bpy.context.scene.collection.objects.link(e);e.location=(sg*.53,F-.08,0);e.rotation_euler[2]=-sg*1.05
    for k in range(3):o=bk(-sg*(.16*k+.16) if sg>0 else .16*k,-.16*k if sg>0 else .16*k+.16,-.025,.025,.70,2.18,wd,R);o.parent=e
    for h in(.95,1.9):o=bk(min(0,-sg*.48),max(0,-sg*.48),-.045,-.025,h,h+.09,br if not flat else wd,R,bev=.006);o.parent=e
def bell(x,y,z):lathe([(0,.16),(.03,.16),(.045,.13),(.06,.06),(.095,.0),(.085,.0),(.05,.05),(0,.12)],32,br,(x,y,z));box(x-.006,x+.006,y-.006,y+.006,z+.16,z+.5,wd)
bell(0,-W-.62,2.48)
# ground, low wall, far hills
if flat:box(-14,14,-14,20,-.1,0,gr)
else:mesh('g',[(-14,-14,0),(14,-14,0),(14,20,0),(-14,20,0)],[(0,1,2,3)],gr)
for x0,x1 in((-6.5,-3.0),(3.0,6.5)):
    for k in range(3):(course(x0,x1,1.6,2.0,.24*k,.24*k+.24,st,R) if not flat else box(x0,x1,1.6,2.0,.24*k,.24*k+.24,st))
hm=mat('hill',(.03,.05,.045),.95)
for j,(d,h,sd) in enumerate(((16,5,1),(30,11,2),(60,24,3))):grid(150,12,160,8,lambda X,Y,h=h,sd=sd:h*(.55+.8*noise(X+80,Y*0+9,.045,5,sd))*np.clip(1-np.abs(Y)/6.5,0,1)**.6,hm,(0,d,-.3))
if flat:world(None,.5,col=(.25,.30,.42));light('SUN',(0,0,9),1.2,(1,1,1),.01,to=(1,2,0))
else:
    night('moonless_golf',.34,(.40,.60,1.),40);light('AREA',(-7,-7,8),900,COOL,5,to=(0,0,2))
    for x in(-1.28,1.28):
        box(x-.008,x+.008,-W-.62,-W-.60,2.02,2.45,wd);practical((x,-W-.61,1.94),46,WARM,.04,14)
        for k in range(4):a=k*math.pi/2+.78;box(x+.075*math.cos(a)-.006,x+.075*math.cos(a)+.006,-W-.61+.075*math.sin(a)-.006,-W-.61+.075*math.sin(a)+.006,1.84,2.06,br)
        lathe([(0,.10),(.06,.07),(.115,0),(.115,-.01),(0,-.01)],6,br,(x,-W-.61,2.06))
    light('POINT',(0,-W-.75,1.75),9,WARM,.15);practical((0,0,z+.25),30)
    for x,y in((-.95,-2.28),(.95,-2.28),(-.98,-2.72),(.98,-2.72)):
        h=.44 if y>-2.5 else .22;lathe([(0,0),(.06,0),(.085,.03),(.08,.035),(.05,.02),(0,.015)],24,br,(x,y,h));practical((x,y,h+.06),3.2,(1,.42,.10),.016,16)
    practical((-4.6,1.8,.95),16,TUNG);practical((4.9,1.8,.95),16,TUNG);steam(-1.55,-2.75,.46,.6,2.6,9,2);lathe([(0,0),(.10,0),(.12,.05),(.10,.12),(.07,.12),(0,.06)],24,br,(-1.55,-2.75,.44));mist(-9,9,-6,26,-.2,3.2,.012)
cam((1.7,-12.6,1.25),(.0,0,2.75),41,dof=11,f=2.0)
im,zz=shoot('/tmp/cine.exr',int(os.environ.get('SPP','40')));np.savez_compressed(out+'.npz',im=im.astype(np.float16),z=zz.astype(np.float32))
if flat:f=(np.clip(im,0,1)**(1/2.2)*255).astype(np.uint8)
else:f=finish(rain(im,zz,1.3,fov=41),1.3)
cv2.imwrite(out,f[...,::-1],[1,93])

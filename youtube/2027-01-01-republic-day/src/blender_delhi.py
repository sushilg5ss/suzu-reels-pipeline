from lib2 import *
import sys,os;sys.path.insert(0,'/home/claude/rday')
import dmap as D
def texmat(img,rough=.95,emis=None):
    m=bpy.data.materials.new('tx');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=.15
    g=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(-D.X0/(D.X1-D.X0),-D.Y0/(D.Y1-D.Y0),0);mp.inputs['Scale'].default_value=(1/(D.X1-D.X0),1/(D.Y1-D.Y0),1);t.links.new(g.outputs['Position'],mp.inputs[0])
    n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(img);n.extension='EXTEND';t.links.new(mp.outputs[0],n.inputs[0]);t.links.new(n.outputs[0],p.inputs['Base Color'])
    if emis:
        e=t.nodes.new('ShaderNodeTexImage');e.image=bpy.data.images.load(emis);e.extension='EXTEND';t.links.new(mp.outputs[0],e.inputs[0]);x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(0,0,0,1);x.inputs[7].default_value=(1,.55,.20,1);t.links.new(e.outputs[0],x.inputs[0]);t.links.new(x.outputs[2],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=0;m['es']=1
    return m
def prism(L,m,name):
    """many extruded polygons in one mesh: L = [(ring xy, z0, z1)]"""
    v=[];f=[]
    for g,z0,z1 in L:
        g=[q for i,q in enumerate(g) if i==0 or abs(q[0]-g[i-1][0])+abs(q[1]-g[i-1][1])>1e-4]
        if len(g)<3:continue
        a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(g,g[1:]+g[:1]))
        if a<0:g=g[::-1]
        b=len(v);n=len(g);v+=[(x,y,z0) for x,y in g]+[(x,y,z1) for x,y in g];f+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)];f.append(tuple(range(b+n,b+2*n)))
    return mesh(name,v,f,m)
def dome(x,y,z,r,h,m,drum=.0,md=None):
    pr=[(r,0),(r,drum)]+[(r*math.cos(a),drum+h*math.sin(a)) for a in np.linspace(0,math.pi/2,16)[1:-1]]+[(.06*r,drum+h),(.05*r,drum+h*1.15),(0,drum+h*1.25)];return lathe(pr,40,m,(x,y,z))
def rot(o,a):o.rotation_euler[2]=a;return o
def build(s):
    night=os.environ.get('NIGHT')
    AX=math.atan2(D.KP[2][1]-D.KP[1][1],D.KP[2][0]-D.KP[1][0])
    gm=texmat('/home/claude/rday/r/ground.png',emis='/home/claude/rday/r/emi.png');mesh('ground',[(D.X0,D.Y0,0),(D.X1,D.Y0,0),(D.X1,D.Y1,0),(D.X0,D.Y1,0)],[(0,1,2,3)],gm);mesh('far',[(-600,-600,-.03),(600,-600,-.03),(600,600,-.03),(-600,600,-.03)],[(0,1,2,3)],mat('far',(.11,.145,.07),.95))
    cols=[(.62,.56,.47),(.52,.49,.45),(.66,.60,.50),(.55,.42,.33),(.48,.47,.46)];ms=[mat(f'b{i}',c,.85) for i,c in enumerate(cols)]
    cream=mat('cream',(.74,.58,.40),.8);red=mat('red',(.50,.17,.10),.85);sand=mat('sand',(.68,.46,.30),.8);cop=mat('cop',(.16,.13,.11),.45,.5);white=mat('wh',(.80,.78,.72),.6);green=mat('gr',(.14,.30,.07),.95)
    _st=next(e for e in D.E if 'Dhyan Chand' in str(e.get('tags')) and e.get('tags',{}).get('leisure')=='stadium');SX,SY=np.mean(D.geom(_st)[:-1],0)
    r=np.random.default_rng(2);B=[[] for _ in ms];sp={'North Block':[],'South Block':[],'Old Parliament House':[],'New Parliament House':[]}
    for g,t,n in D.blds():
        xs=[p[0] for p in g];ys=[p[1] for p in g];a=abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(g,g[1:]+g[:1])))/2;cx,cy=sum(xs)/len(g),sum(ys)/len(g)
        if n in sp:sp[n].append(g);continue
        if (abs(cx-SX)<2.0 and abs(cy-SY)<1.7) or n in('Lahori Gate',) or (abs(cx+29.3)<1.9 and abs(cy-1.5)<1.9):continue
        try:h=float(str(t.get('height','')).split()[0])/100
        except Exception:
            try:h=float(t['building:levels'])*.034
            except Exception:h=(.075+.05*r.random()) if a<.02 else .10+.09*r.random()
        k=int(r.integers(5));B[3 if (cy>35 and r.random()<.35) else k].append((g,0,min(h,1.6)*1.15*(1+.03*r.random())))
    import cv2
    oc=np.zeros((D.N//4,D.N//4),np.uint8)
    for e in D.E:
        g=D.geom(e)
        if len(g)>1:
            q=(np.array([D.px(*p) for p in g])/4).astype(np.int32);h_=e.get('tags',{}).get('highway')
            if h_ in D.W_:cv2.polylines(oc,[q],False,255,max(2,int(D.W_[h_]*D.S/4)+1))
            elif 'building' in e.get('tags',{}) or 'leisure' in e.get('tags',{}) or 'natural' in e.get('tags',{}):cv2.fillPoly(oc,[q],255)
    for i in range(60000):
        x,y=r.uniform(-22,9.5),r.uniform(26,58)
        if y<26+abs(x+6)*.35 or (x>7.2 and y>42):continue
        a,b=r.uniform(.05,.11),r.uniform(.06,.15);p,q=D.px(x,y);p,q=int(p/4),int(q/4);k=int(.5*max(a,b)*D.S/4)+1
        if oc[max(0,q-k):q+k+1,max(0,p-k):p+k+1].any():continue
        oc[max(0,q-k):q+k+1,max(0,p-k):p+k+1]=255;B[int(r.choice([0,1,2,3,3,4]))].append(([(x-a/2,y-b/2),(x+a/2,y-b/2),(x+a/2,y+b/2),(x-a/2,y+b/2)],0,r.uniform(.08,.17)))
    for m,L in zip(ms,B):prism(L,m,'bl')
    bb={n:None for n in sp}
    for e in D.E:
        n=e.get('tags',{}).get('name','')
        if n in bb and 'bounds' in e:q=e['bounds'];bb[n]=(*D.xy(q['minlon'],q['minlat']),*D.xy(q['maxlon'],q['maxlat']))
    for n in('North Block','South Block'):
        x0,y0,x1,y1=bb[n];cx,cy=(x0+x1)/2,(y0+y1)/2;h=.36;w=x1-x0;d=y1-y0
        box(x0,x1,cy-d*.16,cy+d*.16,0,h,sand)
        for u in(0,.27,.64,.90):
            a_=x0+u*w;box(a_,a_+w*.10,y0,y1,0,h*(.965 if u in(0,.9) else .93),sand)
        box(x0-.01,x1+.01,cy-d*.17,cy+d*.17,h*.84,h*.88,cream);dome(x1-w*.10,cy,h,.15,.19,cream,.17)
        for sx in(x0+.06,x1-.06):
            for sy in(y0+.06,y1-.06):dome(sx,sy,h,.045,.04,cream,.03)
    x0,y0,x1,y1=bb['Old Parliament House'];cx,cy=(x0+x1)/2,(y0+y1)/2;R=(x1-x0)/2;lathe([(R*.90,0),(R*.90,.33),(R*.62,.33),(R*.62,.1),(R*.55,.1),(R*.5,.3),(0,.3)],96,cream,(cx,cy,0));lathe([(R,.27),(R,.31),(R*.9,.31)],96,cream,(cx,cy,0));dome(cx,cy,.30,.2,.12,cream,.02)
    for i in range(108):a=2*math.pi*i/108;lathe([(.012,0),(.012,.27)],6,cream,(cx+R*.985*math.cos(a),cy+R*.985*math.sin(a),0))
    x0,y0,x1,y1=bb['New Parliament House'];w,d=x1-x0,y1-y0;prism([([(x0,y0+d*.1),(x0+w*.1,y0),(x1,y0+d*.42),(x1,y0+d*.58),(x0+w*.1,y1),(x0,y1-d*.1)],0,.38)],sand,'np');dome(x0+w*.34,y0+d*.5,.38,.16,.06,cream,.03)
    # Rashtrapati Bhavan
    bx,by=D.xy(77.1996,28.6143);S_=1.25
    for x0,x1,y0,y1,h,m in((-.9,.55,-.95,.95,.25,sand),(-.55,.35,-.62,.62,.32,cream),(.50,.62,-.45,.45,.30,cream),(-.30,.24,-.26,.26,.44,cream)):box(bx+x0*S_,bx+x1*S_,by+y0*S_,by+y1*S_,0,h*S_,m)
    for i in range(13):lathe([(.016,0),(.016,.22)],8,cream,(bx+.66*S_,by+(-.45+.075*i)*S_,.05))
    box(bx+.60*S_,bx+.70*S_,by-.48*S_,by+.48*S_,.27,.33,cream);dome(bx-.03,by,.44*S_,.24*S_,.27*S_,cop,.16)
    for sx in(-.45,.30):
        for sy in(-.5,.5):dome(bx+sx*S_,by+sy*S_,.32*S_,.06,.05,cream,.03)
    jx,jy=D.xy(77.2030,28.6142);lathe([(.03,0),(.02,.06),(.014,.50),(.03,.52),(0,.62)],16,cream,(jx,jy,0))
    # India Gate (x1.9 so it reads from the air)
    k=1.9;G=[]
    def bx_(x0,x1,y0,y1,z0,z1,m=sand,bv=0):o=box(x0*k,x1*k,y0*k,y1*k,z0*k,z1*k,m,bv);G.append(o)
    for sg in(-1,1):
        a,b=sorted((sg*.048,sg*.14));bx_(-.055,.055,a,b,0,.245);a,b=sorted((sg*.040,sg*.150));bx_(-.065,.065,a,b,0,.035);bx_(-.062,.062,a+.004,b,.135,.147)
    n=18;v=[];f=[]
    for xs in(-.055,.055):
        for i in range(n+1):a=math.pi*i/n;v.append((xs*k,-.048*math.cos(a)*k,(.185+.048*math.sin(a))*k));v.append((xs*k,-.048*math.cos(a)*k,.262*k))
    for i in range(n):
        for o in(0,2*(n+1)):q=[o+2*i,o+2*i+2,o+2*i+3,o+2*i+1];f.append(tuple(q))
        f.append((2*i,2*i+2,2*(n+1)+2*i+2,2*(n+1)+2*i))
    G.append(mesh('arch',v,f,sand))
    for z0,z1,e in((.245,.300,0),(.300,.312,.014),(.312,.372,-.004),(.372,.384,.012),(.384,.405,-.012),(.405,.420,-.028)):bx_(-.055-e,.055+e,-.14-e,.14+e,z0,z1)
    P=bpy.data.objects.new('ig',None);bpy.context.scene.collection.objects.link(P)
    for o in G:o.parent=P
    P.rotation_euler[2]=AX
    lathe([(.11,0),(.11,.02),(.07,.03),(.07,.05)],8,sand,(1.85,0,0));[lathe([(.008,.05),(.008,.20)],8,cream,(1.85+.05*math.cos(a),.05*math.sin(a),0)) for a in(.78,2.35,3.93,5.5)];dome(1.85,0,.20,.07,.05,cream,.03)
    # war memorial rings + obelisk
    for R in(.45,.62,.80):lathe([(R,0),(R,.03),(R+.02,.03),(R+.02,0)],72,red,(3.9,-.1,0))
    lathe([(.035,0),(.02,.16),(0,.18)],4,cream,(3.9,-.1,0))
    # National Stadium
    st=next(e for e in D.E if 'Dhyan Chand' in str(e.get('tags')) and e.get('tags',{}).get('leisure')=='stadium');g=D.geom(st)[:-1];cx,cy=np.mean(g,0);sx,sy=np.ptp(np.array(g),0)/2
    nn=72;v=[];f=[]
    for j,(q,z) in enumerate(((1.,0),(1.,.20),(.96,.21),(.66,.05),(.64,.05))):
        for i in range(nn):a=2*math.pi*i/nn;e=.5;c_,s_=math.cos(a),math.sin(a);v.append((cx+sx*.95*q*np.sign(c_)*abs(c_)**e*.92,cy+sy*.95*q*np.sign(s_)*abs(s_)**e*.92,z))
    for j in range(4):
        for i in range(nn):f.append((j*nn+i,j*nn+(i+1)%nn,(j+1)*nn+(i+1)%nn,(j+1)*nn+i))
    mesh('stad',v,f,sand);box(cx-sx*.55,cx+sx*.55,cy-sy*.55,cy+sy*.55,0,.03,mat('turf',(.03,.22,.34),.8));[lathe([(.012,0),(.012,.62),(.05,.63),(.05,.70),(0,.70)],8,white,(cx+a*sx*.95,cy+b*sy*.95,0)) for a in(-1,1) for b in(-1,1)]
    # Red Fort: gate and wall
    fx,fy=D.xy(77.23875,28.65586)
    for sg in(-1,1):lathe([(.20,0),(.20,.52),(.23,.54),(.23,.60),(.18,.60)],8,red,(fx,fy+sg*.30,0));dome(fx,fy+sg*.30,.72,.11,.09,white,.02);[lathe([(.012,.58),(.012,.73)],6,red,(fx+.11*math.cos(a),fy+sg*.30+.11*math.sin(a),0)) for a in np.linspace(0,6.28,8,endpoint=False)]
    box(fx-.12,fx+.14,fy-.22,fy+.22,0,.55,red);[dome(fx-.02,fy-.18+.06*i,.60,.026,.03,white,.02) for i in range(7)]
    W=[(fx+.1,fy-4.4),(fx+.1,fy-.4)],[(fx+.1,fy+.4),(fx+.25,fy+3.6),(fx+2.0,fy+5.0)],[(fx+.1,fy-4.4),(fx+2.2,fy-5.0),(fx+5.0,fy-2.6)]
    for L in W:
        for a,b in zip(L[:-1],L[1:]):
            d=np.subtract(b,a);l=np.hypot(*d);n_=np.array([-d[1],d[0]])/l*.05;prism([([tuple(a+n_),tuple(b+n_),tuple(b-n_),tuple(a-n_)],0,.34)],red,'wall')
            for i in range(int(l/.8)+1):q=np.add(a,d*min(1,i*.8/l));lathe([(.10,0),(.10,.38),(.11,.40),(0,.44)],10,red,(q[0],q[1],0))
    # trees
    T=np.load('/home/claude/rday/r/trees.npy');T=T[~((np.abs(T[:,0]-SX)<2.0)&(np.abs(T[:,1]-SY)<1.7))];t=(1+5**.5)/2;iv=np.array([(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)])/1.9;fi=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
    gs=[mat(f'g{i}',c,.95) for i,c in enumerate(((.045,.085,.022),(.065,.11,.028),(.095,.12,.035)))];pick=r.integers(0,3,len(T))
    for j in range(3):
        Q=T[pick==j];V=(iv[None]*r.uniform(.8,1.25,(len(Q),12,1)))*Q[:,2][:,None,None]*np.array([1,1,.95]);V[...,0]+=Q[:,0:1];V[...,1]+=Q[:,1:2];V[...,2]+=Q[:,2:3]*.95;F_=fi[None]+np.arange(len(Q))[:,None,None]*12;q=bpy.data.meshes.new('tr');v=V.reshape(-1,3).astype(np.float32);ff=F_.reshape(-1,3).astype(np.int32);q.vertices.add(len(v));q.vertices.foreach_set('co',v.ravel());q.loops.add(len(ff)*3);q.loops.foreach_set('vertex_index',ff.ravel());q.polygons.add(len(ff));q.polygons.foreach_set('loop_start',np.arange(0,len(ff)*3,3,dtype=np.int32));q.polygons.foreach_set('use_smooth',np.ones(len(ff),bool));q.update();o=bpy.data.objects.new('tr',q);bpy.context.scene.collection.objects.link(o);q.materials.append(gs[j])
    V_=dict(
     kp=[((-27+3.1*i,1.25-.05*i+.55*math.sin(i*.4),1.15+.10*i),(-12+2.2*i,.55-.09*i,.25),46) for i in range(8)],
     st=[((-6.5+2.2*i,-3.2-.55*i,3.3-.25*i),(1.0+1.35*i,-.1-.05*i,.1),42) for i in range(5)],
     hi=[((-14+1.2*i,-17+1.1*i,15.5-.5*i),(-12.5+.5*i,5.5,0),46) for i in range(4)],
     mt=[((-20+1.3*i,-5.6+.3*i,5.2-.3*i),(-16.5+.5*i,1.1,0),42) for i in range(4)],
     rt=[((-9+1.9*i,-10+5.4*i,7.0-.32*i),(1.5+.95*i,5.5+5.3*i,0),46) for i in range(9)],
     vc=[((-16.2-1.1*i,1.02+.03*i,.62-.04*i),(-29,1.52,.62),25) for i in range(4)])
    vw=os.environ.get('VW','kp');sun=(.9,-.55,.42)
    if night or vw=='vc':
        world(None,.9,col=(.010,.016,.045));ld=(0,0,0);gm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.18
        for m in(sand,cream):p=m.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(1,.56,.22,1)
        for x,y,z,e,c in((bx+2.4,by,.25,60,(1,.50,.20)),(bx+1.0,by-1.2,.2,30,(1,.5,.2)),(bx+1.0,by+1.2,.2,30,(1,.5,.2)),(bx+.2,by,1.3,40,(1,.7,.4))):light('POINT',(x,y,z),e,c,.15)
        for g in('North Block','South Block'):
            q=bb[g];cx,cy=(q[0]+q[2])/2,(q[1]+q[3])/2;sg=1 if cy>1 else -1
            for d in(-1.6,-.6,.4,1.4):light('POINT',(cx+d,cy-sg*.95,.10),9,(1,.52,.20),.08)
            light('POINT',(cx,cy,1.0),30,(1,.6,.28),.1)
    else:
        world('kloppenheim_06_puresky',.42,rot=40);light('SUN',(0,0,10),4.6,(1,.80,.56),.012,to=(-sun[0],-sun[1],10-sun[2]) if 0 else None).rotation_euler=(Vector((-sun[0],-sun[1],-sun[2]))).to_track_quat('-Z','Y').to_euler()
    return dict(cams=V_[vw],passes={'a':lambda:None},spp=16,ex=1.1,pk=[0,len(V_[vw])-1])

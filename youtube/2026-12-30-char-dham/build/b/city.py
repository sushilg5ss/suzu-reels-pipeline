from lib2 import *
def dome(r,m,loc,mk):
    p=[(r*.92,0),(r*.92,r*.22),(r*1.02,r*.26),(r*1.06,r*.5),(r*1.0,r*.78),(r*.80,r*1.08),(r*.5,r*1.32),(r*.22,r*1.46),(r*.10,r*1.55),(r*.16,r*1.64),(r*.05,r*1.75),(r*.02,r*2.1),(0,r*2.12)];return lathe(p,40,m,loc,'dome')
def tower(x,y,w,h,m,g,win,r):
    k=int(max(1,h/5.0));z=0
    for i in range(k):
        q=w*(1-.13*i);hh=h/k;box(x-q/2,x+q/2,y-q/2,y+q/2,z,z+hh,m,.12);box(x-q/2-.35,x+q/2+.35,y-q/2-.35,y+q/2+.35,z+hh-.35,z+hh,g,.08)
        n=max(2,int(q/1.5))
        for a in range(n):
            u=-q/2+(a+.5)*q/n
            for sx,sy in((0,-1),(1,0),(-1,0)):
                cx,cy=(x+u,y-q/2-.03) if sy else (x+sx*(q/2+.03),y+u);d=.32
                v=[(cx-d,cy,z+hh*.2),(cx+d,cy,z+hh*.2),(cx+d,cy,z+hh*.58),(cx,cy,z+hh*.72),(cx-d,cy,z+hh*.58)] if sy else [(cx,cy-d,z+hh*.2),(cx,cy+d,z+hh*.2),(cx,cy+d,z+hh*.58),(cx,cy,z+hh*.72),(cx,cy-d,z+hh*.58)]
                mesh('w',v,[(0,1,2,3,4)],win)
        z+=hh
    t=r.random();q=w*(1-.13*(k-1))
    if t<.55:dome(q*.46,g,(x,y,z),g)
    else:spire((x,y,z),q*.5,q*1.9,g,g)
def build(s):
    bg=world('belfast_sunset_puresky',.9,rot=200);st=pbr('old_sandstone_02',5,tint=(1.0,.80,.55));wh=pbr('marble_cliff_01',6,tint=(1.0,.93,.82));g=mat('gold',(.95,.58,.16),.26,1);win=mat('win',(.02,.01,.0),.3,0,(1,.55,.18),2.4);r=np.random.default_rng(11)
    # terraces
    for i,(a,h) in enumerate(((46,1.2),(37,3.2),(27,6),(16,9.5))):box(-a*1.25,a*1.25,-a*.62+10,a*.62+10,-8,h,wh if i%2 else st,.4)
    for k in range(14):box(-7,7,-18.6-k*.75,-18.6-k*.75+.8,-9,1.2-k*.35,wh,.05)
    P=[]
    for ring,(a,h,n,w0) in enumerate(((42,1.2,26,4.6),(33,3.2,20,5.0),(23,6,12,5.6),(11,9.5,5,6.4))):
        for i in range(n):
            t=2*math.pi*(i+.3*ring)/n+r.uniform(-.05,.05);x=a*1.12*math.cos(t);y=10+a*.55*math.sin(t)
            if abs(x)<4 and y<10:continue
            tower(x,y,w0*r.uniform(.75,1.15),r.uniform(5,9)+ring*2.4,(st,wh)[int(r.integers(2))],g,win,r)
    spire((0,11,9.5),7.5,31,g,g);box(-6.5,6.5,4.5,17.5,9.5,12,wh,.2)
    for sx in(-1,1):spire((sx*12,13,9.5),4,17,g,g)
    k=light('SUN',(0,0,50),2.6,(1,.62,.30),.03,to=(26,22,34));bg.inputs[1].default_value=.42
    cams=[((-30+4.5*i,-96+3*i,9.5+.4*i),(0,8,15),34) for i in range(4)]
    return dict(cams=cams,passes={'a':lambda:None},ex=.8,full=[0,3])

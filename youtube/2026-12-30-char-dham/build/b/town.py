from lib2 import *
def build(s):
    bg=world('kloppenheim_02_puresky',.13,rot=20);st=pbr('old_sandstone_02',7,tint=(.75,.66,.58));wl=pbr('plastered_wall',5,tint=(.62,.55,.48));wl2=pbr('plastered_wall',5,tint=(.50,.55,.60));gd=pbr('brown_mud_leaves_01',9,tint=(.6,.55,.5));g=brass(.3);r=np.random.default_rng(21)
    grid(700,700,60,60,lambda X,Y:0*X,gd,(0,150,-.02))
    W=[mat(f'w{i}',(.01,.01,.01),.4,0,(1,.55+.12*(i%2),.20+.1*(i%2)),9) for i in range(5)]
    L=[[] for _ in range(5)];G=[[] for _ in range(5)]
    spire((0,60,2),12,62,st,g);box(-13,13,47,73,0,2.5,st,.2)
    for(y,w,h) in((40,17,17),(24,15,13),(11,14,10)):
        box(-w/2,w/2,y-w/2,y+w/2,0,h*.55,st,.2)
        for k in range(7):q=w/2*(1.08-k*.13);box(-q,q,y-q,y+q,h*.55+k*h*.075,h*.55+(k+.72)*h*.075,st,.1)
    for a in((-44,44,-10,-7.5),(-44,44,92,94.5),(-44,-41.5,-10,94),(41.5,44,-10,94)):box(*a,0,6.5,st,.3)
    # houses in rings, group = distance ring (far ring dies first)
    n=0
    for i in range(2600):
        x=r.uniform(-250,250);y=r.uniform(-150,330)
        gx=round(x/13)*13;gy=round(y/11)*11;x=gx+r.uniform(-1,1);y=gy+r.uniform(-.8,.8)
        if -52<x<52 and -20<y<104:continue
        if abs(x)<9 and y<0:continue
        if (gx,gy) in L[0]:continue
        L[0].append((gx,gy));w,d,h=r.uniform(7,10.5),r.uniform(6,8.5),r.choice([3.4,3.6,6.4,6.8,9.6],p=[.3,.25,.25,.12,.08]);box(x-w/2,x+w/2,y-d/2,y+d/2,0,h,wl if r.random()<.6 else wl2);D=math.hypot(x,y-45);k=int(np.clip((330-D)/62,0,4))
        if r.random()<.5:box(x-w*.3,x-w*.05,y-1.2,y+1.6,h,h+2.2,wl)
        for fl in range(int(h/3.1)):
            for q in range(3):
                if r.random()<.55:
                    a=x-w/2+w*(q+.5)/3;z=fl*3.1+1.0;v=[(a-.55,y-d/2-.04,z),(a+.55,y-d/2-.04,z),(a+.55,y-d/2-.04,z+1.4),(a-.55,y-d/2-.04,z+1.4)];G[k].append(mesh('w',v,[(0,1,2,3)],W[k]))
        if r.random()<.34:
            l=light('POINT',(x+r.uniform(-4,4),y-d/2-2.0,4.2),260,(1,.58,.25),.2);G[k].append(l)
    for k in range(9):G[4].append(light('POINT',(r.uniform(-34,34),r.uniform(-4,88),6),500,(1,.6,.25),.3))
    G[4]+=[light('SPOT',(sx*26,30,1),26000,(1,.72,.38),1,to=(0,60,34),spot=50) for sx in(-1,1)]+[light('SPOT',(0,-6,1),9000,(1,.7,.36),1,to=(0,40,14),spot=60)]
    tp=light('POINT',(0,60,66),900,(1,.75,.4),.4);mo=light('SUN',(0,0,99),.10,(.5,.65,1),.02,to=(80,60,60))
    A=[q for a in G for q in a]+[tp]
    def sel(k):
        def fn():
            on=set(G[k]) if 0<=k<5 else set()
            for q in A:q.hide_render=q not in on
            bg.inputs[1].default_value=.13 if k<0 else 0;mo.hide_render=k>=0
        return fn
    cams=[((-70+16*i,-190+9*i,74-2*i),(2,70,20),34) for i in range(4)]
    return dict(cams=cams,passes={'amb':sel(-1),**{f'g{k}':sel(k) for k in range(5)}},ex=1.5,spp=16,full=[0,3])

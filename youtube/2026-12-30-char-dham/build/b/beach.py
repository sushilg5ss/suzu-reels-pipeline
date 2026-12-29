from lib2 import *
def build(s):
    bg=world('belfast_sunset_puresky',.36,rot=175);sd=pbr('coast_sand_01',1.1,tint=(1.0,.88,.70),bump=1.6);wet=pbr('damp_beach_sand',1.0,tint=(1.0,.82,.58),bump=.9);r=np.random.default_rng(7)
    def f(X,Y):
        z=-.045*np.clip(Y+3.0,0,None)+.05*noise(X,Y,.8,6,5)*np.clip((2.5-Y)/3,.15,1)+.012*noise(X,Y,6,3,8);R=np.hypot(X,Y+4.6);return z+.10*np.exp(-(R/1.0)**2)-.05*np.exp(-((R-1.15)/.22)**2)
    grid(40,34,620,560,f,sd,(0,4.6,0))
    L=lingam((0,0,.06),1.05,wet,wet)
    F=fmats();
    def sp(r):
        a=r.uniform(0,6.28);d=r.uniform(.68,1.5);x,y=d*math.cos(a),d*math.sin(a)*.8;return x,y,.06-.03*d
    scatter(34,sp,F+(mat('wh',(.9,.87,.8),.7),),3,(.035,.06))
    garland([(.262*math.cos(a),.262*math.sin(a),.06+1.05*(.93-.28*max(0,-math.sin(a))**1.3)) for a in np.linspace(0,2*math.pi,40)[:-1]],F,.036,2)
    K=list(proto('sand_rocks_small_01').values())
    for i in range(10):a=r.uniform(-5,5);put(K[i%len(K)],(a if abs(a)>1.6 else a+3,r.uniform(-1.4,3),-.04),(0,0,r.uniform(0,6)),r.uniform(.4,1.1))
    su=light('SUN',(0,0,9),2.6,(1,.60,.30),.02,to=(-6,-9,7))
    cams=[((1.55-.42*k,-3.1+.10*k,.92-.05*k),(0,.15,.62),38) for k in range(5)]
    return dict(cams=cams,passes={'a':lambda:None},ex=.9,full=[0,2,4])

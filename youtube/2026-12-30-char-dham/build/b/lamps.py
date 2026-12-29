from lib2 import *
P=[(-1.05,0),(-.35,.03),(.35,-.02),(1.05,.02)]
def build(s):
    bg=world('kloppenheim_02_puresky',.10,rot=60);snow=pbr('snow_02',1.2,tint=(.85,.92,1.05));st=pbr('castle_wall_slates',1.6)
    for i in range(7):box(-3.6+i*1.05,-3.6+i*1.05+1.0,-.55,.55,-.42,0,st,.05)
    for i in range(6):box(-3.2+i*1.15,-3.2+i*1.15+1.1,-.85,.75,-.9,-.44,st,.05)
    def f(X,Y):
        z=.035+.05*noise(X,Y,1.7,5,3)-.10*np.clip((np.abs(Y)-.36)/.2,0,1)**2
        for a,b in P:z-=.05*np.exp(-((X-a)**2+(Y-b)**2)/.035)
        return z
    grid(7.4,1.12,260,60,f,snow);sc=.0011
    dem('ked',79.0669,30.775,15,2,(-1.0,15,-2.4),.00095,peakmat(sc),0,1.5)
    b=brass(.22);W=[]
    for a in P:lamp((a[0],a[1],.0),b);W.append(wicks((a[0],a[1],0)))
    G=[]
    for i,a in enumerate(P):
        G.append([light('POINT',(w[0],w[1],w[2]+.03),1.5,(1,.52,.18),.025) for w in W[i][::2]]+[light('POINT',(a[0],a[1],.85),2.2,(1,.55,.2),.05)])
    su=light('SUN',(0,0,5),1.3,(.45,.6,1),.02,to=(3.5,3,2))
    def only(i):
        def fn():
            for j,g in enumerate(G):
                for l in g:l.hide_render=(j!=i)
            bg.inputs[1].default_value=.10 if i<0 else 0;su.hide_render=i>=0
        return fn
    cams=[((-.42+.28*k,-3.35+.28*k,.62-.02*k),(-.04*(2-k),0,.44),32) for k in range(5)]
    return dict(cams=cams,passes={'amb':only(-1),**{f'l{i}':only(i) for i in range(4)}},ex=1.6,full=[0,2,4])

"""Python side of the terrain renderer: scenes, camera paths, projection."""
import json,math,os,subprocess,numpy as np
G="/home/claude/bhakra/geo"; RT={"P":{},"R":{}}
LOOK={ # sun az, el, sun rgb(bgr!), ambient, fog col+density, sky top, sky horizon  (all B,G,R)
 "day":  dict(sun=(118,29),sr=(.74,.86,.95),am=(.34,.255,.195),fg=(.52,.38,.27),fd=.75e-5,s0=(.40,.155,.045),s1=(.60,.44,.31),night=0),
 "gold": dict(sun=(262,17),sr=(.50,1.02,1.75),am=(.36,.24,.20),fg=(.36,.32,.40),fd=.9e-5,s0=(.34,.15,.075),s1=(.36,.46,.72),night=0),
 "dawn": dict(sun=(80,10),sr=(.48,.80,1.75),am=(.38,.22,.18),fg=(.40,.27,.34),fd=1.0e-5,s0=(.28,.115,.065),s1=(.40,.42,.74),night=0),
 "winter":dict(sun=(130,22),sr=(.78,.80,.86),am=(.40,.28,.21),fg=(.60,.47,.38),fd=.9e-5,s0=(.45,.20,.075),s1=(.66,.54,.45),night=0),
 "map":dict(sun=(312,38),sr=(1.02,1.12,1.30),am=(.62,.50,.42),fg=(.055,.026,.012),fd=1.1e-7,s0=(.022,.008,.0035),s1=(.050,.021,.010),night=2),
 "night":dict(sun=(150,38),sr=(.26,.17,.11),am=(.075,.040,.024),fg=(.060,.028,.014),fd=.8e-5,s0=(.022,.008,.0035),s1=(.085,.042,.022),night=1)}
class Scene:
    def __init__(s,geo,look="day",ex=1.25,snl=4900,sna=0.0,cloud=None,det=.55,water=-1e4,routes=(),pts=(),sun=None,fd=None):
        s.g=json.load(open(f"{G}/{geo}.json"));s.geo=geo;s.ex=ex;g=s.g;L=dict(LOOK[look]);s.h=np.memmap(f"{G}/{geo}_h.f32",np.float32,"r",shape=(g["hh"],g["hw"]))
        if sun:L["sun"]=sun
        if fd:L["fd"]=fd
        s.pts=[(*s.xy(p[0],p[1]),(s.alt(p[0],p[1])+(p[2] if len(p)>2 else 0))*ex) for p in pts]
        ca,cd=cloud or (0,0);os.makedirs("/tmp/sc",exist_ok=True);s.f=f"/tmp/sc/{os.getpid()}_{id(s)}.txt";R=[]
        for i,(name,col,p0,wd) in enumerate(routes):
            a=path(name) if isinstance(name,str) else np.array(name,float);xy=np.array([s.xy(*q) for q in a[:, :2]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(xy,axis=0).T))];keep=[0]
            for k in range(1,len(xy)):
                if d[k]-d[keep[-1]]>g["wm"]/g["hw"]*1.2: keep.append(k)
            if keep[-1]!=len(xy)-1: keep.append(len(xy)-1)
            t=(d/d[-1])[keep] if a.shape[1]<3 else a[keep,2];q=f"{s.f}.{i}";np.c_[xy[keep],t].astype(np.float32).tofile(q);R.append(f"{q} {col[0]} {col[1]} {col[2]} {p0} {wd}")
        f3=lambda c:" ".join(map(str,c))
        open(s.f,"w").write(f"{G}/{geo}_h.f32 {g['hw']} {g['hh']} {G}/{geo}_t.bgr {g['tw']} {g['th']} {g['wm']} {g['hm']} {ex} {L['sun'][0]} {L['sun'][1]} {f3(L['sr'])} {f3(L['am'])} {f3(L['fg'])} {L['fd']} {f3(L['s0'])} {f3(L['s1'])} {snl} {sna} {ca} {cd} {det} {L['night']} {water}\n{len(R)}\n"+"\n".join(R)+f"\n{len(s.pts)}\n"+"\n".join("%f %f %f"%p for p in s.pts)+"\n"+(f"{G}/{g['mask']} {g['lz']}\n" if g.get("mask") else ""))
    def xy(s,lon,lat):
        b=s.g["b"];m=lambda q:math.asinh(math.tan(math.radians(q)));return (lon-b[0])/(b[2]-b[0])*s.g["wm"],(m(b[3])-m(lat))/(m(b[3])-m(b[1]))*s.g["hm"]
    def alt(s,lon,lat,r=1):
        x,y=s.xy(lon,lat);return s.altm(x,y,r)
    def altm(s,x,y,r=1):
        i=int(min(max(x/s.g["wm"]*(s.g["hw"]-1),r),s.g["hw"]-1-r));j=int(min(max(y/s.g["hm"]*(s.g["hh"]-1),r),s.g["hh"]-1-r));return float(s.h[j-r:j+r+1,i-r:i+r+1].mean())
    def orbit(s,lon,lat,dist,hgt,az,up=0):
        """camera dist metres from the target, looking towards compass azimuth az, hgt metres above target ground"""
        x,y=s.xy(lon,lat);z=s.alt(lon,lat)*s.ex;a=math.radians(az);return (x-math.sin(a)*dist,y+math.cos(a)*dist,z+hgt,x,y,z+up)
    def proc(s,w,h): return subprocess.Popen([f"{G}/terra",s.f,str(w),str(h)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,bufsize=0)
    def safe(s,c,m=120):
        """keep the camera above ground"""
        c=list(c);g=max(s.altm(c[0]+dx,c[1]+dy,1) for dx in(-250,0,250) for dy in(-250,0,250))*s.ex+m;c[2]=max(c[2],g);return c
def path(k):
    if ">" in k and "|" not in k: return np.array(RT["R"][k],float)
    return np.concatenate([path(q) for q in k.split("|")])
def frame(p,cam,w,h,n):
    p.stdin.write((" ".join("%.6g"%v for v in cam)+"\n").encode());p.stdin.flush();need=w*h*3+12*n;b=bytearray()
    while len(b)<need:
        q=p.stdout.read(need-len(b))
        if not q: raise RuntimeError("terra died")
        b+=q
    return np.frombuffer(bytes(b[:w*h*3]),np.uint8).reshape(h,w,3).copy(),np.frombuffer(bytes(b[w*h*3:]),np.float32).reshape(n,3)

import sys,json,subprocess,numpy as np,wave
sys.path.insert(0,"/home/claude/kc");import music as M
from scipy.ndimage import uniform_filter1d
SR=48000;EP="/home/claude/kc/ep";A="/home/claude/rp/assets/sfx"
src=open("film.py").read().split('if __name__ == "__main__":')[0]
sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(src,"film.py","exec"),g);PART,SHOTS,T=g["PART"],g["SHOTS"],g["TOTAL"]
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64)
N=int((T+.5)*SR);V=np.zeros((N,2))
for i,p in enumerate(PART):
    y=load(f"{EP}/parts/{i+1}.mp3");m=y[:,0];r=np.abs(m)>.02;y*=.11/np.sqrt((m[r]**2).mean());j=int(p["voice"]*SR);V[j:j+len(y)]+=y[:N-j]
st=lambda c:next(s["t"] for s in SHOTS if s["ch"]==c-1)
sh=lambda k:SHOTS[k]["t"]
mood={1:"epic",2:"travel",4:"dream",5:"sacred",6:"travel",7:"epic",8:"dream",9:"travel",11:"dream",12:"travel",13:"dream",14:"travel",15:"tense",16:"travel",20:"epic"}
S=[(0 if c==1 else st(c),m) for c,m in mood.items()];S.sort();print(S)
mu=M.score(S,T)[:N]
e=np.sqrt(np.maximum(0,uniform_filter1d(V[:,0]**2,int(.12*SR))));e=np.clip(e/.035,0,1);e=uniform_filter1d(e,int(.35*SR));mu*= (1-.66*e)[:,None]*1.0
fo=np.minimum(1,np.maximum(0,(T-np.arange(N)/SR)/4));mu*=fo[:,None]
X=np.zeros((N,2));wh=load(f"{A}/whoosh.mp3");sw=load(f"{A}/swoosh.mp3");im=load(f"{A}/impact.mp3");wd=load(f"{A}/wind.mp3");nrm=lambda y:y/np.abs(y).max();wh,sw,im,wd=map(nrm,(wh,sw,im,wd))
def put(y,t,v):
    i=max(0,int(t*SR));y=y[:max(0,N-i)];X[i:i+len(y)]+=y*v
xf=int(.5*SR);w=wd.copy();w[:xf]*=np.linspace(0,1,xf)[:,None];w[-xf:]*=np.linspace(1,0,xf)[:,None]
rng=np.random.default_rng(3)
for k,s in enumerate(SHOTS):
    kind=s.get("kind","photo");L=s["end"]-s["t"]
    if kind=="fly":
        put(wh,s["t"]-.15,.13);n=int((L+.6)*SR);y=np.concatenate([w]*(n//(len(w)-1)+2))[:n].copy();f=int(.6*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None];put(y,s["t"]-.3,.05 if s["scene"]["geo"] in("val","jk") else .085)
        if s.get("day"):put(im,s["t"]+.1,.34);put(sw,s["t"]+.45,.16)
    elif kind in("list","table","stat","quote","cta","sleep"):put(sw,s["t"]-.05,.12)
    elif k and kind=="photo":put(sw,s["t"]-.05,.055)
    for it in ([] if kind=="hf" else s.get("items",[])+s.get("rows",[])):
        n=int(.09*SR);t=np.arange(n)/SR;put(np.repeat((np.sin(2*np.pi*(880*t+260*t*t))*np.exp(-t*48))[:,None],2,1),it["at"],.07)
    if s.get("anim",{}).get("quake"):
        n=int(L*SR);t=np.arange(n)/SR;y=M.lp(rng.normal(size=n),70);y/=np.abs(y).max();y*=np.interp(t/L,[0,.1,.6,.9,1],[0,1,.75,0,0]);put(np.repeat(y[:,None],2,1),s["t"],.42)
    if s.get("anim",{}).get("water"):
        n=int(L*SR);t=np.arange(n)/SR;y=M.lp(M.hp(rng.normal(size=n),160),1500);y/=np.abs(y).max();y*=(.55+.45*np.sin(2*np.pi*t/3.7))*np.interp(t/L,[0,.08,.4,.85,1],[0,1,1,.12,0]);put(np.repeat(y[:,None],2,1),s["t"],.22)
# ---- animated scenes: cuts, stamps, trains, horns, rain
def tone(fs,d,at=.02,rel=.1):
    n=int(d*SR);t=np.arange(n)/SR;y=sum(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t) for f in fs);y*=np.minimum(1,t/at)*np.minimum(1,(d-t)/rel);y=M.lp(y,3200);return np.repeat((y/np.abs(y).max())[:,None],2,1)
horn=np.concatenate([tone((392,494),.16),np.zeros((int(.07*SR),2)),tone((392,494),.30)]);toot=tone((523,659,784),.75,.06,.3)
def chug(d):
    n=int(d*SR);y=np.zeros(n);b=M.lp(M.hp(rng.normal(size=int(.1*SR)),200),1400)*np.exp(-np.arange(int(.1*SR))/SR*38);b/=np.abs(b).max()
    for i in range(int(d/.16)):
        j=int(i*.16*SR)
        if i%4<3 and j+len(b)<n:y[j:j+len(b)]+=b*(1 if i%4==0 else .6)
    return np.repeat((y*np.interp(np.arange(n)/n,[0,.1,.75,1],[0,1,.8,0]))[:,None],2,1)
def rain(d):n=int(d*SR);y=M.lp(M.hp(rng.normal(size=n),700),6500);y/=np.abs(y).max();return np.repeat((y*np.interp(np.arange(n)/n,[0,.08,.9,1],[0,1,1,0]))[:,None],2,1)
kick=lambda t:put(im,t,.30);W_=lambda t:put(wh,t-.32,.20);pp=lambda t:put(np.repeat((np.sin(2*np.pi*(520*np.arange(int(.12*SR))/SR+900*(np.arange(int(.12*SR))/SR)**2))*np.exp(-np.arange(int(.12*SR))/SR*30))[:,None],2,1),t,.10)
HS={"hook":[("K",0,.2),("W","snow",-.1),("W","road",-.1),("H","road",1.2),("K","stuck",0),("W","tulip",-.1),("P","month",0),("K","closed",0),("P","sign",0)],
"promise":[("P","a",.1),("P","b",0),("P","c",0),("P","d",0),("W","e",0),("P","f",0),("P","f",.6),("W","g",0),("K","m",.2)],
"flight":[("K",0,.2),("W",0,2.5),("S","del",0),("S","bom",0),("S","pnq",0),("P","morn",0)],
"train":[("T",0,.3),("G",0,.5,3.0),("K","no",.2),("P","jm",0),("G","t1",0,5.0),("P","t1",0),("P","t2",0),("P","t3",0),("K","h5",.1),("P","day",0)],
"gondola":[("K",0,.2),("W","r1",-.1),("P","r1b",0),("K","sum",.1),("W","r2",-.1),("P","d120",0),("P","upi",0),("W","r3",-.1),("K","r3",.6),("W","r4",-.1),("P","full",0),("P","half",0),("K","night",.1)],
"tulip":[("K",0,.2),("W","ques",0),("K","truth",.1),("P","guess",0),("S","y25",0),("S","y26",0),("P","ann",0),("W","how",0),("P","both",0)],
"months":[("K",0,.2),("W","jan",-.2),("P","cold",0),("W","mar",-.2),("W","may",-.2),("P","crowd",0),("W","jul",-.2),("R","jul",0,8.0),("P","rush",0),("W","sep",-.2),("W","oct",-.1),("W","nov",-.1),("W","dec",-.1)],
"now":[("K",0,.2),("P","date",0),("W","storm",0),("K","road",0),("K","fl",0),("P","open",0),("H","open",.5),("P","open2",0),("W","met",0),("P","night",0),("K","next",.1)],
"plans":[("K",0,.2),("S","d4",0),("S","d5",0),("S","d6",0),("P","old",0),("S","d9",0),("W","no",-.1),("K","no",.8)],
"food":[("K",0,.2),("W","waz",-.2),("P","r1",0),("P","r2",0),("P","r3",0),("W","veg",0),("P","v1",0),("P","v2",0),("P","v3",0)],
"compare":[("K",0,.2),("W","self",-.1),("P","hb",0),("P","ht",0),("P","car",0),("H","car",.4),("K","price",.2),("W","inc",-.1),("W","cond",-.1),("P","not",0),("W","peak",-.1),("K","peak",.6)],
"cost":[("K",0,.2),("P","pk",0),("P","ln",0),("P","ac",0),("K","s32",.1),("P","dl",0),("K","dls",.1),("P","pn",0),("K","pns",.1),("P","bm",0),("K","bms",.1),("P","bl",0),("K","bls",.1),("S","note",0)],
"mistakes":[("K",0,.2)]+[("W",f"m{i}",-.1) for i in range(1,6)]+[("P","ok1",0),("P","w3",0),("K","m5",.6),("P","fix",.3),("P","fix",1.7)]}
for s in SHOTS:
    if s.get("kind")=="tunnel":n=int((s["end"]-s["t"]+.4)*SR);y=M.lp(M.hp(rng.normal(size=n),60),700);y/=np.abs(y).max();y*=np.interp(np.arange(n)/n,[0,.08,.78,1],[0,1,.9,0]);put(np.repeat(y[:,None],2,1),s["t"],.22);W_(s["t"]+.2);W_(s["end"]-.4)
    if s.get("kind")!="hf":continue
    I={i["k"]:i["at"] for i in s["items"]}
    for ev in HS[s["id"]]:
        t=(s["t"] if ev[1]==0 else I[ev[1]])+ev[2];c=ev[0]
        if c=="K":kick(t)
        elif c=="W":W_(t)
        elif c=="S":put(sw,t,.17)
        elif c=="P":pp(t)
        elif c=="H":put(horn,t,.085)
        elif c=="T":put(toot,t,.085)
        elif c=="G":put(chug(ev[3]),t,.13)
        elif c=="R":put(rain(ev[3]),t,.075)
z=e>.5;db=lambda a:20*np.log10(np.sqrt((a[z]**2).mean())+1e-9);print("in speech: voice",db(V),"music",db(mu*.62),"fx",db(X));O=V+mu*.62+X;O/=max(1,np.abs(O).max()/.97);print("voice rms",np.sqrt((V**2).mean()),"music",np.sqrt((mu**2).mean())*.62,"fx",np.sqrt((X**2).mean()))
w_=wave.open("ep/mix.wav","wb");w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((O*32767).astype("<i2").tobytes());w_.close()

r=subprocess.run("ffmpeg -hide_banner -i ep/mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1",shell=True,capture_output=True,text=True).stdout;G=-14.3-float(r.split()[1])
subprocess.run(["ffmpeg","-v","error","-y","-i","ep/mix.wav","-af",f"volume={G}dB,aresample=192000,alimiter=limit=0.74:attack=3:release=60:level=0,aresample=48000","-t",str(T),"-c:a","aac","-b:a","192k","ep/audio.m4a"],check=True)
print(subprocess.run("ffmpeg -hide_banner -i ep/audio.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:' | tail -3",shell=True,capture_output=True,text=True).stdout)

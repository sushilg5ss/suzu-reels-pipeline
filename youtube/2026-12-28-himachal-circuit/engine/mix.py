import sys,json,subprocess,numpy as np,wave
sys.path.insert(0,"/home/claude/him");import music as M
from scipy.ndimage import uniform_filter1d
SR=48000;EP="/home/claude/him/ep";A="/home/claude/rp/assets/sfx"
src=open("film.py").read().split('if __name__ == "__main__":')[0]
sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(src,"film.py","exec"),g);PART,SHOTS,T=g["PART"],g["SHOTS"],g["TOTAL"]
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64)
N=int((T+.5)*SR);V=np.zeros((N,2))
for i,p in enumerate(PART):
    y=load(f"{EP}/parts/{i+1}.mp3");m=y[:,0];r=np.abs(m)>.02;y*=.11/np.sqrt((m[r]**2).mean());j=int(p["voice"]*SR);V[j:j+len(y)]+=y[:N-j]
st=lambda c:next(s["t"] for s in SHOTS if s["ch"]==c-1)
sh=lambda k:SHOTS[k]["t"]
mood={1:"epic",2:"travel",4:"dream",5:"travel",6:"epic",7:"travel",9:"dream",10:"epic",11:"tense",12:"travel",13:"sacred",14:"dream",15:"epic",16:"sacred",17:"travel",18:"dream",19:"travel",21:"tense",22:"epic"}
S=[(0 if c==1 else st(c),m) for c,m in mood.items()];S+=[(next(x["t"] for x in SHOTS if x["ch"]==15 and x.get("kind")=="table"),"travel")];S.sort();print(S)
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
        put(wh,s["t"]-.15,.13);n=int((L+.6)*SR);y=np.concatenate([w]*(n//(len(w)-1)+2))[:n].copy();f=int(.6*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None];put(y,s["t"]-.3,.05 if s["scene"]["geo"] in("wide","big") else .085)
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
HS={"hook":[("K","date",.22),("G",0,.2,2.2),("T",0,.4),("W","road",-.05),("H","road",1.5),("P","one",-.4),("W","sissu",-.05),("K","closed",0)],
"promise":[("P","a",.1),("P","b",0),("P","c",0),("P","d",0),("W","e",0),("P","f",0),("P","f",.62),("P","f",1.24),("W","g",0),("K","g",.4)],
"train":[("G",0,.1,3.4),("P","tue",0),("G","t2",0,4.0),("P","arr2",0),("W","taxi",0),("H","taxi",1.0)],
"toy":[("T",0,.2),("K","one",3.4),("W","two",-.1),("R","two",-.1,12.9),("G","two",0,3.2),("K","bridge",1.45),("K","stop",.78)],
"flight":[("K",0,.2),("W",0,2.5),("P","in",0),("P","out",0),("S","pune",.1),("P","land",.2),("S","blr",.1),("S","bom",.1),("S","ret",.3)],
"rules":[("K",0,.2),("W",0,2.55),("K","stop",.4),("H","stop",.7),("P","four",0),("W","chain",0),("K","chain",1.42),("W","daily",0),("W","spare",0)],
"sissu":[("W",0,0),("W","ask",-.1),("P","ask",.3)],"clock":[("W",0,0),("P","par",0),("P","seat",0),("P","go",.3),("H","go",1.0),("P","sum",0)],
"plans":[("K",0,.2),("W","d4",-.9),("S","d4",0),("S","d6",0),("P","first",0),("S","d5",1.0),("S","d9",0),("S","d10",0),("W","no",0),("H","no",.7),("K","no",2.92),("H","no",3.9)],
"months":[("K",0,.2),("W","jan",-.7),("P","cheap",0),("W","mar",0),("W","may",0),("W","jul",0),("R","jul",0,7.0),("W","oct",0),("W","dec",0),("P","peak",0)],
"compare":[("K",0,.2),("W","bus",-.8),("H","bus",.4),("P","ten",0),("W","car",-.1),("K","price",.25),("W","peak",0),("K","peak",.72),("P","two",.7)],
"cost":[("K",0,.2),("W","pk",-1.1),("P","pk",0),("P","ln",0),("P","ac",0),("K","s31",.8),("P","dl",0),("K","dls",.1),("P","pn",0),("K","pns",.1),("P","bl",0),("K","bl",1.5),("S","note",1.9)],
"mistakes":[("K",0,.2)]+[("W",f"m{i}",-.1) for i in range(1,6)]+[("K","m2",.2),("S","m3",1.2),("H","m3",2.2),("P","m4",4.8),("K","m5",2.92),("P","fix",.3),("P","fix",1.7),("P","fix",3.0)]}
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

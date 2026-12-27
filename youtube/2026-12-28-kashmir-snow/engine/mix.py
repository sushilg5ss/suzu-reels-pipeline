import sys,json,subprocess,numpy as np,wave
sys.path.insert(0,"/home/claude/ksh");import music as M
from scipy.ndimage import uniform_filter1d
SR=48000;EP="/home/claude/ksh/ep";A="/home/claude/rp/assets/sfx"
src=open("film.py").read().split('if __name__ == "__main__":')[0]
sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(src,"film.py","exec"),g);PART,SHOTS,T=g["PART"],g["SHOTS"],g["TOTAL"]
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64)
N=int((T+.5)*SR);V=np.zeros((N,2))
for i,p in enumerate(PART):
    y=load(f"{EP}/parts/{i+1}.mp3");m=y[:,0];r=np.abs(m)>.02;y*=.11/np.sqrt((m[r]**2).mean());j=int(p["voice"]*SR);V[j:j+len(y)]+=y[:N-j]
st=lambda c:next(s["t"] for s in SHOTS if s["ch"]==c-1)
sh=lambda k:SHOTS[k]["t"]
mood={1:"tense",2:"tense",3:"epic",4:"epic",5:"dream",6:"tense",7:"dream",8:"tense",9:"travel",10:"epic",11:"travel",13:"dream"}
S=[(0 if c==1 else st(c),m) for c,m in mood.items()];K=lambda i:next(x["t"] for x in SHOTS if x.get("id")==i)
S+=[(next(x["t"] for x in SHOTS if x["ch"]==5 and x.get("kind")=="quote"),"dream"),(K("co"),"tense")];S.sort();print(S)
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
        put(wh,s["t"]-.15,.13);n=int((L+.6)*SR);y=np.concatenate([w]*(n//(len(w)-1)+2))[:n].copy();f=int(.6*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None];put(y,s["t"]-.3,.05 if s["scene"]["geo"]=="jk" else .085)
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
def wind(d):n=int(d*SR);y=M.lp(M.hp(rng.normal(size=n),180),900);y/=np.abs(y).max();t=np.arange(n)/SR;y*=(.6+.4*np.sin(2*np.pi*t/2.9))*np.interp(t/d,[0,.12,.85,1],[0,1,1,0]);return np.repeat(y[:,None],2,1)
def rumble(d):n=int(d*SR);y=M.lp(rng.normal(size=n),85);y/=np.abs(y).max();return np.repeat((y*np.interp(np.arange(n)/n,[0,.15,.7,1],[0,1,.8,0]))[:,None],2,1)
def thunder():n=int(2.6*SR);t=np.arange(n)/SR;y=M.lp(rng.normal(size=n),240);y/=np.abs(y).max();return np.repeat((y*np.exp(-t*1.7)*np.minimum(1,t/.02))[:,None],2,1)
def beep():n=int(.16*SR);t=np.arange(n)/SR;return np.repeat((np.sin(2*np.pi*740*t)*np.minimum(1,t/.01)*np.minimum(1,(.16-t)/.03))[:,None],2,1)
HS={"bury":[("V",0,0,10.6),("K","power",.05),("P","diesel",.1),("B","people",-1.2),("B","people",-.76),("B","people",-.32),("K","people",0)],
"ques":[("K",0,.05),("W","b",0),("W","c",.1),("P","c",1.85),("P","c",2.45)],"src":[("S",0,.05)]+[("P","v",.55+.36*i) for i in range(6)]+[("K","d",.33)],
"d25":[("K",0,.2),("W","date",-.1),("K","warn",.1),("R","rain",0,4.6),("S","fl",.1),("P","fl",.95),("P","fl",1.2),("P","fl",1.44)],
"depth":[("K",0,.2),("W","man",-.2),("P","man",.9),("S","sri",.3),("V","mug",.2,3.2),("K","gone",.1),("V","zoj",.2,1.8),("V","son",.2,2.2),("K","son",1.7)],
"drift":[("K",0,.05),("P","soc",0),("P","soc",.7),("V","wind",-.1,3.2),("S","rul",0),("S","rul",1.2)],"gul":[("S",0,.1),("S","gov",.2),("K","v",.54)],
"storm":[("K",0,.2),("W","med",-.35),("V","med",2,4.5),("W","go",.2),("K","name",0),("W","three",0),("S","one",0),("S","two",0),("S","ara",0),("R","moist",0,2.6)],
"oro":[("V",0,0,4.2),("K","hit",.9),("S","up",0),("S","cold",0),("K","fall",.44),("R","fall",0,2.3)],
"rain":[("K",0,.2),("W","dec",-4.1),("R","dec",-4.1,7.8),("T","bolt",0),("K","warm",-.85),("W","warm",-.05),("S","snow",0),("R","melt",.2,3.0),("S","high",.2)],
"nino":[("W",0,.2),("K","big",.1),("W","shift",.3),("S","near",0)],
"aval":[("K",0,.2),("W","old",-.1),("S","old",.3),("K","new",.5),("S","weak",0),("P","weak",1.5),("P","ang",.2),("U","slide",0,3.0),("K","slide",.59)],
"co":[("K",0,.1),("V",0,.8,3.0),("S","gas",0),("S","trap",0),("P","s1",0),("W","s1",.7),("P","s2",0),("P","s3",0)],
"air":[("K",0,.2),("W","three",-.6),("K","three",.67),("K","three",1.57),("K","three",2.27),("K","t28",.67),("W","dir",-.1),("P","dir",2.0),("W","noon",.9),("P","msg",0)],
"train":[("K",0,.2),("H","rail",.1),("G","rail",.2,7.4),("P","two",0),("K","num",1.5)],
"do":[("K",0,.2),("W","a",-.45),("S","a",0),("P","cm",0),("S","b",0),("P","msg",0),("S","c",0)],"dont":[("K",0,.05),("K","a",.05),("K","b",.05),("K","c",.05),("K","d",.05)],
"num":[("K",0,.05),("P","g",0),("P","g",.16),("P","g",.32),("P","g",.48),("K","shot",.15)],
"cal":[("K",0,.2),("W","d29",-1.6),("P","d29",.1)]+[("P","j3",-.6+.22*i) for i in range(5)]+[("S","d30",0)],
"open":[("W","jan",0),("W","jan",1.6),("K","road",.1),("P","sky",0),("P","then",0)],"who":[("S",0,.1),("S","b",0),("P","c1",0),("P","c2",0),("P","c3",0),("S","c",0)],
"money":[("K",0,.2),("W","right",-1.35),("P","right",.7),("P","right",2.3),("K","no",.1),("W","mis",-.1),("K","mis",.2),("S","self",0),("K","self",1.6),("P","cut",1.1),("S","full",0),("W","wait",-.1),("P","wait",1.2),("P","wait",1.4),("S","hotel",0),("K","hotel",3.2)]}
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
        elif c=="T":put(thunder(),t,.45)
        elif c=="G":put(chug(ev[3]),t,.13)
        elif c=="R":put(rain(ev[3]),t,.075)
        elif c=="V":put(wind(ev[3]),t,.13)
        elif c=="U":put(rumble(ev[3]),t,.5)
        elif c=="B":put(beep(),t,.05)
z=e>.5;db=lambda a:20*np.log10(np.sqrt((a[z]**2).mean())+1e-9);print("in speech: voice",db(V),"music",db(mu*.62),"fx",db(X));O=V+mu*.62+X;O/=max(1,np.abs(O).max()/.97);print("voice rms",np.sqrt((V**2).mean()),"music",np.sqrt((mu**2).mean())*.62,"fx",np.sqrt((X**2).mean()))
w_=wave.open("ep/mix.wav","wb");w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((O*32767).astype("<i2").tobytes());w_.close()

r=subprocess.run("ffmpeg -hide_banner -i ep/mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1",shell=True,capture_output=True,text=True).stdout;G=-14.3-float(r.split()[1])
subprocess.run(["ffmpeg","-v","error","-y","-i","ep/mix.wav","-af",f"volume={G}dB,aresample=192000,alimiter=limit=0.74:attack=3:release=60:level=0,aresample=48000","-t",str(T),"-c:a","aac","-b:a","192k","ep/audio.m4a"],check=True)
print(subprocess.run("ffmpeg -hide_banner -i ep/audio.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:' | tail -3",shell=True,capture_output=True,text=True).stdout)

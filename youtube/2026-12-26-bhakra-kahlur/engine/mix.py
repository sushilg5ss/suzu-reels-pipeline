import sys,json,subprocess,numpy as np,wave
sys.path.insert(0,"/home/claude/bhakra");import music as M
from scipy.ndimage import uniform_filter1d
SR=48000;EP="/home/claude/bhakra/ep";A="/home/claude/rp/assets/sfx"
src=open("film.py").read().split('if __name__ == "__main__":')[0]
sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(src,"film.py","exec"),g);PART,SHOTS,T=g["PART"],g["SHOTS"],g["TOTAL"]
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).copy().copy()
N=int((T+.5)*SR);V=np.zeros((N,2),np.float32)
for i,p in enumerate(PART):
    y=load(f"{EP}/parts/{i+1}.mp3");m=y[:,0];r=np.abs(m)>.02;y*=.11/np.sqrt((m[r]**2).mean());j=int(p["voice"]*SR);V[j:j+len(y)]+=y[:N-j]
def cue(c,txt):   # start of the shot whose cue begins with txt in chapter c
    return next(s["t"] for s in SHOTS if s["ch"]==c-1 and s.get("cue","").startswith(txt) and s.get("kind")!="card")
def st(c): return next(s["t"] for s in SHOTS if s["ch"]==c-1)
S=[(0,"dark"),(cue(1,"एक बाँध,"),"chase"),(cue(1,"और एक"),"tense"),
 (st(2),"dream"),(cue(2,"इसी सितंबर"),"tense"),(cue(2,"मैं हूँ"),"travel"),(cue(2,"जानेंगे, बाँध"),"epic"),(cue(2,"और आख़िर"),"tense"),
 (st(3),"sacred"),(cue(3,"आगे चलकर"),"travel"),(st(4),"travel"),(cue(4,"शहर छोटा"),"dream"),(cue(4,"किसी को"),"tense"),
 (st(5),"tense"),(cue(5,"उधर दक्षिण"),"travel"),(st(6),"dream"),(cue(6,"1948 में"),"epic"),(cue(6,"और 12"),"tense"),(cue(6,"बिलासपुर कुछ"),"travel"),(cue(6,"पर 1"),"epic"),
 (st(7),"epic"),(cue(7,"मज़दूरों के बच्चे"),"dream"),(cue(7,"उसके बाद,"),"chase"),(st(8),"epic"),(cue(8,"पर बाँध"),"dark"),
 (st(9),"tense"),(cue(9,"21 अगस्त।"),"dark"),(cue(9,"पीछे पूरी"),"chase"),(cue(9,"उसी अख़बार"),"dark"),(st(10),"chase"),(cue(10,"बाँध बच"),"dream"),(cue(10,"और इस"),"tense"),
 (st(11),"sacred"),(st(12)-.4,"dark"),(cue(12,"लोग कितने"),"tense"),
 (st(13),"dream"),(cue(13,"नियम ये"),"tense"),(cue(13,"शहर वालों"),"dream"),(st(14),"travel"),(cue(14,"पहुँचे, तो"),"tense"),(cue(14,"एक लड़की,"),"dream"),(cue(14,"ज़मीन का"),"tense"),
 (st(15),"epic"),(cue(15,"पर जिसने"),"dream"),(st(16),"travel"),(cue(16,"पर उन"),"tense"),
 (st(17),"tense"),(cue(17,"जो बच्चे"),"dream"),(st(18),"sacred"),(cue(18,"हर साल,"),"dark"),
 (st(19),"tense"),(cue(19,"उनका अंतिम"),"dream"),(cue(19,"भाखड़ा पर"),"epic"),(cue(19,"उस शहर"),"sacred"),(st(20),"dream")]
mu=M.score(S,T)[:N]
e=np.sqrt(np.maximum(0,uniform_filter1d(V[:,0].astype(np.float64)**2,int(.12*SR))));e=np.clip(e/.035,0,1);e=uniform_filter1d(e,int(.35*SR)).astype(np.float32);mu*= (1-.80*e)[:,None]*1.0
fo=np.minimum(1,np.maximum(0,(T-np.arange(N)/SR)/4)).astype(np.float32);mu*=fo[:,None]
_b=st(12);tt=np.arange(N)/SR
quiet=np.interp(tt,[_b-3.6,_b-2.6,_b-.2,_b+1.4],[1,0,0,1]).astype(np.float32);del tt;mu*=quiet[:,None]
X=np.zeros((N,2),np.float32);wh=load(f"{A}/whoosh.mp3");sw=load(f"{A}/swoosh.mp3");im=load(f"{A}/impact.mp3");wd=load(f"{A}/wind.mp3");nrm=lambda y:y/np.abs(y).max();wh,sw,im,wd=map(nrm,(wh,sw,im,wd))
def put(y,t,v):
    i=max(0,int(t*SR));y=y[:max(0,N-i)];X[i:i+len(y)]+=y*v
xf=int(.5*SR);w=wd.copy();w[:xf]*=np.linspace(0,1,xf)[:,None];w[-xf:]*=np.linspace(1,0,xf)[:,None]
rng=np.random.default_rng(3)
for k,s in enumerate(SHOTS):
    kind=s.get("kind","photo");L=s["end"]-s["t"]
    if kind=="tour": put(wh,s["t"]-.15,.11)
    elif kind=="flames": s["fx"]=["fire"]
    elif kind in("under","spring"): bed_w=1
    if kind=="fly":
        put(wh,s["t"]-.15,.13);n=int((L+.6)*SR);y=np.concatenate([w]*(n//(len(w)-1)+2))[:n].copy();f=int(.6*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None];put(y,s["t"]-.3,.075)
        if s.get("day"):put(im,s["t"]+.1,.34);put(sw,s["t"]+.45,.16)
    elif kind in("cal","list","table","stat","quote","cta","sleep"):put(sw,s["t"]-.05,.12)
    elif k and kind=="photo":put(sw,s["t"]-.05,.055)
    for it in ([] if kind=="tour" else s.get("items",[]))+s.get("rows",[]):
        n=int(.09*SR);t=np.arange(n)/SR;put(np.repeat((np.sin(2*np.pi*(880*t+260*t*t))*np.exp(-t*48))[:,None],2,1),it["at"],.07)
    fx={(f if isinstance(f,str) else f[0]):(1 if isinstance(f,str) else f[1]) for f in s.get("fx",[])};n=int((L+.5)*SR);t=np.arange(n)/SR;ed=np.minimum(1,t/.35)*np.minimum(1,(t[-1]-t)/.4);lv=.55 if kind in("list","stat","quote") else 1
    bed=lambda y,g:put(np.stack([y,np.roll(y,977)],1)*ed[:,None]/np.abs(y).max(),s["t"]-.1,g*lv)
    if "rain" in fx: bed(M.lp(M.hp(rng.normal(size=n),500),6500),.085)
    if "storm" in fx: y=np.concatenate([w]*(n//(len(w)-1)+2))[:n].copy();put(y*ed[:,None],s["t"]-.1,.11*lv)
    elif "snow" in fx or "fogk" in s: y=np.concatenate([w]*(n//(len(w)-1)+2))[:n].copy();put(y*ed[:,None],s["t"]-.1,.05*lv)
    if "fire" in fx:
        y=np.zeros(n);k_=rng.integers(0,n-900,int(L*26))
        for i in k_: y[i:i+700]+=M.hp(rng.normal(size=700),1500)*np.exp(-np.arange(700)/90)*rng.random()**2
        bed(y,.10);bed(M.lp(rng.normal(size=n),240)*(.6+.4*np.sin(t*9)),.06)
    if "holy" in fx:
        y=sum(np.sin(2*np.pi*M.hz(q)*t+q)*(.5+.5*np.sin(t*(.7+.2*i)+i)) for i,q in enumerate((62,69,74,81)));bed(y,.030)
    for ft in s.get("flash",[]):
        q=int(3.4*SR);u=np.arange(q)/SR;y=M.lp(rng.normal(size=q),190)*np.exp(-u*1.15)*(1-np.exp(-u*18))*(1+.6*np.sin(u*13+k));y/=np.abs(y).max();c=M.hp(rng.normal(size=q),900)*np.exp(-u*22);put(np.stack([y+c/np.abs(c).max()*.18]*2,1),s["t"]+ft+.12,.36*lv)
def riser(t1,d=2.4,g=.16):
    n=int(d*SR);u=np.arange(n)/n;y=M.hp(rng.normal(size=n),700)*u**3+.5*np.sin(2*np.pi*np.cumsum(120+500*u**2)/SR)*u**2.5;put(np.repeat((y/np.abs(y).max())[:,None],2,1),t1-d,g)
def boom(t1,g=.44): 
    n=int(3.2*SR);u=np.arange(n)/SR;y=np.sin(2*np.pi*(38*u+16*(1-np.exp(-u*9))/9*2))*np.exp(-u*1.7);put(np.repeat(y[:,None],2,1),t1,g);put(im,t1,.30)
for c,q,o in((1,"एक बाँध,",1.6),(9,"पीछे पूरी",None),(9,"पानी बाँध",.3),(15,"",1.2)):
    t_=st(c) if q=="" else cue(c,q);sh=next(x for x in SHOTS if x["t"]==t_);o=o if o is not None else next((i["at"]-t_ for i in sh.get("items",[]) if i.get("k")=="burst"),2)
    riser(t_+o);boom(t_+o)
def noise(L,lo,hi): n=int(L*SR);return M.lp(M.hp(rng.normal(size=n),lo),hi)
def water(t0,L,g,lo=250,hi=2600,fi=.6,fo=.9):
    y=noise(L,lo,hi);n=len(y);u=np.arange(n)/SR;y*=(.72+.28*np.sin(u*2.1+np.sin(u*.7)*2))*np.minimum(1,u/fi)*np.minimum(1,(L-u)/fo);y/=np.abs(y).max();put(np.stack([y,np.roll(y,1301)],1),t0,g)
for s in SHOTS:
    L=s["end"]-s["t"];kd=s.get("kind")
    if kd=="rise": water(s["t"]-.1,L+.3,.13)
    if kd=="cut":
        b_=next((i["at"] for i in s.get("items",[]) if i.get("k") in("burst","crack")),None)
        if b_: water(b_,s["end"]-b_+.2,.26 if any(i.get("k")=="burst" for i in s["items"]) else .10,120,3200,.08,.5)
        elif s.get("state",0)>=1: water(s["t"],L+.2,.15,120,2600)
        else: water(s["t"],L+.2,.045,80,700)
        if s.get("rocks"):
            for i in range(5): put(im,s["t"]+.5+i*.45,.12)
    if kd=="date":
        for i in s.get("items",[]):
            if i.get("k")=="flip":
                for j in range(34): put(sw,i["at"]+3.0*(1-(1-j/34)**(1/2.2)),.05)
    if kd in("paper","table"):
        for i in s.get("items",[]):
            if i.get("k")=="stamp": hh=int(.35*SR);u=np.arange(hh)/SR;y=(np.sin(2*np.pi*70*u)+M.lp(rng.normal(size=hh),1500)*.8)*np.exp(-u*22);put(np.repeat((y/np.abs(y).max())[:,None],2,1),i["at"]+.14,.42)
    if s["ch"]==10 and kd=="fly": water(s["t"]-.2,L+.4,.10,200,1900)
water(st(12)-3.9,4.4,.20,160,1500,1.0,1.2)
for s in SHOTS:
    for o in s.get("over",[]):
        if o["kind"] in("warn","num"): boom(s["t"]+o.get("dt",0)+.15,.24)
        elif o["kind"]=="chip": put(sw,s["t"]+o.get("dt",0)+.1,.07)
def ping(t,n):   # a star lights up: soft temple bell, rising through the scale
    y=M.bell(62+12*(n%3>1)+[0,2,4,7,9][n%5],3.2);put(np.repeat(y[:,None],2,1)/np.abs(y).max(),t,.10)
def hit(t,v=.16):
    n=int(1.1*SR);u=np.arange(n)/SR;y=np.sin(2*np.pi*(52*u+3*(1-np.exp(-u*30))))*np.exp(-u*5);put(np.repeat(y[:,None],2,1),t,v);m=int(.5*SR);w_=np.arange(m)/m;z_=M.hp(rng.normal(size=m),1800)*w_**3;put(np.repeat((z_/np.abs(z_).max())[:,None],2,1),t-.5,.045)
for s in SHOTS:
    if s.get("kind")=="tour":
        if s.get("rain") and s["rain"][1]>0:
            for i in range(51): hit(s["t"]+s["rain"][0]+(s["rain"][1]-s["rain"][0])*(i/50)**.8,.07);(i%4==0) and ping(s["t"]+s["rain"][0]+(s["rain"][1]-s["rain"][0])*(i/50)**.8,i)
        for q in s["items"]:
            if q.get("n") and not s.get("re"): hit(q["at"]);ping(q["at"]+.05 if s.get("bond") else q["at"]+.72,q["n"])
    if s.get("kind")=="constel" and s.get("links",[0,0])[0]>0:
        for i in range(12): ping(s["t"]+s["links"][0]+(s["links"][1]-s["links"][0])*i/12,i)
    if s.get("kind")=="constel" and s.get("stars",[0,0])[0]>0:
        for i in range(0,51,3): ping(s["t"]+s["stars"][0]+(s["stars"][1]-s["stars"][0])*i/50,i)
for s in SHOTS:
    if s.get("kind")=="cal":
        for n_,it in enumerate(s.get("items",[])): ping(it["at"]+.12,n_);it.get("d") and tuple(it["d"]) in((3,6),(3,8),(4,14)) and boom(it["at"]+.15,.3)
    if s.get("kind")=="card": boom(s["t"]+.1,.4)
    if s.get("kind")=="stat" and s.get("color")=="red": boom(s["t"]+.2,.45)
X*=(1-.55*e)[:,None]
for s in SHOTS:
    a_,b_=int(s['t']*SR),int(s['end']*SR);r=lambda q:20*np.log10(np.sqrt((q[a_:b_]**2).mean())+1e-9);v_,x_,m_=r(V),r(X),r(mu*.62)
    if x_>v_-9 or m_>v_-7: print('loud bed',round(s['t']),s.get('cue'),round(v_,1),round(x_,1),round(m_,1))
z=e>.5;db=lambda a:20*np.log10(np.sqrt((a[z]**2).mean())+1e-9);print("in speech: voice",db(V),"music",db(mu*.62),"fx",db(X));O=V+mu*.62+X;O/=max(1,np.abs(O).max()/.97);print("voice rms",np.sqrt((V**2).mean()),"music",np.sqrt((mu**2).mean())*.62,"fx",np.sqrt((X**2).mean()))
w_=wave.open("ep/mix.wav","wb");w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((O*np.float32(32767)).astype("<i2").tobytes());w_.close()

r=subprocess.run("ffmpeg -hide_banner -i ep/mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1",shell=True,capture_output=True,text=True).stdout;G=-13.4-float(r.split()[1])
subprocess.run(["ffmpeg","-v","error","-y","-i","ep/mix.wav","-af",f"volume={G}dB,aresample=192000,alimiter=limit=0.66:attack=3:release=60:level=0,aresample=48000","-t",str(T),"-c:a","aac","-b:a","192k","ep/audio.m4a"],check=True)
print(subprocess.run("ffmpeg -hide_banner -i ep/audio.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:' | tail -3",shell=True,capture_output=True,text=True).stdout)

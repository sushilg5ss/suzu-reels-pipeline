import sys
ep_=sys.argv[1];only=[int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
sys.argv=["film_v.py",ep_,"none"];exec(compile(open("/home/claude/bhakra/reels/film_v.py").read(),"film_v.py","exec"))
import music as M
from scipy.ndimage import uniform_filter1d
SR=48000
def seg(k):
    out=f"{EP}/seg/{k:02d}.mp4";wr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-threads","1","-pix_fmt","yuv420p","-g","50",f"{EP}/seg/tmp{k:02d}.mp4"],stdin=subprocess.PIPE)
    for fr in render_frames(k): wr.stdin.write(fr.tobytes())
    wr.stdin.close();assert wr.wait()==0;os.replace(f"{EP}/seg/tmp{k:02d}.mp4",out);return k
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64)
def audio():
    T=TOTAL;n=int(T*SR);V=np.zeros((n,2));y=load(f"{EP}/parts/1.mp3");m=y[:,0];r=np.abs(m)>.02;y*=.11/np.sqrt((m[r]**2).mean());j=int(PART[0]["voice"]*SR);y=y[:n-j];V[j:j+len(y)]+=y
    mu=M.score([(u*T,x) for u,x in ep["mood"]],T)[:n];e=np.sqrt(np.maximum(0,uniform_filter1d(V[:,0]**2,int(.12*SR))));e=uniform_filter1d(np.clip(e/.035,0,1),int(.35*SR));mu=mu*(1-.60*e)[:,None]*.7
    mu*=np.minimum(1,np.maximum(0,(T-np.arange(len(mu))/SR)/1.0))[:,None];X=np.zeros((n,2));A_=f"{A}/sfx";nr=lambda q:q/np.abs(q).max();wh,sw,im,wd=[nr(load(f"{A_}/{q}.mp3")) for q in("whoosh","swoosh","impact","wind")]
    def put(q,t,g):
        i=max(0,int(t*SR));q=q[:max(0,n-i)];X[i:i+len(q)]+=q*g
    put(im,0,.36)
    for k,s in enumerate(SHOTS):
        L=s["end"]-s["t"];kd=s.get("kind","photo")
        if k: put(wh if kd=="fly" else sw,s["t"]-.08,.15 if kd=="fly" else .10)
        if (s.get("label") or {}).get("n"): put(im,s["t"]+.05,.16)
        if kd in("fly","rope"): q=np.concatenate([wd]*(int(L*SR)//len(wd)+1))[:int(L*SR)].copy();f=int(.3*SR);q[:f]*=np.linspace(0,1,f)[:,None];q[-f:]*=np.linspace(1,0,f)[:,None];put(q,s["t"],.08)
        if s.get("anim",{}).get("quake"): t=np.arange(int(L*SR))/SR;q=M.lp(np.random.default_rng(1).normal(size=len(t)),70);q/=np.abs(q).max();put(np.repeat((q*np.interp(t/L,[0,.1,.6,.9,1],[0,1,.75,0,0]))[:,None],2,1),s["t"],.45)
        if isinstance(s.get("anim",{}).get("water"),list) and s["scene"]["geo"]=="town": t=np.arange(int(L*SR))/SR;q=M.lp(M.hp(np.random.default_rng(1).normal(size=len(t)),160),1500);q/=np.abs(q).max();put(np.repeat((q*(.55+.45*np.sin(2*np.pi*t/3.7))*np.interp(t/L,[0,.08,.4,.85,1],[0,1,1,.8,0]))[:,None],2,1),s["t"],.22)
    rng=np.random.default_rng(3)
    for k,s in enumerate(SHOTS):
        L=s["end"]-s["t"];fx={(f if isinstance(f,str) else f[0]) for f in s.get("fx",[])};m_=int((L+.4)*SR);t=np.arange(m_)/SR;ed=np.minimum(1,t/.3)*np.minimum(1,(t[-1]-t)/.35);bed=lambda y,g:put(np.repeat((y*ed/np.abs(y).max())[:,None],2,1),s["t"]-.1,g)
        if "rain" in fx: bed(M.lp(M.hp(rng.normal(size=m_),500),6500),.075)
        if fx&{"storm","snow"}: q=np.concatenate([wd]*(m_//len(wd)+1))[:m_]*ed[:,None];put(q,s["t"]-.1,.09 if "storm" in fx else .045)
        if "fire" in fx:
            y=np.zeros(m_)
            for i in rng.integers(0,m_-900,int(L*26)): y[i:i+700]+=M.hp(rng.normal(size=700),1500)*np.exp(-np.arange(700)/90)*rng.random()**2
            bed(y,.09)
        for ft in s.get("flash",[]):
            q=int(3.0*SR);u=np.arange(q)/SR;y=M.lp(rng.normal(size=q),190)*np.exp(-u*1.15)*(1-np.exp(-u*18));put(np.repeat((y/np.abs(y).max())[:,None],2,1),s["t"]+ft+.1,.34)
        if s.get("boom"): put(im,s["t"]+.05,.42);q=int(2.6*SR);u=np.arange(q)/SR;put(np.repeat((np.sin(2*np.pi*(38*u+32*(1-np.exp(-u*9))/9))*np.exp(-u*1.7))[:,None],2,1),s["t"]+.05,.40)
    def water(t0,L,g,lo=250,hi=2600,fi=.3,fo=.4):
        m=int(L*SR);u=np.arange(m)/SR;y=M.lp(M.hp(rng.normal(size=m),lo),hi)*(.72+.28*np.sin(u*2.1+np.sin(u*.7)*2))*np.minimum(1,u/fi)*np.minimum(1,(L-u)/fo);y/=np.abs(y).max();put(np.stack([y,np.roll(y,1301)],1),t0,g)
    for k,s in enumerate(SHOTS):
        L=s["end"]-s["t"];kd=s.get("kind")
        if kd=="rise": water(s["t"],L,.13)
        if kd=="cut":
            b=next((i["at"] for i in s.get("items",[]) if i.get("k") in("burst","crack")),None);bu=any(i.get("k")=="burst" for i in s.get("items",[]))
            if b: water(b,s["end"]-b+.1,.28 if bu else .10,120,3200,.06,.3)
            elif s.get("state",0)>=1: water(s["t"],L+.1,.15,120,2600)
            else: water(s["t"],L,.045,80,700)
            if b and bu: put(im,b,.45);q=int(2.6*SR);u=np.arange(q)/SR;put(np.repeat((np.sin(2*np.pi*(38*u+32*(1-np.exp(-u*9))/9))*np.exp(-u*1.7))[:,None],2,1),b,.42)
            if s.get("rocks"):
                for i in range(6): put(im,s["t"]+.6+i*.45,.12)
    X*=(1-.5*e)[:,None];O=V+mu[:n]+X;O/=max(1,np.abs(O).max()/.97);import wave;w=wave.open(f"{EP}/mix.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((O*32767).astype("<i2").tobytes());w.close()
    I=lambda p:float(subprocess.run(f"ffmpeg -hide_banner -i {p} -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1",shell=True,capture_output=True,text=True).stdout.split()[1])
    G=-13.6-I(f"{EP}/mix.wav");subprocess.run(["ffmpeg","-v","error","-y","-i",f"{EP}/mix.wav","-af",f"volume={G}dB,aresample=192000,alimiter=limit=0.78:attack=3:release=60:level=0,aresample=48000","-c:a","aac","-b:a","192k",f"{EP}/audio.m4a"],check=True);return I(f"{EP}/audio.m4a")
if __name__=="__main__":
    os.makedirs(f"{EP}/seg",exist_ok=True);ks=only or range(len(SHOTS))
    with Pool(2) as p:
        for k in p.imap_unordered(seg,ks): print(k,end=" ",flush=True)
    print("LUFS",audio());cover(f"{EP}/cover.jpg")
    open(f"{EP}/list.txt","w").write("".join(f"file 'seg/{k:02d}.mp4'\n" for k in range(len(SHOTS))))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{EP}/list.txt","-i",f"{EP}/audio.m4a","-map","0:v","-map","1:a","-c","copy","-movflags","+faststart",f"{EP}/reel.mp4"],check=True);print("DONE",TOTAL,os.path.getsize(f"{EP}/reel.mp4")/1e6)

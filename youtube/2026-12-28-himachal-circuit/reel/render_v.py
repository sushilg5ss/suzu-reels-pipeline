import sys,os
os.chdir("/home/claude/him/tr");only=[int(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 and sys.argv[1]!="a" else None;aud=len(sys.argv)>1 and sys.argv[1]=="a"
sys.argv=["film_v.py","ep","none"];exec(compile(open("film_v.py").read(),"film_v.py","exec"))
sys.path.insert(0,"/home/claude/him");import music as M,wave
from scipy.ndimage import uniform_filter1d
SR=48000
def seg(k):
    out=f"{EP}/seg/{k:02d}.mp4"
    if os.path.isfile(out) and not only:return k
    wr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","fast","-crf","18","-threads","1","-pix_fmt","yuv420p","-g","50",f"{EP}/seg/tmp{k:02d}.mp4"],stdin=subprocess.PIPE);n=0
    for fr in render_frames(k): wr.stdin.write(fr.tobytes());n+=1
    wr.stdin.close();assert wr.wait()==0;assert n==round(SHOTS[k]["end"]*FPS)-round(SHOTS[k]["t"]*FPS),(k,n);os.replace(f"{EP}/seg/tmp{k:02d}.mp4",out);return k
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64)
def audio():
    T=TOTAL;n=int(T*SR);V=np.zeros((n,2));y=load("v.wav");y*=1.0;j=int(PART[0]["voice"]*SR);y=y[:n-j];V[j:j+len(y)]+=y
    mu=M.score([(u*T,x) for u,x in ep["mood"]],T)[:n];e=np.sqrt(np.maximum(0,uniform_filter1d(V[:,0]**2,int(.12*SR))));e=uniform_filter1d(np.clip(e/.035,0,1),int(.3*SR));mu=mu*(1-.60*e)[:,None]*.46
    mu*=np.minimum(1,np.maximum(0,(T-np.arange(len(mu))/SR)/1.0))[:,None];X=np.zeros((n,2));A_=f"{A}/sfx";nr=lambda q:q/np.abs(q).max();wh,sw,im,wd=[nr(load(f"{A_}/{q}.mp3")) for q in("whoosh","swoosh","impact","wind")]
    def put(q,t,g):
        i=max(0,int(t*SR));q=q[:max(0,n-i)];X[i:i+len(q)]+=q*g
    pop=lambda t:put(np.repeat((np.sin(2*np.pi*(520*np.arange(5760)/SR+900*(np.arange(5760)/SR)**2))*np.exp(-np.arange(5760)/SR*30))[:,None],2,1),t,.12)
    put(im,0,.38);rng=np.random.default_rng(1)
    for k,s in enumerate(SHOTS):
        L=s["end"]-s["t"];kd=s.get("kind","photo")
        if k: put(wh if kd in("fly","tunnel","yt") else sw,s["t"]-.1,.17 if kd in("fly","tunnel","yt") else .11)
        if (s.get("label") or {}).get("n"): put(im,s["t"]+.05,.20)
        if kd=="fly": q=np.concatenate([wd]*(int(L*SR)//len(wd)+1))[:int(L*SR)].copy();f=int(.3*SR);q[:f]*=np.linspace(0,1,f)[:,None];q[-f:]*=np.linspace(1,0,f)[:,None];put(q,s["t"],.08)
        if kd=="tunnel": m=int((L+.3)*SR);q=M.lp(M.hp(rng.normal(size=m),60),700);q/=np.abs(q).max();q*=np.interp(np.arange(m)/m,[0,.08,.78,1],[0,1,.9,0]);put(np.repeat(q[:,None],2,1),s["t"],.22);put(wh,s["end"]-.4,.2)
        if kd=="five":
            for j in range(5): put(im,s["t"]+.5+j*.22,.16)
        if kd=="plans":
            for j in range(4): pop(s["items"][0]["at"]-.1+j*.3)
        if kd in("cost","yt"):
            for q in s["items"]: pop(q["at"]);put(im,q["at"],.12)
        if kd=="cost":
            for j in range(int((s["end"]-s["items"][0]["at"])*8)): put(np.repeat((np.sin(2*np.pi*1500*np.arange(900)/SR)*np.exp(-np.arange(900)/SR*180))[:,None],2,1),s["items"][0]["at"]+j/8,.03)
    z=e>.5;db=lambda a:round(20*np.log10(np.sqrt((a[z]**2).mean())+1e-9),1);print("in speech voice/music/fx",db(V),db(mu),db(X))
    O=V+mu[:n]+X;O/=max(1,np.abs(O).max()/.97);w=wave.open(f"{EP}/mix.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((O*32767).astype("<i2").tobytes());w.close()
    I=lambda p:float(subprocess.run(f"ffmpeg -hide_banner -i {p} -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1",shell=True,capture_output=True,text=True).stdout.split()[1])
    g_=-13.6-I(f"{EP}/mix.wav");subprocess.run(["ffmpeg","-v","error","-y","-i",f"{EP}/mix.wav","-af",f"volume={g_}dB,aresample=192000,alimiter=limit=0.78:attack=3:release=60:level=0,aresample=48000","-c:a","aac","-b:a","192k",f"{EP}/audio.m4a"],check=True);return I(f"{EP}/audio.m4a")
if __name__=="__main__":
    if not aud:
        with Pool(2) as p:
            for k in p.imap_unordered(seg,only or range(len(SHOTS))): print(k,end=" ",flush=True)
    print("LUFS",audio())
    open(f"{EP}/list.txt","w").write("".join(f"file 'seg/{k:02d}.mp4'\n" for k in range(len(SHOTS))))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{EP}/list.txt","-i",f"{EP}/audio.m4a","-map","0:v","-map","1:a","-c","copy","-movflags","+faststart",f"{EP}/reel.mp4"],check=True);print("DONE",TOTAL,os.path.getsize(f"{EP}/reel.mp4")/1e6)

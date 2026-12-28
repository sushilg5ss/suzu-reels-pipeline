"""trailer voice: picks sentences of the finished film voice (word timings) and joins them -> tr/ep/parts/1.{mp3,json,txt}"""
import json,subprocess,re,numpy as np,wave,sys,os
SR=48000
L=[
(1,"सोनमर्ग","ढक जाए",.30),
(1,"ये हुआ क्यों","या रुकें",.34),
(4,"पर इस बार","उठा ली",.24),
(4,"फिर ये नमी","गिरा दिया",.40),
("now","","",.36),
(11,"तो 28 और","सोनमर्ग न हो",.40),
("cta","","",.0)]
n=lambda w:re.sub(r"[^\w]","",w.replace("़","")).lower()
def load(p):
    b=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(b,np.float32).astype(np.float64)
out=[];W=[];t=0
for i,(p,a,b,g) in enumerate(L):
    f=f"tr/ep/{p}" if isinstance(p,str) else f"ep/parts/{p}"
    if not os.path.isfile(f+".mp3"):print("no cta yet, seconds so far",round(t,1));break
    y=load(f+".mp3");w=json.load(open(f+".json"));w=w["words"] if isinstance(w,dict) else w;w=[x for x in w if x.get("type","word")=="word" and n(x["text"]) and "[" not in x["text"]]
    k=[n(x["text"]) for x in w]
    if a:
        qa=[n(x) for x in a.split()];qb=[n(x) for x in b.split()];i0=next(j for j in range(len(k)) if k[j:j+len(qa)]==qa);i1=next(j for j in range(i0,len(k)) if k[j:j+len(qb)]==qb)+len(qb)-1
    else:i0,i1=0,len(k)-1
    e=np.sqrt(np.convolve(y**2,np.ones(960)/960,"same"))
    # quietest point between neighbours
    def quiet(lo,hi):
        lo,hi=int(max(0,lo)*SR),int(min(len(y)/SR,hi)*SR);return (lo+int(np.argmin(e[lo:hi])))/SR if hi>lo+10 else lo/SR
    s0=quiet(w[i0-1]["end"]-.02 if i0 else 0,w[i0]["start"]+.01) if i0 else max(0,w[0]["start"]-.12);s0=max(s0,w[i0]["start"]-.14)
    s1=quiet(w[i1]["end"]-.02,w[i1+1]["start"]+.01) if i1+1<len(w) else len(y)/SR;s1=min(s1,w[i1]["end"]+.30)
    pk=lambda u:np.abs(y[int(u*SR):int(u*SR)+480]).max() if 0<=int(u*SR)<len(y)-480 else 0
    o0,o1=s0,s1
    if i0:
        g_=[w[i0]["start"]+.02-k*.01 for k in range(33)];q=[u for u in g_ if pk(u)<.012];s0=(q[0] if q else o0)
    if i1+1<len(w):
        g_=[w[i1]["end"]-.25+k*.01 for k in range(int((.25+w[i1+1]["start"]-w[i1]["end"])/.01)+1)];v=[pk(u) for u in g_];s1=g_[int(np.argmin(v))]+.01;s1=min(s1,w[i1]["end"]+.3)
    z=y[int(s0*SR):int(s1*SR)].copy();r=np.abs(z)>.02;z*=.11/np.sqrt((z[r]**2).mean());f_=int(.012*SR);z[:f_]*=np.linspace(0,1,f_);z[-f_:]*=np.linspace(1,0,f_)
    for x in w[i0:i1+1]:W.append({"text":x["text"],"type":"word","start":round(t+x["start"]-s0,3),"end":round(t+x["end"]-s0,3)})
    print(f"{t:6.2f} {len(z)/SR:5.2f}s part {p}:"," ".join(x["text"] for x in w[i0:i1+1]))
    D=int(o1*SR)-int(o0*SR);out.append((t+s0-o0,z));t+=D/SR+int(g*SR)/SR;print("   start moved",round(s0-o0,3),"end moved",round(s1-o1,3))
Y=np.zeros(int(t*SR)+SR//10)
for u,z in out:
    j=max(0,int(u*SR));Y[j:j+len(z)]+=z[:len(Y)-j]
Y=Y[:int(t*SR)];w_=wave.open("tr/v0.wav","wb");w_.setnchannels(1);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((np.clip(Y,-1,1)*32767).astype("<i2").tobytes());w_.close()
Q=1.05;subprocess.run(["ffmpeg","-v","error","-y","-i","tr/v0.wav","-af",f"atempo={Q}","tr/v.wav"],check=True);subprocess.run(["ffmpeg","-v","error","-y","-i","tr/v.wav","-b:a","192k","tr/ep/parts/1.mp3"],check=True)
for x in W:x["start"]=round(x["start"]/Q,3);x["end"]=round(x["end"]/Q,3)
json.dump({"words":W},open("tr/ep/parts/1.json","w"),ensure_ascii=False);open("tr/ep/parts/1.txt","w").write(" ".join(x["text"] for x in W));print("total",round(len(Y)/SR/Q,2))

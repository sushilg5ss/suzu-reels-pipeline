"""builds each reel's voice from the film's own voice: slices by word number, no new speech"""
import json,subprocess,os,numpy as np
SR=44100;K="/home/claude/kumbh/ep/parts/";S="/home/claude/shri/reels/vo/parts/4"
ld=lambda p:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"],stdout=subprocess.PIPE,check=True).stdout,np.float32).copy()
W=lambda p:[x for x in json.load(open(p))["words"] if x.get("type","word")=="word" and "[" not in x["text"]]
CTA=(S,96,103,.25)
R={1:[(K+"1",22,35,.18),(K+"1",52,62,.32),(K+"2",5,18,.25),(K+"2",19,32,.32),(K+"3",58,77,.32),(K+"4",61,74,.28),(K+"4",81,94,.30),(K+"4",95,106,.34),CTA],
   2:[(K+"14",4,7,.22),(K+"14",8,77,.35),(K+"15",0,33,.35),CTA]}
def build(n):
    out=[np.zeros(int(.10*SR),np.float32)];words=[];t=.10
    for p,a,b,gap in R[n]:
        w=W(p+".json");y=ld(p+".mp3");rms=np.sqrt((y[abs(y)>.02]**2).mean());y*=.11/rms
        lo=max(w[a]["start"]-.06,(w[a-1]["end"]+.01) if a else 0);hi=min(w[b]["end"]+.10,(w[b+1]["start"]-.01) if b+1<len(w) else len(y)/SR)
        z=y[int(lo*SR):int(hi*SR)].copy();f=int(.018*SR);z[:f]*=np.linspace(0,1,f);z[-f:]*=np.linspace(1,0,f)
        for x in w[a:b+1]: words.append({"text":x["text"],"type":"word","start":round(x["start"]-lo+t,3),"end":round(min(x["end"],hi)-lo+t,3)})
        out+=[z,np.zeros(int(gap*SR),np.float32)];t+=len(z)/SR+int(gap*SR)/SR
    d=f"/home/claude/kumbh/reels/r{n}/parts";os.makedirs(d,exist_ok=True);o=np.concatenate(out).astype(np.float32)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",d+"/1.mp3"],input=o.tobytes(),check=True)
    json.dump({"words":words},open(d+"/1.json","w"),ensure_ascii=False);open(d+"/1.txt","w").write(" ".join(x["text"] for x in words));print(n,round(t,1),"s\n"," ".join(x["text"] for x in words))
for n in R: build(n)

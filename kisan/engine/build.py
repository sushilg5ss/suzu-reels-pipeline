"""usage: python3 kisan/engine/build.py EP_DIR   -> writes EP_DIR/page.html from vo.mp3, words.json, scenes.js (and prints caption phrases)
words.json = {"words":[{"text","start","end"}...]} as ElevenLabs returns it (audio tags like [warm] are dropped)."""
import re,json,subprocess,sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));ep=sys.argv[1].rstrip('/')
svg=open(f"{H}/character.svg").read();b=svg.index('<path d="M540 950 C470');body,bk=svg[:b],svg[b:]
smile=re.search(r'<path d="M452 690[^>]*></path>',svg)[0]
css="".join("@font-face{font-family:B;font-weight:%d;src:url('file://%s/fonts/baloo-2-%s-%d-normal.woff2');unicode-range:%s}"%(w,H,n,w,u) for w in(600,700,800) for n,u in[("devanagari","U+0900-097F,U+200C-200D,U+20B9,U+25CC"),("latin","U+0000-00FF,U+2000-206F")])
raw=subprocess.run(["ffmpeg","-v","error","-i",f"{ep}/vo.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.float32);n=16000/30;dur=len(a)/16000
env=[float(np.sqrt((a[int(i*n):int((i+1)*n)]**2).mean())) if (i+1)*n<=len(a) else 0 for i in range(int(dur*30)+90)]
m=np.percentile(env,95);env=[round(min(1,e/m),2) for e in env]
W=[w for w in json.load(open(f"{ep}/words.json"))["words"] if not w["text"].startswith("[") and re.search(r"\w",w["text"])]
caps=[];cur=[]
def flush():
    global cur
    if cur:caps.append([cur[0]["start"],cur[-1]["end"]," ".join(x["text"] for x in cur).replace("…","").strip(" ,।")]);cur=[]
for w in W:
    if cur and len(" ".join(x["text"] for x in cur))+len(w["text"])>34:flush()
    cur.append(w)
    if re.search(r"[।!?…]$",w["text"]) or (w["text"].endswith(",") and len(" ".join(x["text"] for x in cur))>12):flush()
flush()
hide=json.load(open(f"{ep}/hide_captions.json")) if os.path.exists(f"{ep}/hide_captions.json") else []   # [[from,to],...] seconds with no caption
caps=[c for c in caps if not any(x<=c[0]<y for x,y in hide)]
for c in caps:print(f"{c[0]:6.2f} {c[1]:6.2f}  {c[2]}")
open(f"{ep}/page.html","w").write(f'<meta charset=utf-8><style>{css}*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#0E5A3A}}svg{{display:block;font-family:B}}</style><div id=r></div><script>const DUR={dur+1.1:.2f},BODY={json.dumps(body)},BOOK={json.dumps(bk)},SMILE={json.dumps(smile)},ENV={json.dumps(env)},CAPS={json.dumps(caps,ensure_ascii=False)};\n{open(H+"/lib.js").read()}\n{open(ep+"/scenes.js").read()}</script>')
print("voice",round(dur,2),"s -> reel",round(dur+1.1,2),"s")

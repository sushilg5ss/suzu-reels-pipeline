"""insert silence after a word: hold.py EP PART WORDINDEX(-based on text match "words ...") SECONDS ; keeps an untouched copy in parts/orig"""
import sys,json,os,shutil,subprocess
ep,n,phrase,sec=sys.argv[1],sys.argv[2],sys.argv[3].split(),float(sys.argv[4]);o=f"{ep}/parts/orig";os.makedirs(o,exist_ok=True)
for x in("mp3","json"):
    if not os.path.isfile(f"{o}/{n}.{x}"):shutil.copy(f"{ep}/parts/{n}.{x}",f"{o}/{n}.{x}")
d=json.load(open(f"{o}/{n}.json"));w=[q for q in d["words"] if q.get("type","word")=="word"];T=[q["text"] for q in w]
i=next(i for i in range(len(T)) if T[i:i+len(phrase)]==phrase)+len(phrase)-1;a=w[i]["end"];b=w[i+1]["start"];c=(a+b)/2;print("cut",a,b,"->",c)
for q in d["words"]:
    if q["start"]>=c-1e-6:q["start"]+=sec;q["end"]+=sec
json.dump(d,open(f"{ep}/parts/{n}.json","w"),ensure_ascii=False)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{o}/{n}.mp3","-filter_complex",f"[0]atrim=0:{c},afade=t=out:st={c-.06}:d=0.06[a];[0]atrim={c},asetpts=PTS-STARTPTS,afade=t=in:d=0.05[b];anullsrc=r=44100:cl=mono,atrim=0:{sec}[s];[a]aresample=44100,aformat=channel_layouts=mono[a1];[b]aresample=44100,aformat=channel_layouts=mono[b1];[a1][s][b1]concat=n=3:v=0:a=1","-c:a","libmp3lame","-b:a","192k",f"{ep}/parts/{n}.mp3"],check=True)

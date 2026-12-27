import sys
out,fr,ks=sys.argv[1],[float(x) for x in sys.argv[2].split(",")],sys.argv[3] if len(sys.argv)>3 else ""
import os;os.chdir("/home/claude/him/tr");sys.argv=["film_v.py","ep","none"];exec(compile(open("film_v.py").read(),"film_v.py","exec"))
print("match",PART[0]["match"],"total",TOTAL)
for k,s in enumerate(SHOTS):print(k,round(s["t"],2),round(s["end"]-s["t"],2),s.get("kind","photo"),s.get("cue"))
ks=[int(x) for x in ks.split(",")] if ks else range(len(SHOTS))
def one(k):
    s=SHOTS[k];return [cv2.resize(f,(360,640),interpolation=cv2.INTER_AREA) for f in render_frames(k,[s["t"]+(s["end"]-s["t"])*u for u in fr])]
if __name__=="__main__":
    with Pool(2) as p:R=[i for r in p.map(one,ks,chunksize=1) for i in r]
    c=7
    for j in range(0,len(R),14):
        q=R[j:j+14];q+=[np.zeros((640,360,3),np.uint8)]*((-len(q))%c);cv2.imwrite(f"{out}_{j//14}.jpg",np.vstack([np.hstack(q[i:i+c]) for i in range(0,len(q),c)]),[1,85])

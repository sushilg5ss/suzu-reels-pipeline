"""pv.py OUTPREFIX kind|all|k,k,k fracs"""
import sys
out,sel,fr=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(",")]
sys.argv=["film.py","ep","none"]
src=open("film.py").read().split('if __name__ == "__main__":')[0];exec(compile(src,"film.py","exec"))
ks=[k for k,s in enumerate(SHOTS) if sel=="all" or s.get("kind","photo")==sel] if not sel[0].isdigit() else [int(x) for x in sel.split(",")]
def one(k):
    s=SHOTS[k];o=[]
    try:
        for im in render_frames(k,[s["t"]+(s["end"]-s["t"])*f for f in fr]): im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA);cv2.putText(im,f"{k}",(6,352),0,.6,(0,255,255),2);o.append(im)
    except Exception as e: import traceback;traceback.print_exc();o=[np.zeros((360,640,3),np.uint8)]*len(fr)
    return o
if __name__=="__main__":
    with Pool(2) as p: R=p.map(one,ks,chunksize=1)
    T=[i for r in R for i in r];c=4;n=24
    for j in range(0,len(T),n):
        q=T[j:j+n];q+= [np.zeros((360,640,3),np.uint8)]*((-len(q))%c);cv2.imwrite(f"{out}_{j//n}.jpg",np.vstack([np.hstack(q[i:i+c]) for i in range(0,len(q),c)]),[1,85])
    print(len(T))

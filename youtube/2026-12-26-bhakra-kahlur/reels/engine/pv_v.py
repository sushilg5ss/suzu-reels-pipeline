import sys
ep_,out,us,ks=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(",")],sys.argv[4] if len(sys.argv)>4 else ""
sys.argv=["film_v.py",ep_,"none"];exec(compile(open("/home/claude/bhakra/reels/film_v.py").read(),"film_v.py","exec"))
print("match",PART[0]["match"],"total",TOTAL);T_=[]
for k,s in enumerate(SHOTS):
    print(k,round(s["t"],2),round(s["end"]-s["t"],2),s.get("kind","photo"),s.get("bg") or s.get("scene",{}).get("geo"))
if out!="-":
    sel=[int(x) for x in ks.split(",")] if ks else range(len(SHOTS))
    for k in sel:
        s=SHOTS[k]
        for fr in render_frames(k,[s["t"]+(s["end"]-s["t"])*u for u in us]): T_.append(cv2.resize(fr,(360,640),interpolation=cv2.INTER_AREA))
    n=6
    while len(T_)%n:T_.append(np.zeros((640,360,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T_[i:i+n]) for i in range(0,len(T_),n)]),[1,88])

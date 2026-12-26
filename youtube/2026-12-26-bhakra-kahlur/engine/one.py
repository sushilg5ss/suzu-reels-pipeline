import sys
ARGS_=[x.split(":") for x in sys.argv[2:]];OUT_=sys.argv[1]
sys.argv=["film.py","ep","none"];src=open("film.py").read().split('if __name__ == "__main__":')[0];exec(compile(src,"film.py","exec"))
IM_=[]
for k_,f_ in ARGS_:
    k_=int(k_);s_=SHOTS[k_]
    for im in render_frames(k_,[s_["t"]+(s_["end"]-s_["t"])*float(f_)]): IM_.append(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA))
while len(IM_)%2: IM_.append(IM_[-1]*0)
cv2.imwrite(OUT_,np.vstack([np.hstack(IM_[i:i+2]) for i in range(0,len(IM_),2)]),[1,85])

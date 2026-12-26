import sets,os,json,numpy as np,cv2,sys
G=sets.gorge();r=np.random.default_rng(5);off=r.uniform(-9,7,61);os.makedirs("/dev/shm/g",exist_ok=True);L=[330]+list(np.linspace(356,512,21))+[sets.CR]
for i,l in enumerate(L):
    h,t=sets.dam_state(G,l,off);n=f"g{i:02d}";h.astype(np.float32).tofile(f"/dev/shm/g/{n}_h.f32");t.tofile(f"/dev/shm/g/{n}_t.bgr");json.dump({"b":sets.GB,"hw":h.shape[1],"hh":h.shape[0],"tw":t.shape[1],"th":t.shape[0],"wm":G[8],"hm":G[9]},open(f"/dev/shm/g/{n}.json","w"))
    for e in(".json","_h.f32","_t.bgr"):
        p=f"geo/{n}{e}"
        if os.path.lexists(p):os.remove(p)
        os.symlink(f"/dev/shm/g/{n}{e}",p)
print(len(L))

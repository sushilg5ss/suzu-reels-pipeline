import sys,cv2,numpy as np
o=sys.argv[1];L=[cv2.imread(p) for p in sys.argv[2:]];w=640;L=[cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1]))) for i in L if i is not None];h=max(i.shape[0] for i in L);L=[np.pad(i,((0,h-i.shape[0]),(0,0),(0,0))) for i in L];n=3 if len(L)>4 else 2
while len(L)%n:L.append(np.zeros_like(L[0]))
cv2.imwrite(o,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))

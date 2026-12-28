import sys,cv2,numpy as np,subprocess,json,os
a,b=int(sys.argv[1]),int(sys.argv[2]);J=json.load(open("ep/shots.json"));T=[]
for k in range(a,b):
    p=f"ep/seg2/{k:03d}.mp4"
    if not os.path.isfile(p): continue
    L=J[k][1]-J[k][0];f=subprocess.run(["ffmpeg","-v","error","-ss",str(L*.7),"-i",p,"-frames:v","1","-vf","scale=480:270","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout
    im=np.frombuffer(f,np.uint8).reshape(270,480,3).copy();cv2.putText(im,str(k),(225,22),0,.7,(0,0,255),2);T.append(im)
while len(T)%4:T.append(np.zeros((270,480,3),np.uint8))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]),[1,88])

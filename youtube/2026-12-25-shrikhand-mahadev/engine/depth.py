"""MiDaS large depth maps: depth.py files... -> same folder NAME.d.png (8 bit, near = white), sharpened to the picture's edges"""
import sys,cv2,numpy as np,onnxruntime as ort,time,os
o=ort.SessionOptions();o.intra_op_num_threads=2;s=ort.InferenceSession("/tmp/midas.onnx",o,providers=["CPUExecutionProvider"]);i=s.get_inputs()[0];print(i.name,i.shape,flush=True)
for f in sys.argv[1:]:
    q=f[:-4]+".d.png"
    if os.path.isfile(q):continue
    t=time.time();im=cv2.imread(f);h,w=im.shape[:2];x=cv2.resize(im,(384,384),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255;x=(x-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32);d=s.run(None,{i.name:x.transpose(2,0,1)[None]})[0].squeeze();a,b=np.percentile(d,[.5,99.5]);d=np.clip((d-a)/(b-a),0,1).astype(np.float32);W,H=960,round(960*h/w);d=cv2.resize(d,(W,H),interpolation=cv2.INTER_CUBIC);g=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
    # joint upsample: guided filter with the picture
    G=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;r=(17,17);m=lambda z:cv2.boxFilter(z,-1,r);mg,md=m(G),m(d);va=m(G*G)-mg*mg;A=(m(G*d)-mg*md)/(va+2e-3);B=md-A*mg;d=np.clip(m(A)*G+m(B),0,1)
    d=cv2.dilate(d,np.ones((7,7)));d=cv2.GaussianBlur(d,(0,0),3.2);cv2.imwrite(q,(d*255).astype(np.uint8));print(q,round(time.time()-t,1),flush=True)

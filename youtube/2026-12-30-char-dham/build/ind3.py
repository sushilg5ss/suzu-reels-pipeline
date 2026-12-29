import json,math,numpy as np,cv2
from geo_tiles import mosaic
b=[56.0,2.0,108.0,46.0];d,k=mosaic('d',8,b);d=d.astype(np.float32);h=d[...,2]*256+d[...,1]+d[...,0]/256-32768;del d
m=math.cos(math.radians((5.5+37.2)/2))*40075016.686/360*(b[2]-b[0]);h=cv2.medianBlur(h,3);h.tofile('geo/ind_h.f32')
json.dump({"b":b,"hw":h.shape[1],"hh":h.shape[0],"tw":1,"th":1,"wm":m,"hm":m*h.shape[0]/h.shape[1]},open('geo/ind.json','w'));print(h.shape,k)

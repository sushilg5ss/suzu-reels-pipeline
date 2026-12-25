import numpy as np,cv2,ov
from PIL import Image
im=cv2.imread('ph/cover.png');h,w=im.shape[:2]
s=1080/w*1.10;M=np.float32([[s,0,-(w*s-1080)/2+10],[0,s,-(h*s-1920)+150]]);c=cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
g=np.ones((1920,1,1),np.float32);y=np.arange(1920);g[:,0,0]=np.where(y<760,.42+.58*np.clip((y-430)/330,0,1),1);c=(c*g).astype(np.uint8)
def put(t,sz,col,y,st=9,w='ExtraBold'):
    i=ov.text_img(t,sz,col,w,1040,st);ov.blend(c,i,0,y);return i.shape[0]
put('ताला बंद, चाबी जेब में…',84,ov.WHITE,175,8)
put('बुलेट फिर',190,(255,214,60,255),285,13)
put('गायब!',235,(255,74,48,255),500,15)
b=ov.band('राजस्थान की लोक-कथा · किरदार काल्पनिक · दृश्य AI से बने');ov.blend(c,b,0,1920-b.shape[0])
cv2.imwrite('thanedar-bullet-cover.jpg',c,[1,93]);cv2.imwrite('c.jpg',cv2.resize(c,(540,960),interpolation=cv2.INTER_AREA))

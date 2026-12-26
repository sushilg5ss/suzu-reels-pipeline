import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from gfx import F,SER,INT,tw
b=cv2.imread('th/push.png')[...,::-1]   # 1280x720
s=1.52;x0,y0=150,22;w,h=int(1280/s),int(720/s);c=cv2.resize(b[y0:y0+h,x0:x0+w],(1280,720),interpolation=cv2.INTER_LANCZOS4)
c=cv2.addWeighted(c,1.6,cv2.GaussianBlur(c,(0,0),2.2),-.6,0).astype(np.float32)/255
c=np.clip((c-.5)*1.12+.55,0,1);g=c.mean(2,keepdims=True);c=np.clip(g+(c-g)*1.22,0,1)
y=np.linspace(0,1,720)[:,None,None];k=np.clip((y-.50)/.34,0,1);c=c*(1-.93*k**1.1);im=Image.fromarray((c*255).astype(np.uint8)).convert('RGBA')
def put(t,f,x,y,col,st,sc=(20,8,2,255),gl=None):
    sh=Image.new('RGBA',im.size);d=ImageDraw.Draw(sh);d.text((x,y+6),t,font=f,fill=(0,0,0,255),anchor='ms',stroke_width=st+7,stroke_fill=(0,0,0,255));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.text((x,y),t,font=f,fill=col,anchor='ms',stroke_width=st,stroke_fill=sc)
    if gl:
        m=Image.new('L',im.size);ImageDraw.Draw(m).text((x,y),t,font=f,fill=255,anchor='ms');a=np.array(l);mm=np.array(m)[...,None]/255.;ys=np.where(np.array(m).max(1))[0];v=np.clip((np.arange(720)-ys[0])/(ys[-1]-ys[0]),0,1)
        G=np.stack([np.interp(v,(0,.45,1),[q[i] for q in gl]) for i in range(3)],1)[:,None,:];a[...,:3]=(a[...,:3]*(1-mm)+G*mm).astype(np.uint8);l=Image.fromarray(a)
    im.alpha_composite(l)
put('22 दिन तक',F('ExtraBold',168),640,560,(255,215,60,255),9,gl=((255,250,190),(255,212,50),(240,140,20)))
f=F('ExtraBold',74);put('श्रीकृष्ण से लड़ता रहा ये देवता',f,640,672,(255,255,255,255),6)
im.convert('RGB').save('chautha-yug-thumbnail.jpg',quality=93);print(tw('22 दिन तक',F('ExtraBold',168)),tw('श्रीकृष्ण से लड़ता रहा ये देवता',f))

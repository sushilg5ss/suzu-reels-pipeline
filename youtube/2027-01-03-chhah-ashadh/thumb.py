import sys;sys.path.insert(0,'/home/claude/ns')
import cv2,numpy as np,glob
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/ns/fonts/';W,H=1920,1080;f32=np.float32
def ft(n,s):return ImageFont.truetype(F+n,s,layout_engine=ImageFont.Layout.RAQM)
def mask(s,n,size,rot=0):
    f=ft(n,size);x0,y0,x1,y1=ImageDraw.Draw(Image.new('L',(8,8))).textbbox((0,0),s,font=f,anchor='ls');m=Image.new('L',(int(x1-x0)+160,int(y1-y0)+160));ImageDraw.Draw(m).text((80-x0,80-y0),s,font=f,fill=255,anchor='ls')
    if rot:m=m.rotate(rot,resample=Image.BICUBIC,expand=True)
    return np.array(m).astype(f32)/255
def put(im,m,x,y,top,bot,stroke=16,glow=None):
    """x,y = top left of the ink box"""
    h,w=m.shape;x0,y0=int(x)-80,int(y)-80;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(stroke*2+1,)*2);st=cv2.dilate(m,k);sh=cv2.GaussianBlur(st,(0,0),22)
    def on(a,c,g=1.):
        X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h);q=(a[Y0-y0:Y1-y0,X0-x0:X1-x0]*g)[...,None];r=im[Y0:Y1,X0:X1];cc=c if np.ndim(c)<2 else c[Y0-y0:Y1-y0];r[:]=r*(1-q)+cc*q
    on(sh,np.array(glow or (0,0,0),f32),.95);on(st,np.array((0,0,0),f32));v=np.linspace(0,1,h)[:,None,None];on(m,(np.array(top,f32)*(1-v)+np.array(bot,f32)*v))
def base(p,z=1.,cx=.5,cy=.5,con=1.25):
    a=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB);h,w=a.shape[:2];cw,chh=w/z,h/z;x=min(max(cx*w-cw/2,0),w-cw);y=min(max(cy*h-chh/2,0),h-chh);a=cv2.resize(a[int(y):int(y+chh),int(x):int(x+cw)],(W,H),interpolation=cv2.INTER_AREA).astype(f32)/255
    a=np.clip(a*con,0,1);a=a*a*(3-2*a)*.35+a*.65;g=a.mean(2,keepdims=True);return np.clip(g+(a-g)*1.22,0,1)*255
def eye(im,x,y,r,g=1.):
    """burning iris: bright ring, black pupil, soft halo"""
    Y,X=np.mgrid[0:H,0:W];d=((X-x)**2+(Y-y)**2)**.5;an=np.arctan2(Y-y,X-x);ir=(np.clip((r-d)/2.5+.5,0,1)*np.clip((Y-(y-r*.62+((X-x)/r)**2*r*.10))/4+.5,0,1)*np.clip(((y+r*.80)-Y)/4+.5,0,1))[...,None];lid=np.clip((im.max(2,keepdims=True)+90)/160,0,1);rng=np.exp(-((d-r*.68)/(r*.30))**2)[...,None];pu=np.clip((r*.36-d)/2+.5,0,1)[...,None]
    c=(np.array((140,50,2),f32)+rng*np.array((110,120,30),f32))*(1+.16*np.sin(an*23)*np.sin(an*7+1)+.10*np.sin(an*41))[...,None]*(1-.35*np.clip((y-Y)/r,0,1))[...,None];im[:]=im*(1-ir*.92*g)+c*ir*.92*g;im[:]=im*(1-pu*.95);im[:]=np.clip(im+np.exp(-(d/(r*3.0))**2)[...,None]*np.array((150,44,0),f32)*.45*g,0,255)
Y_=((255,238,120),(255,178,20));WH=((255,255,255),(226,226,226));RD=((255,96,70),(214,16,12))
def A():
    im=base(glob.glob('post/Woman_staring*')[0],1.0,con=1.42)
    for x,y in((1224,381),(1472,379)):eye(im,x,y,25)
    red=np.linspace(1,0,W)[None,:,None]**2*np.linspace(.2,1,H)[:,None,None];im+=red*np.array((70,0,0),f32);im=np.clip(im,0,255)
    put(im,mask('यहाँ','RozhaOne-Regular.ttf',150),84,92,*WH,stroke=12);put(im,mask('बाँसुरी','RozhaOne-Regular.ttf',330),70,250,*Y_,stroke=17);put(im,mask('मत बजाना','RozhaOne-Regular.ttf',236),74,690,*RD,stroke=16);return im
def B():
    im=base(glob.glob('post/Terrified*')[0],1.12,.5536,.42,1.6)
    k=1920/2576*1.12;ox=(.5536-.5/1.12)*2576;oy=(.42*1449-.5*1449/1.12);oy=max(0,oy)
    for x,y in((1190,552),(1345,552)):eye(im,(x-ox)*k,(y-oy)*k,15)
    X=np.linspace(0,1,W)[None,:,None];im*=1-np.clip((X-.62)/.2,0,1)*.55;im+=np.clip((X-.6)/.4,0,1)**2*np.linspace(.1,1,H)[:,None,None]*np.array((66,0,0),f32);im=np.clip(im,0,255)
    put(im,mask('पीछे','RozhaOne-Regular.ttf',350),1255,110,*Y_,stroke=17);put(im,mask('कौन है?','RozhaOne-Regular.ttf',246),1190,520,*RD,stroke=16);return im
if __name__=='__main__':
    a=A();cv2.imwrite('6-ashadh-thumb-mat-bajana.jpg',cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2BGR),[1,92]);b=B();cv2.imwrite('6-ashadh-thumb-peeche-kaun.jpg',cv2.cvtColor(b.astype(np.uint8),cv2.COLOR_RGB2BGR),[1,85])

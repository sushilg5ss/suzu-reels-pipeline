import sys
sys.argv=["film.py","ep","none"];src=open("film.py").read().split('if __name__ == "__main__":')[0];exec(compile(src,"film.py","exec"))
def grad_text(s,size,c0,c1,stroke=14):
    tw=int(width(s,size,"ExtraBold"))+80;h=int(size*1.75);b=int(size*1.18);m=Image.new("L",(tw,h),0);im=canvas(tw,h);d=ImageDraw.Draw(im);draw_text(d,40,b+6,s,size,"ExtraBold",(0,0,0),stroke+4,(0,0,0));draw_text(d,40,b,s,size,"ExtraBold",(0,0,0),stroke,(10,4,2))
    q=canvas(tw,h);draw_text(ImageDraw.Draw(q),40,b,s,size,"ExtraBold",(255,255,255));a=np.array(q)[...,3];g=np.linspace(0,1,h)[:,None];y0,y1=.30,.80;g=np.clip((g-y0)/(y1-y0),0,1);C=np.zeros((h,tw,4),np.uint8)
    for k in range(3): C[...,k]=(c0[k]+(c1[k]-c0[k])*g)
    C[...,3]=a;im.alpha_composite(Image.fromarray(C));return im
def make(out,l1,l2,kick,foot,crop=(0,.02,1.0),s1=150,s2=170):
    im=cv2.imread("ep/art/s09.jpg");h,w=im.shape[:2];x,y,z=crop;cw=int(w/z);chh=int(cw*9/16);x0=int((w-cw)*x);y0=int((h-chh)*y);im=cv2.resize(im[y0:y0+chh,x0:x0+cw],(1280,720),interpolation=cv2.INTER_AREA)
    im=im.astype(np.float32);hsv=cv2.cvtColor(np.clip(im,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV);hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.22);im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR);im=cv2.convertScaleAbs(im,alpha=1.16,beta=3);bl=cv2.GaussianBlur(im,(0,0),2);im=cv2.addWeighted(im,1.35,bl,-.35,0)
    X=np.arange(1280)/1280;sh=np.clip(1-.62*np.clip((.62-X)/.5,0,1),0,1)[None,:,None];im=(im*sh).astype(np.uint8)
    fr=Image.fromarray(im[...,::-1]).convert("RGBA")
    if kick: p=pill(kick,50,RED,WHITE,"ExtraBold",28,10);fr.alpha_composite(p,(46,56))
    a=grad_text(l1,s1,(255,255,255),(255,236,200));fr.alpha_composite(a,(6,150));b=grad_text(l2,s2,(255,232,120),(255,140,20));fr.alpha_composite(b,(6,150+int(s1*1.22)))
    if foot: p=pill(foot,44,GOLD,INK,"ExtraBold",26,10);fr.alpha_composite(p,(46,720-p.height-44))
    fr.convert("RGB").save(out,quality=93);print(out,a.width,b.width)
make("ep/thumb_a.jpg","सती के अंग","कहाँ गिरे?","51 शक्तिपीठ","पूरी कथा + 3D नक्शा",(1,.35,1.12),150,176)
make("ep/thumb_b.jpg","51 शक्तिपीठ","कहाँ क्या गिरा?","महादेव का तांडव","भारत से पाकिस्तान तक",(1,.35,1.12),128,122)
cv2.imwrite("/tmp/th.jpg",np.vstack([cv2.imread("ep/thumb_a.jpg"),cv2.imread("ep/thumb_b.jpg")]))

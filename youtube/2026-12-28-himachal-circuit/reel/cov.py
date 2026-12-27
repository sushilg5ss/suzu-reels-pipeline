import sys,os
os.chdir("/home/claude/him/tr");sys.argv=["film_v.py","ep","none"];exec(compile(open("film_v.py").read(),"film_v.py","exec"))
s=cv2.imread("/home/claude/him/ep/thumb_src.png");k=.60;im=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);x0=int(480*k);im=im[:,x0:x0+W];h=im.shape[0];Y=560
bg=np.zeros((H,W,3),np.float32);top=cv2.GaussianBlur(im[:40],(0,0),30).mean(0);bot=cv2.GaussianBlur(im[::-1],(0,0),40)
bg[:Y]=top[None]*np.linspace(.55,1,Y)[:,None,None];bb=np.repeat(top[None],H-Y-h,0);bg[Y+h:]=bb*np.linspace(.85,.4,H-Y-h)[:,None,None];bg[Y:Y+h]=im
m=np.zeros((H,1,1),np.float32);m[Y:Y+h]=1;m=cv2.GaussianBlur(m[:,:,0],(1,161),0)[:,:,None] if False else m
# soft seams
b2=cv2.GaussianBlur(bg,(0,0),28);yy_=np.arange(H,dtype=np.float32)[:,None,None];w=np.clip(1-np.abs(yy_-Y)/70,0,1)+np.clip(1-np.abs(yy_-(Y+h))/150,0,1);bg=bg*(1-w)+b2*w
im=Image.fromarray(np.clip(bg*1.05,0,255).astype(np.uint8)[...,::-1]).convert("RGBA");d=ImageDraw.Draw(im)
def T(t,z,y,c,mx=980):
    z=fit(t,z,mx,"ExtraBold");x=(W-width(t,z,"ExtraBold"))/2;draw_text(d,x,y+7,t,z,"ExtraBold",INK,20,INK);draw_text(d,x,y,t,z,"ExtraBold",c,3,INK)
d.text((W//2,290),"SUZU TRAVELS",font=font("brand",50),fill=(255,255,255,255),anchor="ms")
T("पूरा हिमाचल",200,530,WHITE);T("2027",270,765,GOLD)
p=pill("10 दिन, पूरा प्लान, पूरा ख़र्च",72,RED,WHITE,"ExtraBold",36,16);im.alpha_composite(p,((W-p.width)//2,1440))
im.convert("RGB").save("ep/cover.jpg",quality=92)

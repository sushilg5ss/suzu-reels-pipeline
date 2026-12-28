import sys,os
os.chdir("/home/claude/ksh/tr");sys.argv=["film_v.py","ep","none"];exec(compile(open("film_v.py").read(),"film_v.py","exec"))
s=cv2.imread("/home/claude/ksh/th/bg.jpg");k=1.62;im=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);x0=im.shape[1]-W-40;im=im[0:H,x0:x0+W]
y=np.arange(H,dtype=np.float32)[:,None];g=1-.72*np.clip((y-980)/330,0,1)*(1-.35*np.clip((y-1600)/320,0,1))-.35*np.clip((330-y)/330,0,1)
f=im.astype(np.float32)*g[...,None]+np.array([30,14,4])*(1-g)[...,None];im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)[...,::-1]).convert("RGBA");d=ImageDraw.Draw(im)
def T(t,z,y,c,mx=1000):
    z=fit(t,z,mx,"ExtraBold");x=(W-width(t,z,"ExtraBold"))/2;draw_text(d,x,y+7,t,z,"ExtraBold",INK,20,INK);draw_text(d,x,y,t,z,"ExtraBold",c,3,INK)
d.text((W//2,330),"SUZU TRAVELS",font=font("brand",50),fill=(255,255,255,255),anchor="ms",stroke_width=3,stroke_fill=INK)
q=pill("कश्मीर",96,RED,WHITE,"ExtraBold",44,12);im.alpha_composite(q,((W-q.width)//2,900))
T("10 फ़ुट बर्फ़!",230,1270,(255,210,31));T("जाएँ या रुकें?",170,1500,WHITE)
d.text((W-30,1890),"फ़ाइल फ़ोटो: Mohamad Talib Bhat, CC BY-SA 3.0",font=font("d",24,"SemiBold"),fill=(230,230,230,255),anchor="rs")
im.convert("RGB").save("ep/cover.jpg",quality=92)

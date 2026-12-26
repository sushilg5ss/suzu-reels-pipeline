import cv2,numpy as np,subprocess,sys
exec(open("/home/claude/kumbh/tools/thumb.py").read().split("D={}")[0].replace("/home/claude/kumbh/{n}","/home/claude/bhakra/{n}"))
W,H=1920,1080;rng=np.random.default_rng(4)
def cover(im,w,h,fx=.5,fy=.5,z=1.0):
    s=max(w/im.shape[1],h/im.shape[0])*z;q=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);x=int((q.shape[1]-w)*fx);y=int((q.shape[0]-h)*fy);return q[y:y+h,x:x+w]
def paste(bg,p,x,y):
    h,w=p.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(W,x+w),min(H,y+h);q=p[Y0-y:Y1-y,X0-x:X1-x];a=q[...,3:]/255.;bg[Y0:Y1,X0:X1]=bg[Y0:Y1,X0:X1]*(1-a)+q[...,:3]*a
dam=cv2.imread("ep/img/b-gs-g-7.jpg");town=cv2.imread("th/town.jpg");tem=cv2.imread("th/temple.png",-1)
yl=560                                   # water line
x=np.arange(W);wl=yl+9*np.sin(x/95.)+6*np.sin(x/41.+1)+3*np.sin(x/17.)
def build(name,with_dam):
    top=np.zeros((H,W,3),np.float32)
    if with_dam:
        d=dam[250:800,250:1224];top[:640]=cover(d,W,640,.5,.35)
        top=np.clip((top-118)*1.18+112,0,255);top[...,0]*=1.02
    g=np.linspace(0,1,H)[:,None,None]
    und=cover(town[330:],W,H-yl+60,.5,.6,1.05).astype(np.float32);U=np.zeros((H,W,3),np.float32);U[yl-60:]=und
    if name!="x":
        lum=U.mean(2,keepdims=True);U=U*.45+lum*.55;U=U*np.array([1.05,.92,.42])+np.array([64,40,2]);dd=np.clip((np.arange(H)-yl)/(H-yl),0,1)[:,None,None];U*=1.12-.45*dd
    full=top.copy();t=cv2.resize(tem,None,fx=1.06,fy=1.06,interpolation=cv2.INTER_CUBIC);tx,ty=1150,112
    A=full.copy();paste(A,t,tx,ty);B=U.copy();q=t.astype(np.float32);l=q[...,:3].mean(2,keepdims=True);q[...,:3]=(q[...,:3]*.5+l*.5)*np.array([1.15,1.02,.5])+np.array([46,30,0]);paste(B,q,tx,ty)
    # light shafts under water
    S=np.zeros((H,W),np.float32)
    for i in range(9): x0=rng.uniform(0,W);w=rng.uniform(30,90);cv2.fillPoly(S,[np.array([[x0,yl],[x0+w,yl],[x0+w*2.6-260,H],[x0-260,H]],int)],float(rng.uniform(10,26)))
    S=cv2.GaussianBlur(S,(0,0),16)[...,None];B+=S*np.array([1,.95,.6])
    m=(np.arange(H)[:,None]>wl[None]).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),1.2)[...,None];O=A*(1-m)+B*m
    ln=np.exp(-((np.arange(H)[:,None]-wl[None])/6.)**2)[...,None];O=O*(1-ln*.85)+np.array([255,252,240])*ln*.85
    gl=np.exp(-np.clip(np.arange(H)[:,None]-wl[None],0,None)/38.)[...,None]*m;O+=gl*np.array([70,60,30])
    cv2.imwrite(f"th/bg{name}.jpg",np.clip(O,0,255).astype(np.uint8),[1,94])
build("A",True)
D={}
D["A"]=pic("th/bgA.jpg",flt="saturate(1.18) contrast(1.05)")+grad("linear-gradient(90deg,rgba(0,12,30,.55) 0%,rgba(0,12,30,.18) 45%,rgba(0,0,0,0) 62%)")+tag(36,26,66,"भाखड़ा बाँध","#d80f0f","#fff")+big(14,328,166,"ये शहर",W0,W1,26)+big(14,492,162,"कहाँ गया?",Y0,Y1,26)
D["B"]=pic("th/bgA.jpg",flt="saturate(1.18) contrast(1.05)")+grad("linear-gradient(90deg,rgba(0,12,30,.5) 0%,rgba(0,12,30,.12) 50%,rgba(0,0,0,0) 62%)")+tag(36,26,66,"भाखड़ा बाँध","#d80f0f","#fff")+big(14,330,150,"डूबा शहर",W0,W1,26)+big(14,486,170,"65 साल से",Y0,Y1,28)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page(viewport={"width":1280,"height":720},device_scale_factor=1.5)
        for k in D:
            open(f"th/{k}.html","w").write(f"<meta charset=utf8><style>{CSS}</style>{D[k]}");await pg.goto(f"file:///home/claude/bhakra/th/{k}.html");await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(400);await pg.screenshot(path=f"th/{k}.jpg",type="jpeg",quality=93)
        await b.close()
asyncio.run(main())

import os,sys,json,math,ctypes,subprocess,numpy as np,cv2
sys.path.insert(0,'/home/claude/vd')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1);R_='/home/claude/vd';W,H,FPS=1920,1080,25
L=ctypes.CDLL(R_+'/rp.so');P=ctypes.c_void_p;p_=lambda a:a.ctypes.data_as(P);f32=np.float32;cf=ctypes.c_float
def camv(pos,to,fov):
    p=np.array(pos,float);F=np.array(to,float)-p;F/=np.linalg.norm(F);Rr=np.cross(F,[0,0,1.]);Rr/=np.linalg.norm(Rr);U=np.cross(Rr,F);return np.r_[p,Rr,U,F,1/math.tan(math.radians(fov)/2),0,0].astype(f32)
def proj(T,q,W_=W,H_=H):
    d=np.array(q,float)-T[:3];z=float(d@T[9:12]);
    if z<.02:return None
    k=T[12]*H_/2/z;return W_/2+float(d@T[3:6])*k,H_/2-float(d@T[6:9])*k,z,k
def rdx(p):
    import OpenEXR
    with OpenEXR.File(p) as f:
        o={k:c.pixels for q in f.parts for k,c in q.channels.items()}
    rgb=next(v for k,v in o.items() if 'Combined' in k);z=next((v for k,v in o.items() if 'Depth' in k or k=='Z' or k.endswith('.Z')),None)
    z=np.nan_to_num(np.asarray(z).astype(f32).squeeze(),nan=4000,posinf=4000);return np.ascontiguousarray(np.nan_to_num(np.asarray(rgb)[...,:3].astype(f32))),np.ascontiguousarray(np.minimum(z,4000))
_c={}
def load(sc,k,ps):
    q=(sc,k,ps)
    if q not in _c:
        d=f'{R_}/r/{sc}';_c[q]=rdx(f'{d}/{k}_{ps}.exr')
    return _c[q]
def lerp(a,b,t):return a+(b-a)*t
def sm(x):x=min(1,max(0,x));return x*x*(3-2*x)
def sm5(x):x=min(1,max(0,x));return x**3*(x*(6*x-15)+10)
def eo(x):x=min(1,max(0,x));return 1-(1-x)**3
_tmp=np.zeros(W*H*5,f32)
_m={}
_FE={}
def _fea(h,w):
    """weight falls toward the picture edge, so two anchors melt into each other without a visible frame"""
    if (h,w) not in _FE:
        f=lambda n,p:np.clip(np.minimum(np.arange(n)+.5,n-np.arange(n)-.5)/(n*p),0,1);a=f(w,.24)[None]*np.ones((h,1));b=f(h,.24)[:,None]*np.ones((1,w));q=np.minimum(a,b);_FE[(h,w)]=(.004+.996*(q*q*(3-2*q))).astype(f32)
    return _FE[(h,w)]
def msk(z):
    k=id(z)
    if k not in _m:
        n=cv2.erode(z,np.ones((5,5)));_m[k]=np.ascontiguousarray(np.where(z>n*1.05+.02,0.,1.)*_fea(*z.shape),f32)
    return _m[k]
def fill(acc,ws,zo):
    """normalise; holes are filled from far neighbours, smoothly"""
    bad=ws<2e-5
    w=np.maximum(ws,1e-9);c=acc/w[...,None];z=zo/w
    if bad.any():
        g=np.where(bad,0,np.minimum(z,400)**1.5+1e-3).astype(f32)
        hf=lambda a:cv2.resize(a,(max(1,a.shape[1]//2),max(1,a.shape[0]//2)),interpolation=cv2.INTER_AREA)
        g1=hf(g);A=[np.dstack([hf(c*g[...,None]),g1])];Q=[np.dstack([hf(np.minimum(z,4000)*g),g1])]
        for i in range(7):A.append(hf(A[-1]));Q.append(hf(Q[-1]))
        def up(A):
            o=A[-1]/np.maximum(A[-1][...,-1:],1e-12)
            for q in A[-2::-1]:
                u=cv2.resize(o,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_LINEAR);k=np.clip(q[...,-1:]/(np.maximum(cv2.blur(q[...,-1],(3,3)),1e-9)[...,None]*.5),0,1);o=u*(1-k)+q/np.maximum(q[...,-1:],1e-12)*k
            return cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR)
        c[bad]=up(A)[bad][:,:3];z[bad]=up(Q)[bad][:,0]
    return c.astype(f32),z.astype(f32)
_ds=None
def depth(name):
    f=f'{R_}/ph/{name}.npy'
    if not os.path.isfile(f):
        global _ds
        import onnxruntime as ort
        if _ds is None:o=ort.SessionOptions();o.intra_op_num_threads=2;_ds=ort.InferenceSession(R_+'/models/da2s.onnx',o)
        im=cv2.imread(f'{R_}/ph/{name}.jpg')[...,::-1];h,w=im.shape[:2];a=b=518;x=cv2.resize(im,(a,b),interpolation=cv2.INTER_AREA).astype(f32)/255;x=(x-np.array([.485,.456,.406],f32))/np.array([.229,.224,.225],f32)
        d=_ds.run(None,{_ds.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0].squeeze();lo,hi=np.percentile(d,[1,99]);d=np.clip((d-lo)/(hi-lo),0,1).astype(f32);np.save(f,d)
    return np.load(f)
class Pho:
    """a still with real depth. crop = (cx,cy,width) in image fractions"""
    def __init__(s,name,rel=.55,gain=1.,sat=1.,maxw=2000):
        im=cv2.imread(f'{R_}/ph/{name}.jpg');h,w=im.shape[:2];k=min(2.,maxw/w) if w<maxw else maxw/w
        if k!=1:im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA)
        if k>1.2:b=cv2.GaussianBlur(im,(0,0),1.6);im=cv2.addWeighted(im,1.5,b,-.5,0)
        im=im[...,::-1].astype(f32)/255
        if sat!=1:g=im.mean(-1,keepdims=True);im=np.clip(g+(im-g)*sat,0,1)
        s.im=np.ascontiguousarray((im**2.2*gain).astype(f32));s.h,s.w=im.shape[:2];d=cv2.resize(depth(name),(s.w,s.h),interpolation=cv2.INTER_CUBIC);d=cv2.GaussianBlur(cv2.dilate(d.astype(f32),np.ones((9,9))),(0,0),s.w/210);s.z=np.ascontiguousarray((2/(1+rel*(d-.35))).astype(f32));s.m=np.ones_like(s.z)
    def at(s,cx,cy,wd,dx=0,dy=0,dz=0):
        A=np.r_[0,0,0,1,0,0,0,1,0,0,0,1,2.,0,0].astype(f32);sc=W/(wd*s.w);ft=sc*s.h;zr=2.;ft2=ft*(zr-dz)/zr;T=np.r_[dx,dy,dz,1,0,0,0,1,0,0,0,1,ft2/(H/2),-(cx-.5)*s.w*sc+dx/zr*ft,-(cy-.5)*s.h*sc-dy/zr*ft].astype(f32)
        acc=np.zeros((H,W,3),f32);ws=np.zeros((H,W),f32);zo=np.zeros((H,W),f32);L.warp(p_(s.im),p_(s.z),p_(s.m),s.w,s.h,p_(A),p_(T),W,H,cf(1),p_(acc),p_(ws),p_(zo),p_(_tmp));c,z=fill(acc,ws,zo);return c
def gam(x):return (np.clip(x,0,1)**(1/2.2)*255+.5).astype(np.uint8)
class Blen:
    """anchors rendered by Blender, moved with depth. ks: anchor ids used; cam(u) on their path"""
    def __init__(s,sc,ks=None):
        s.sc=sc=sc if any(f.endswith('.exr') for f in (os.listdir(f'{R_}/r/{sc}') if os.path.isdir(f'{R_}/r/{sc}') else [])) and not (os.environ.get('PREV') and os.path.isdir(f'{R_}/r/{sc}_p') and not os.path.isfile(f'{R_}/r/{sc}/ok')) else sc+'_p';s.cams=json.load(open(f'{R_}/r/{sc}/cams.json'));s.ks=ks or sorted({int(f.split('_')[0]) for f in os.listdir(f'{R_}/r/{sc}') if f.endswith('.exr') and '.t.' not in f})
    def cam(s,k):
        """camera at fractional anchor id k (piecewise linear through all scene cams)"""
        k=min(max(k,0),len(s.cams)-1);i=min(int(k),len(s.cams)-2) if len(s.cams)>1 else 0;t=k-i;a=s.cams[i];b=s.cams[min(i+1,len(s.cams)-1)];g=lambda x,y:[lerp(q,w,t) for q,w in zip(x,y)];return g(a[0],b[0]),g(a[1],b[1]),lerp(a[2],b[2],t)
    def at(s,k,gains,dpos=(0,0,0),dto=(0,0,0),fov=None):
        p,t,f=s.cam(k);p=[a+b for a,b in zip(p,dpos)];t=[a+b for a,b in zip(t,dto)];T=camv(p,t,fov or f);acc=np.zeros((H,W,3),f32);ws=np.zeros((H,W),f32);zo=np.zeros((H,W),f32)
        on=[p_n for p_n,g in gains.items() if np.max(g)>.02] or list(gains);ks=[q for q in s.ks if all(os.path.isfile(f'{R_}/r/{s.sc}/{q}_{p_n}.exr') for p_n in on)] or s.ks;j=[q for q in ks if q<=k];n=[q for q in ks if q>k];use=[]
        if j:use.append(j[-1])
        if n:use.append(n[0])
        if len(use)==2:a=(k-use[0])/(use[1]-use[0]);wt=[1-a,a]
        else:wt=[1.]
        for q,w in zip(use,wt):
            w=max(w,.0015);im=None
            for ps,g in gains.items():
                if np.max(g)<=0 or ps not in on:continue
                try:r,z=load(s.sc,q,ps)
                except (FileNotFoundError,RuntimeError):
                    r,z=load(s.sc,min(ks,key=lambda c:(not os.path.isfile(f'{R_}/r/{s.sc}/{c}_{ps}.exr'),abs(c-q))),ps)
                im=r*f32(g) if im is None else im+r*f32(g)
            if im is None:r,z=load(s.sc,q,on[0]);im=r*0
            z=load(s.sc,q,on[0])[1];c=s.cams[q];A=camv(*c);h,w_=im.shape[:2];im=np.ascontiguousarray(im,f32)
            L.warp(p_(im),p_(z),p_(msk(z)),w_,h,p_(A),p_(T),W,H,cf(w),p_(acc),p_(ws),p_(zo),p_(_tmp))
        s.T=T;acc,zo=fill(acc,ws,zo);return acc,zo,T
_env={}
def env(name,ex=1.):
    if name not in _env:
        os.environ['OPENCV_IO_ENABLE_OPENEXR']='1';e=cv2.imread(f'{R_}/as/{name}.hdr',cv2.IMREAD_UNCHANGED)[...,::-1];e=cv2.resize(e,(1024,512),interpolation=cv2.INTER_AREA);_env[name]=np.ascontiguousarray(np.clip(e,0,30),f32)
    return _env[name]
def ocean(rgb,z,T,envn,t,level=0,amp=.05,scale=1.,swell=(0,0,1,0,-1),deep=(.01,.06,.08),sun=(0,0,1),sunc=(1,.7,.4),rot=0,eg=1.,foam=1.,clar=1.):
    E=env(envn);s=np.array(sun,float);s/=np.linalg.norm(s);p=np.array([level,amp,scale,t,*swell,*deep,*s,*sunc,rot,eg,foam,clar],f32);rgb=np.ascontiguousarray(rgb,f32);z=np.ascontiguousarray(z,f32);L.ocean(p_(rgb),p_(z),W,H,p_(T),p_(E),1024,512,p_(p));return rgb,z
def tone(x,ex=1.):
    x=np.ascontiguousarray(x,f32);o=np.empty(x.shape,np.uint8);L.tonemap(p_(x),p_(o),x.size,cf(ex));return o
def bloom(x,th=1.1,g=.35):
    s=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.maximum(s-th,0);b=np.minimum(b,6);o=cv2.GaussianBlur(b,(0,0),4)*.6+cv2.GaussianBlur(b,(0,0),16)*.5+cv2.GaussianBlur(b,(0,0),44)*.35;return x+cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR)*f32(g)
def flame(rgb,x,y,s,t,seed,g=1.):
    """additive candle-like flame, tip up; s = height in px"""
    if g<=.01 or s<2:return
    s=float(s)*(1+.10*math.sin(t*9.1+seed)+.06*math.sin(t*23+seed*2));w=int(s*.9)+3;h=int(s*1.35)+3;X,Y=np.meshgrid(np.arange(-w,w+1),np.arange(-h,int(s*.35)+1));v=-Y/s;u=X/s;bend=.10*math.sin(t*5.3+seed*1.7)+.05*math.sin(t*13+seed);u=u-bend*np.clip(v,0,1.4)**2
    wd=np.where(v<.18,.155*np.sqrt(np.clip((v+.16)/.34,0,1)),.155*np.clip(1-(v-.18)/.92,0,1)**.85);q=np.clip(1.25-np.abs(u)/np.maximum(wd,1e-3),0,1)*(v>-.16);q=cv2.GaussianBlur(q.astype(f32),(0,0),max(.7,s*.035));core=np.clip(q*1.6-.5,0,1)
    im=q[...,None]*np.array([1.,.42,.08],f32)*5+core[...,None]*np.array([1,.86,.55],f32)*9*(np.clip(v,0,1)[...,None]*.7+.3);bl=np.exp(-((v+.02)/.09)**2-(u/.09)**2)[...,None]*np.array([.05,.12,.5],f32);im=(im+bl)*g
    x0=int(round(x))-w;y0=int(round(y))-h;a,b=max(0,x0),max(0,y0);c,d=min(W,x0+im.shape[1]),min(H,y0+im.shape[0])
    if c>a and d>b:rgb[b:d,a:c]+=im[b-y0:d-y0,a-x0:c-x0].astype(f32)
def glow(rgb,x,y,r,col,g):
    if g<=0:return
    r=int(r);a,b,c,d=max(0,int(x)-r),max(0,int(y)-r),min(W,int(x)+r),min(H,int(y)+r)
    if c<=a or d<=b:return
    X=(np.arange(a,c)-x)/r;Y=(np.arange(b,d)-y)/r;q=np.clip(1-(X[None]**2+Y[:,None]**2),0,1)**3;rgb[b:d,a:c]+=(q[...,None]*np.array(col,f32)*g).astype(f32)
_g=[np.random.default_rng(i).normal(0,1,(H//2+64,W//2+64)).astype(f32) for i in range(6)]
_vg=None
def finish(u8,i,grain=2.6,vig=.26,tint=None):
    """grain and vignette on uint8 rgb"""
    global _vg
    if _vg is None or _vg[0]!=vig:
        X=np.linspace(-1,1,W);Y=np.linspace(-1,1,H);r=np.sqrt(X[None]**2*.9+Y[:,None]**2*.75);_vg=(vig,(np.clip(1-vig*np.clip(r-.35,0,None)**1.8*1.6,0,1)*256).astype(np.uint16)[...,None])
    o=(u8.astype(np.uint16)*_vg[1]>>8).astype(np.int16);g=_g[i%6];dx,dy=(i*37)%64,(i*53)%64;n=cv2.resize(g[dy:dy+H//2,dx:dx+W//2],(W,H),interpolation=cv2.INTER_LINEAR);o+=(n*grain).astype(np.int16)[...,None];return np.clip(o,0,255).astype(np.uint8)
class Snow:
    def __init__(s,n,seed=1,wind=30,fall=90):r=np.random.default_rng(seed);s.p=r.uniform(0,1,(n,2))*(W+200,H+60);s.z=r.uniform(.25,1,n)**1.5;s.ph=r.uniform(0,6.3,n);s.w=wind;s.f=fall
    def draw(s,fr,t,g=1.,col=(235,242,255)):
        l=np.zeros((H,W),np.uint8)
        for i in range(len(s.z)):
            z=s.z[i];x=(s.p[i,0]+s.w*t*z*2+14*math.sin(s.ph[i]+t*1.3*z))%(W+200)-100;y=(s.p[i,1]+s.f*t*(.4+z*1.3))%(H+60)-30;cv2.circle(l,(int(x*8),int(y*8)),int((.8+3.6*z**2)*8),int(255*(.35+.65*z)*g),-1,cv2.LINE_AA,3)
        l=cv2.GaussianBlur(l,(0,0),1.1);a=l.astype(np.uint16)[...,None];fr[:]=((fr.astype(np.uint16)*(255-a)+np.array(col,np.uint16)*a)//255).astype(np.uint8)
class Motes:
    def __init__(s,n,seed=1,col=(255,190,100),up=10,size=1.6,box=None):r=np.random.default_rng(seed);s.p=r.uniform(0,1,(n,2))*(W,H);s.z=r.uniform(.2,1,n);s.ph=r.uniform(0,6.3,n);s.c=np.array(col,f32)/255;s.u=up;s.s=size
    def draw(s,rgb,t,g=.6,mask=None):
        l=np.zeros((H//2,W//2),np.uint8)
        for i in range(len(s.z)):
            z=s.z[i];x=(s.p[i,0]+26*math.sin(s.ph[i]+t*.35)+t*8*z)%W;y=(s.p[i,1]-s.u*t*(.5+z)+12*math.sin(s.ph[i]*2+t*.5))%H;b=.35+.65*math.sin(s.ph[i]*3+t*1.1)**2;cv2.circle(l,(int(x*4),int(y*4)),int((.5+s.s*z*z)*8),int(255*b*z),-1,cv2.LINE_AA,3)
        l=cv2.GaussianBlur(l,(0,0),1.0);q=cv2.resize(l,(W,H)).astype(f32)*(g/255)
        if mask is not None:q*=mask
        rgb+=q[...,None]*s.c
class Out:
    """encode one part; frame count is exact"""
    def __init__(s,p):s.p=p;s.q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',p+'.t.mp4'],stdin=subprocess.PIPE)
    def w(s,f):s.q.stdin.write(f.tobytes())
    def end(s):
        s.q.stdin.close()
        if s.q.wait()==0:os.replace(s.p+'.t.mp4',s.p)
        else:raise SystemExit('encode failed '+s.p)

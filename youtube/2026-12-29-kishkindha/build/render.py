import sys,subprocess,math,numpy as np,cv2
sys.path.insert(0,'/home/claude/rp/youtube/2026-12-27-sidh-chano/build')
import importlib.util
sp=importlib.util.spec_from_file_location('gfx','/home/claude/rp/youtube/2026-12-27-sidh-chano/build/gfx.py');G=importlib.util.module_from_spec(sp);sp.loader.exec_module(G)
exec(open('edl.py').read())
W,H=1920,1080;NF=int(DUR*FPS)
def rd(f,vf='null'):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'../clips/{f}.mp4','-vf',vf,'-r','24','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: return
        yield np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vg=1-.42*np.clip((((xx/W-.5)/.72)**2+((yy/H-.5)/.72)**2),0,1)**1.3
rng=np.random.default_rng(4);GR=[rng.normal(0,3.2,(H//2,W//2)).astype(np.float32) for _ in range(6)];GR=[cv2.resize(g,(W,H))[...,None] for g in GR]
def curve(x,c=.18): return x+c*(x-.5)*4*x*(1-x)
def grade(f,k,i):
    x=f.astype(np.float32)/255
    if k=='cave':
        l=x.mean(2,keepdims=True);gm=np.clip((x[...,1:2]-np.maximum(x[...,0:1],x[...,2:3]))*9,0,1)      # leaves go to dusk
        x=x*(1-gm*.6)+(l*np.array([.62,.86,.98],np.float32)*.62)*gm*.6
        sky=np.clip((l-.52)*3.2,0,1)*np.clip((x[...,2:3]-x[...,0:1]+.12)*7,0,1);x=x*(1-sky*.45)+l*np.array([.42,.56,.72],np.float32)*sky*.45*.9
        x=curve(np.clip(x,0,1)**.84*1.06,.16)*(.25+.75*vg[...,None])
    elif k=='king': x=curve(np.clip(x*np.array([1.02,1.0,1.0],np.float32),0,1),.16)*(.35+.65*vg[...,None])
    elif k=='roar': x=curve(x,.1)*(.5+.5*vg[...,None])
    elif k=='today': x=curve(np.clip(x,0,1)**.86*1.05,.08)
    x=x*255+GR[i%6]*(1. if k!='today' else .5);return np.clip(x,0,255).astype(np.uint8)
def shake(f,a,i):
    if a<.3: return f
    r=np.random.default_rng(i);dx,dy=r.normal(0,a,2);z=1.02+.0008*a;M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
ban=G.banner();ai=G.line([('दृश्य ',G.F('Medium',25),(235,230,222,235)),('AI',G.F(G.INT,23),(235,230,222,235)),(' से बनाए गए हैं',G.F('Medium',25),(235,230,222,235))],20,6)
c1=G.line([('आज',G.F('ExtraBold',60),G.GOLD),('   असली तस्वीर',G.F('SemiBold',36),G.WH)],26,9)
c2=G.line([('बाली की गुफा, आनेगुंदी (कर्नाटक)',G.F('Bold',42),G.WH)],26,9)
cr=G.line([('Photo: iMahesh, CC BY-SA 4.0 / Wikimedia Commons',G.F(G.INT,19),(235,230,222,225))],16,6)
t1=G.goldtext('किष्किंधा',235);t2=G.line([('आज भी है',G.F('ExtraBold',92),G.WH)],40,16);em=G.Embers(90,3,70)
def paste(fr,rgbm,cx,cy,a,s=1.):
    rgb,m=rgbm;im=np.dstack([rgb,m]);
    if s!=1: im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR)
    G.blend(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,a)
def seq():
    n=lambda a,b:round(b*FPS)-round(a*FPS)
    g=list(range(144));m=n(K,F);src=list(rd('king'))
    for i in range(m): yield 'king',src[min(143,int(i*144/m))]
    del src
    m=n(F,F+4.0);a=0
    for f in rd('roar','trim=0:2.3,setpts=(PTS-STARTPTS)/0.55,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1'):
        if a>=m: break
        a+=1;last=f;yield 'roar',f
    while a<m: a+=1;yield 'roar',last
    m=n(F+4.0,C);a=0
    for f in rd('roar','trim=2.2,setpts=PTS-STARTPTS'):
        if a>=m: break
        a+=1;yield 'roar',f
    m=n(C,P);a=0
    for f in rd('cave'):
        if a>=m: break
        a+=1;yield 'cave',f
    td=cv2.cvtColor(cv2.imread('../ref/caveB.jpg'),cv2.COLOR_BGR2RGB);m=n(P,E)
    for i in range(m):
        z=1+.055*(i/m);M=np.float32([[z,0,W*.52*(1-z)],[0,z,H*.55*(1-z)]]);yield 'today',cv2.warpAffine(td,M,(W,H),flags=cv2.INTER_CUBIC)
    for i in range(n(E,DUR)): yield 'title',np.zeros((H,W,3),np.uint8)
only=[float(x) for x in sys.argv[1:]]
if not only: enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-i','mix.wav','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest','../Kishkindha-sample.mp4'],stdin=subprocess.PIPE)
want={round(x*FPS) for x in only};tiles=[]
def ev(t,t0,a,d): return a*math.exp(-(t-t0)/d) if t>=t0 else 0
for i,(k,f) in enumerate(seq()):
    if only and i not in want: continue
    t=i/FPS
    if k!='title': f=grade(f,k,i)
    if k=='roar': f=shake(f,ev(t,R-.1,13,.75),i)
    if k=='cave': f=shake(f,sum(ev(t,C+x,a,.28) for x,a in((.2,2),(1.2,2.5),(2.2,3.5),(3.05,8),(3.65,9),(6.5,14))),i)
    if k!='title':
        G.blend(f,ban,40,28,min(1,max(0,(t-.3)/.5)))
        if k!='today': G.blend(f,ai,44,86,min(1,max(0,(t-.3)/.5))*.9)
    if k=='today':
        a=min(1,max(0,(t-P-.9)/.5))*min(1,max(0,(E-t)/.25));G.blend(f,c1,70,820,a);G.blend(f,c2,70,905,a);G.blend(f,cr,W-cr.shape[1]-30,1010,a)
        if t>E-.3: f=(f*max(0,(E-t)/.3)).astype(np.uint8)
    if k=='title':
        u=t-E;a=min(1,u/.12);l=np.exp(-(((xx-W/2)/620)**2+((yy-470)/250)**2))*(.5*math.exp(-u*1.6)+.22);f=np.clip(np.stack([l*200,l*110,l*30],-1),0,255).astype(np.uint8)
        em.draw(f,u+2,.9);paste(f,t1,W/2,455,a,1+.05*(u/3.6)+.25*math.exp(-u*14));G.blend(f,t2,W/2-t2.shape[1]/2,610,min(1,max(0,(u-.75)/.4)))
        G.blend(f,ban,W/2-ban.shape[1]/2,900,min(1,max(0,(u-1.2)/.4)))
        if t>DUR-.6: f=(f*max(0,(DUR-t)/.6)).astype(np.uint8)
    if i<8: f=(f*(i/8)).astype(np.uint8)
    if only: tiles.append(cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA))
    else: enc.stdin.write(f.tobytes())
if only:
    while len(tiles)%3: tiles.append(np.zeros_like(tiles[0]))
    s=np.vstack([np.hstack(tiles[j:j+3]) for j in range(0,len(tiles),3)]);cv2.imwrite('../p.jpg',cv2.cvtColor(s,cv2.COLOR_RGB2BGR),[1,88])
else: enc.stdin.close();enc.wait()

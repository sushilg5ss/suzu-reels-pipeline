import subprocess,sys,os,math,numpy as np,cv2,glob
from edl import *
from gfx import *
cv2.setNumThreads(1)
SRC='src';C7='../c7'
NAMES={s[0]:i for i,s in enumerate(S)}
def src(c): 
    p=f'{SRC}/{c}.mp4';return p if os.path.exists(p) else f'{C7}/{c}.mp4'
def reader(c,a,n,v):
    """n frames from clip c starting at a with speed v"""
    vf=[]
    if v<1: vf.append(f"minterpolate=fps={24/v:.4f}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,setpts=N/24/TB")
    vf.append(f'scale={W}:{H}:flags=lanczos');vf.append('unsharp=5:5:0.35:3:3:0')
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a:.4f}','-i',src(c),'-an','-vf',','.join(vf),'-r','24','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
    last=None
    for _ in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        yield last.copy()
    p.stdout.close();p.wait()
# ------------------------------------------------ look
x=np.arange(256)/255.;def_=x
def curve(con=.12,sat=0,r=0,g=0,b=0,lift=0):
    y=x+con*(x-.5)*(1-(2*x-1)**2)*1.6-con*.06;o=np.stack([y+r*(x*(1-x))*4,y+g*(x*(1-x))*4,y+b*(x*(1-x))*4],1)+lift;return (np.clip(o,0,1)*255).astype(np.uint8).reshape(256,1,3)
LUTS={'warm':curve(.09,r=.018,b=-.018),'cold':curve(.09,r=-.010,b=.016),'neu':curve(.08),'lift':curve(.05,r=.085,g=.07,b=.05)}
LOOK=dict(host1='lift',gs0='cold',gs1='cold',gopen='cold',storm='cold',shiva='cold',army='cold',armyB='cold',army0='cold',frA='cold',frB='cold',witness='cold',court='cold',throne='cold',rain='cold',ksA='cold',ksB='cold',mother='warm',kingdom='warm',swords='warm',garland='warm',elefly='warm',arm='warm',bells='warm',farmer='warm',host2='lift',push='warm',clash='warm')
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=((xx/W-.5)**2*1.1+(yy/H-.5)**2*1.25);VIG=np.repeat((np.clip(1.03-rr*.62,0,1)*255).astype(np.uint8)[...,None],3,2);del yy,xx,rr
GR=[np.repeat(np.clip(cv2.GaussianBlur(np.random.default_rng(i).normal(128,34,(H,W)).astype(np.float32),(0,0),.7),0,255).astype(np.uint8)[...,None],3,2) for i in range(6)]
def look(fr,n,i):
    fr=cv2.LUT(fr,LUTS[LOOK.get(n,'neu')]);fr=cv2.multiply(fr,VIG,scale=1/255.);return cv2.addWeighted(fr,1,GR[(i*5+hash(n)%3)%6],.055,-7.04)
# ------------------------------------------------ hits (segment, seconds, strength) shake + flash
HIT=[('army0',2.1,1.),('palmB',.0,1.6),('swords',.45,.5),('throw',2.25,1.5),('gopen',4.75,1.3),('shiva',4.6,.9),('trA',2.42,1.4),('throne',5.0,.7),('army',5.95,1.5),('roar',2.5,.8),('clash',2.6,1.),('arm',4.3,1.2),('rain',3.7,.7),('lapse',2.09,.5),('lapse',2.97,.6),('lapse',3.93,.8),('feet',1.35,.7),('feet2',.1,.9),('feet2',1.4,1.3),('down',4.9,.5),('upp',.4,.7),('creat',1.5,1.),('sparrow',2.0,.7),('roost',1.15,1.3),('push',.05,.8),('end',.0,.4)]
HF=[(int(round((T[k]+o)*24)),v) for k,o,v in HIT]
def shake(fr,f):
    s=0;g=0
    for h,v in HF:
        d=f-h
        if 0<=d<20: s+=v*math.exp(-d/6.5);g=max(g,v*max(0,1-d/3.2)*.30)
    if s>.03:
        z=1+.022*min(1.6,s);dx=(math.sin(f*2.9)*.7+math.sin(f*5.3))*11*s;dy=(math.sin(f*3.7+1)+.6*math.sin(f*6.1))*9*s;a=math.sin(f*2.2)*.0035*s;m=(z-1)*W*.5
        dx=max(-m,min(m,dx));dy=max(-m*.56,min(m*.56,dy));M=np.float32([[z*math.cos(a),-math.sin(a),W/2-z*W/2+dx+a*H/2],[math.sin(a),z*math.cos(a),H/2-z*H/2+dy-a*W/2]]);fr=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if g>.02: fr=cv2.addWeighted(fr,1,np.full_like(fr,(255,236,196)),g,0)
    return fr
XF=dict(kingdom=14,mother=8,riders=12,elefly=0,witness=14,gs1=16,shiva=18,boulder=16,garland=14,armyB=0,frA=14,kwalk=8,ksA=14,luna=16,down=10,recog=12,bless=14,bells=10,farmer=22,host2=16,end=18,host1=0)
FI=dict(feet=14,host1=12,storm=20,throne=8,aerial=6)      # fade in from black
FO=dict(title=12,jeal=9,gopen=0,garland=9,frB=9,roar=0)     # fade out to black
BAN=banner();SUP={}
def sup(k,a,b,parts,y=930,x=None): SUP.setdefault(k,[]).append((a,b,line(parts),y,x))
f1=F('SemiBold',34);f2=F('Bold',58);f3=F('Medium',34)
sup('feet',.2,3.58,[('हिमाचल की लोककथा और मान्यता पर आधारित   |   दृश्य ',F('Medium',31),DIM),('AI',F(INT,26),DIM),(' से बनाए गए हैं',F('Medium',31),DIM)],975)
sup('kw0',-1,2.7,[('हिमाचल की लोककथा और मान्यता पर आधारित   |   दृश्य ',F('Medium',31),DIM),('AI',F(INT,26),DIM),(' से बनाए गए हैं',F('Medium',31),DIM)],975)
def duo(k,a,b,big,small): sup(k,a,b,[(big,F(SER,66),GOLD)],820,110);sup(k,a+.15,b,[(small,F('Medium',33),WH)],930,112)
duo('kingdom',.8,5.4,'द्वापर युग','राजा कैलाश का राज्य');duo('mother',.5,3.2,'चाणूर','सबसे छोटा राजकुमार')
duo('throne',.8,4.6,'कंस','मथुरा का राजा');duo('garland',.7,5,'लूणा','सूर्य देश की राजकुमारी')
for i,t in enumerate(('पहला पहर','दूसरा पहर','तीसरा पहर','चौथा पहर')): sup('gs1',.25+i*.92,.25+i*.92+.86,[(t,F(SER,54),GOLD if i==3 else WH)],900)
duo('push',.35,3.4,'पहला दिन','मल्लयुद्ध');duo('creat',.1,2.4,'बाईसवाँ दिन','आख़िरी दाँव')
NUM=[(2.05,.90,'७'),(2.93,.98,'१४'),(3.89,1.32,'२१')]
class Stamp:
    def __init__(q,txt):
        q.rgb,q.m=goldtext(txt,300);q.sub=line([('दिन',F(SER,92),GOLD)],30,10)
    def __call__(q,fr,t,life):
        z=1+.55*math.exp(-t*20);h,w=q.m.shape;k=min(1,(t+.05)/.08)*min(1,max(0,life-t)/.12);cx,cy=100+(w-160)/2,800
        M=np.float32([[z,0,cx-z*w/2],[0,z,cy-z*h/2]]);A=cv2.warpAffine(q.m,M,(W//2+200,H));R=cv2.warpAffine(q.rgb,M,(W//2+200,H));g=cv2.GaussianBlur(cv2.resize(A,(290,270)),(0,0),16);g=cv2.resize(g,(W//2+200,H)).astype(np.float32)/255*k
        r=fr[:,:W//2+200];a=(A.astype(np.float32)/255*k)[...,None];x=r*(1-.55*g[...,None])+g[...,None]*np.float32([70,38,8]);r[:]=np.clip(x*(1-a)+R*a,0,255).astype(np.uint8);blend(fr,q.sub,84,826,k)
def supers(fr,n,t):
    for a,b,im,y,x in SUP.get(n,()):
        if a<=t<b: 
            k=min(1,(t-a)/.35) if a>=0 else 1;k=min(k,max(0,(b-t)/.3));e=1-(1-k)**3;blend(fr,im,(W-im.shape[1])//2 if x is None else x-30+int((1-e)*-26),y-30,e)
NOBAN={'black','title','end'}
def seg_frames(n):
    i=NAMES[n];_,c,a,b,v=S[i];N_=nfr(S[i])
    if n=='black':
        for f in range(N_): yield np.zeros((H,W,3),np.uint8)
    elif n=='title': yield from title(N_)
    elif n=='end': yield from endcard(N_)
    elif v==0:
        fr=next(reader(c,a-.05,1,1))
        for f in range(N_): yield fr.copy()
    else: yield from reader(c,a,N_,v)
def title(N_):
    bg=list(reader('palms',3.7,55,1));bg=[cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(b,(480,270)),(0,0),7),(W,H)),alpha=.42) for b in bg[::1]]
    rgb,m=goldtext('चौथा युग',330);hh,ww=m.shape;em=Embers(150,4,70);subt=line([('बाबा सिद्ध चानो की कथा',F('Bold',74),(255,240,214,255))],40,12)
    def comp(fr,z,al,t):
        M=np.float32([[z,0,W/2-z*ww/2],[0,z,455-z*hh/2]]);A=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR);R=cv2.warpAffine(rgb,M,(W,H),flags=cv2.INTER_LINEAR);g=cv2.GaussianBlur(cv2.resize(A,(W//4,H//4)),(0,0),14);g=cv2.resize(g,(W,H))
        x0=-300+(t-.7)*1500;sw=np.exp(-((np.arange(W)-x0)/90.)**2)*.75
        fr=cv2.subtract(fr,np.repeat((g*.55*al).astype(np.uint8)[...,None],3,2));fr=cv2.add(fr,np.stack([g*.50*al,g*.27*al,g*.07*al],-1).astype(np.uint8))
        a=(A.astype(np.float32)/255*al)[...,None];lit=np.clip(R.astype(np.float32)*(1+sw[None,:,None]),0,255);return (fr*(1-a)+lit*a).astype(np.uint8)
    for f in range(N_):
        t=f/24;fr=bg[min(f//2,54)].copy();em.draw(fr,t,1)
        z=1.0+.9*math.exp(-t*13)+.012*t;fr=comp(fr,z,min(1,(f+1)/3),t)
        if f<4: fr=cv2.addWeighted(fr,1,np.full_like(fr,(255,226,170)),.5*(1-f/4),0)
        if t>1.68*1.0 and f>=40:
            k=min(1,(t-1.68)/.3);blend(fr,subt,(W-subt.shape[1])//2,690+int((1-k)*18),k)
            lw=int(330*min(1,(t-1.68)/.6));cv2.line(fr,(W//2-lw,690),(W//2+lw,690),(214,164,82),2,cv2.LINE_AA)
        yield cv2.addWeighted(fr,1,GR[f%6],.05,-6.4)
def endcard(N_):
    bg=[cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(b,(480,270)),(0,0),6),(W,H)),alpha=.34) for b in reader('bells',2,96,1)];tint=np.array([1.12,.86,.52],np.float32);bg=[np.clip(b*tint,0,255).astype(np.uint8) for b in bg]
    rgb,m=goldtext('चौथा युग',170);hh,ww=m.shape;em=Embers(90,8,45)
    L_=[(line([('भारत दर्शन',F('ExtraBold',78),GOLD)],40,12),430),(line([('Suzu Travels',F(INT,46),WH)],30,8),545),(line([('ऐसी ही कथाओं के लिए चैनल सब्सक्राइब कीजिए',F('SemiBold',44),WH)],30,8),660),(line([('भागवत पुराण में चाणूर की कथा अलग है। यह हिमाचल की लोक मान्यता है।',F('Medium',31),DIM)],24,6),860),(line([('सभी दृश्य ',F('Medium',28),DIM),('AI',F(INT,23),DIM),(' से बनाए गए हैं',F('Medium',28),DIM)],24,6),915)]
    for f in range(N_):
        t=f/24;fr=bg[min(f*2//3,95)].copy();em.draw(fr,t,.8);k=min(1,(f+4)/16);x=(W-ww)//2;y=250-hh//2;a=(m.astype(np.float32)/255*k)[...,None];r=fr[y:y+hh,x:x+ww];r[:]=(r*(1-a)+rgb*a).astype(np.uint8)
        for j,(im,yy_) in enumerate(L_): e=max(0,min(1,(t-.25-j*.22)/.4));blend(fr,im,(W-im.shape[1])//2,yy_-30+int((1-e)**2*14),e)
        yield cv2.addWeighted(fr,1,GR[f%6],.05,-6.4)
def lastframe(n):
    i=NAMES[n];_,c,a,b,v=S[i]
    if c is None: return None
    return next(reader(c,b-(.06 if v else .05),1,1))
def render(n,out=None,only=None):
    i=NAMES[n];N_=nfr(S[i]);f0=round(T[n]*24);xf=XF.get(n,0);prev=None
    if xf: 
        prev=lastframe(S[i-1][0]);pn=S[i-1][0]
    p=None
    if out: p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-g','48','-video_track_timescale','24000',out+'.part.mp4'],stdin=subprocess.PIPE)
    nums=[(a,l,Stamp(q)) for a,l,q in NUM] if n=='lapse' else ()
    for f,fr in enumerate(seg_frames(n)):
        if only is not None and f not in only: continue
        t=f/24
        if n not in('black','title','end'):
            fr=look(fr,n,f0+f)
        for a,l,q in nums:
            if a<=t<a+l: q(fr,t-a,l)
        if n!='freeze': fr=shake(fr,f0+f)
        if xf and f<xf and prev is not None:
            q=look(prev,pn,f0) if pn!='end' else prev;k=(f+1)/(xf+1);k=k*k*(3-2*k);fr=cv2.addWeighted(fr,k,q,1-k,0)
        k=1.
        if n in FI: k=min(k,(f+1)/FI[n])
        if n in FO and FO[n]: k=min(k,(N_-f)/FO[n])
        if n=='gopen' and t>5.35: k=max(0,1-(t-5.35)/.25)
        if n=='end': k=min(k,(N_-f)/20)
        if k<1: fr=cv2.convertScaleAbs(fr,alpha=max(0,k))
        supers(fr,n,t)
        if n not in NOBAN: blend(fr,BAN,30,18,.88*(min(1,(t+.01)/.6) if n in('feet','host1') else 1)*(k if n in('gopen',) else 1))
        if only is not None: cv2.imwrite(f'st_{n}_{f}.jpg',fr[...,::-1],[1,90])
        if p: p.stdin.write(fr.tobytes())
        if only is not None and f>=max(only): break
    if p: p.stdin.close();assert p.wait()==0;os.rename(out+'.part.mp4',out)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for q in sys.argv[2:]: n,t=q.split(':');render(n,only=[int(float(t)*24)])
    else:
        os.makedirs('seg',exist_ok=True)
        for n in sys.argv[2:] or [s[0] for s in S]:
            o=f'seg/{NAMES[n]:02d}_{n}.mp4';i=NAMES[n];need=[S[i][1]]+([S[i-1][1]] if XF.get(n) else [])
            if any(c and not os.path.exists(f'src/{c}.mp4') for c in need): print('wait',n,flush=True);continue
            if not os.path.exists(o): render(n,o);print(n,flush=True)

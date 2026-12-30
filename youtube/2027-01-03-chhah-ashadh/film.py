"""render shots: python3 film.py worker_i workers  |  python3 film.py still id:sec ..."""
import sys,os;sys.path.insert(0,'/home/claude/ns')
R='/home/claude/kh';sys.path.insert(0,R)
import tl;from kit import *;import terra as TR
FPS=24;W,H=1920,1080;f32=np.float32;BAR=138
HANS='खैट पर्वत की आछरियाँ'
def once(k,f,_c={}):
    if k not in _c:_c[k]=f()
    return _c[k]
class Clip:
    """720p clip read by time; frames cached; fractional times are blended"""
    def __init__(s,n):s.c=cv2.VideoCapture(f'{R}/c/{n}.mp4');s.n=int(s.c.get(7));s.fps=s.c.get(5);s.i=-1;s.b={}
    def raw(s,i):
        i=min(max(i,0),s.n-1)
        if i in s.b:return s.b[i]
        if i<=s.i or i>s.i+40:s.c.set(1,i);s.i=i-1
        while s.i<i:
            ok,f=s.c.read();s.i+=1
            if not ok:f=next(reversed(s.b.values()));break
            s.b[s.i]=f
            while len(s.b)>6:s.b.pop(next(iter(s.b)))
        return f
    def at(s,t):
        x=t*s.fps;i=int(math.floor(x+1e-6));u=x-i
        a=s.raw(i)
        if u<.04 or i+1>=s.n:return a
        return cv2.addWeighted(a,1-u,s.raw(i+1),u,0)
def place(f,z,cx,cy,rot=0,sx=0,sy=0):
    """window of the source, zoomed, to 1920x1080 with gentle detail"""
    h,w=f.shape[:2];k=W/w*z;cx=min(max(cx,.5/z),1-.5/z);cy=min(max(cy,.5/z),1-.5/z);c,s=math.cos(rot),math.sin(rot);M=np.array([[k*c,-k*s,0],[k*s,k*c,0]],float);p=M[:,:2]@np.array([cx*w,cy*h]);M[:,2]=[W/2-p[0]+sx,H/2-p[1]+sy]
    o=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);b=cv2.GaussianBlur(o,(0,0),1.9);return cv2.addWeighted(o,1.55,b,-.55,0)
def curve(lift,g,gain):
    x=np.arange(256)/255.;y=np.clip(x*gain,0,1)**g;y=y*y*(3-2*y)*.42+y*.58;return np.clip((lift+(1-lift)*y)*255,0,255)
LOOKS={'n':((.004,1.10,.97),(.002,1.12,.93),(.006,1.10,.93),.88),  # b,g,r curves, saturation
       'c':((.012,1.02,1.0),(.004,1.12,.93),(.002,1.24,.88),.78),'red':((.0,1.5,.62),(.0,1.55,.58),(.012,1.0,1.02),.55)}
def grade(f,look,ex):
    ex=ex*1.15;k=(look,round(ex,2));L=once(('lut',)+k,lambda:np.stack([curve(l,g,a*ex) for l,g,a in LOOKS[look][:3]],1).astype(np.uint8)[None].reshape(1,256,3));sa=LOOKS[look][3]
    g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=cv2.addWeighted(f,sa,g,1-sa,0);return cv2.LUT(f,L)
def nz():
    def g():
        r=np.random.default_rng(7);t=lambda s,a:cv2.GaussianBlur(np.tile(r.normal(size=(270,480)).astype(f32),(3,3)),(0,0),s)[270:540,480:960]*a
        a=t(34,34)+t(12,6)+t(5,1.6);return (a-a.min())/(a.max()-a.min())
    return once('nz',g)
def fog(f,T,g=.22,col=(120,112,104),y0=.25,sp=9):
    a=nz();r=lambda d:np.roll(a,-int(d),1);d=T*sp;q=(r(d)*(1-d%1)+r(d+1)*(d%1))*np.roll(a[::-1],int(T*sp*.6),1);m=np.clip((q*4-.70)*1.6,0,1)*np.clip((np.linspace(0,1,270)-y0)/(1-y0),0,1)[:,None]**.8*g
    m=cv2.resize(m.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];return (f*(1-m)+np.array(col,f32)*m).astype(np.uint8)
def rain(f,T,g=.5):
    r=once('rain',lambda:np.random.default_rng(4).uniform(0,1,(420,4)));l=np.zeros((H//2,W//2),np.uint8)
    for x,y,z,p in r:
        v=900+900*z;Y=(y*700+v*T)%700-60;X=x*W/2-Y*.10;n=14+26*z;cv2.line(l,(int(X*4),int(Y*4)),(int((X-n*.10)*4),int((Y+n)*4)),int(70+130*z),1,cv2.LINE_AA,2)
    l=cv2.resize(l,(W,H));return cv2.add(f,cv2.cvtColor((l*g).astype(np.uint8),cv2.COLOR_GRAY2BGR))
_G=[np.random.default_rng(i).normal(0,1,(H//2+64,W//2+64)).astype(f32) for i in range(6)]
def finish(f,i,bar=1.,vig=.62,grain=3.0):
    v=once('vig',lambda:(lambda r:np.clip(1-vig*np.clip(r-.42,0,None)**1.7,0,1).astype(f32)[...,None])(np.sqrt(np.linspace(-1,1,W)[None]**2*.85+np.linspace(-1,1,H)[:,None]**2*.7)));g=_G[i%6];dx,dy=(i*37)%64,(i*53)%64;n=cv2.resize(g[dy:dy+H//2,dx:dx+W//2],(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*grain
    o=np.clip(f*v+n,0,255).astype(np.uint8);b=int(BAR*bar)
    if b>0:o[:b]=0;o[H-b:]=0
    return o
BL=np.array
def tx(f,*a,**k):text(f,*a,**k)   # lettering colours are symmetric enough; frames are BGR so swap
def bgr(c):return c[::-1]
CREAM=bgr((244,236,220));BLOOD=bgr((214,40,34));AMB=bgr((255,196,104))
def flat(s,font,size,col,glow_=None):
    """text layer (h,w,1 mask) centred helper"""
    def g():
        ft=F(font,size);x0,y0,x1,y1=ImageDraw.Draw(Image.new('L',(8,8))).textbbox((0,0),s,font=ft,anchor='ls');w=int(x1-x0)+80;h=int(y1-y0)+80;m=Image.new('L',(w,h));ImageDraw.Draw(m).text((40-x0,40-y0),s,font=ft,fill=255,anchor='ls');return np.array(m)
    return once(('flat',s,font,size),g)
def stamp(f,m,x,y,col,a=1.,add=False):
    """mask m centred at x,y"""
    if a<=.004:return
    h,w=m.shape;x0=int(round(x-w/2));y0=int(round(y-h/2));X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    q=(m[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(f32)/255*a)[...,None];r=f[Y0:Y1,X0:X1];r[:]=np.clip(r+np.array(col,f32)*q if add else r*(1-q)+np.array(col,f32)*q,0,255).astype(np.uint8)
def soft(m,s,g=1.):
    p=int(s*3);return np.clip(cv2.GaussianBlur(cv2.copyMakeBorder(m,p,p,p,p,cv2.BORDER_CONSTANT),(0,0),s).astype(f32)*g,0,255).astype(np.uint8)
def dark(f,x,y,rx,ry,a):
    X,Y=once('uv',lambda:np.meshgrid(np.arange(0,W,4,dtype=f32),np.arange(0,H,4,dtype=f32)));m=np.exp(-((X-x)/rx)**2-((Y-y)/ry)**2)*a;f[:]=(f*(1-cv2.resize(m,(W,H)))[...,None]).astype(np.uint8)
def line(f,s,x,y,size,a,col=CREAM,font='M',sh=.75):
    m=flat(s,font,size,col);k=('sh',s,font,size);sm_=once(k,lambda:soft(m,max(4,size*.13),1.7));stamp(f,sm_,x,y+2,(0,0,0),a*sh);stamp(f,m,x,y,col,a)
def ripple(f,t,cx,cy,amp,lam=46.,v=220.,dec=.0035,y0=0):
    X,Y=once('grid',lambda:np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)));dx,dy=X-cx,(Y-cy)*2.6;r=np.sqrt(dx*dx+dy*dy)+1e-3;q=amp*np.sin((r-v*t)/lam*6.283)*np.exp(-r*dec)*np.clip((v*t+60-r)/120,0,1)*(Y>=y0);return cv2.remap(f,X+dx/r*q,Y+dy/r*q*.6,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def number(n,u,d,T,i):
    """countdown: the figure stands on black water; nine footprints of light"""
    s={5:'5',3:'3',1:'1'}[n];f=np.zeros((H,W,3),np.uint8);yy=np.linspace(0,1,H,dtype=f32)[:,None,None];f[:]=np.clip(np.array((30,17,12),f32)*np.exp(-((yy-.56)/.16)**2)*1.7+np.array((9,5,4),f32),0,255)
    m=flat(s,'R',560,CREAM);a=sm(u/.35)*(1-sm((u-d+.3)/.3));k=1+.05*u/d
    if k>1.001:m=cv2.resize(m,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
    fl=1-.35*(math.sin(u*31)>.93)-.5*(.18<u<.24);X=W/2-190;base=620;h=m.shape[0]
    stamp(f,once(('nb',n,round(k,2)),lambda:soft(m,42,1.1)),X,base-h/2+40,(30,26,150),a*fl*.75,True);stamp(f,m,X,base-h/2+40,bgr((226,44,36)),a*fl)
    line(f,'दिन बाकी',W/2+190,520,132,sm((u-.35)/.4)*(1-sm((u-d+.3)/.3)),CREAM,'X')
    r=f[:base][::-1][:H-base];f[base:]=np.clip(f[base:]+r[:H-base]*np.linspace(.55,.05,H-base,dtype=f32)[:,None,None],0,255).astype(np.uint8);f=ripple(f,u+.2,W/2-190,base+40,9,60,260,.0016,base+1);return fog(f,T,.35,(70,52,44),.30)
class Land:
    def __init__(s,look,keys,**k):s.sc=TR.Scene('khait',look,ex=1.55,**k);s.k=keys;s.p=None
    def at(s,u):
        if s.p is None:s.p=s.sc.proc(W,H)
        K=s.k;x=u*(len(K)-1);i=min(int(x),len(K)-2);t=x-i;c=[]
        g=lambda j:K[min(max(j,0),len(K)-1)];o=[.5*(2*b+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3) for a,b,c_,d in zip(g(i-1),g(i),g(i+1),g(i+2))];return TR.frame(s.p,(*s.sc.safe(s.sc.orbit(*o)),44,u*8,1,0,-1e4,0),W,H,len(s.sc.pts))[0]
LAND=dict(land=lambda:Land('dawn',[(78.60,30.52,15500,5200,20,0),(78.61,30.50,12500,3300,42,0),(78.62,30.49,9800,2300,58,0)],cloud=(2300,.62),det=.7),
 way=lambda:Land('night',[(78.57,30.47,15500,5200,30,0),(78.60,30.50,13000,4300,18,0),(78.62,30.53,11000,3500,6,0)],cloud=(2100,.5),det=.7,sna=.0),
 khn=lambda:Land('dawn',[(78.62,30.52,16500,5400,-34,0),(78.61,30.52,14500,4700,-24,0)],cloud=(2200,.7),det=.7))
CL={}
def shot(q,u,T,i):
    """BGR frame of shot q at u seconds"""
    d=q['dur'];x=u/d;fx=q['fx'];n=q['clip']
    if n in('@5','@3','@1'):return finish(number(int(n[1]),u,d,T,i),i)
    if n=='@black':return np.zeros((H,W,3),np.uint8)
    if n=='@card':return card(u,d,T,i)
    if n[0]=='@':
        k=n[1:];L_=once(('land',k),LAND[k]);f=L_.at(x)
        if k=='way':f=grade(f,'c',1.35);f=fog(f,T,.5,(70,58,54),.1,14)
        else:f=grade(f,'c' if k=='khn' else 'n',.95);f=fog(f,T,.5 if k=='khn' else .42,(176,168,160),.0,14)
        if k=='land':
            a=sm((u-.8)/.6)*(1-sm((u-d+.5)/.5));line(f,'बगूड़ी',W/2,560,190,a,CREAM,'R');line(f,'टिहरी गढ़वाल, उत्तराखंड',W/2,690,54,sm((u-1.2)/.6)*(1-sm((u-d+.5)/.5)),AMB,'S')
        if k=='way':line(f,'रैथल का रास्ता',W/2,590,120,sm((u-2.9)/.6)*(1-sm((u-5.2)/.5)),CREAM,'R')
        return finish(f,i)
    if n not in CL:
        if len(CL)>2:CL.pop(next(iter(CL)))
        CL[n]=Clip(n)
    ts=q['a']+u*q['sp']
    if 'W' in fx:ts=q['a']+(u if u<2.6 else 2.6+(1-math.exp(-(u-2.6)*2.2))/2.2*1.0) *.68   # the fall slows down and stands still
    e=x if 'W' not in fx else x;z=q['z'][0]+(q['z'][1]-q['z'][0])*(e*e*(3-2*e)*.35+e*.65);cx=q['c'][0]+(q['c2'][0]-q['c'][0])*sm(x);cy=q['c'][1]+(q['c2'][1]-q['c'][1])*sm(x)
    hx=math.sin(T*.7)*.0016+math.sin(T*1.9+1)*.0007;hy=math.sin(T*.9+2)*.0014;sx=sy=0
    for a,g in HIT.get(q['id'],()):
        if 0<=u-a<.6:w=math.exp(-(u-a)*8)*g;sx+=w*22*math.sin((u-a)*61);sy+=w*16*math.sin((u-a)*47+1)
    f=place(CL[n].at(ts),max(z,1.012+abs(sx)/900),cx+hx,cy+hy,0,sx,sy);ex=q['ex']
    if 'Z' in fx:ex*=1+.0
    f=grade(f,q['look'],ex)
    if 'R' in fx:f=rain(f,T,.55)
    if 'F' in fx:f=fog(f,T,.30)
    if 'H' in fx:                                  # everything stops: colour drains
        g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);k=.55*sm(u/2.2);f=cv2.addWeighted(f,1-k,g,k*.86,0)
    if 'T' in fx:f=ttl(f,u,d,T)
    if 'P' in fx:                                  # the date burns itself on the almanac
        a=sm((u-3.75)/.5)*(1-sm((u-d+.4)/.4))
        if a>0:dark(f,1330,420,520,260,.62*a);k=1+.05*math.sin(T*11)*math.sin(T*5.3);m=flat('6 आषाढ़','R',210,AMB);stamp(f,once('pg',lambda:soft(m,26,1.3)),1330,430,(20,80,190),a*k*.8,True);stamp(f,m,1330,430,bgr((255,206,130)),a)
    if 'K' in fx:
        a=sm((u-.45)/.5)*(1-sm((u-d+.45)/.45));dark(f,W/2,420,760,260,.5*a);line(f,'खैट पर्वत',W/2,430,210,a,CREAM,'R')
    if 'N' in fx:
        a=sm((u-1.75)/.35)*(1-sm((u-d+.35)/.35));dark(f,470,560,560,330,.6*a);line(f,'आछरी',470,560,230,a,bgr((236,60,48)),'R')
    for c,s_ in(('1','1'),('5','5')):
        if c in fx:
            t0={'1':.35,'5':.15}[c];a=sm((u-t0)/.3)*(1-sm((u-t0-3.6)/.6));dots(f,int(c),u-t0,a)
    if '6' in fx:
        k=5+sum(u>=v for v in N678);dots(f,k,u-(N678[max(0,k-6)] if k>5 else 0),sm(u/.3)*(1-sm((u-d+.3)/.3)))
    if q['id']=='nine1':dots(f,8 if u<N9 else 9,u-N9 if u>=N9 else 9,sm(u/.2)*(1-sm((u-d+.35)/.35)))
    if q['id']=='fee':
        k=sum(u>=v for v in STEP);
        if k:dots(f,k,u-STEP[k-1],1-sm((u-d+.35)/.35))
    a=1.
    if q['id']=='take':a=sm(u/1.1)
    if q['id']=='end':a=1-sm((u-d+.10)/.10)
    if q['id']=='q3':a=1-sm((u-d+.9)/.9)
    if q['id']=='emp':a=1.
    if a<1:f=(f*a).astype(np.uint8)
    for a_,g in FLASH.get(q['id'],()):
        if 0<=u-a_<.3:k=g*math.exp(-(u-a_)*11);f=np.clip(f.astype(f32)*(1+k)+k*26,0,255).astype(np.uint8)
    return finish(f,i)
N678=(.35,1.45,2.55);N9=1.95;STEP=(.55,1.0,1.45,1.9,2.35,2.8,3.25,3.7,4.15)
HIT=dict(eyes0=[(1.95,1.)],goat1=[(.35,.5)],eyes1=[(1.55,1.1)],bell=[(.35,.7)],pil2=[(.1,.5)],dru=[(.62,.5)],whi=[(1.2,.8)],title=[(.7,.8)],ank=[(3.5,.8)])
FLASH=dict(bell=[(.3,1.4),(3.6,.9)],eyes0=[(1.95,.35)],eyes1=[(1.55,.35)])
def dots(f,k,u,a):
    """nine notes: small lights in the lower bar edge"""
    if a<=0:return
    for j in range(9):
        x=W/2+(j-4)*58;y=868;on=j<k;p=math.exp(-u*5) if on and j==k-1 else 0
        dark_=(18,18,20);r=6+(4*p if on else 0);l=f[y-60:y+60,int(x)-60:int(x)+60]
        if on:
            Y,X=np.ogrid[-60:60,-60:60];g=np.exp(-(X*X+Y*Y)/(150.+900*p))[...,None]*(.75+.9*p)*a;l[:]=np.clip(l+g*np.array((50,60,225),f32),0,255).astype(np.uint8)
        o=l.copy();cv2.circle(o,(60*8,60*8),int(r*8),(70,80,250) if on else (150,146,142),-1 if on else 1,cv2.LINE_AA,3);l[:]=cv2.addWeighted(o,a*(1 if on else .55),l,1-a*(1 if on else .55),0)
def ttl(f,u,d,T):
    a=sm((u-.62)/.25)*(1-sm((u-d+.7)/.6));dark(f,W/2,520,1100,420,.62*sm(u/.8))
    m=flat('6 आषाढ़','R',330,CREAM);w=12*math.exp(-(u-.62)*2.2) if u>.62 else 0;k=1.0+.035*u/d
    l=np.zeros_like(f);stamp(l,once('t1',lambda:soft(m,48,1.5)),W/2,500,(22,18,150),1,True);stamp(l,m,W/2,500,bgr((238,52,40)),1)
    if w>.2:l=ripple(l,u,W/2,520,w,70,320,.0012)
    l=cv2.warpAffine(l,np.array([[k,0,W/2*(1-k)],[0,k,500*(1-k)]]),(W,H));f=np.clip(f.astype(f32)*(1-np.clip(l.max(2,keepdims=True)/150.,0,1)*a)+l*a,0,255).astype(np.uint8)
    b=sm((u-2.0)/.6)*(1-sm((u-d+.7)/.6));line(f,HANS,W/2,740,76,b,CREAM,'X');line(f,'गढ़वाल की लोकगाथा   •   सांकेतिक दृश्य, AI से बने',W/2,836,36,sm((u-2.6)/.6)*(1-sm((u-d+.7)/.6)),bgr((214,206,194)),'S');return f
def card(u,d,T,i):
    c=CL.setdefault('ridge',Clip('ridge')) if 'ridge' in CL else CL.setdefault('ridge',Clip('ridge'));f=grade(place(c.at(.3+u*.28),1.12+.05*u/d,.5,.42),'c',.72);f=fog(f,T,.4);a=sm(u/1.0);f=(f*a*.72).astype(np.uint8)
    line(f,'यह गढ़वाल की लोकगाथा है। आज भी गाई जाती है।',W/2,218,50,sm((u-.6)/.6),CREAM,'M');line(f,'संवाद, रातों के दृश्य और सुनाने वाली की कल्पना हमारी है।',W/2,286,36,sm((u-1.1)/.6),bgr((206,200,190)),'S')
    line(f,'आपके गाँव में ऐसी कौन सी कथा सुनाई जाती है? कमेंट में लिखिए।',W/2,884,46,sm((u-1.8)/.6),AMB,'M');return finish(f,i)
# subtitles in the lower bar
def subs():
    import json
    TXT=json.load(open(f'{R}/subs.json')) if os.path.isfile(f'{R}/subs.json') else [];return TXT
def sub(f,T):
    for a,b,s in once('subs',subs):
        if a<=T<b:
            m=flat(s,'S',54,CREAM);k=min(1,(T-a)/.12,(b-T)/.12);
            if m.shape[1]>W-80:m=cv2.resize(m,None,fx=(W-80)/m.shape[1],fy=(W-80)/m.shape[1],interpolation=cv2.INTER_AREA)
            stamp(f,m,W/2,H-BAR/2-2,CREAM,k*.95);break
def frame(q,j):
    u=j/FPS;T=q['t']+u;i=int(round(T*FPS));f=shot(q,u,T,i)
    if q['cut'] and u<q['cut']:
        p=tl.S[tl.S.index(q)-1];k=sm((u+1/FPS)/q['cut']);f=cv2.addWeighted(f,k,shot(p,min(p['dur']+u,p['dur']+q['cut']),T,i),1-k,0)
    sub(f,T);return f
def render(q):
    o=f"{R}/seg/{q['id']}.mp4";n=int(round(q['dur']*FPS));pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-threads','2',o+'.t.mp4'],stdin=subprocess.PIPE)
    for j in range(n):pr.stdin.write(frame(q,j).tobytes())
    pr.stdin.close();assert pr.wait()==0;os.replace(o+'.t.mp4',o)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for k in sys.argv[2:]:
            a,b=k.split(':');cv2.imwrite(f'{R}/st_{a}_{b}.jpg',cv2.resize(frame(tl.SH[a],int(float(b)*FPS)),(960,540),interpolation=cv2.INTER_AREA),[1,88])
    elif sys.argv[1]=='only':
        for k in sys.argv[2:]:render(tl.SH[k]);print(k,flush=True)
    else:
        a,n=int(sys.argv[1]),int(sys.argv[2])
        for j,q in enumerate(tl.S):
            if j%n==a and not os.path.isfile(f"{R}/seg/{q['id']}.mp4"):render(q);print(q['id'],flush=True)

import cv2,numpy as np,subprocess,sys,os,json
import ov,fix
from edl import *
os.makedirs('seg',exist_ok=True)
B1=ov.band('राजस्थान की लोक-कथा · किरदार काल्पनिक · दृश्य AI से बने')
BP={'P1':ov.band('Daniel Villafruela / Wikimedia Commons, CC BY-SA',True),'P2':ov.band('Clément Bardot / Wikimedia Commons, CC BY-SA',True)}
B2=ov.band('राजस्थान की लोक-कथा · दृश्य AI से बने')
P0=T[[e[0] for e in E].index('P1')]
ITEMS=[] # (t0,t1,img,x,y,kind)
for c,a,b,s,t in SUB:
    im=ov.text_img(t,78 if len(t)<24 else 70,ov.GOLD if s==OFF else ov.CYAN);ITEMS.append((at(c,a),at(c,b),im,0,1560-im.shape[0],'sub'))
for a,b,t in [(0.05,2.0,'कहते हैं, उस दिन के बाद'),(2.0,4.05,'बुलेट को वहाँ से किसी ने नहीं हटाया।'),(4.45,7.75,'वो आज भी पाली-जोधपुर हाईवे पर खड़ी है…'),(7.75,8.95,'काँच के अंदर!')]:
    im=ov.text_img(t,70,ov.WHITE);ITEMS.append((P0+a,P0+b,im,0,1590-im.shape[0],'sub'))
h1=ov.text_img('थाने से भाग जाने वाली',74,ov.WHITE);h2=ov.text_img('बुलेट!',150,ov.GOLD,stroke=10)
ITEMS+=[(0.0,2.17,h1,0,205,'hook'),(0.0,2.17,h2,0,288,'hook')]
def cd(t0,t1,s): ITEMS.append((t0,t1,ov.card(s),44,190,'card'))
cd(4.8,7.6,'1988 · एक थाना, पाली')
cd(at('s2',.7),at('s2',4.3),'अगली सुबह · वही पेड़, जहाँ हादसा हुआ था')
cd(at('s3',2.6),at('s3',4.4),'उसी दोपहर, थाने में')
cd(at('s4',.35),at('s4',4.0),'उस रात')
cd(at('s5',.95),at('s5',3.9),'रात 2 बजे')
cd(at('s7',.55),at('s7',3.8),'सुबह होते ही…')
cd(P0+.1,P0+4.4,'आज · असली बुलेट, RNJ 7773')
cd(P0+4.65,P0+8.8,'ओम बन्ना धाम, चोटिला (पाली)')
def ease(x): x=np.clip(x,0,1);return x*x*(3-2*x)
LUT={}
def lut(g,c):
    k=(g,c)
    if k not in LUT: x=np.arange(256)/255.;y=x**g;y=y+(c*(y-.5)*(1-np.abs(2*y-1)));LUT[k]=(np.clip(y,0,1)*255).astype(np.uint8)
    return LUT[k]
GR={'s5':(.72,.12),'s6':(.84,.10),'s4':(.88,.08),'s1b':(.92,.10),'s1c':(.92,.10)}
PH={}
def photo(p,u):
    if p not in PH: PH[p]=cv2.imread({'P1':'ph/bike.jpg','P2':'ph/ob_big.jpg'}[p])
    im=PH[p];H0,W0=im.shape[:2];e=ease(u)
    if p=='P1': h=2540-260*e;cx=(.335+.235*e)*W0;cy=H0*.5
    else: h=2560*(1100/2560)**e;cx=(.47+(.262-.47)*e)*W0;cy=H0*(.5+(.80-.5)*e)
    w=h*W/H;x=np.clip(cx-w/2,0,W0-w);y=np.clip(cy-h/2,0,H0-h);M=np.float32([[W/w,0,-x*W/w],[0,H/h,-y*H/h]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if h>H else cv2.INTER_CUBIC)
def frames(i):
    n,a,b,z,cx,cy,_=E[i];N=round((b-a)*FPS)
    if n[0]=='P':
        for k in range(N): yield photo(n,k/(N-1))
        return
    p=subprocess.Popen(['ffmpeg','-v','quiet','-ss',f'{a:.3f}','-i',f'raw/{n}_720.mp4','-frames:v',str(N),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    for k in range(N):
        d=p.stdout.read(720*1280*3);f=np.frombuffer(d,np.uint8).reshape(1280,720,3).copy() if len(d)==720*1280*3 else last;last=f.copy()
        if n=='s8' and a+k/FPS<5.3: fix.nametag(f,x1=.45 if a<3 else .62,y0=.30 if a<3 else .55)
        if n=='s3' and a<4: fix.armpatch(f,(.80,.22,.99,.42))
        if n in('s2',) and a<4.5: f[1150:]=f[1150:]
        zz=z*(1.012+.02*k/N);w=720/zz;h=1280/zz;x=np.clip(cx*720-w/2,0,720-w);y=np.clip(cy*1280-h/2,0,1280-h);s=W/w
        g=cv2.warpAffine(f,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_CUBIC)
        bl=cv2.GaussianBlur(g,(0,0),1.6);g=cv2.addWeighted(g,1.45,bl,-.45,0)
        if n in GR: g=cv2.LUT(g,lut(*GR[n]))
        yield g
def compose(fr,t,n):
    b=BP.get(n,B2 if n=='s10b' else B1);ov.blend(fr,b,0,H-b.shape[0])
    for t0,t1,im,x,y,k in ITEMS:
        if t0-1e-6<=t<t1:
            a=1. if k=='sub' and t-t0>.08 else min(1,(t-t0)/.10+.35);
            if k=='hook': a=min(1,(t1-t)/.25)
            if k=='card': a=min(1,(t-t0)/.2+.1,(t1-t)/.2+.05)
            dx=int(-60*(1-ease((t-t0)/.22))) if k=='card' else 0;dy=int(16*(1-ease((t-t0)/.12))) if k=='sub' else 0
            ov.blend(fr,im,x+dx,y+dy,a)
    return fr
def seg(i):
    out=f'seg/{i:02d}.mp4';tmp=out+'.t.mp4'
    q=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-g','48','-threads','2',tmp],stdin=subprocess.PIPE)
    for k,f in enumerate(frames(i)): q.stdin.write(compose(f,T[i]+k/FPS,E[i][0]).tobytes())
    q.stdin.close()
    if q.wait()==0: os.replace(tmp,out)
def still(t,scale=.3):
    i=max(j for j in range(len(E)) if T[j]<=t+1e-6);k=round((t-T[i])*FPS)
    for j,f in enumerate(frames(i)):
        if j==k: return cv2.resize(compose(f,t,E[i][0]),None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2].split(',')];r=[still(t) for t in ts];c=int(sys.argv[3]) if len(sys.argv)>3 else 7
        while len(r)%c: r.append(np.zeros_like(r[0]))
        cv2.imwrite('still.jpg',np.vstack([np.hstack(r[k:k+c]) for k in range(0,len(r),c)]))
    else:
        for i in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(E))): seg(i)

"""the vertical short: python3 sh/s.py prev OUT t t ... | python3 sh/s.py A B OUT.mp4 (seconds)"""
import os,sys,json,math
os.environ['VERT']='1';os.chdir('/home/claude/rday');sys.path.insert(0,'/home/claude/rday');a_=sys.argv;sys.argv=['x','none']
src=open('rd.py').read();src=src[:src.index("if __name__=='__main__'")].replace("exec(open('rparts.py').read())","");exec(src);sys.argv=a_
LD=.3;END=94.0;W0=json.load(open('sh/w0.json'))
PH=lambda n,**k:once('p_'+n+str(k),lambda:Pho(n,maxw=2800,**k))
def flag(t,d,T):
    im=once('fl',lambda:cv2.resize(cv2.imread('ph/flag1.jpg')[...,::-1],(3320,2198),interpolation=cv2.INTER_CUBIC));z=1.0+.06*t/d;w,h=W/z,H/z;x0,y0=850+40*t/d,(2198-h)*.25
    X,Y=once('gr',lambda:np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)));mx=X/z+x0;my=Y/z+y0;r=np.clip((mx-955)/1240,0,1);p=mx*.0076-T*6.2;dy=r*34*np.sin(p)+r*13*np.sin(mx*.0152-T*9.6+1);dx=r*14*np.sin(p*.9+1.2);o=cv2.remap(im,mx+dx,my+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)
    b=(o[...,2]>o[...,0]*1.25)&(o[...,2]>120);m=cv2.GaussianBlur((1-b.astype(f32)),(0,0),3)*r;o*=(1+.15*m*np.sin(p+.9))[...,None];return grade(np.clip(o,0,255).astype(np.uint8),'')
flag.cr=CR('flag1')
def lit(t,d,T,t0=79.0,sp=1.1):
    HH,WW=1530,2720;im=once('br',lambda:cv2.resize(cv2.imread('ph/ai_br.jpg')[...,::-1],(WW,HH)).astype(f32));dk=once('brd',lambda:_dark(im));u=sm(t/max(d,.1));w=lerp(840,640,u);h=w*H/W;M=np.float32([[W/w,0,-(WW*.5-w/2)*W/w],[0,H/h,-(HH*.5-h/2)*H/h]]);k=(T-t0)/sp
    if k<=0:q=dk
    elif k>=1.6:q=im
    else:R=once('brr',lambda:np.hypot((np.arange(WW)[None]-WW/2)/620,(np.arange(HH)[:,None]-860)/900).astype(f32));m=np.clip((k*1.5-R)/.22,0,1)[...,None];fl=1+.3*np.exp(-((k*1.5-R)/.12)**2)[...,None];q=(dk*(1-m)+im*m)*fl
    return np.clip(cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR)*(1+.02*math.sin(T*7)),0,255).astype(np.uint8)
lit.cr=CR('ai_br')
def oA(f,T,C):line3(f,C,D.KP[1:],(255,150,40),14,min(1,.15+.85*sm(T/2.6)),.05)
def oB(f,T,C):
    P=[(-6,.2),(-1.5,1.0),(.6,3.0),(3.4,2.4),(5.2,1.1),(6.0,-.2)];v=line3(f,C,P,(255,150,40),15,sm((T-5.7)/1.9),.06)
    if v and T<7.9:disc(f,v[0],v[1],80,(255,210,140),1.)
    pin(f,T,C,0,0,'इंडिया गेट',5.8,99,60,150,(255,255,255),z=.8);pin(f,T,C,*STAD,'ध्यानचंद स्टेडियम',7.6,99,66,230,z=.2)
spB=lambda T:1-sm((T-5.6)/.8)
m_=dict(mi=.12,step=2.0)
S=[(-9,d3('kv',0,3.2,oA,haze=.012),0),
 (4.05,ph('ai_b',(.19,.60,.30),(.19,.55,.26),'',dx=.03,mo=.4),0),(5.55,d3('sv',0,3,oB,sep=spB),.25),
 (10.0,hf('v_tkt'),0),(15.75,hf('v_sale'),0),
 (34.35,ph('aerial25',(.50,.50,.40),(.50,.52,.31),'w',dx=.03),0),(36.35,ph('pt2',(.42,.55,.30),(.55,.55,.36),'',**m_),0),(38.95,ph('navy',(.42,.62,.34),(.55,.60,.28),'w',step=2.0),0),
 (41.15,ph('rf1',(.50,.55,.28),(.50,.55,.38),'w'),0),(43.1,ph('ai_hp',(.42,.50,.38),(.52,.50,.30),'w',pe=60),0),(44.75,ph('ai_tab',(.45,.50,.30),(.58,.50,.36),'w',pe=60),0),
 (46.15,hf('v_metro'),0),(53.9,hf('v_ban'),0),(58.65,flag,0),(61.8,hf('v_guns'),0),
 (68.8,ph('petals',(.60,.34,.36),(.52,.42,.30),'w',pe=110),0),(70.15,ph('pt1',(.50,.48,.28),(.52,.46,.36),'',**m_),0),(71.25,ph('ai_tab',(.66,.50,.30),(.52,.50,.36),'w',pe=60),0),(72.75,ph('ai_a',(.60,.32,.34),(.68,.30,.28),'',dx=.05),0),(74.55,ph('ai_a',(.56,.55,.30),(.60,.50,.38),'w'),0),
 (75.9,ph('rb1',(.45,.50,.34),(.55,.50,.30),'c'),0),(77.75,lit,.35),(82.75,None,.3)]
def endc(t,d,T):
    f=d3('kv',2.2,4.0,haze=.012)(t,d,T);f=(cv2.GaussianBlur(cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA),(0,0),2.2).astype(f32)*.42);f=np.ascontiguousarray(cv2.resize(f,(W,H)).astype(np.uint8))
    p=eo(t/.7);im=once('th',lambda:_card());k=(.80+.20*p)*(1+.012*math.sin(T*2.2));a=3.0*math.sin(T*1.1);h_,w_=im.shape[:2];M=cv2.getRotationMatrix2D((w_/2,h_/2),a,k);M[:,2]+=(W/2-w_/2,690+220*(1-p)-h_/2);q=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR);blit(f,q,0,0,min(1,p*1.4));return f
endc.cr=None
def _card():
    a=cv2.resize(cv2.imread('thumb_B.jpg')[...,::-1],(960,540),interpolation=cv2.INTER_AREA);h,w=660,1080;c=np.zeros((h,w,4),np.uint8);m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(60,60),(1020,600),255,-1);sh=cv2.GaussianBlur(m,(0,0),22);c[...,3]=(sh*.7).astype(np.uint8);cv2.rectangle(c,(50,50),(1030,610),(255,206,116,255),-1);c[60:600,60:1020,:3]=a;c[60:600,60:1020,3]=255;return c
S[-1]=(82.75,endc,.3)
def head(f,t,s,y,size,t0,t1,gold=True,col=WHITE,mode='pop',font=None):text(f,t,s,W/2,y,size,t0,t1,font or('R' if gold else 'X'),col,'c',gold=gold,mode=mode,i=.35,o=.2,sh=20)
def top(f,t,t0,t1,k=.6):
    if t0<=t<t1:g=np.clip(1-np.linspace(0,1,H)/.46,0,1)**1.0*k*inout(t,t0,t1,.3,.2);f[:]=(f*(1-g)[:,None,None]).astype(np.uint8)
def ov(f,t):
    top(f,t,-9,4.05,.55);head(f,t,'26 जनवरी की',360,150,-9,4.05);head(f,t,'पहली परेड',520,178,-9,4.05)
    if 2.55<=t<4.05:stampv(f,t,2.75,4.05)
    top(f,t,4.05,10,.5);head(f,t,'1950',430,300,4.05,5.6);head(f,t,'पहली परेड यहाँ हुई',350,110,7.7,10,False,SAF)
    top(f,t,34.35,46.1,.62);head(f,t,'टिकट न मिले तो',340,112,34.4,36.35,False);head(f,t,'2 चीज़ें मुफ़्त!',500,160,35.0,36.35)
    head(f,t,'1',420,260,36.35,41.15);head(f,t,'फ़ुल ड्रेस रिहर्सल',560,112,36.6,41.15,False);head(f,t,'पिछले साल: 23 जनवरी',670,80,39.0,41.15,False,SAF)
    head(f,t,'2',420,260,41.15,46.1);head(f,t,'भारत पर्व, लाल क़िला',560,106,41.4,46.1,False);head(f,t,'पिछले साल: एंट्री मुफ़्त',670,80,42.6,46.1,False,SAF)
    top(f,t,58.65,61.8,.35);head(f,t,'10:30',400,290,58.75,61.8)
    top(f,t,68.8,75.9,.45);head(f,t,'फूलों की बारिश',390,140,68.85,70.15);head(f,t,'18 टुकड़ियाँ',390,160,70.15,71.25);head(f,t,'झाँकियाँ',390,190,71.25,72.75);head(f,t,'29 विमान!',420,210,73.3,75.9)
    top(f,t,75.9,82.75,.45);head(f,t,'29 जनवरी की शाम',330,90,75.95,82.7,False,SAF);head(f,t,'बीटिंग रिट्रीट',480,168,76.6,82.7)
    if t>=82.75:
        head(f,t,'पूरा प्लान, डिटेल्ड वीडियो में',330,86,82.9,99,False);b=14*abs(math.sin((t-85.9)*3.4))
        if t>=86.2:
            head(f,t,'लिंक डिस्क्रिप्शन में',1150,112,86.2,99,False,(255,217,70));cv2.arrowedLine(f,(W//2,int(1195+b)),(W//2,int(1275+b)),(255,217,70),16,cv2.LINE_AA,tipLength=.45)
        if t>=88.6:head(f,t,'जय हिंद!',1500,210,88.6,99)
        head(f,t,'+91 70874 88961  •  suzutravels.com',1640,48,84.0,99,False)
def stampv(f,t,t0,t1):
    p=min(1,(t-t0)/.2)
    if t<t0:return
    k=2.6-1.6*p;im=once('stv',lambda:_st('यहाँ नहीं हुई थी!',118,(226,46,24)));sh=14*math.exp(-(t-t0-.2)*9)*math.sin((t-t0)*70) if t>t0+.2 else 0;q=im if k<=1.001 else cv2.resize(im,None,fx=k,fy=k);blit(f,q,W/2-q.shape[1]/2+sh,900-q.shape[0]/2,min(1,p*1.5))
COVER=False
# ---------- word captions
def chunks():
    w=[dict(x) for x in W0];w[0]['text']=w[0]['text'].split(']')[-1].strip();w=[x for x in w if x['text'].strip()];P_=[];c=[]
    for x in w:
        c.append(x)
        if x['text'].strip()[-1] in ',।!?':P_.append(c);c=[]
    if c:P_.append(c)
    ln=lambda q:len(' '.join(y['text'].strip(' ।,') for y in q));O=[]
    for p in P_:
        if O and ln(p)<=6 and ln(O[-1])+ln(p)<16 and O[-1][-1]['text'].strip()[-1]==',':O[-1]=O[-1]+p;continue
        n=max(1,-(-ln(p)//18))
        while True:      # best even split into n lines
            import itertools
            if n==1:best=[p]
            else:
                best=min(([p[i:j] for i,j in zip((0,)+k,k+(len(p),))] for k in itertools.combinations(range(1,len(p)),n-1)),key=lambda q:max(ln(z) for z in q))
            if max(ln(z) for z in best)<=21 or n>=len(p):break
            n+=1
        O+=best
    return O
CHK=chunks()
def cspr(ci,wi):
    k=('c',ci,wi)
    if k in _o:return _o[k]
    c=[x['text'].strip().rstrip('।') for x in CHK[ci]];c=[x.rstrip(',') for x in c];sz=104;ft=F('X',sz);sp=ft.getlength(' ')*1.15;ws=[ft.getlength(x) for x in c];tw=sum(ws)+sp*(len(c)-1)
    if tw>960:sz=int(104*960/tw);ft=F('X',sz);sp=ft.getlength(' ')*1.15;ws=[ft.getlength(x) for x in c];tw=sum(ws)+sp*(len(c)-1)
    im=Image.new('RGBA',(W,260),(0,0,0,0));d=ImageDraw.Draw(im);x=(W-tw)/2
    for i,(s,w_) in enumerate(zip(c,ws)):d.text((x,165),s,font=ft,fill=(255,214,50,255) if i==wi else (255,255,255,255),anchor='ls',stroke_width=11,stroke_fill=(8,10,20,255));x+=w_+sp
    _o[k]=np.array(im);return _o[k]
def caps(f,t):
    for i,c in enumerate(CHK):
        a=c[0]['start']-.05;b=min(c[-1]['end']+.25,(CHK[i+1][0]['start']-.05) if i+1<len(CHK) else 99)
        if a<=t<b and t<86.1:
            wi=max([j for j,x in enumerate(c) if x['start']-.05<=t] or [0]);im=cspr(i,wi);p=eo((t-a)/.14);k=.86+.14*p
            if k<.995:im=cv2.warpAffine(im,np.float32([[k,0,W/2*(1-k)],[0,k,130*(1-k)]]),(W,260))
            y=1390
            blit(f,im,0,y,min(1,.3+p));return
def frameV(t):
    i=max(j for j,s in enumerate(S) if s[0]<=t);t0,fn,xf=S[i];end=S[i+1][0] if i+1<len(S) else END;t0r=max(t0,-LD);f=fn(t-t0r,end-t0r,t)
    if xf and t<t0+xf:
        q=S[i-1];q0=max(q[0],-LD);g=q[1](t-q0,t0-q0+xf,t);a=sm((t-t0)/xf);f=cv2.addWeighted(f,a,g,1-a,0)
    k=(t-t0)/.1
    if i and not xf and 0<=k<1:f=np.clip(f.astype(f32)*(1+.5*(1-k)),0,255).astype(np.uint8)
    f=np.ascontiguousarray(f)
    if COVER:shade(f,'b',.4,.6);ov(f,t);return f
    shade(f,'b',.55,.58) if t<82.75 and fn.cr is not None else None;ov(f,t);caps(f,t)
    for (im,pad,asc,w),x in((spr('भारत दर्शन','M',36,GOLD,7),54),(spr('| Suzu Travels','S',30,WHITE,7),232)):blit(f,im,x-pad,128-pad-asc,.92)
    cr=getattr(fn,'cr',None)
    if cr and t<82.75:
        im,pad,asc,w=spr(cr,'S',24,DIM,5);blit(f,im,54-pad,166-pad-asc,.85)
    return f
if __name__=='__main__':
    if sys.argv[1]=='cover':
        COVER=True;cv2.imwrite(sys.argv[2],frameV(3.55)[...,::-1],[1,93])
    elif sys.argv[1]=='chk':print('\n'.join(f"{c[0]['start']:.1f} "+' '.join(x['text'] for x in c) for c in CHK))
    elif sys.argv[1]=='prev':
        O=[]
        for a in sys.argv[3:]:
            try:f=frameV(float(a))
            except Exception:
                import traceback;traceback.print_exc();f=np.zeros((H,W,3),np.uint8)
            f=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA);cv2.putText(f,a,(200,14),0,.42,(255,255,0),1);O.append(f)
        while len(O)%9:O.append(np.zeros_like(O[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(O[i:i+9]) for i in range(0,len(O),9)])[...,::-1],[1,90])
    else:
        A_,B_=int(sys.argv[1]),int(sys.argv[2]);o=Out(sys.argv[3])
        for i in range(A_,B_):o.w(np.ascontiguousarray(finish(frameV(i/FPS-LD),i,grain=2.0,vig=.18)))
        o.end();print('SEG',A_,B_,flush=True)

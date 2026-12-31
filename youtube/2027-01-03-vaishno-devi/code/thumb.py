from fx2 import *
def big(f,s,x,y,sz,fill,al='l',w=1100,font='R',edge=9):
    ft=F(font,sz);W_,H_=f.shape[1],f.shape[0];m=Image.new('L',(W_,H_));d=ImageDraw.Draw(m);bb=d.textbbox((0,0),s,font=ft,anchor='ls');x=x-(bb[2]-bb[0])/2 if al=='c' else x;d.text((x,y),s,font=ft,fill=255,anchor='ls');a=np.array(m).astype(f32)/255;o=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(edge*2+1,)*2));sh=np.clip(cv2.GaussianBlur(o,(0,0),16)*1.5,0,1)
    f[:]=np.clip(f*(1-.85*sh)[...,None],0,255);f[:]=f*(1-o)[...,None]+np.array([22,4,8],f32)*o[...,None]
    if fill=='gold':
        ys=np.where(a.max(1)>.5)[0];v=np.clip((np.arange(H_)-ys[0])/(ys[-1]-ys[0]),0,1);c=np.stack([np.interp(v,[0,.35,.6,1],q) for q in((255,255,250,226),(248,224,190,140),(200,110,40,20))],1)[:,None,:]
    else:c=np.array(fill,f32)[None,None]
    f[:]=f*(1-a)[...,None]+c*a[...,None];return bb[2]-bb[0]
def shafts(f,cx,cy,g,th=170):
    s=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);m=np.maximum(s-th,0);acc=np.zeros_like(m);cx/=4;cy/=4
    for k in range(26):q=1+.075*k;acc+=cv2.warpAffine(m,np.float32([[q,0,cx*(1-q)],[0,q,cy*(1-q)]]),(W//4,H//4))*(1-k/26)
    return np.clip(f+cv2.resize(cv2.GaussianBlur(acc,(0,0),3),(W,H))*np.array([1,.72,.36],f32)*g,0,255)
def A(i,out):
    im=cv2.imread(f'r/open/{i}.jpg')[...,::-1].astype(f32);z=1.16;M=np.float32([[z,0,1500-960*z],[0,z,560-560*z]]);f=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);l=f.mean(-1,keepdims=True);f=l+(f-l)*1.25;f=shafts(f,1500,600,.12);g=np.clip(1-np.linspace(0,1,W)/.62,0,1)**.8*.80;f*=(1-g)[None,:,None].astype(f32);f=f.astype(f32)
    big(f,'वैष्णो देवी',70,215,130,(255,255,255),font='X');big(f,'असली गुफा',60,520,268,'gold');big(f,'बंद क्यों?',60,870,320,(255,60,40))
    cv2.imwrite(out,cv2.resize(np.clip(f,0,255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA)[...,::-1],[1,94])
def B(out):
    r,z,C=BL('cave').at(8.0,{'a':1});v=proj(C,(path_(28.9),28.9,1.0));f=tone(bloom(r,1.1,.4),2.1).astype(f32);l=f.mean(-1,keepdims=True);f=l+(f-l)*1.2;u=np.ascontiguousarray(np.clip(f,0,255).astype(np.uint8))
    halo(u,v[0],v[1],300,1.0);halo(u,v[0],v[1],90,1.6,(255,250,235))
    f=u.astype(f32);z_=1.25;M=np.float32([[z_,0,1330-v[0]*z_],[0,z_,430-v[1]*z_]]);f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);f=shafts(f,1330,430,.05);g=np.clip(1-np.linspace(0,1,W)/.62,0,1)**.8*.72;f=(f*(1-g)[None,:,None]).astype(f32)
    big(f,'वैष्णो देवी',70,215,130,(255,255,255),font='X');big(f,'पुरानी गुफा',60,530,290,'gold');big(f,'अंदर क्या है?',60,870,250,(255,60,40))
    cv2.imwrite(out,cv2.resize(np.clip(f,0,255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA)[...,::-1],[1,94])
if __name__=='__main__':
    A(int(sys.argv[1]) if len(sys.argv)>1 else 24,'th/vaishno-devi-thumb-darwaza.jpg');B('th/vaishno-devi-thumb-gufa.jpg');cv2.imwrite('t.jpg',np.vstack([cv2.imread('th/vaishno-devi-thumb-darwaza.jpg'),cv2.imread('th/vaishno-devi-thumb-gufa.jpg')]))

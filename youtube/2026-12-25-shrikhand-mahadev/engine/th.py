import sys
sys.argv=["film.py","ep","none"];src=open("film.py").read().split('if __name__ == "__main__":')[0];exec(compile(src,"film.py","exec"))
from PIL import ImageChops
def finish(im,out,lines,tag,pillt,y0,x=40,note=None):
    fr=Image.fromarray(im[...,::-1]).convert("RGBA");d=ImageDraw.Draw(fr)
    if tag: p=pill(tag,50,RED,WHITE,"ExtraBold",26,10);fr.alpha_composite(p,(x,24))
    y=y0
    for t,sz,c in lines:
        gl=Image.new("RGBA",fr.size,(0,0,0,0));draw_text(ImageDraw.Draw(gl),x,y+6,t,sz,"ExtraBold",(0,0,0,255),22,(0,0,0,255));fr.alpha_composite(gl.filter(ImageFilter.GaussianBlur(9)));draw_text(ImageDraw.Draw(fr),x,y,t,sz,"ExtraBold",INK,14,INK);draw_text(ImageDraw.Draw(fr),x,y,t,sz,"ExtraBold",c);y+=172
    if pillt: p=pill(pillt,62,RED,WHITE,"ExtraBold",30,12);p=p.rotate(3,expand=True,resample=Image.BICUBIC);fr.alpha_composite(p,(x-4,720-p.height-22))
    if note: draw_text(ImageDraw.Draw(fr),1280-width(note,20,"SemiBold")-14,708,note,20,"SemiBold",(235,235,235))
    fr.convert("RGB").save(out,quality=93)
# A: the real rock and the real pilgrims, stormy grade
im=cv2.imread("com/Lord_ShivaShankara.jpg").astype(np.float32);im=np.clip((im-30)*1.25,0,255);S=960;k=S/1920;im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);im=im[215:935]
c=np.zeros((720,1280,3),np.float32);c[:,320:]=im[:,:S];g=cv2.GaussianBlur(im[:,:40],(0,0),9)[:,:1];sl=np.array([np.roll(im[:,2],int((320-x)*.42),0) for x in range(320)]).transpose(1,0,2);sl[:]=cv2.GaussianBlur(sl,(0,0),4);c[:,:320]=sl
for x in range(200): a=(x/200)**1.5;c[:,320+x]=c[:,320+x]*a+sl[:,269]*(1-a)
gry=c.mean(2)/255;yy_,xx_=np.mgrid[0:720,0:1280].astype(np.float32);rk=gry
r=np.hypot((xx_-860)/1.0,(yy_-300)/1.0);glow=np.exp(-(r/430)**2);n=cv2.resize(fog_tex(),(1280,720))
sky=np.stack([.62+.0*glow,.30+.30*glow,.12+1.15*glow],2);lum=np.clip((gry-.12)/.62,0,1)[...,None]
o=lum*(sky*255*(.82+.66*n[...,None]))+(1-lum)*np.array([16,10,8]);snowm=np.clip((yy_-(520-.30*(xx_-600)))/50,0,1)[...,None]*lum;o=o*(1-.45*snowm)+lum*np.array([215,190,165])*.8*.45*snowm*1.2
o*=(1-.55*np.clip((520-xx_)/520,0,1))[...,None]
f=np.clip(o,0,255).astype(np.uint8);P0=Parts("embers",60,3)
W0,H0=W,H;W,H=1280,720;f=Parts("snow",150,5).draw(f,2.0);f=P0.draw(f,1.3);W,H=W0,H0
finish(f,"ep/thumb_a.jpg",[("भारत की सबसे",104,WHITE),("कठिन यात्रा?",138,GOLD)],"श्रीखंड महादेव","46 की जान गई",236)
# B: the storm ledge
b=cv2.resize(cv2.imread("ep/art/a01.jpg"),(1500,837),interpolation=cv2.INTER_AREA)[60:780,0:1280];b=b[:,::-1].copy();b=cv2.convertScaleAbs(b,alpha=1.35,beta=6)
finish(b,"ep/thumb_b.jpg",[("भारत की सबसे",104,WHITE),("कठिन यात्रा?",138,GOLD)],"श्रीखंड महादेव","रास्ता बंद!",236,note="एआई से बना दृश्य")
cv2.imwrite("/tmp/th.jpg",np.vstack([cv2.imread("ep/thumb_a.jpg"),cv2.imread("ep/thumb_b.jpg")]))

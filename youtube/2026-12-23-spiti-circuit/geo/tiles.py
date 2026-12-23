"""usage: tiles.py NAME lon0 lat0 lon1 lat1 zdem zimg -> geo/NAME_h.f32 (metres), NAME_t.bgr, NAME.json ; mercator grid"""
import sys,os,math,json,io,urllib.request,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
def get(u,p):
    if os.path.isfile(p) and os.path.getsize(p)>0: return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    for k in range(5):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"SuzuTravelsVideo/1.0 (info@suzutravels.com)"}),timeout=40).read();open(p,"wb").write(b);return
        except Exception as e: err=e
    print("FAIL",u,err)
def px(lon,lat,z): n=256*2**z;return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
def mosaic(kind,z,b):
    x0,y1=px(b[0],b[1],z);x1,y0=px(b[2],b[3],z);X0,Y0,X1,Y1=int(x0//256),int(y0//256),int(x1//256),int(y1//256)
    jobs=[(x,y) for x in range(X0,X1+1) for y in range(Y0,Y1+1)]
    f=(lambda x,y:(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png",f"tiles/d{z}/{x}_{y}.png")) if kind=="d" else (lambda x,y:(f"https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg",f"tiles/s{z}/{x}_{y}.jpg"))
    with ThreadPoolExecutor(12) as ex: list(ex.map(lambda j:get(*f(*j)),jobs))
    im=np.zeros(((Y1-Y0+1)*256,(X1-X0+1)*256,3),np.uint8)
    for x,y in jobs:
        t=cv2.imread(f(x,y)[1]); 
        if t is not None: im[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=t
    a,c=int(round(x0-X0*256)),int(round(y0-Y0*256));w,h=int(round(x1-x0)),int(round(y1-y0));return im[c:c+h,a:a+w],len(jobs)
if __name__=="__main__":
    n=sys.argv[1];b=[float(v) for v in sys.argv[2:6]];zd,zi=int(sys.argv[6]),int(sys.argv[7])
    d,k=mosaic("d",zd,b);d=d.astype(np.float32);h=d[...,2]*256+d[...,1]+d[...,0]/256-32768
    t,k2=mosaic("s",zi,b)
    m=math.cos(math.radians((b[1]+b[3])/2))*40075016.686/360*(b[2]-b[0])   # ground width in metres
    h=cv2.medianBlur(h,3);h.astype(np.float32).tofile(f"geo/{n}_h.f32");t.tofile(f"geo/{n}_t.bgr")
    json.dump({"b":b,"hw":h.shape[1],"hh":h.shape[0],"tw":t.shape[1],"th":t.shape[0],"wm":m,"hm":m*h.shape[0]/h.shape[1]},open(f"geo/{n}.json","w"))
    cv2.imwrite(f"geo/{n}.jpg",cv2.resize(t,None,fx=1000/t.shape[1],fy=1000/t.shape[1],interpolation=cv2.INTER_AREA));print(n,h.shape,t.shape,"m wide",round(m),"alt",h.min(),h.max(),"tiles",k,k2)

"""Example: move rain, lamp flicker and a slow push-in over one rendered frame (npz from demo.py) and write an mp4"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,subprocess,math
from cine import rain,finish
from multiprocessing import Pool
A=np.load('/tmp/F.jpg.npz');im=A['im'].astype(np.float32);z=A['z'];fl=cv2.imread('/tmp/Fflat.jpg');H,W=z.shape;N=210
def fr(i):
    cv2.setNumThreads(1);t=i/30;k=1+.05*t/7;M=cv2.getRotationMatrix2D((W*.45,H*.62),0,k);w=lambda a,f=cv2.INTER_LINEAR:cv2.warpAffine(a,M,(W,H),flags=f,borderMode=cv2.BORDER_REPLICATE)
    x=w(im);fk=1+.05*math.sin(t*11)+.035*math.sin(t*23+1);m=np.clip((x[...,:1]-x[...,2:])*1.2,0,1);x=x*(1+(fk-1)*m);o=finish(rain(x,w(z,cv2.INTER_NEAREST),t,1000,fov=41),1.3,i=i%8)[...,::-1]
    u=np.clip((t-1.5)/1.1,0,1);u=u*u*(3-2*u);c=int(u*(W+4))-2
    if c<W:
        f=w(fl);o=o.copy();o[:,max(0,c):]=f[:,max(0,c):]
        if 0<c<W:o[:,max(0,c-2):c+2]=255
    return o.tobytes()
if __name__=='__main__':
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -movflags +faststart /tmp/Look-8-points-sample.mp4'.split(),stdin=subprocess.PIPE)
    with Pool(2) as P:
        for b in P.imap(fr,range(N),4):p.stdin.write(b)
    p.stdin.close();p.wait()

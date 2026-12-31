import sys;sys.path.insert(0,'/home/claude/vd');sys.path.insert(0,'/home/claude/vd/b')
from lib2 import *
import cv2,time,mouth
s=reset(1280,720,8);s.cycles.samples=8
ang,both,ins,gl=mouth.build(s,True);both();cam((.02,-4.9,1.34),(0,0,1.22),42);E0=ins.data.materials[0].node_tree.nodes['Principled BSDF']
ks=[int(x) for x in sys.argv[1:]] or [i for st in(8,4,2,1) for i in range(0,60,st)]+[59]
for i in ks:
    o=f'/home/claude/vd/r/open/{i}'
    if os.path.isfile(o+'.jpg'):continue
    u=i/59;e=u*u*(3-2*u);a=.6+101*e+1.2*math.sin(u*19)*u*(1-u);ang(-a) ;t=time.time();render(o+'.t.exr');im,z=rd(o+'.t.exr');im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC);cv2.imwrite(o+'.jpg',tone(im,1.45)[...,::-1],[1,94]);os.remove(o+'.t.exr');print(i,round(time.time()-t,1),flush=True)

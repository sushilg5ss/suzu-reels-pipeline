import sys,time;sys.path.insert(0,'/home/claude/cd');from bl import *
import cv2
s=reset(640,360,8);world('kloppenheim_02_puresky',.35)
e,L=app('brass_diya_lantern');print([(o.name,o.type,tuple(round(v,2) for v in o.dimensions)) for o in L])
e2,L2=app('brass_candleholders',(1,0,0));print([(o.name,o.type,tuple(round(v,2) for v in o.dimensions),tuple(round(v,2) for v in o.location)) for o in L2])
grid(8,8,200,200,lambda X,Y:noise(X,Y,1.5)*.05,pbr('snow_02',1.5))
light('POINT',(0,-.1,.3),3,(1,.6,.25),.02)
cam((.6,-1.6,.6),(.4,0,.15),35)
t=time.time();render('/home/claude/cd/b/t1.exr');print('T',time.time()-t)
r,z=rd('/home/claude/cd/b/t1.exr');print(r.shape,z.shape,z.min(),z.max());cv2.imwrite('/home/claude/cd/b/t1.jpg',tone(r,1.3)[...,::-1])
for (w,h,sp) in ((1920,1080,16),(1280,720,24)):
    s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=sp;t=time.time();render('/home/claude/cd/b/t1b.exr');print('T',w,sp,time.time()-t)
s.render.use_persistent_data=True
s.cycles.use_denoising=False;t=time.time();render('/home/claude/cd/b/t1b.exr');print('T nodenoise',time.time()-t)

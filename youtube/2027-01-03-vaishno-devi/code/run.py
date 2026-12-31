"""run.py SCENE prev|full  -> r/SCENE/{k}_{pass}.exr + cams.json. A scene module gives build(s,q)->dict(cams=[(pos,to,fov)..],passes={name:fn},spp,dof)"""
import sys,os,json,time,importlib.util
sys.path.insert(0,'/home/claude/vd');from lib2 import *
import cv2
n,q=sys.argv[1],sys.argv[2];only=sys.argv[3:] 
sp=importlib.util.spec_from_file_location(n,f'/home/claude/vd/b/{n}.py');M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
s=reset(*((560,315,10) if q=='prev' else ((1600,900,16) if n in('mouth','heli') else (1280,720,14) if n=='garbh' else (1440,810,16))));R=M.build(s);d=f'/home/claude/vd/r/{n}'+('_p' if q=='prev' else '');os.makedirs(d,exist_ok=True)
if q!='prev':s.cycles.samples=min(16,R.get('spp',16))
C_=R['cams'];ks=R.get('full',range(len(C_))) if q!='prev' else R.get('pk',[0,len(C_)-1])
json.dump([[list(map(float,a)),list(map(float,b)),float(f)] for a,b,f in C_],open(d+'/cams.json','w'))
for k in ks:
    cam(*C_[k][:3],dof=R.get('dof'),f=R.get('f',2.8))
    if 'at' in R:R['at'](k)
    ac=None
    for pn,fn in R['passes'].items():
        o=f'{d}/{k}_{pn}.exr'
        if q!='prev' and 'skip' in R and R['skip'](k,pn):continue
        if q!='prev' and os.path.isfile(o):continue
        fn();t=time.time();render(o[:-4]+'.t.exr');os.replace(o[:-4]+'.t.exr',o);print(n,k,pn,round(time.time()-t,1),flush=True)
        if q=='prev':
            im,z=rd(o);ac=im if ac is None else ac+im;cv2.imwrite(f'{d}/{k}_{pn}.jpg',tone(im,R.get('ex',1))[...,::-1])
    if q=='prev':cv2.imwrite(f'{d}/{k}.jpg',tone(ac,R.get('ex',1))[...,::-1])
open(d+'/ok','w').write('1');print('OK',n,flush=True)

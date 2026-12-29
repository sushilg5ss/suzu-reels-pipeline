import sys;sys.path.insert(0,'/home/claude/cd/b');from _terr import *
def build(s):
    world('kloppenheim_06_puresky',.55,rot=200);at,cm=terrain('ked',.001,xy0=(79.0669,30.7352),snow=(3900,4900));light('SUN',(0,0,50),4.2,(1,.80,.60),.01,to=(-40,18,22))
    return dict(cams=[cm(79.0669,30.7352,12-1.5*k,4.4-.62*k,2+2.5*k,42,.55) for k in range(5)],passes={'a':lambda:None},ex=.8,full=[0,2,4])

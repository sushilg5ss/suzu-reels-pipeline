import sys;sys.path.insert(0,'/home/claude/cd/b');from _terr import *
def build(s):
    world('kloppenheim_06_puresky',.6,rot=250);at,cm=terrain('badri',.001,xy0=(79.4937,30.7447),snow=(3900,5000));light('SUN',(0,0,50),4.4,(1,.72,.46),.01,to=(-40,-10,16))
    return dict(cams=[cm(79.4937,30.7447,13-1.6*k,5.4-.55*k,322+6*k,42,.5) for k in range(5)],passes={'a':lambda:None},ex=.8,full=[0,2,4])

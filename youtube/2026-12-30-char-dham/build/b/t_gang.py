import sys;sys.path.insert(0,'/home/claude/cd/b');from _terr import *
def build(s):
    """up the river from Gangotri to the glacier mouth"""
    world('kloppenheim_06_puresky',.6,rot=120);at,cm=terrain('gang',.001,xy0=(79.02,30.95),snow=(4100,5100));light('SUN',(0,0,50),4.2,(1,.86,.70),.01,to=(-20,36,24));K=[(78.9398,30.9947,9,3.2,105),(78.975,30.978,8.4,3.0,118),(79.02,30.957,7.8,2.7,128),(79.055,30.937,7.0,2.4,138),(79.081,30.9255,6.0,2.0,150)]
    return dict(cams=[cm(a,b,d,h,z,44,.35) for a,b,d,h,z in K],passes={'a':lambda:None},ex=.8)

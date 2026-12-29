import sys;sys.path.insert(0,'/home/claude/cd/b');from _terr import *
def build(s):
    """the four Himalayan shrines in one frame, night and gold passes"""
    b=world('kloppenheim_02_puresky',.16,rot=60);at,cm=terrain('him',.0002,xy0=(79.0,30.75),zex=1.5,snow=(4300,5500));g=light('SUN',(0,0,50),4.0,(1,.66,.40),.01,to=(40,22,18));m=light('SUN',(0,0,50),1.0,(.45,.62,1),.02,to=(-30,24,30))
    def day():b.inputs[1].default_value=.16*3;g.hide_render=False;m.hide_render=True
    def nig():b.inputs[1].default_value=.16;g.hide_render=True;m.hide_render=False
    return dict(cams=[cm(78.97,30.80,98-7*k,45-4.2*k,-4+4*k,44,.5) for k in range(5)],passes={'day':day,'night':nig},ex=.9,full=[0,2,4])

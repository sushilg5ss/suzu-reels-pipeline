from lib3 import *
def path(s):return .30*np.sin(s*.9)+.1*np.sin(s*2.3+1),.42+.10*np.sin(s*1.1+.6)
def rad(s):
    k=np.clip((s-4.7)/1.2,0,1);e=np.clip((.4-s)/1.4,0,1);return .30+.05*np.sin(s*2.4)+.7*k+.7*e,.42+.07*np.sin(s*1.9)+1.0*k+.9*e,.42+.0*s
def build(s):
    world(None,.012,col=(.5,.62,1));m=wetrock((.72,.70,.68),1.,.46);cavetube(7.6,path,rad,900,320,m,12,.12,.03,None,.55)
    cx=lambda y:float(path(np.array(y*1.))[0]);b=brass(.3);rock((cx(7.6),8.3,.9),(1.7,.8,1.6),5,m,.25);L=[]
    for y,sd in((.35,-1),(2.6,1),(4.3,-1)):
        x=cx(y)+sd*(float(rad(np.array(y))[0])*.72);L.append(diya((x,y,.16),b,2.2,r=.035))
    light('AREA',(cx(6.4),6.6,1.5),46,(1,.72,.40),.6,to=(cx(4),3,.4));light('AREA',(.2,-1.6,1.3),20,(.55,.72,1),.8,to=(0,2,.4))
    K=[-.75+4.85*i/12 for i in range(13)];cams=[((cx(y),y,.50),(cx(y+1.5),y+1.5,.44),70) for y in K]
    return dict(cams=cams,passes={'a':lambda:None},spp=20,ex=1.9,pk=[0,4,8,12])

"""Edit list of 'Chautha Yug' (24 fps). (name, clip, in, out, speed)  clip None = drawn by code."""
FPS=24
S=[
('black',None,0,1.2,1),
('feet','feet',0,3.6,1),
('kw0','kwalk',.6,3.4,1),
('army0','army',3.7,8,1),
('gs0','gateshut',.2,2.9,1),
('palmA','palms',0,2.12,.76),
('palmB','palms',2.12,3.7,1),
('title',None,0,5.2,1),
('host1','host1',1.3,9.8,1),
('kingdom','kingdom',0,6,1),
('swords','swords',0,6,.8),
('mother','mother',.7,8,1),
('jeal','jeal',.6,5.9,1),
('riders','riders',0,6,1),
('bow','bow',.8,8,1),
('throw','throw',0,7.4,1),
('elefly','elefly',.5,4.7,1),
('witness','witness',0,8,1),
('court','court',.6,7.9,1),
('gs1','gateshut',0,3.9,1),
('gopen','gateopen',.2,6,1),
('storm','storm',0,6,1),
('shiva','shiva',0,8,1),
('trA','transf',0,5,1),
('trB','transf',5,8,.75),
('boulder','boulder',0,6,1),
('garland','garland',0,5.8,1),
('throne','throne',.4,8,1),
('army','army',0,6.3,1),
('armyB','army',6.3,8,.6),
('frA','friend',0,5.5,1),
('frB','friend',5.5,8,.6),
('aerial','aerial',0,3.5,1),
('kwalk','kwalk',0,5.4,1),
('roar','roar',.4,4.0,1),
('push','push',0,6.5,1),
('clash','clash',0,5.8,1),
('arm','arm',0,6,1),
('rain','leap',0,5.6,1),
('lapse','lapse',0,5.2,1),
('feet2','feet',3.3,6,1),
('ksA','kstars',.2,5,1),
('ksB','kstars',5,8,.6),
('luna','luna',.2,8,1),
('down','down',0,6.3,1),
('upp','upp',.2,8,1),
('creat','creatures',0,2.4,1),
('sparrow','sparrow',0,6,1),
('roost','roost',0,5.6,1),
('freeze','roost',5.6,5.6,0),   # held frame, time stops
('eye','eye',0,6,1),
('recog','recog',1.2,7.8,1),
('surr','surr',1.4,6,1),
('bless','bless',.6,9.8,1),
('bells','bells',0,6,.85),
('farmer','farmer',0,6,1),
('host2','host2',1.6,10,1),
('end',None,0,6,1),
]
HOLD={'freeze':.9}
def nfr(s):
    n,c,a,b,v=s
    return round(HOLD.get(n,0)*FPS) if v==0 else round((b-a)/v*FPS)
T={};L={};t=0
for s in S: T[s[0]]=t/FPS;L[s[0]]=nfr(s)/FPS;t+=nfr(s)
NF=t;DUR=t/FPS
# narration: (file, in, out, start time on the film)
def at(n,o=0): return T[n]+o
N=[
('loud0',.10,2.60,at('feet',.45)),
('loud0',2.94,5.46,at('kw0',.15)),
('loud0',5.50,9.80,at('army0',.0)),
('loud0',10.69,13.54,at('gs0',.05)),
('loud0',13.55,16.08,at('palmA',.1)),
('x1',.22,1.60,at('kingdom',.3)),
('x1',1.98,6.48,at('kingdom',2.0)),
('x1',6.54,9.40,at('swords',.9)),
('x1',10.22,14.24,at('swords',4.0)),
('x2',.14,6.05,at('riders',.2)),
('x2',7.71,8.90,at('bow',4.7)),
('x2',10.07,12.95,at('throw',3.9)),
('x3',.06,4.10,at('witness',.2)),
('x3',4.14,8.25,at('witness',4.2)),
('x3',9.34,12.72,at('gs1',.4)),
('x4',.15,1.90,at('storm',2.6)),
('x4',2.95,4.67,at('shiva',1.2)),
('x4',5.90,8.62,at('trB',-1.1)),
('x4',8.86,10.94,at('trB',2.0)),
('x4',12.21,14.60,at('boulder',1.2)),
('x4',14.62,18.32,at('garland',.4)),
('x5',.06,3.70,at('army',.5)),
('x5',4.53,6.98,at('armyB',.25)),
('x5',8.59,10.66,at('frB',.25)),
('x5',10.78,14.08,at('frB',2.4)),
('x6',.14,4.70,at('lapse',.15)),
('x6',5.82,8.32,at('feet2',.1)),
('x7',.14,1.98,at('ksB',-.1)),
('x7',2.22,5.10,at('ksB',2.0)),
('x7',6.94,8.54,at('creat',.9)),
('x7',8.55,10.26,at('sparrow',1.5)),
('x7',10.30,12.14,at('roost',-.9)),
('x7',12.15,13.68,at('roost',1.5)),
('x8',.22,3.95,at('bless',5.7)),
('x8',4.78,7.20,at('bells',.3)),
('x8',8.22,12.72,at('farmer',1.1)),
]
if __name__=='__main__':
    for s in S: print(f"{s[0]:9s} {T[s[0]]:7.2f} {L[s[0]]:5.2f}")
    print('DUR',DUR,NF)
    p=0
    for f,a,b,s in N:
        if s<p-.02: print('OVERLAP',f,a,s,p)
        p=s+b-a

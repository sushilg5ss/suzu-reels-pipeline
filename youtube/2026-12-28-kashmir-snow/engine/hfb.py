"""hfb.py [ids] -> hf/compositions/<id>.html from hf/src/<id>.html ({{token}} helpers)"""
import json,re,sys,random,math,numpy as np
HF=json.load(open("ep/hf.json"));RT=json.load(open("geo/route.json"));GB=json.load(open("geo/jk.json"))["b"];IN={"lo":6,"hi":84,"la":50,"lb":6,"w":3550,"h":2362}
m=lambda p:math.asinh(math.tan(math.radians(p)))
def rx(o,a,W=1560,H=1268):return ((o-GB[0])/(GB[2]-GB[0])*W,(m(GB[3])-m(a))/(m(GB[3])-m(GB[1]))*H)
def ix(o,a):return ((o-IN["lo"])/(IN["hi"]-IN["lo"])*IN["w"],(m(IN["la"])-m(a))/(m(IN["la"])-m(IN["lb"]))*IN["h"])
def leg(k):
    o=[]
    for q in k.split("|"):
        a=RT["R"][q];o+=a
    o=np.array([rx(x[0],x[1]) for x in o]);keep=[0]
    for i in range(1,len(o)):
        if np.hypot(*(o[i]-o[keep[-1]]))>5:keep.append(i)
    return "M"+"L".join("%.1f %.1f"%tuple(o[i]) for i in keep)
def hills(seed,base,amp,col,w=1920,h=1080):
    r=random.Random(int(seed));base=float(base);amp=float(amp);n=9;P=[r.random() for _ in range(n+4)];pts=[]
    for i in range(0,97):
        x=i/96*n;k=int(x);f=x-k;f=f*f*(3-2*f);y=P[k]*(1-f)+P[k+1]*f;y=y*.75+.25*(.5+.5*math.sin(x*3.1+seed_f(seed)));pts.append((i/96*w,base-amp*y))
    return f'<path d="M0 {h}L'+"L".join("%.0f %.0f"%p for p in pts)+f'L{w} {h}Z" fill="{col}"/>'
def seed_f(s):return int(s)*1.7
def peaks(seed,base,amp,col,snow,w=1920,h=1080):
    r=random.Random(int(seed));base=float(base);amp=float(amp);w=int(w);x=-60;pts=[(-60,base)];caps=[]
    while x<w+100:
        dx=r.uniform(110,230);hh=amp*r.uniform(.45,1);px,py=x+dx,base-hh;pts.append((px,py));d2=r.uniform(110,230);v=base-hh*r.uniform(.15,.5);l=pts[-2]
        t=.42;a=(px+(l[0]-px)*t,py+(l[1]-py)*t);b=(px+d2*t,py+(v-py)*t);z=(b[0]-a[0]);caps.append(f'M{px:.0f} {py:.0f}L{a[0]:.0f} {a[1]:.0f}L{a[0]+z*.28:.0f} {a[1]-hh*.06:.0f}L{a[0]+z*.45:.0f} {a[1]+hh*.09:.0f}L{a[0]+z*.66:.0f} {b[1]-hh*.08:.0f}L{b[0]:.0f} {b[1]:.0f}Z')
        x=px+d2;pts.append((x,v))
    return f'<path d="M-60 {h}L'+"L".join("%.0f %.0f"%p for p in pts)+f'L{w+60} {h}Z" fill="{col}"/><path d="{"".join(caps)}" fill="{snow}"/>'
def tree(x,y,s,c="#0c3a2d",c2="#145241",snow=""):
    x,y,s=float(x),float(y),float(s);o=f'<g transform="translate({x} {y}) scale({s})"><rect x="-4" y="-14" width="8" height="16" fill="#3a2a1e"/>'
    for i,(w,t) in enumerate(((46,-10),(38,-38),(29,-64),(19,-88))):
        o+=f'<path d="M0 {t-44}L{w} {t}Q0 {t-9} {-w} {t}Z" fill="{c if i%2 else c2}"/>'
        if snow:o+=f'<path d="M0 {t-44}L{w*.62:.0f} {t-17}Q{w*.2:.0f} {t-26} 0 {t-20}Q{-w*.2:.0f} {t-26} {-w*.62:.0f} {t-17}Z" fill="{snow}"/>'
    return o+"</g>"
def forest(seed,y,n,smin,smax,snow="",w=1920):
    r=random.Random(int(seed));o=[]
    for i in range(int(n)):o.append((r.uniform(-20,w+20),float(y)+r.uniform(-14,14),r.uniform(float(smin),float(smax))))
    return "".join(tree(a,b,c,snow=snow) for a,b,c in sorted(o,key=lambda q:q[1]))
def wheel(x,y,r=22):return f'<g class="wh" data-x="{x}" data-y="{y}"><circle cx="{x}" cy="{y}" r="{r}" fill="#15191c"/><circle cx="{x}" cy="{y}" r="{r*.55}" fill="#cfd8dc"/><path d="M{x-r*.5} {y}H{x+r*.5}M{x} {y-r*.5}V{y+r*.5}" stroke="#5c6b73" stroke-width="{r*.16}"/></g>'
def car(col="#FFB82E",taxi="1",dark="#c98a12"):
    return f'<g class="car"><ellipse cx="130" cy="112" rx="128" ry="9" fill="#000" opacity=".28"/><path d="M12 92V66Q12 54 26 51L56 46L82 16Q88 9 98 9H168Q178 9 184 16L208 46L236 52Q250 56 250 70V92Q250 98 244 98H18Q12 98 12 92Z" fill="{col}"/><path d="M12 78H250V92Q250 98 244 98H18Q12 98 12 92Z" fill="{dark}"/><path d="M68 47L90 21Q93 18 98 18H126V47Z" fill="#CDEBF5"/><path d="M134 18H165Q170 18 173 22L193 47H134Z" fill="#CDEBF5"/><path d="M98 18H112L92 47H70Z" fill="#fff" opacity=".35"/><rect x="142" y="56" width="18" height="5" rx="2" fill="{dark}"/><rect x="236" y="60" width="13" height="11" rx="4" fill="#fff6d0"/><rect x="12" y="62" width="10" height="13" rx="3" fill="#E03048"/>'+('<rect x="112" y="-3" width="42" height="13" rx="4" fill="#08182E"/><rect x="116" y="0" width="34" height="7" rx="2" fill="#fff"/>' if taxi=="1" else "")+wheel(64,96)+wheel(198,96)+"</g>"
def suv(col="#3FAF7A",dark="#257a53"):
    return f'<g class="car"><ellipse cx="140" cy="132" rx="138" ry="10" fill="#000" opacity=".28"/><path d="M10 104V44Q10 34 20 32L38 14Q42 8 52 8H176Q184 8 188 14L206 44L258 50Q270 54 270 66V104Q270 110 264 110H16Q10 110 10 104Z" fill="{col}"/><path d="M10 88H270V104Q270 110 264 110H16Q10 110 10 104Z" fill="{dark}"/><path d="M30 42L48 20H92V42Z" fill="#CDEBF5"/><path d="M100 20H142V42H100Z" fill="#CDEBF5"/><path d="M150 20H174L190 42H150Z" fill="#CDEBF5"/><rect x="60" y="-4" width="106" height="8" rx="3" fill="#15191c"/><rect x="0" y="52" width="14" height="40" rx="6" fill="#15191c"/><rect x="256" y="62" width="13" height="13" rx="4" fill="#fff6d0"/>'+wheel(70,106,28)+wheel(214,106,28)+"</g>"
def bus():
    w="".join(f'<rect x="{34+i*62}" y="26" width="52" height="44" rx="6" fill="#CDEBF5"/>' for i in range(6))
    return f'<g class="car"><ellipse cx="230" cy="168" rx="228" ry="11" fill="#000" opacity=".28"/><rect x="8" y="6" width="446" height="144" rx="20" fill="#F4F7F2"/><rect x="8" y="84" width="446" height="26" fill="#1f8a5a"/><rect x="8" y="116" width="446" height="9" fill="#FFB82E"/>{w}<path d="M408 26H438Q448 26 448 40V96H408Z" fill="#CDEBF5"/><rect x="442" y="118" width="13" height="14" rx="4" fill="#fff6d0"/><rect x="60" y="-6" width="260" height="13" rx="4" fill="#9a6b3f"/><rect x="90" y="-26" width="64" height="24" rx="5" fill="#b5493a"/><rect x="164" y="-20" width="48" height="18" rx="5" fill="#3b6ea5"/><rect x="222" y="-30" width="70" height="28" rx="5" fill="#d8a13a"/>'+wheel(98,150,27)+wheel(364,150,27)+"</g>"
def toy(n="4"):
    o='<g class="car"><path d="M0 100V26Q0 18 8 18H52V6H120V18H150Q176 20 182 60V100Z" fill="#1f56a0"/><rect x="0" y="66" width="184" height="12" fill="#F6E7BE"/><rect x="60" y="24" width="50" height="32" rx="4" fill="#CDEBF5"/><rect x="168" y="70" width="14" height="13" rx="5" fill="#fff6d0"/>'+"".join(wheel(x,104,13) for x in(26,58,120,152))+"</g>"
    for i in range(int(n)):
        X=-(i+1)*218;o+=f'<g transform="translate({X} 0)"><rect x="206" y="84" width="16" height="7" fill="#222"/><rect x="0" y="14" width="208" height="86" rx="8" fill="#F6E7BE"/><rect x="0" y="62" width="208" height="38" rx="6" fill="#1f56a0"/><path d="M-4 16Q104 -8 212 16Z" fill="#c9d3d6"/>'+"".join(f'<rect x="{12+j*39}" y="26" width="29" height="28" rx="3" fill="#6fb4d6"/>' for j in range(5))+"".join(wheel(x,104,13) for x in(30,62,146,178))+"</g>"
    return o
def vb(n="3"):
    c=lambda X,front:f'<g transform="translate({X} 0)">'+(f'<path d="M0 100V14H190Q262 18 300 84Q304 100 290 100Z" fill="#fff"/><path d="M212 28Q250 38 274 66H224Q212 66 212 54Z" fill="#1b2a3a"/><path d="M0 58H284L298 82H0Z" fill="#2a6fd0"/>'+"".join(f'<rect x="{14+j*46}" y="28" width="36" height="22" rx="4" fill="#1b2a3a"/>' for j in range(4)) if front else '<rect x="0" y="14" width="300" height="86" rx="5" fill="#fff"/><rect x="0" y="58" width="300" height="24" fill="#2a6fd0"/>'+"".join(f'<rect x="{12+j*47}" y="28" width="37" height="22" rx="4" fill="#1b2a3a"/>' for j in range(6)))+"".join(wheel(x,102,12) for x in(36,64,226,254))+"</g>"
    return "".join(c(-304*(i+1),False) for i in range(int(n)))+c(0,True)
def shat(n="3"):
    c='<rect x="0" y="14" width="250" height="86" rx="8" fill="#d8412f"/><rect x="0" y="60" width="250" height="14" fill="#fff"/><rect x="206" y="24" width="38" height="28" rx="4" fill="#CDEBF5"/><path d="M60 14L90 -8L120 14" stroke="#333" stroke-width="5" fill="none"/>'+"".join(wheel(x,102,13) for x in(34,64,186,216))
    for i in range(int(n)):c+=f'<g transform="translate({-(i+1)*306} 0)"><rect x="0" y="14" width="300" height="86" rx="6" fill="#4d8fc4"/><rect x="0" y="22" width="300" height="34" fill="#e9eef0"/>'+"".join(f'<rect x="{12+j*47}" y="28" width="37" height="22" rx="4" fill="#1b2a3a"/>' for j in range(6))+"".join(wheel(x,102,12) for x in(36,64,226,254))+"</g>"
    return c
def plane(col="#fff"):return f'<g transform="translate(-60 -60)"><path d="M118 60Q112 53 98 53H76L44 8H32L47 53H24L12 39H4L11 60L4 81H12L24 67H47L32 112H44L76 67H98Q112 67 118 60Z" fill="{col}" stroke="#08182E" stroke-width="2.5"/></g>'
def plan_side():return '<g><path d="M20 70Q24 44 70 44H300Q352 46 372 74Q352 96 300 96H90Q40 96 20 70Z" fill="#fff"/><path d="M24 62L0 8H34L84 46Z" fill="#E03048"/><path d="M150 84L110 142H146L236 88Z" fill="#cfd8dc"/><path d="M326 58H346Q360 64 364 70H330Z" fill="#1b2a3a"/>'+"".join(f'<circle cx="{112+j*20}" cy="64" r="5.5" fill="#2a6fd0"/>' for j in range(10))+"</g>"
def topi(w,h,id="tp"):
    """road-barrier stripes"""
    return f'<svg width="{w}" height="{h}" class="topi"><defs><pattern id="{id}" width="120" height="120" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)"><rect width="120" height="120" fill="#F4F8FC"/><rect width="60" height="120" fill="#F0482A"/></pattern></defs><rect width="100%" height="100%" fill="url(#{id})"/></svg>'
def fl(seed,n,kind,w=1920):
    """seeded snow or rain"""
    r=random.Random(int(seed));o="";w=int(w)
    for i in range(int(n)):
        if kind=="snow":s=r.uniform(4,13);o+=f'<i class="fl" data-d="{r.uniform(5,9):.2f}" data-o="{r.random():.3f}" data-s="{r.uniform(-60,60):.0f}" style="left:{r.uniform(-20,w):.0f}px;width:{s:.0f}px;height:{s:.0f}px;opacity:{r.uniform(.45,.95):.2f}"></i>'
        else:o+=f'<i class="rn" data-d="{r.uniform(.45,.7):.2f}" data-o="{r.random():.3f}" style="left:{r.uniform(-100,w+80):.0f}px;height:{r.uniform(40,90):.0f}px;opacity:{r.uniform(.25,.6):.2f}"></i>'
    return o
def op(k,a,b,v="car",cls=''):
    V={"car":(car(),1.35,772),"suv":(suv(),1.3,746),"bus":(bus(),1.05,752),"toy":(toy(4),1.3,768),"red":(car("#E03048","0","#a81f36"),1.35,772)}
    if v=="plane":w='<path id="ovp" d="M-60 900C500 940 1100 880 1980 420" stroke="#fff" stroke-width="6" stroke-dasharray="3 22" stroke-linecap="round" fill="none" opacity=".7"/><g id="ov"><g transform="scale(2.6)">'+plane()+'</g></g>'
    else:
        g,sc,y=V[v];w=f'<path d="M36 912H1920" stroke="#050f1d" stroke-width="22"/><path d="M36 912H1920" stroke="#7FE0FF" stroke-width="5" stroke-dasharray="54 40"/><g id="ov"><g transform="translate(0 {y}) scale({sc})">{g}</g></g>'
    return f'<section class="sc green" id="op"><svg class="f">{w}</svg><div class="rail">{topi(36,1080,"tr")}</div><div class="a k g x" style="left:120px;top:200px;font-size:52px">{k}</div><div class="a t1 x" style="left:112px;top:260px;font-size:170px;line-height:1.3">{a}</div><div class="a t2 x g" style="left:112px;top:470px;font-size:150px;line-height:1.3">{b}</div></section>'
def op2(k,a,b,col="#F0482A"):
    return f'<section class="sc green" id="op"><svg class="f hz">{peaks(7,1130,430,"#0e2746","#dfeaf6")}</svg>{fl(5,60,"snow")}<div class="rail">{topi(36,1080,"tr")}</div><div class="a k g x" style="left:120px;top:210px;font-size:52px">{k}</div><div class="a t1 x sh" style="left:112px;top:270px;font-size:168px;line-height:1.3">{a}</div><div class="a t2 x sh" style="left:112px;top:480px;font-size:150px;line-height:1.3;color:#7FE0FF">{b}</div></section>'
FN=dict(op2=op2,op=op,hills=hills,peaks=peaks,tree=tree,forest=forest,car=car,suv=suv,bus=bus,toy=toy,vb=vb,shat=shat,plane=plane,pside=plan_side,topi=topi,fl=fl,leg=lambda *a:leg("|".join(a)))
def fill(s):
    def f(q):
        a=q.group(1).split(":");n=a[0]
        if n in("rx","ry","ix","iy"):p=RT["P"].get(a[1]) or CITY[a[1]];v=(rx if n[0]=="r" else ix)(*p[:2]);return "%.1f"%v[0 if n[1]=="x" else 1]
        return FN[n](*a[1:])
    return re.sub(r"\{\{([^{}]+)\}\}",f,s)
CITY={}
CSS=open("hf/src/_base.css").read();LIB=open("hf/src/_lib.js").read()
if __name__=="__main__":
    for i in sys.argv[1:] or HF:
        h=HF[i];s=fill(open(f"hf/src/{i}.html").read());b,js=s.split("<!--JS-->");css=""
        if "<!--CSS-->" in b:css,b=b.split("<!--CSS-->")
        open(f"hf/compositions/{i}.html","w").write(f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><style>{CSS}{css}</style><script src="../assets/gsap.min.js"></script></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{h["d"]}" data-width="1920" data-height="1080"><div id="stage" class="clip" data-start="0" data-duration="{h["d"]}" data-track-index="1"><div id="bg"></div>{b}<div id="sweep">{topi(216,1080,"tw")}</div></div></div><script>const D={h["d"]},C={json.dumps(h["items"])};{LIB}
{js}
finish();</script></body></html>''')
        print(i,h["d"])

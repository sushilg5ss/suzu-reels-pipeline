"""vertical HyperFrames pages: hv.py -> ../hf/compositions/v*.html (durations and cue times from the timed shots)"""
import sys,json,os,subprocess,random
os.chdir("/home/claude/ksh/tr");sys.argv=["film_v.py","ep","none"];exec(compile(open("film_v.py").read(),"film_v.py","exec"))
J={}
for s in SHOTS:
    if s.get("kind")=="hf":J[s["id"]]={"d":(round(s["end"]*FPS)-round(s["t"]*FPS))/FPS,"items":{i["k"]:round(i["at"]-s["t"],2) for i in s["items"]}}
os.chdir("/home/claude/ksh");src=open("hfb.py").read().split('if __name__')[0];G={};exec(src,G)
CSS=G["CSS"].replace("1920px","WWW").replace("1080px","1920px").replace("WWW","1080px").replace("/*","/*")
LIB=G["LIB"].replace("y:1110","y:1950").replace("960-x*z","540-x*z").replace("500-y*z","800-y*z")
P={}
P["vbury"]='''<!--CSS-->
<section class="sc" id="A" style="background:linear-gradient(180deg,#081428,#15305a 45%,#3a5f8c)"><svg style="left:0;top:0;width:1080px;height:1920px"><g transform="translate(-300 280)">{{peaks:4:760:470:#12284a:#8fabcb}}{{peaks:9:860:330:#0d2140:#a9c1dc}}</g>
<g transform="translate(-172 -110) scale(1.5)"><path d="M190 900V600H640V900Z" fill="#8a5a3c"/><path d="M150 606L290 470H540L680 606Z" fill="#a33b2c"/><path d="M150 606L290 470H540L680 606Q600 560 415 566Q240 560 150 606Z" fill="#eef5fb"/><rect x="240" y="690" width="90" height="90" fill="#FFD27a"/><rect x="500" y="690" width="90" height="90" fill="#FFD27a"/><rect x="368" y="700" width="96" height="200" fill="#4a2c1c"/></g>
<g id="snow"><path id="sp2" fill="#C5D6E8"/><path id="sp" fill="#EAF2FA"/></g><g id="rul"></g></svg>{{fl:3:90:snow:1080}}</section>
<!--JS-->
first('#A');fall();$('#sp').setAttribute('d',DRIFT(-20,1100,850,1.3,1400));$('#sp2').setAttribute('d',DRIFT(-20,1100,800,1,1400));
let R='<path d="M985 1240V790" stroke="#FFC83D" stroke-width="10"/>';for(let f=0;f<=10;f+=2)R+=`<path d="M${f==10?950:962} ${1240-f*45}H1008" stroke="#FFC83D" stroke-width="9"/>`;NS('#rul',R+'<text x="1040" y="768" text-anchor="end" font-size="62" font-weight="800" fill="#FFC83D" stroke="#08182E" stroke-width="12" paint-order="stroke">10 फ़ुट</text>');
tl.fromTo('#snow',{y:420},{y:0,duration:Math.min(2.1,D-.3),ease:'power1.inOut'},.05);'''
P["vstorm"]='''.w{position:absolute;left:0;top:0;width:3550px;height:2362px;transform-origin:0 0}.wb{position:absolute;left:-455px;top:0;width:5006px;height:2362px;background:url(../assets/img/world.jpg)}.cy{position:absolute;width:760px;height:760px;background:url(../assets/img/cyc.png) center/cover;margin:-380px 0 0 -380px;left:0;top:0}.tg{position:absolute;white-space:nowrap;font-weight:800;text-shadow:0 4px 18px #000,0 0 6px #000}
.cd{position:absolute;left:60px;width:960px;height:216px;border-radius:26px;background:rgba(8,24,46,.95);border-left:14px solid #7FE0FF;white-space:nowrap}.cd b{position:absolute;left:40px;top:26px;width:110px;font-size:150px;line-height:170px;color:#7FE0FF}.cd i{position:absolute;left:180px;top:18px;font-style:normal;font-size:84px}.cd u{position:absolute;left:182px;top:128px;text-decoration:none;font-size:52px;color:#C8DCF0;font-weight:600}<!--CSS-->
<section class="sc" id="A" style="background:#06142a"><div class="w" id="W"><div class="wb"></div><svg style="left:0;top:0;width:3550px;height:2362px" viewBox="0 0 3550 2362"><path id="pt" d="M880 905C1300 760 1650 980 2050 960S2750 860 3140 912" stroke="#7FE0FF" stroke-width="16" fill="none" opacity=".75"/><g id="mo" stroke="#54B8FF" stroke-width="24" fill="none" stroke-linecap="round"><path d="M2500 1640C2560 1450 2700 1310 2900 1120"/><path d="M2680 1700C2740 1520 2840 1370 3000 1150"/><path d="M2860 1760C2900 1590 2990 1430 3080 1180"/></g><g id="dr"></g><g id="kp"><circle cx="3140" cy="912" r="34" fill="none" stroke="#F0482A" stroke-width="12" id="kr"/><circle cx="3140" cy="912" r="22" fill="#F0482A" stroke="#fff" stroke-width="7"/></g></svg>
<div class="cy" id="c2"></div><div class="cy" id="c1"></div><div class="tg" id="ta" style="left:2270px;top:1375px;font-size:112px;color:#BFE9FF">अरब सागर</div><div class="tg" id="tk" style="left:2985px;top:955px;font-size:108px">कश्मीर</div></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,12,26,.92),rgba(4,12,26,.25) 34%,transparent 45%,transparent 66%,#06142a 88%)"></div>
<div class="a x sh th" style="left:0;width:1080px;text-align:center;top:400px;font-size:104px">इस बार <span class="g">3 चीज़ें</span></div><div class="a x sh th" style="left:0;width:1080px;text-align:center;top:530px;font-size:84px">एक साथ हुईं</div>
<div class="cd e1" style="top:385px"><b>1</b><i>एक नहीं, 2 सिस्टम</i><u>एक के पीछे एक</u></div><div class="cd e2" style="top:385px"><b>2</b><i>चाल बहुत धीमी</i><u>3 से 4 दिन बरसते रहे</u></div><div class="cd e3" style="top:385px"><b>3</b><i>अरब सागर की नमी</i><u>रास्ते में भर-भर के मिली</u></div></section>
<!--JS-->
first('#A');cam('#W',2350,1000,.85,0);cam('#W',2780,1000,.88,C.one-.9,1.8);cam('#W',2800,1050,.9,C.ara-.3,1.8);
tl.fromTo('#c1',{rotation:0},{rotation:-420,duration:D,ease:'none'},0);tl.fromTo('#c2',{rotation:60},{rotation:-340,duration:D,ease:'none'},0);
const PT=$('#pt'),PL=PT.getTotalLength(),mv=(s,a,b,t,d,e)=>{const o={u:a},f=()=>{const p=PT.getPointAtLength(PL*o.u);gsap.set(s,{x:p.x,y:p.y})};f();tl.to(o,{u:b,duration:d,ease:e??'none',onUpdate:f},t)};
gsap.set('#c1',{opacity:.96,scale:.85});gsap.set('#c2',{opacity:0,scale:.8});tl.to('#c1',{scale:1.15,duration:4},C.ara);
mv('#c2',.36,.58,C.one,C.two-C.one,'power1.out');mv('#c2',.58,.78,C.two,D-C.two);mv('#c1',.55,.86,0,C.two,'power1.out');mv('#c1',.86,.985,C.two,D-C.two);tl.to('#c2',{opacity:.92,duration:.7},C.one+.5);
rise('.th',.05,{st:.12});off('.th',C.one-.2,.18);slide('.e1',C.one);off('.e1',C.two-.2,.18);slide('.e2',C.two);off('.e2',C.ara-.2,.18);slide('.e3',C.ara);
pop('#tk',.5,{from:.7});tl.fromTo('#kr',{attr:{r:26},opacity:1},{attr:{r:100},opacity:0,duration:1.1,repeat:Math.ceil(D/1.1)-1,ease:'power1.out'},0);
pop('#ta',C.ara+.5,{from:.7});line('#mo path',C.moist-.6,1.5,{st:.18});let q='';for(let i=0;i<24;i++)q+=`<path class="dp" d="M0 -20Q16 4 0 16Q-16 4 0 -20Z" fill="#DFF3FF"/>`;NS('#dr',q);const MP=$$('#mo path');$$('.dp').forEach((e,i)=>{const p=MP[i%3],L=p.getTotalLength(),o={u:0};gsap.set(e,{opacity:0});tl.set(e,{opacity:1},C.moist+.2+i*.07);tl.to(o,{u:1,duration:1.25,repeat:2,ease:'none',onUpdate(){const c=p.getPointAtLength(L*o.u);e.setAttribute('transform',`translate(${c.x} ${c.y}) scale(1.9)`)}},C.moist+.2+i*.07)});'''
import re
oro=open("hf/src/oro.html").read();sv=re.search(r'<svg class="f">(.*?)</svg>',oro,re.S).group(1).replace("V1100Z","V1500Z").replace("H-10 1100","")
sv=sv.replace('M-10 1100V900','M-10 1700V900').replace("V1500Z","V1700Z")
P["voro"]='''.st2{position:absolute;left:0;width:1080px;top:380px;text-align:center;white-space:nowrap;font-weight:800}.st2 span{display:inline-block;font-size:92px;border-radius:99px;padding:8px 60px;line-height:1.35;background:rgba(8,24,46,.95);border:6px solid #7FE0FF}<!--CSS-->
<section class="sc" id="A" style="background:linear-gradient(180deg,#17365f,#5f8fbd 65%)"><svg style="left:0;top:0;width:1080px;height:1920px"><g transform="translate(-776 345) scale(1.17)">'''+sv+'''</g></svg><div id="S" style="position:absolute;left:300px;top:640px;width:770px;height:900px;overflow:hidden">{{fl:72:110:snow:770}}</div><div id="RR" style="position:absolute;left:-60px;top:680px;width:470px;height:900px;overflow:hidden">{{fl:73:80:rain:470}}</div>
<div class="st2 a1"><span>नमी भरी हवा टकराई</span></div><div class="st2 a2"><span>ऊपर उठी</span></div><div class="st2 a3"><span>ठंडी हुई</span></div><div class="st2 a4"><span style="background:#F0482A;border-color:#fff">सारा पानी यहीं गिरा!</span></div><div class="a x sh" style="left:430px;top:1130px;font-size:96px">पीर पंजाल</div></section>
<!--JS-->
first('#A');fall();gsap.set('#A>svg',{transformOrigin:'60% 45%'});tl.fromTo('#A>svg',{scale:1},{scale:1.08,duration:D,ease:'none'},0);line('#ar path',.05,2.2,{st:.15,ease:'power1.in'});rise('.a1',C.hit-.2);off('.a1',C.up-.12,.12);shake('#mt',C.hit+.9,4);rise('.a2',C.up);off('.a2',C.cold-.12,.12);tl.fromTo('#cd',{opacity:0,y:90},{opacity:1,y:0,duration:1.1,immediateRender:true},C.up+.1);rise('.a3',C.cold);off('.a3',C.fall-.1,.1);tl.to('#cd',{attr:{fill:'#9FB2C8'},duration:.8},C.cold);slam('.a4',C.fall+.15,{r:0});tl.fromTo('#S,#RR',{opacity:0},{opacity:1,duration:.4,immediateRender:true},C.fall);tl.to('#ar',{opacity:.35,duration:.4},C.fall);'''
P["vwho"]='''.cx{position:absolute;left:50px;width:980px;height:222px;border-radius:28px;background:rgba(8,24,46,.95);white-space:nowrap;border-left:16px solid #F0482A}.cx i{position:absolute;left:40px;top:14px;font-style:normal;font-size:66px;font-weight:700;color:#C8DCF0}.cx b{position:absolute;left:40px;top:100px;font-size:82px;font-weight:800}.cx.k{border-color:#2EB878}
.ck{position:absolute;left:70px;width:940px;height:98px;white-space:nowrap;font-size:62px;font-weight:700}.ck s{position:absolute;left:0;top:8px;width:78px;height:78px;border-radius:20px;background:#2EB878;text-decoration:none}.ck s svg{left:0;top:0;width:78px;height:78px}.ck span{position:absolute;left:104px;top:6px}<!--CSS-->
<section class="sc" id="A" style="background:linear-gradient(180deg,#0c2344,#2a4d7a 70%,#1b2c44)"><svg style="left:0;top:0;width:1080px;height:1920px"><g opacity=".45" transform="translate(-400 760)">{{peaks:41:900:520:#16325a:#b8cde4}}</g></svg>{{fl:33:50:snow:1080}}
<div class="cx e1" style="top:372px"><i>28 और 29 दिसंबर वाले</i><b class="n1">अभी मत निकलो</b><b class="n2" style="color:#FFC83D">तारीख़ बदलवाओ</b></div>
<div class="cx k e2" style="top:616px"><i>30 दिसंबर से 3 जनवरी वाले</i><b>घबराकर कैंसल मत करो</b></div>
<div class="a x sh g ct" style="left:60px;top:850px;font-size:72px">पहले 3 बातें पक्की करो</div>
<div class="ck q1" style="top:952px"><s><svg viewBox="0 0 78 78"><path d="M18 40L34 56L61 24" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></s><span class="sh">फ़्लाइट चालू हो</span></div>
<div class="ck q2" style="top:1052px"><s><svg viewBox="0 0 78 78"><path d="M18 40L34 56L61 24" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></s><span class="sh">होटल में बिजली, पानी, हीटिंग</span></div>
<div class="ck q3" style="top:1152px"><s><svg viewBox="0 0 78 78"><path d="M18 40L34 56L61 24" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></s><span class="sh">प्लान में अभी सोनमर्ग नहीं</span></div></section>
<!--JS-->
first('#A');fall();slide('.e1',.05);off('.n1',C.chg-.12,.12);rise('.n2',C.chg,{y:40});slide('.e2',C.b);shake('.e2',C.can+.1,7);rise('.ct',C.chk);[['q1','c1'],['q2','c2'],['q3','c3']].forEach(([a,c])=>{slide('.'+a,C[c]);pop('.'+a+' s',C[c]+.15)});'''
for i,h in J.items():
    b,js=G["fill"](P[i]).split("<!--JS-->");css,b=b.split("<!--CSS-->")
    open(f"hf/compositions/{i}.html","w").write(f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><style>{CSS}{css}</style><script src="../assets/gsap.min.js"></script></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{h["d"]}" data-width="1080" data-height="1920"><div id="stage" class="clip" data-start="0" data-duration="{h["d"]}" data-track-index="1"><div id="bg"></div>{b}</div></div><script>const D={h["d"]},C={json.dumps(h["items"])};{LIB}
{js}
finish();</script></body></html>''');print(i,h)

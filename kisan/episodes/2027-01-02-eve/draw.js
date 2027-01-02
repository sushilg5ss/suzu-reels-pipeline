// खीस में देर मत कीजिए. Still photo post 1080x1350: lantern-lit cow shed at dusk, desi cow, calf at the udder. New drawings for this topic.
const W=1080,H=1350,CV=document.getElementById('c'),g=CV.getContext('2d'),S=Math.sin,PI=Math.PI;
const rnd=i=>{const v=S(i*127.1+11.7)*43758.5453;return v-Math.floor(v)},R2=(i,a,b)=>a+rnd(i)*(b-a);
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),ra=(c,a)=>{const h=hx(c);return `rgba(${h},${a})`};
const mix=(a,b,k)=>{const x=hx(a),y=hx(b);return '#'+x.map((v,i)=>Math.round(v+(y[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const off=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return c};
const lg=(c,x0,y0,x1,y1,...s)=>{const q=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,k])=>q.addColorStop(o,k));return q};
const rg=(c,x,y,r,...s)=>{const q=c.createRadialGradient(x,y,0,x,y,r);s.forEach(([o,k])=>q.addColorStop(o,k));return q};
const sv=(c,f)=>{c.save();f();c.restore()},el=(c,x,y,a,b,f,r=0)=>{c.fillStyle=f;c.beginPath();c.ellipse(x,y,a,b,r,0,7);c.fill()};
const LX=98,LY=452; // lantern flame
const glow=(x,y,r,c,a)=>sv(g,()=>{g.globalCompositeOperation='lighter';g.fillStyle=rg(g,x,y,r,[0,ra(c,a)],[.3,ra(c,a*.42)],[1,ra(c,0)]);g.fillRect(x-r,y-r,2*r,2*r)});
const MOTT=off(512,512,c=>{c.fillStyle='#808080';c.fillRect(0,0,512,512);for(let i=0;i<1300;i++){const r=2+rnd(i+41)*20;el(c,rnd(i+5)*512,rnd(i+21)*512,r,r*.6,rnd(i+61)>.5?'rgba(255,255,255,.10)':'rgba(0,0,0,.12)',rnd(i)*3)}});
// ---------- shed: mud wall, doorway to a blue dusk, posts, thatch ----------
g.fillStyle=lg(g,0,300,0,900,[0,'#5A3820'],[1,'#7A4E2C']);g.fillRect(0,0,W,H);
sv(g,()=>{g.globalCompositeOperation='overlay';g.globalAlpha=.75;for(let i=0;i<3;i++)for(let j=0;j<3;j++)g.drawImage(MOTT,i*512,j*512)});
for(let i=0;i<420;i++){g.strokeStyle=i%2?'rgba(240,196,130,.20)':'rgba(40,18,6,.24)';g.lineWidth=2;const x=rnd(i)*W,y=330+rnd(i+600)*560,a=rnd(i+9)*6;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a)*16,y+S(a)*16);g.stroke()} // straw in the mud plaster
const DX=596,DY=392,DW=330; // doorway
g.fillStyle=lg(g,0,DY,0,880,[0,'#16294E'],[.5,'#3B5A86'],[.82,'#8FA3B8'],[1,'#B9B7AE']);g.fillRect(DX,DY,DW,500);
sv(g,()=>{g.beginPath();g.rect(DX,DY,DW,500);g.clip();for(let i=0;i<26;i++)el(g,DX+rnd(i+3)*DW,DY+rnd(i+77)*190,1.2+rnd(i)*1.4,1.2+rnd(i)*1.4,'rgba(255,255,255,.7)');
 el(g,DX+250,DY+70,24,24,'#FBF3DA');el(g,DX+240,DY+64,22,22,'#1E335B');
 for(const [k,y,u] of[['#33507A',700,60],['#24405E',748,44]]){g.fillStyle=k;g.beginPath();g.moveTo(DX,900);for(let x=0;x<=DW;x+=6)g.lineTo(DX+x,y-u*Math.abs(S(x*.021+u))-rnd(x+u)*9);g.lineTo(DX+DW,900);g.fill()}
 for(let i=0;i<14;i++){const r=90+rnd(i)*80;g.fillStyle=rg(g,DX+rnd(i+30)*DW,800+rnd(i+50)*50,r,[0,'rgba(208,220,230,.24)'],[1,'rgba(208,220,230,0)']);g.fillRect(DX,600,DW,300)}});
const post=(x,w,y0,y1)=>{g.fillStyle=lg(g,x,0,x+w,0,[0,x>LX?'#B9783E':'#3A2212'],[.35,'#7A4A26'],[1,x>LX?'#2C180C':'#A9672F']);g.beginPath();g.moveTo(x+3,y0);g.lineTo(x+w-2,y0);g.lineTo(x+w+3,y1);g.lineTo(x-2,y1);g.fill();for(let i=0;i<9;i++){g.strokeStyle=i%2?'rgba(30,12,4,.4)':'rgba(255,206,140,.22)';g.lineWidth=2;const u=x+5+rnd(i+x)*(w-10);g.beginPath();g.moveTo(u,y0);g.bezierCurveTo(u+6,y0+160,u-6,y0+300,u+2,y1);g.stroke()}};
post(DX-26,30,360,895);post(DX+DW-4,32,360,895);
sv(g,()=>{g.fillStyle=lg(g,0,DY-34,0,DY+4,[0,'#A56C38'],[1,'#3A2010']);g.fillRect(DX-44,DY-32,DW+92,34)});
// ---------- floor and straw ----------
const GY=868;
g.fillStyle=lg(g,0,GY,0,H,[0,'#8A5A2E'],[.3,'#6B4320'],[1,'#2A170B']);g.fillRect(0,GY,W,H-GY);
const straw=(n,y0,y1,s,seed,al=1)=>{for(let i=0;i<n;i++){const x=rnd(i+seed)*1160-40,y=y0+rnd(i+seed+500)*(y1-y0),a=R2(i+seed+900,-.55,.55),l=(26+rnd(i+seed+1300)*52)*s,d=Math.max(0,1-Math.hypot(x-LX,y-800)/900),k=mix(mix('#7A5526','#C9973F',rnd(i+seed+1700)),'#FFDE8C',d*.6);g.strokeStyle='rgba(30,14,4,.35)';g.lineWidth=4*s;g.beginPath();g.moveTo(x,y+3);g.lineTo(x+Math.cos(a)*l,y+3+S(a)*l*.5);g.stroke();g.globalAlpha=al;g.strokeStyle=k;g.lineWidth=(2.2+rnd(i)*2)*s;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.5,y+S(a)*l*.25-5*s,x+Math.cos(a)*l,y+S(a)*l*.5);g.stroke();g.globalAlpha=1}};
straw(900,GY-4,1000,1,1);
// warm light of the lamp on wall and floor
glow(LX,LY,800,'#FF8E2E',.50);glow(LX,LY,300,'#FFA24A',.28);
sv(g,()=>{g.globalCompositeOperation='multiply';const q=g.createRadialGradient(LX,LY+80,260,LX,LY+80,1150);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(1,'rgba(74,62,92,1)');g.fillStyle=q;g.fillRect(0,0,W,H)});
// ---------- animals ----------
// fur: short strokes that follow the body, lit from the lamp side (left)
const fur=(c,x,y,w,h,n,a,b,ang,seed)=>{for(let i=0;i<n;i++){const X=x+rnd(i+seed)*w,Y=y+rnd(i+seed+4000)*h,l=7+rnd(i+seed+8000)*10,t=ang+R2(i+seed+100,-.35,.35);c.strokeStyle=i%2?a:b;c.lineWidth=1.3;c.beginPath();c.moveTo(X,Y);c.lineTo(X+Math.cos(t)*l,Y+S(t)*l);c.stroke()}};
function shape(c,path,base,lit,dark,box,seed,ang=.5){const p=new Path2D(path),[x,y,w,h]=box;c.fillStyle=lg(c,x,y+h*.1,x+w,y+h*.55,[0,lit],[.3,base],[.75,mix(base,dark,.55)],[1,dark]);c.fill(p);sv(c,()=>{c.clip(p);c.fillStyle=lg(c,0,y,0,y+h,[0,ra(lit,.30)],[.35,ra(lit,0)],[.7,ra(dark,.15)],[1,ra(dark,.75)]);c.fillRect(x,y,w,h);fur(c,x,y,w,h,Math.round(w*h/95),ra(lit,.16),ra(dark,.17),ang,seed);c.strokeStyle=ra('#FFD08A',.55);c.lineWidth=7;c.filter='blur(3px)';c.translate(3,4);c.stroke(p)});return p}
function leg(c,pts,base,lit,dark,hoof='#2B1D16',fade=.34){const M=c.getTransform(),O=off(W,H,o=>{o.setTransform(M);leg0(o,pts,base,lit,dark,hoof);const y0=pts[0][1],y1=pts.at(-1)[1],f=(y1-y0)*fade;o.globalCompositeOperation='destination-out';o.fillStyle=lg(o,0,y0,0,y0+f,[0,'rgba(0,0,0,1)'],[.25,'rgba(0,0,0,.9)'],[1,'rgba(0,0,0,0)']);o.fillRect(-900,y0-60,1800,f+60)});sv(c,()=>{c.setTransform(1,0,0,1,0,0);c.drawImage(O,0,0)})}
function leg0(c,pts,base,lit,dark,hoof){ // pts: [x,y,halfwidth]... last = fetlock, then hoof
 const L=[],Rr=[];pts.forEach(([x,y,w])=>{L.push([x-w,y]);Rr.unshift([x+w,y])});const a=[...L,...Rr];const xs=pts.map(p=>p[0]),x0=Math.min(...xs)-50,x1=Math.max(...xs)+40;
 c.fillStyle=lg(c,x0,0,x1,0,[0,lit],[.45,base],[1,dark]);c.beginPath();c.moveTo(...L[0]);for(let i=1;i<L.length;i++){const q=L[i-1],r=L[i];c.bezierCurveTo(q[0],q[1]+(r[1]-q[1])*.45,r[0],r[1]-(r[1]-q[1])*.45,r[0],r[1])}c.lineTo(...Rr[0]);for(let i=1;i<Rr.length;i++){const q=Rr[i-1],r=Rr[i];c.bezierCurveTo(q[0],q[1]+(r[1]-q[1])*.45,r[0],r[1]-(r[1]-q[1])*.45,r[0],r[1])}c.closePath();c.fill();
 sv(c,()=>{c.clip();fur(c,x0,pts[0][1],x1-x0,pts.at(-1)[1]-pts[0][1],260,ra(lit,.18),ra(dark,.2),1.5,pts[0][0]+900)});
 const [x,y,w]=pts.at(-1);c.fillStyle=lg(c,x-w-6,0,x+w+6,0,[0,mix(hoof,'#FFC98A',.35)],[1,hoof]);c.beginPath();c.moveTo(x-w-1,y-3);c.lineTo(x+w+1,y-3);c.lineTo(x+w+7,y+24);c.lineTo(x-w-9,y+24);c.closePath();c.fill();c.strokeStyle='rgba(0,0,0,.5)';c.lineWidth=2.5;c.beginPath();c.moveTo(x-3,y+2);c.lineTo(x-5,y+24);c.stroke()}
const shadow=(x,y,w,h)=>{for(let i=0;i<5;i++)el(g,x+i*9,y+i*2,w+i*15,h+i*6,'rgba(20,8,2,.17)')};
// cow: desi, red-brown, faces left. Origin = ground under the middle of the body
const CB='#A3532A',CL='#E09A5A',CD='#4A1E0E';
sv(g,()=>{g.translate(672,915);g.scale(1.0,1.0);shadow(0,6,350,26);
 // far legs
 leg(g,[[-178,-200,34],[-186,-104,19],[-184,-60,14],[-186,-22,16]],'#6B3219','#8A4826','#35150A','#2B1D16',.02);
 leg(g,[[196,-250,46],[222,-150,25],[206,-74,14],[204,-22,16]],'#6B3219','#8A4826','#35150A','#2B1D16',.02);
 // tail behind the thigh, to the right edge
 g.strokeStyle=lg(g,0,-400,0,-120,[0,'#8A4220'],[1,'#4A1E0E']);g.lineWidth=15;g.lineCap='round';g.beginPath();g.moveTo(300,-392);g.bezierCurveTo(352,-372,346,-260,338,-170);g.stroke();
 for(let i=0;i<26;i++){g.strokeStyle=i%3?'#1F120C':'#4A2C1C';g.lineWidth=4;g.beginPath();g.moveTo(338+R2(i,-5,5),-182);g.quadraticCurveTo(338+R2(i+40,-22,22),-130,338+R2(i+80,-16,16),-84+R2(i+9,-18,14));g.stroke()}
 // udder with teats
 g.fillStyle=rg(g,118,-190,110,[0,'#F6BFA4'],[.6,'#DB8E74'],[1,'#8E4A3A']);g.beginPath();g.moveTo(52,-196);g.bezierCurveTo(50,-136,92,-112,140,-118);g.bezierCurveTo(186,-122,206,-160,206,-214);g.closePath();g.fill();
 for(const [x,y,r] of[[82,-130,-.05],[118,-120,0],[158,-121,.06]])sv(g,()=>{g.translate(x,y);g.rotate(r);g.fillStyle=lg(g,-9,0,9,0,[0,'#F7BFA6'],[1,'#B56A55']);g.beginPath();g.roundRect(-8,-6,16,34,8);g.fill()});
 // body, neck, hump, dewlap in one outline
 shape(g,'M300 -396 C326 -372 332 -318 322 -262 C316 -226 296 -196 262 -190 C226 -186 204 -214 176 -206 C110 -176 20 -150 -70 -152 C-130 -152 -186 -156 -222 -176 C-262 -150 -300 -176 -318 -214 C-336 -196 -356 -222 -362 -256 C-384 -268 -398 -300 -398 -330 L-372 -436 C-330 -442 -276 -432 -236 -446 C-226 -488 -170 -506 -138 -474 C-122 -456 -112 -434 -92 -424 C-20 -408 90 -408 176 -420 C226 -428 276 -420 300 -396 Z',CB,CL,CD,[-400,-510,740,370],11,.35);
 // soft muscles: shoulder, ribs, hip, flank
 sv(g,()=>{g.filter='blur(9px)';g.strokeStyle='rgba(60,22,8,.42)';g.lineWidth=12;g.beginPath();g.moveTo(-122,-418);g.bezierCurveTo(-92,-340,-108,-250,-150,-190);g.stroke();g.beginPath();g.moveTo(196,-404);g.bezierCurveTo(160,-340,158,-280,190,-216);g.stroke();g.strokeStyle='rgba(255,196,128,.20)';g.lineWidth=14;for(const x of[-50,0,50,100]){g.beginPath();g.moveTo(x,-370);g.quadraticCurveTo(x+18,-290,x-4,-214);g.stroke()}el(g,-190,-320,46,70,'rgba(255,190,120,.24)',.2);el(g,246,-330,44,60,'rgba(255,190,120,.16)')});
 sv(g,()=>{g.strokeStyle='rgba(66,26,10,.45)';g.lineWidth=5;g.lineCap='round';for(const [a,b,d,e,f,h] of[[-352,-330,-340,-280,-334,-226],[-322,-340,-308,-270,-306,-200],[-288,-330,-270,-250,-262,-184]]){g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(d,e,f,h);g.stroke()}});
 // near legs
 leg(g,[[-212,-300,62],[-226,-196,42],[-236,-118,23],[-232,-64,16],[-234,-22,18]],CB,CL,CD);
 leg(g,[[246,-350,70],[254,-250,62],[284,-158,31],[262,-82,17],[258,-22,18]],CB,'#C4763F',CD);
 // head, lowered a little, looking at us from the side
 sv(g,()=>{g.translate(-398,-384);g.rotate(-.10);
  // far horn, near horn
  const horn=(x,y,m,k1,k2)=>{g.fillStyle=lg(g,x-30,0,x+30,0,[0,k1],[1,k2]);g.beginPath();g.moveTo(x-15,y);g.bezierCurveTo(x-34,y-40,x-30+m,y-78,x+8+m,y-96);g.bezierCurveTo(x-2+m,y-66,x+4,y-36,x+15,y-4);g.closePath();g.fill()};
  horn(-26,-64,0,'#9A8266','#4E3A2A');
  shape(g,'M34 -60 C10 -84 -38 -86 -62 -58 C-86 -26 -112 24 -140 62 C-158 84 -156 116 -130 126 C-106 136 -82 126 -62 116 C-26 104 6 84 26 52 C48 18 54 -32 34 -60 Z',CB,'#EBAA68',CD,[-160,-90,215,225],71,1.0);
  horn(8,-66,0,'#E5D2AE','#6E5640');
  // muzzle
  g.fillStyle=lg(g,-158,60,-80,130,[0,'#7A5A4C'],[.5,'#3C2822'],[1,'#21140F']);g.beginPath();g.moveTo(-140,60);g.bezierCurveTo(-166,84,-160,120,-130,128);g.bezierCurveTo(-112,132,-98,126,-92,114);g.bezierCurveTo(-94,92,-112,68,-140,60);g.fill();
  el(g,-136,88,7,10,'#0E0806',.6);g.strokeStyle='#120906';g.lineWidth=4;g.beginPath();g.moveTo(-146,112);g.quadraticCurveTo(-112,120,-84,100);g.stroke();el(g,-146,76,8,4,'rgba(255,230,200,.55)',-.9);
  // eye: big, dark, soft lashes
  el(g,-46,-6,19,15,'rgba(50,18,6,.55)',.5);el(g,-46,-5,14.5,12,'#160B07',.4);el(g,-51,-9,4.5,4.5,'#FFF3DC');el(g,-41,0,2.4,2.4,'rgba(255,214,150,.8)');g.strokeStyle='#1A0D07';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(-65,-4);g.quadraticCurveTo(-50,-25,-29,-9);g.stroke();
  // ear, long and hanging back
  sv(g,()=>{g.translate(28,-36);g.rotate(.5);shape(g,'M-6 -14 C34 -34 92 -18 112 22 C84 40 28 34 -6 14 Z',CB,CL,CD,[-10,-36,126,80],33,.3);g.fillStyle='rgba(240,170,140,.45)';g.beginPath();g.moveTo(12,2);g.quadraticCurveTo(56,-10,92,18);g.quadraticCurveTo(50,24,12,2);g.fill()});
  // rope halter with a small brass bell on the neck
 });
 g.strokeStyle='#D9B36A';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-318,-434);g.quadraticCurveTo(-292,-340,-336,-234);g.stroke();g.strokeStyle='rgba(90,50,14,.7)';g.lineWidth=2;for(let i=0;i<20;i++){const u=i/19,x=-318*(1-u)**2+2*u*(1-u)*-292+u*u*-336,y=-434*(1-u)**2+2*u*(1-u)*-340+u*u*-234;g.beginPath();g.moveTo(x-5,y-3);g.lineTo(x+5,y+3);g.stroke()}
 g.fillStyle=lg(g,-360,0,-316,0,[0,'#FFE08A'],[.5,'#D39A2E'],[1,'#7A4C10']);g.beginPath();g.moveTo(-348,-232);g.quadraticCurveTo(-338,-246,-328,-232);g.lineTo(-318,-196);g.lineTo(-358,-196);g.closePath();g.fill();el(g,-338,-192,6,7,'#4A2C08');
});
// calf: pale fawn, in front, faces right, muzzle up at the teat
const KB='#CC8A50',KL='#FFD9A0',KD='#70401F';
sv(g,()=>{g.translate(620,957);shadow(-6,4,170,18);
 leg(g,[[-128,-130,22],[-112,-84,13],[-122,-42,9],[-122,-14,10]],'#8E5930','#B9783F','#55301A','#2B1D16',.02);leg(g,[[4,-120,18],[8,-66,11],[6,-34,9],[8,-14,10]],'#8E5930','#B9783F','#55301A','#2B1D16',.02);
 g.strokeStyle='#A9693A';g.lineWidth=11;g.lineCap='round';g.beginPath();g.moveTo(-170,-218);g.bezierCurveTo(-198,-206,-196,-150,-190,-118);g.stroke();for(let i=0;i<14;i++){g.strokeStyle=i%3?'#4A2A16':'#7A4A28';g.lineWidth=3.5;g.beginPath();g.moveTo(-190,-132);g.quadraticCurveTo(-190+R2(i,-11,11),-108,-190+R2(i+30,-8,8),-84+R2(i+5,-8,8));g.stroke()}
 shape(g,'M-172 -222 C-140 -240 -80 -228 -36 -226 C-6 -226 16 -236 40 -238 C66 -236 78 -206 70 -184 C58 -160 46 -134 22 -112 C-14 -98 -70 -98 -104 -110 C-130 -100 -160 -112 -172 -146 C-184 -172 -186 -206 -172 -222 Z',KB,KL,KD,[-190,-242,270,150],5,.25);
 sv(g,()=>{g.filter='blur(6px)';g.strokeStyle='rgba(96,50,20,.38)';g.lineWidth=8;g.beginPath();g.moveTo(-96,-214);g.quadraticCurveTo(-118,-170,-98,-122);g.stroke();g.beginPath();g.moveTo(-8,-214);g.quadraticCurveTo(6,-170,-12,-120);g.stroke()});
 leg(g,[[-140,-200,34],[-144,-140,30],[-134,-88,16],[-152,-44,10],[-150,-10,12]],KB,KL,KD);leg(g,[[2,-188,28],[-6,-130,23],[-14,-70,14],[-14,-36,10],[-14,-10,12]],KB,KL,KD);
 // head: reaches up to the udder
 sv(g,()=>{g.translate(40,-190);g.rotate(-.12);
  shape(g,'M-34 -18 C-20 -44 18 -46 40 -28 C62 -14 84 2 100 12 C116 24 112 46 94 50 C70 56 40 54 12 46 C-20 40 -44 10 -34 -18 Z',KB,KL,KD,[-44,-48,160,106],19,.5);
  g.fillStyle=lg(g,80,0,116,50,[0,'#8A6450'],[1,'#3A221A']);g.beginPath();g.moveTo(92,6);g.bezierCurveTo(118,20,116,46,94,51);g.bezierCurveTo(82,46,80,22,92,6);g.fill();el(g,102,22,4,5.5,'#150A07',-.5);
  el(g,30,-8,11.5,9.5,'#1A0D08',-.2);el(g,27,-12,3.6,3.6,'#FFF6E4');g.strokeStyle='#2A150C';g.lineWidth=3.5;g.lineCap='round';g.beginPath();g.moveTo(17,-9);g.quadraticCurveTo(30,-24,44,-10);g.stroke();
  sv(g,()=>{g.translate(-20,-14);g.rotate(2.75);shape(g,'M-4 -10 C26 -24 66 -12 80 16 C58 30 20 24 -4 10 Z',KB,KL,KD,[-8,-26,92,60],55,.3);g.fillStyle='rgba(246,180,150,.55)';g.beginPath();g.moveTo(10,2);g.quadraticCurveTo(40,-6,66,14);g.quadraticCurveTo(36,16,10,2);g.fill()})});
});
straw(330,955,1010,1.15,7000);
// breath steam near the cow's nose and the calf: cold evening
for(let i=0;i<22;i++){const u=i/22,x=118-u*70+R2(i,-16,16),y=640-u*70+R2(i+20,-16,16),r=22+u*46;g.fillStyle=rg(g,x,y,r,[0,`rgba(255,226,186,${.15*(1-u*.6)})`],[1,'rgba(255,226,186,0)']);g.fillRect(x-r,y-r,2*r,2*r)}
// ---------- lantern ----------
sv(g,()=>{g.translate(LX,LY);g.strokeStyle='#2A180C';g.lineWidth=5;g.beginPath();g.moveTo(0,-170);g.lineTo(0,-92);g.stroke();g.strokeStyle='#5A4634';g.lineWidth=5;g.beginPath();g.arc(0,-40,52,PI*1.05,PI*1.95);g.stroke();
 const m=lg(g,-46,0,46,0,[0,'#3E4A46'],[.35,'#9DB0A4'],[.6,'#5E6F68'],[1,'#1E2624']);g.fillStyle=m;g.beginPath();g.moveTo(-20,-76);g.lineTo(20,-76);g.lineTo(32,-50);g.lineTo(-32,-50);g.fill();
 g.fillStyle=rg(g,0,4,58,[0,'#FFF6CF'],[.45,'#FFCF6A'],[1,'#E07E1E']);g.beginPath();g.moveTo(-24,-50);g.bezierCurveTo(-50,-20,-46,30,-26,48);g.lineTo(26,48);g.bezierCurveTo(46,30,50,-20,24,-50);g.fill();
 g.fillStyle='#FFFDF0';g.beginPath();g.moveTo(0,-26);g.bezierCurveTo(22,6,14,34,0,36);g.bezierCurveTo(-14,34,-20,8,0,-26);g.fill();
 g.strokeStyle='#4A5650';g.lineWidth=5;for(const d of[-1,1]){g.beginPath();g.moveTo(d*28,-52);g.bezierCurveTo(d*62,-20,d*60,30,d*36,54);g.stroke()}g.lineWidth=3;g.beginPath();g.moveTo(-46,0);g.quadraticCurveTo(0,10,46,0);g.stroke();
 g.fillStyle=m;g.beginPath();g.moveTo(-34,48);g.lineTo(34,48);g.lineTo(46,86);g.lineTo(-46,86);g.fill()});
glow(LX,LY,210,'#FF9E40',.34);glow(LX,LY,80,'#FFE2A0',.45);
// dust in the light, three depths
sv(g,()=>{g.globalCompositeOperation='lighter';for(let i=0;i<90;i++){const d=rnd(i+3),r=1.2+d*d*6,x=rnd(i)*W,y=350+rnd(i+50)*600,k=Math.max(0,1-Math.hypot(x-LX,y-LY)/760);el(g,x,y,r,r,`rgba(255,206,130,${k*(d>.8?.16:.5)})`)}});
// ---------- thatch eave and dark top for the headline ----------
g.fillStyle='#23110A';g.fillRect(0,0,W,318);
for(let i=0;i<520;i++){const x=rnd(i+15)*W,l=24+rnd(i+70)*44,k=Math.max(0,1-Math.abs(x-LX)/620);g.strokeStyle=mix(mix('#3A2110','#7A5226',rnd(i+5)),'#FFC766',k*.55*rnd(i+8));g.lineWidth=3+rnd(i)*3;g.beginPath();g.moveTo(x,296);g.lineTo(x+R2(i+2,-9,9),316+l*.6);g.stroke()}
g.fillStyle=lg(g,0,240,0,312,[0,'rgba(35,17,10,1)'],[1,'rgba(35,17,10,0)']);g.fillRect(0,240,W,72);
// ---------- grade: warm light, cool shadow, soft bloom, vignette, grain ----------
const SM=off(135,169,c=>{c.drawImage(CV,0,0,135,169);c.globalCompositeOperation='multiply';c.drawImage(c.canvas,0,0)});
sv(g,()=>{g.globalCompositeOperation='lighter';g.globalAlpha=.16;g.imageSmoothingQuality='high';g.filter='blur(14px)';g.drawImage(SM,-10,-10,W+20,H+20)});
{const q=g.createRadialGradient(500,660,480,540,700,1000);q.addColorStop(0,'rgba(14,8,20,0)');q.addColorStop(1,'rgba(14,8,20,.5)');g.fillStyle=q;g.fillRect(0,300,W,H)}
const d=g.getImageData(0,0,W,H);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;const v=(s%13)-6;d.data[i]+=v;d.data[i+1]+=v;d.data[i+2]+=v}g.putImageData(d,0,0);
// ---------- text layer ----------
const T=(x,y,s,t,f='#fff',an='middle',w=800,ex='')=>`<text x="${x}" y="${y}" font-size="${s}" font-weight="${w}" fill="${f}" text-anchor="${an}" ${ex}>${t}</text>`;
const card=(x,n,a,b,ic)=>`<g transform="translate(${x} 990)"><rect width="318" height="236" rx="26" fill="#FFF4DD"/><rect x="9" y="9" width="300" height="218" rx="19" fill="none" stroke="#D08A3A" stroke-width="3"/><circle cx="54" cy="54" r="31" fill="#A33A1E"/>${T(54,70,45,n,'#FFF4DD')}${ic}${T(159,158,42,a,'#4A1E0E')}${T(159,212,42,b,'#4A1E0E')}</g>`;
const K='#4A1E0E';
const i1=`<g transform="translate(186 56) scale(.78)"><path d="M-44-20C-84-44-98-14-92 2-72 10-54 4-42-4ZM44-20C84-44 98-14 92 2 72 10 54 4 42-4Z" fill="#C98A52" stroke="${K}" stroke-width="5" stroke-linejoin="round"/><path d="M-44-26C-34-58 34-58 44-26 48 0 36 20 32 40H-32C-36 20-48 0-44-26Z" fill="#E6AE72" stroke="${K}" stroke-width="5"/><ellipse cy="40" rx="40" ry="25" fill="#F2B7A0" stroke="${K}" stroke-width="5"/><ellipse cx="-15" cy="34" rx="6" ry="8" fill="${K}"/><ellipse cx="15" cy="34" rx="6" ry="8" fill="${K}"/><path d="M-12 52Q0 58 12 52" stroke="${K}" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="-24" cy="-10" r="7" fill="${K}"/><circle cx="24" cy="-10" r="7" fill="${K}"/></g>`;
const i2=`<g transform="translate(190 60) scale(.92)"><path d="M-66 28C-60 4-62-18-50-32-20-42 26-26 56-38 66-14 54 8 64 30 30 40-28 22-66 28Z" fill="#D9A45E" stroke="${K}" stroke-width="5" stroke-linejoin="round"/><path d="M-58-4C-20-14 24 4 60-8M-62 14C-24 4 26 22 60 12M-52-20C-20-28 22-12 58-24M-34-36C-38-10-34 8-38 26M-4-34C-8-8-2 10-6 30M26-32C22-8 30 10 28 34" stroke="#9A6226" stroke-width="3.5" fill="none"/></g>`;
const i3=`<g transform="translate(190 58) scale(.92)"><circle r="45" fill="#fff" stroke="${K}" stroke-width="7"/><path d="M0-36V-30M36 0H30M0 36V30M-36 0H-30" stroke="${K}" stroke-width="5" stroke-linecap="round"/><path d="M0-25V0L17 11" stroke="#A33A1E" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
document.getElementById('s').innerHTML=`<svg width="1080" height="1350" viewBox="0 0 1080 1350">
${T(540,104,66,'गाय या भैंस ब्याई है?','#FFD98A')}
${T(540,232,122,'खीस में देर नहीं!','#FFFFFF')}
${card(48,1,'नाक-मुँह','साफ़ कीजिए',i1)}${card(381,2,'पोंछकर','सूखा रखिए',i2)}${card(714,3,'आधे से 2 घंटे','के भीतर खीस',i3)}
${T(540,1276,39,'बच्चा कमज़ोर हो या दूध न पिए, तो तुरंत पशु चिकित्सक को बुलाइए','#FFE7B8','middle',700)}
${T(540,1322,34,'@thekisanacademy','#FFC53A','middle',700)}
</svg>`;

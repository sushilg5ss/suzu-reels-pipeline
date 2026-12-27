const tl=gsap.timeline({paused:true}),$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$$('.stamp,.ctr').length&&gsap.set('.stamp,.ctr',{transformOrigin:'50% 50%'});
const IR={immediateRender:true};
function pop(s,t,o={}){tl.fromTo(s,{scale:o.from??.3,opacity:0},{scale:1,opacity:1,duration:o.d??.55,ease:o.e??'back.out(1.7)',stagger:o.st??0,...IR},t)}
function rise(s,t,o={}){tl.fromTo(s,{y:o.y??70,opacity:0},{y:0,opacity:1,duration:o.d??.6,ease:'expo.out',stagger:o.st??0,...IR},t)}
function slide(s,t,o={}){tl.fromTo(s,{x:o.x??-120,opacity:0},{x:0,opacity:1,duration:o.d??.6,ease:'expo.out',stagger:o.st??0,...IR},t)}
function slam(s,t,o={}){tl.fromTo(s,{scale:2.7,opacity:0,rotation:(o.r??-7)-9},{scale:1,opacity:1,rotation:o.r??-7,duration:.24,ease:'power4.in',...IR},t);if(o.shake!==0)shake(o.on??'#stage',t+.24,o.a??9)}
function shake(s,t,a=9){tl.to(s,{keyframes:[{x:a,y:-a*.6},{x:-a*.8,y:a*.5},{x:a*.5,y:a*.3},{x:-a*.25,y:-a*.2},{x:0,y:0}],duration:.36,ease:'none'},t)}
function wipe(s,t,o={}){tl.fromTo(s,{clipPath:'inset(-20% 100% -20% 0%)'},{clipPath:'inset(-20% -5% -20% 0%)',duration:o.d??.6,ease:o.e??'power3.inOut',stagger:o.st??0,...IR},t)}
function fade(s,t,d=.4){tl.fromTo(s,{opacity:0},{opacity:1,duration:d,ease:'none',...IR},t)}
function off(s,t,d=.25){tl.to(s,{opacity:0,duration:d,ease:'none',overwrite:false},t)}
function line(s,t,d,o={}){$$(s).forEach(e=>{e.setAttribute('pathLength',1000);e.style.strokeDasharray='1000 1000'});tl.fromTo(s,{strokeDashoffset:1000},{strokeDashoffset:0,duration:d,ease:o.e??'power2.inOut',stagger:o.st??0,...IR},t)}
function count(s,a,b,t,d,f,e='power2.out'){const o={v:a},el=$(s);f=f??(v=>Math.round(v).toLocaleString('en-IN'));el.textContent=f(a);tl.to(o,{v:b,duration:d,ease:e,onUpdate(){el.textContent=f(o.v)}},t)}
function wheels(s,t,d,turns){$$(s+' .wh').forEach(w=>{gsap.set(w,{svgOrigin:w.dataset.x+' '+w.dataset.y});tl.fromTo(w,{rotation:0},{rotation:360*turns,duration:d,ease:'none',immediateRender:false},t)})}
function bob(s,t,d,a=3,p=.22){const n=Math.max(1,Math.floor(d/p));tl.fromTo(s,{y:0},{y:-a,duration:p,ease:'sine.inOut',yoyo:true,repeat:n%2?n:n-1,immediateRender:false},t)}
function ken(s,t,d,o={}){tl.fromTo(s,{scale:o.a??1.02,x:o.x0??0,y:o.y0??0},{scale:o.b??1.13,x:o.x??0,y:o.y??0,duration:d,ease:'none',...IR},t)}
function show(s,t){tl.set(s,{visibility:'visible'},t)}function hide(s,t){tl.set(s,{visibility:'hidden'},t)}
function first(s){gsap.set(s,{visibility:'visible'})}
/* woven topi band crosses the frame and uncovers the next scene */
function cut(a,b,t){const d=.62,s=t-d/2;show(b,s);tl.set('#sweep',{visibility:'visible'},s);tl.fromTo('#sweep',{x:0},{x:2436,duration:d,ease:'power2.inOut',immediateRender:false},s);tl.fromTo(b,{clipPath:'inset(0px 1920px 0px 0px)'},{clipPath:'inset(0px 0px 0px 0px)',duration:d*.86,ease:'power2.inOut',immediateRender:false},s+.03);if(a)hide(a,s+d);tl.set('#sweep',{visibility:'hidden'},s+d+.01)}
function fall(){$$('.fl').forEach(e=>{const d=+e.dataset.d,o=+e.dataset.o,n=Math.ceil(D/d)+1;const q=gsap.timeline({paused:true});q.fromTo(e,{y:-30,x:0},{y:1110,x:+e.dataset.s,duration:d,ease:'none',repeat:n},0);tl.fromTo(q,{time:d*o},{time:d*o+D,duration:D,ease:'none'},0)});
$$('.rn').forEach(e=>{const d=+e.dataset.d,o=+e.dataset.o,n=Math.ceil(D/d)+1;const q=gsap.timeline({paused:true});q.fromTo(e,{y:-100,x:60},{y:1110,x:-140,duration:d,ease:'none',repeat:n},0);tl.fromTo(q,{time:d*o},{time:d*o+D,duration:D,ease:'none'},0)})}
function finish(){tl.set({}, {}, D);window.__timelines=window.__timelines||{};window.__timelines['main']=tl}
/* chapter title: used by scenes that open a chapter */
function title(id,d,k){rise(id+' .k',.12,{y:40,d:.45});wipe(id+' .t1',.22,{d:.5});wipe(id+' .t2',.42,{d:.5});slide(id+' .rail',0,{x:-40,d:.4});if($('#ovp')){const p=$('#ovp'),L=p.getTotalLength(),o={u:.1},f=()=>{const a=p.getPointAtLength(L*o.u),b=p.getPointAtLength(Math.min(L,L*o.u+9));$('#ov').setAttribute('transform',`translate(${a.x} ${a.y}) rotate(${Math.atan2(b.y-a.y,b.x-a.x)*57.3})`)};f();tl.to(o,{u:.93,duration:d+.3,ease:'sine.inOut',onUpdate:f},0)}else{tl.fromTo('#ov',{x:-330},{x:k??1500,duration:d+.4,ease:'sine.inOut'},0);wheels('#ov',0,d+.4,d*2.2);bob('#ov',0,d+.4,3,.18)}}
const NS=(sel,h)=>{const e=$(sel);e.insertAdjacentHTML('beforeend',h)};
function op2(d){slide('#op .rail',0,{x:-40,d:.4});rise('#op .k',.1,{y:40,d:.45});wipe('#op .t1',.2,{d:.5});wipe('#op .t2',.4,{d:.5});tl.fromTo('#op .hz',{y:60},{y:-20,duration:d+.4,ease:'none'},0)}
function cam(s,x,y,z,t,d,e){const v={x:960-x*z,y:500-y*z,scale:z};d?tl.to(s,{...v,duration:d,ease:e??'power2.inOut'},t):tl.set(s,v,t)}
function along(sel,path,t,d,a,b,o={}){const p=$(path),L=p.getTotalLength(),q={u:a},f=()=>{const c=p.getPointAtLength(L*q.u);$(sel).setAttribute('transform',`translate(${c.x} ${c.y}) scale(${o.s??1})`)};f();tl.to(q,{u:b,duration:d,ease:o.e??'none',onUpdate:f},t)}
const MAN=(x,y,h,c='#0d1f38',o=1)=>`<g transform="translate(${x} ${y}) scale(${h/372})" opacity="${o}"><circle cx="0" cy="-338" r="34" fill="${c}"/><path d="M-30 -298H30Q58 -298 60 -268L68 -150Q68 -134 54 -134Q42 -134 41 -148L38 -210L40 0H8L2 -140H-2L-8 0H-40L-38 -210L-41 -148Q-42 -134 -54 -134Q-68 -134 -68 -150L-60 -268Q-58 -298 -30 -298Z" fill="${c}"/></g>`;
const DRIFT=(x0,x1,y,s=1,h=700)=>{let p=`M${x0} ${y+h}V${y}`;const n=Math.max(2,Math.round((x1-x0)/90));for(let i=1;i<=n;i++){const a=x0+(x1-x0)*(i-.5)/n,b=x0+(x1-x0)*i/n;p+=`Q${a} ${y+(i%2?-16:10)*s} ${b} ${y}`}return p+`V${y+h}Z`};

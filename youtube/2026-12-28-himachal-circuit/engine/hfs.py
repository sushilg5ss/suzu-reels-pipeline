"""hfs.py id t,t,t [id ...] -> /tmp/hf_<id>.jpg sheet of stills via headless chrome (same page, timeline seek)"""
import sys,json,subprocess,os
ids=sys.argv[1::2];ts=sys.argv[2::2];js='''
const p=require('/home/claude/him/hf/node_modules/puppeteer-core');(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});const J=%s;for(const [id,T] of J){const g=await b.newPage();await g.setViewport({width:1920,height:1080});g.on('pageerror',e=>console.log(id,'ERR',e.message));g.on('console',m=>console.log(id,m.text()));g.on('requestfailed',r=>console.log(id,'MISS',r.url()));await g.goto('file:///home/claude/him/hf/compositions/'+id+'.html');await g.evaluate(()=>document.fonts.ready);let i=0;for(const t of T){await g.evaluate(t=>{const l=window.__timelines&&window.__timelines.main;if(l){l.seek(0,false);l.seek(t,false)}},t);await new Promise(r=>setTimeout(r,80));await g.screenshot({path:'/tmp/hs_'+id+'_'+(i++)+'.jpg',type:'jpeg',quality:88})}await g.close()}await b.close()})()'''%json.dumps([[i,[float(x) for x in t.split(",")]] for i,t in zip(ids,ts)])
open("/tmp/hs.js","w").write(js);r=subprocess.run(["node","/tmp/hs.js"],capture_output=True,text=True);print(r.stdout[-1500:],r.stderr[-1500:])
import cv2,numpy as np
for i,t in zip(ids,ts):
    I=[cv2.resize(cv2.imread(f"/tmp/hs_{i}_{k}.jpg"),(800,450),interpolation=cv2.INTER_AREA) for k in range(len(t.split(",")))]
    for q,x in zip(I,t.split(",")):cv2.putText(q,x,(8,440),0,.8,(0,255,255),2)
    I+=[np.zeros_like(I[0])]*((-len(I))%3);cv2.imwrite(f"/tmp/hf_{i}.jpg",np.vstack([np.hstack(I[a:a+3]) for a in range(0,len(I),3)]),[1,85])

"""com.py find N "query" ... -> ep/com/<slug>_<i>.jpg + ep/com.json (credit); sheet ep/comsheet_K.jpg"""
import urllib.error,sys,json,re,html,io,os,time,urllib.request,urllib.parse
from PIL import Image,ImageDraw,ImageFont
UA={"User-Agent":"SuzuTravelsVideo/1.0 (https://suzutravels.com; info@suzutravels.com)"}
def get(u):
    for k in range(14):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            err=e
            if e.code!=429: raise
            time.sleep(float(e.headers.get("retry-after") or 10)+4+k*3)
        except Exception as e:err=e;time.sleep(5)
    raise err
n=int(sys.argv[2]);os.makedirs("ep/com",exist_ok=True);C=json.load(open("ep/com.json")) if os.path.isfile("ep/com.json") else {};new=[]
for q in sys.argv[3:]:
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=n*3,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=1920))
    d={}
    for r in range(4):
        try:d=json.loads(get(u)).get("query",{}).get("pages",{})
        except Exception as e:print("ERR",q,e,flush=True)
        if d:break
        time.sleep(3)
    P=sorted(d.values(),key=lambda x:x["index"]);k=0;slug=re.sub(r"[^a-z0-9]+","-",q.lower())[:26]
    for p in P:
        i=p["imageinfo"][0];m=i["extmetadata"];lic=m.get("LicenseShortName",{}).get("value","")
        if i['width']<1400 or not re.match(r"(CC BY|CC0|Public domain|PDM)",lic) or "NC" in lic or "ND" in lic: continue
        a=re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")))).strip()[:60];name=f"{slug}_{k}"
        try:Image.open(io.BytesIO(get((i.get("thumburl") or i["url"]).split('?')[0]))).convert("RGB").save(f"ep/com/{name}.jpg",quality=92)
        except Exception as e:print("skip",e);continue
        C[name]=f"Photo: {a or 'Unknown'}, {lic} / Wikimedia Commons";new.append((name,p["title"][5:60]));k+=1;time.sleep(.4)
        if k>=n:break
    print(q,k,flush=True);time.sleep(.6)
json.dump(C,open("ep/com.json","w"),ensure_ascii=False,indent=1);f=ImageFont.truetype("/home/claude/rp/assets/fonts/Inter-SemiBold.otf",14)
k0=len([x for x in os.listdir("ep") if x.startswith("comsheet_")])
for s in range(0,len(new),25):
    t=new[s:s+25];sh=Image.new("RGB",(5*330,((len(t)+4)//5)*240),(20,20,20));d=ImageDraw.Draw(sh)
    for i,(nm,ti) in enumerate(t):
        im=Image.open(f"ep/com/{nm}.jpg");im.thumbnail((326,200));x,y=i%5*330,i//5*240;sh.paste(im,(x,y));d.text((x+3,y+202),nm,font=f,fill=(255,220,90));d.text((x+3,y+219),ti[:44],font=f,fill=(200,200,200))
    sh.save(f"ep/comsheet_{k0+s//25}.jpg",quality=85)

"""com2.py N query... : titles from the search page (html), licences in one api call"""
import sys,json,re,html,io,os,time,urllib.request,urllib.parse,urllib.error
from PIL import Image,ImageDraw,ImageFont
UA={"User-Agent":"SuzuTravelsVideo/1.0 (https://suzutravels.com; info@suzutravels.com)"}
def get(u,n=40):
    for k in range(n):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            err=e
            if e.code!=429:raise
            time.sleep(4+k%4*3)
        except Exception as e:err=e;time.sleep(4)
    raise err
N=int(sys.argv[1]);S={}
import collections
ZR=collections.Counter();QS=list(sys.argv[2:])
for q in QS:
    try:h=get("https://commons.wikimedia.org/w/index.php?"+urllib.parse.urlencode({"search":q+" filetype:bitmap","ns6":1,"title":"Special:MediaSearch" if 0 else "Special:Search","fulltext":1,"limit":20}),12).decode()
    except Exception as e:print("ERR",q,e,flush=True);continue
    t=[];[t.append(x) for x in re.findall(r'href="/wiki/(File:[^"#?]+\.(?:jpe?g|JPE?G|png))"',h) if x not in t]
    if not t and ZR[q]<6:ZR[q]+=1;QS.append(q);time.sleep(9);continue
    S[q]=[urllib.parse.unquote(x).replace("_"," ") for x in t[:N*3]];print(q,len(t),flush=True);time.sleep(1)
json.dump(S,open("ep/com_titles.json","w"),ensure_ascii=False)
A=sorted({x for v in S.values() for x in v});I={}
for i in range(0,len(A),40):
    d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",titles="|".join(A[i:i+40]),prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=1920)),200))
    for p in d["query"]["pages"].values():
        if "imageinfo" in p:I[p["title"]]=p["imageinfo"][0]
    print("meta",i,len(I),flush=True)
C=json.load(open("ep/com.json")) if os.path.isfile("ep/com.json") else {};new=[]
for q,v in S.items():
    slug=re.sub(r"[^a-z0-9]+","-",q.lower())[:26];k=0
    for t in v:
        i=I.get(t)
        if not i:continue
        m=i["extmetadata"];lic=m.get("LicenseShortName",{}).get("value","")
        if i["width"]<1300 or not re.match(r"(CC BY|CC0|Public domain|PDM)",lic) or "NC" in lic or "ND" in lic:continue
        a=re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")))).strip()[:60];nm=f"{slug}_{k}"
        try:Image.open(io.BytesIO(get((i.get("thumburl") or i["url"]).split("?")[0]))).convert("RGB").save(f"ep/com/{nm}.jpg",quality=92)
        except Exception as e:print("skip",t,e,flush=True);continue
        C[nm]=f"Photo: {a or 'Unknown'}, {lic} / Wikimedia Commons";new.append((nm,t[5:60]));k+=1;json.dump(C,open("ep/com.json","w"),ensure_ascii=False,indent=1);time.sleep(.5)
        if k>=N:break
    print("got",q,k,flush=True)
f=ImageFont.truetype("/home/claude/rp/assets/fonts/Inter-SemiBold.otf",14);k0=len([x for x in os.listdir("ep") if x.startswith("comsheet_")])
for s in range(0,len(new),25):
    t=new[s:s+25];sh=Image.new("RGB",(5*330,((len(t)+4)//5)*240),(20,20,20));d=ImageDraw.Draw(sh)
    for i,(nm,ti) in enumerate(t):
        im=Image.open(f"ep/com/{nm}.jpg");im.thumbnail((326,200));x,y=i%5*330,i//5*240;sh.paste(im,(x,y));d.text((x+3,y+202),nm,font=f,fill=(255,220,90));d.text((x+3,y+219),ti[:44],font=f,fill=(200,200,200))
    sh.save(f"ep/comsheet_{k0+s//25}.jpg",quality=85)
print("DONE",len(new))

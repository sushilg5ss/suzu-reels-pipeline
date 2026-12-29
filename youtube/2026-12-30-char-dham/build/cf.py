import json,re,html,io,os,time,urllib.request,urllib.parse,urllib.error,sys
from PIL import Image
UA={"User-Agent":"SuzuTravelsVideo/1.0 (https://suzutravels.com; info@suzutravels.com)"}
def get(u,n=40):
    for k in range(n):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(min(45,float(e.headers.get('retry-after') or 3)+1+k))
        except Exception: time.sleep(4)
    raise RuntimeError('gave up')
C=json.load(open('credits.json')) if os.path.isfile('credits.json') else {}
for spec in sys.argv[1:]:
    slug,n,q=spec.split('|');n=int(n)
    try:d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=20,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=1280)))).get('query',{}).get('pages',{})
    except Exception as e:print('ERR',slug,e,flush=True);continue
    k=0
    for p in sorted(d.values(),key=lambda x:x['index']):
        i=p['imageinfo'][0];m=i['extmetadata'];lic=m.get('LicenseShortName',{}).get('value','')
        if i['width']<1400 or i['width']<i['height']*1.1 or not re.match(r'(CC BY|CC0|Public domain|PDM)',lic) or 'NC' in lic or 'ND' in lic: continue
        a=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')))).strip()[:60]
        nm=f'{slug}_{k}'
        try:Image.open(io.BytesIO(get(i['thumburl'].split('?')[0]))).convert('RGB').save(f'ph/{nm}.jpg',quality=92)
        except Exception as e:print('skip',nm,e,flush=True);continue
        C[nm]=dict(title=p['title'][5:],by=a or 'Unknown',lic=lic,page=i.get('descriptionurl'));json.dump(C,open('credits.json','w'),ensure_ascii=False,indent=1)
        print(nm,p['title'][5:70],flush=True);k+=1;time.sleep(1.5)
        if k>=n:break
print('DONE',flush=True)

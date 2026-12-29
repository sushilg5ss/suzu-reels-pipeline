"""slug|exact Commons title -> ph/slug.jpg (max 2200 wide) + credits.json"""
import sys
A=sys.argv[1:];exec(open('/home/claude/cd/cf.py').read().split('for spec in')[0])
T=dict(a.split('|',1) for a in A);inv={}
L=[(k,v) for k,v in T.items() if not os.path.isfile(f'ph/{k}.jpg')]
for q in range(0,len(L),12):
    b=L[q:q+12];d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",titles='|'.join('File:'+v for _,v in b),prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=1920))))
    P={p['title'][5:]:p for p in d['query']['pages'].values()}
    for k,v in b:
        p=P.get(v) or P.get(v.replace('_',' ')) or P.get(v[0].upper()+v[1:])
        if not p or 'imageinfo' not in p:print('MISS',k,v);continue
        i=p['imageinfo'][0];m=i['extmetadata'];lic=m.get('LicenseShortName',{}).get('value','');a=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')))).strip()[:70]
        try:Image.open(io.BytesIO(get(i.get('thumburl',i['url']).split('?')[0]))).convert('RGB').save(f'ph/{k}.jpg',quality=93)
        except Exception as e:print('ERR',k,e);continue
        C[k]=dict(title=v,by=a or 'Unknown',lic=lic,page=i.get('descriptionurl'));json.dump(C,open('credits.json','w'),ensure_ascii=False,indent=1);print(k,i['width'],i['height'],lic,'|',a,flush=True);time.sleep(1.2)

import json,re,time,urllib.parse,sys
exec(open('cf.py').read().split('C=json.load')[0])
for c in sys.argv[1:]:
    try:d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",list="categorymembers",cmtitle="Category:"+c,cmlimit=200,cmtype="file|subcat"))))
    except Exception as e:print('ERR',c);continue
    print('##',c,'|'.join(m['title'].replace('File:','').replace('Category:','[C]') for m in d['query']['categorymembers'])[:3800],flush=True);time.sleep(2)

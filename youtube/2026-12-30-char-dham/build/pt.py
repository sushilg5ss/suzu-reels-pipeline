import json,re,html,time,urllib.parse,sys
sys.argv=['x'];exec(open('cf.py').read().split('C=json.load')[0])
Q=['Adi Shankara Ravi Varma', 'Shankaracharya painting', 'Ganga Avataran Ravi Varma', 'Bhagiratha', 'Descent of the Ganges painting', 'Rama linga worship painting', 'Rameshvara Rama linga', 'Rama Rameswaram', 'Hanuman Ravi Varma', 'Hanuman flying', 'Hanuman mountain painting', 'Dvaraka Harivamsa', 'Krishna Dvaraka', 'Dwaraka painting', 'Pandavas painting', 'Pandavas Himalayas', 'Bhima painting', 'Jagannath Kalighat', 'Jagannath Puri painting', 'Badrinath 1', 'Badrinath old', 'Badrinath painting', 'Nara Narayana', 'Vishnu Ravi Varma', 'Vishnu Shesha painting', 'Yamuna goddess painting', 'Yama painting', 'Vishvakarman painting', 'Kedarnath 1882', 'Kedarnath temple', 'Kedarnath temple snow', 'Kedarnath peak', 'Gangotri Fraser', 'Gungotri', 'Jumnotri', 'Jagannath temple Puri 18', 'Puri temple Fergusson', 'Rameswaram 18', 'Rameswaram corridor', 'Ramanathaswamy corridor', 'Dwarka 18', 'Dwarka temple', 'Dwarkadhish', 'pilgrims Himalaya 19', 'Yamunotri', 'Ramanathaswamy Temple', 'Sringeri Vidyashankara', 'Jagannath Rath Yatra Puri', 'Adi Shankara samadhi Kedarnath', 'Kedarnath 2013 temple', 'Kedarnath Bhairavnath', 'Bhagirathi Gangotri river', 'Hemkund Sahib', 'Gomukh glacier', 'Badrinath Neelkanth peak', 'Agni Teertham', 'Dhanushkodi', 'Indian soldiers 1962', 'Border Roads Himalaya', 'Haridwar Ganga aarti', 'Dwarka lighthouse sea']
O=json.load(open('pt.json')) if __import__('os').path.isfile('pt.json') else {}
for q in Q:
    if q in O: continue
    try:d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=25,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=1920)))).get('query',{}).get('pages',{})
    except Exception as e: print('ERR',q,flush=True);continue
    L=[]
    for p in sorted(d.values(),key=lambda x:x['index']):
        i=p['imageinfo'][0];m=i['extmetadata'];lic=m.get('LicenseShortName',{}).get('value','')
        if max(i['width'],i['height'])<1000 or not re.match(r'(CC BY|CC0|Public domain|PDM|No restr)',lic) or 'NC' in lic or 'ND' in lic: continue
        a=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')))).strip()[:60]
        L.append(dict(t=p['title'][5:],w=i['width'],h=i['height'],lic=lic,by=a,u=i['thumburl'].split('?')[0],page=i['descriptionurl']))
    O[q]=L;json.dump(O,open('pt.json','w'),ensure_ascii=False,indent=1)
    print('##',q);[print('  ',k,x['w'],x['h'],x['lic'][:9],x['t'][:95]) for k,x in enumerate(L[:12])]
    sys.stdout.flush();time.sleep(2)
print('DONE')

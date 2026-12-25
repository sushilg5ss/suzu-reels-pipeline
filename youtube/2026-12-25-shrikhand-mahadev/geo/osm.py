import glob,xml.etree.ElementTree as ET,json
N,NT,WY={},{},{}
for f in glob.glob('osm/*.osm'):
    try:r=ET.parse(f).getroot()
    except Exception as e: print(f,e);continue
    for n in r.iter('node'):
        N[n.get('id')]=(float(n.get('lon')),float(n.get('lat')));t={k.get('k'):k.get('v') for k in n.findall('tag')}
        if t: NT[n.get('id')]=t
    for w in r.iter('way'):
        t={k.get('k'):k.get('v') for k in w.findall('tag')}
        if 'highway' in t or 'natural' in t or 'waterway' in t: WY[w.get('id')]=(t,[x.get('ref') for x in w.findall('nd')])
json.dump([N,NT,WY],open('osm.json','w'))
for i,t in NT.items():
    if 'name' in t: print(N[i],t.get('name'),t.get('name:en'),{k:v for k,v in t.items() if k in('place','natural','tourism','amenity','ele')})
for i,(t,n) in WY.items():
    if t.get('highway') in('path','footway','track','steps') : 
        a=[N[k] for k in n if k in N]
        if len(a)>25 or t.get('name'):print(i,t.get('highway'),t.get('name'),len(a),a[0],a[-1])

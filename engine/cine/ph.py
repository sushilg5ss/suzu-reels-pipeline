import urllib.request,json,os,sys
from concurrent.futures import ThreadPoolExecutor
H={"User-Agent":"SuzuTravelsVideo/1.0 (info@suzutravels.com)"};R=os.environ.get("CINE_ASSETS",os.path.expanduser("~/.cache/cine_assets"))
def raw(u):
    for k in range(4):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read()
        except Exception as e:er=e
    raise er
def save(u,p):
    if os.path.isfile(p):return
    os.makedirs(os.path.dirname(p),exist_ok=True);b=raw(u);open(p,'wb').write(b)
def model(i,res='2k'):
    d=f"{R}/{i}";o=f"{d}/{i}.blend"
    if os.path.isfile(o):return o
    f=json.loads(raw(f"https://api.polyhaven.com/files/{i}"))['blend'];r=res if res in f else sorted(f)[0];q=f[r]['blend']
    with ThreadPoolExecutor(6) as e:list(e.map(lambda k:save(k[1]['url'],f"{d}/{k[0]}"),q.get('include',{}).items()))
    save(q['url'],o);return o
def tex(i,res='2k'):
    d=f"{R}/t_{i}";f=json.loads(raw(f"https://api.polyhaven.com/files/{i}")) if not os.path.isfile(f"{d}/ok") else None
    if f:
        for k,n in(('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('Displacement','disp')):
            if k in f:
                r=res if res in f[k] else sorted(f[k])[0];save(f[k][r]['jpg']['url'],f"{d}/{n}.jpg")
        open(f"{d}/ok",'w').write('1')
    return d
def hdri(i,res='2k'):
    p=f"{R}/{i}.hdr";save(f"https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/{res}/{i}_{res}.hdr",p);return p
if __name__=="__main__":
    for a in sys.argv[1:]:
        k,i=a.split(':')
        try:print({'m':model,'t':tex,'h':hdri}[k](i),flush=True)
        except Exception as e:print('ERR',a,e,flush=True)

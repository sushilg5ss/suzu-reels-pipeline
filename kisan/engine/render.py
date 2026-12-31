"""usage: python3 kisan/engine/render.py EP_DIR sheet T1 T2 ...  -> EP_DIR/sheet.jpg (look at every tile)
          python3 kisan/engine/render.py EP_DIR cover            -> EP_DIR/cover.jpg (1080x1920)
          python3 kisan/engine/render.py EP_DIR all              -> EP_DIR/reel.mp4 (needs mix.wav from audio.py)"""
import sys,subprocess,os,re,glob,shutil
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
ep=os.path.abspath(sys.argv[1]);mode=sys.argv[2]
exe=shutil.which("google-chrome") or shutil.which("chromium") or None
def page(p,f=None):
    b=p.chromium.launch(executable_path=exe);g=b.new_page(viewport={"width":1080,"height":1920});errs=[];g.on("pageerror",lambda e:errs.append(str(e)));g.goto(f"file://{ep}/page.html");g.evaluate("render(1);document.fonts.ready");g.wait_for_timeout(700)
    if errs:sys.exit("PAGE ERROR: "+errs[0])
    return g
def part(k,a,b):
    o=f"{ep}/part{k}.mp4";t=f"{ep}/tmp_part{k}.mp4"
    ff=subprocess.Popen(f"ffmpeg -y -v error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -vf scale=in_range=pc:out_range=tv {t}".split(),stdin=subprocess.PIPE)
    with sync_playwright() as p:
        g=page(p)
        for i in range(a,b):g.evaluate(f"render({i/30})");ff.stdin.write(g.screenshot(type="jpeg",quality=92))
    ff.stdin.close();assert ff.wait()==0;os.rename(t,o);return o
if __name__=="__main__":
    if mode=="sheet":
        ts=[float(x) for x in sys.argv[3:]]
        with sync_playwright() as p:
            g=page(p)
            for i,t in enumerate(ts):g.evaluate(f"render({t})");g.wait_for_timeout(50);g.screenshot(path=f"{ep}/s{i:02d}.jpg",type="jpeg",quality=85)
        fs=[f"{ep}/s{i:02d}.jpg" for i in range(len(ts))];subprocess.run(["montage",*fs,"-resize","360x","-tile","6x","-geometry","+6+6",f"{ep}/sheet.jpg"],check=True);[os.remove(f) for f in fs]
    elif mode=="cover":
        with sync_playwright() as p:
            g=page(p);g.evaluate("document.getElementById('r').innerHTML='<svg width=1080 height=1920 viewBox=\"0 0 1080 1920\">'+cover()+'</svg>'");g.wait_for_timeout(100);g.screenshot(path=f"{ep}/cover.jpg",type="jpeg",quality=93)
    else:
        d=float(re.search(r"const DUR=([\d.]+)",open(f"{ep}/page.html").read())[1]);n=int(d*30);k=max(2,min(4,os.cpu_count() or 2));cut=[n*i//k for i in range(k+1)]
        with ProcessPoolExecutor(k) as ex:fs=list(ex.map(part,range(k),cut[:-1],cut[1:]))
        open(f"{ep}/l.txt","w").write("".join(f"file {f}\n" for f in fs))
        subprocess.run(f"ffmpeg -y -v error -f concat -safe 0 -i {ep}/l.txt -i {ep}/mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart {ep}/reel.mp4".split(),check=True)
        [os.remove(f) for f in fs+[f"{ep}/l.txt"]];print(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size:stream=width,height","-of","compact",f"{ep}/reel.mp4"],capture_output=True,text=True).stdout)

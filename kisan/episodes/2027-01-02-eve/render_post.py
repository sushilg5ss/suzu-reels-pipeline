"""usage: python3 render_post.py  -> post.jpg (1080x1350 still photo post) from draw.js"""
import os,shutil
from playwright.sync_api import sync_playwright
ep=os.path.dirname(os.path.abspath(__file__));F=os.path.abspath(ep+"/../../engine/fonts")
css="".join("@font-face{font-family:B;font-weight:%d;src:url('file://%s/baloo-2-%s-%d-normal.woff2');unicode-range:%s}"%(w,F,n,w,u) for w in(600,700,800) for n,u in[("devanagari","U+0900-097F,U+200C-200D,U+20B9,U+25CC"),("latin","U+0000-00FF,U+2000-206F")])
open(ep+"/page.html","w").write(f'<meta charset=utf-8><style>{css}*{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden;background:#23110A}}canvas,#s{{position:absolute;left:0;top:0}}svg{{display:block;font-family:B}}</style><canvas id=c width=1080 height=1350></canvas><div id=s></div><script src="draw.js"></script>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which("google-chrome") or None);g=b.new_page(viewport={"width":1080,"height":1350});g.on("pageerror",lambda e:print("ERR",e))
    g.goto(f"file://{ep}/page.html");g.evaluate("document.fonts.ready");g.wait_for_timeout(900);g.screenshot(path=ep+"/post.jpg",type="jpeg",quality=94)

import sys
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in sys.argv[1:]:
        g=b.new_page(viewport={"width":1920,"height":1080});g.goto(f"file:///home/claude/cd/th/{n}.html");g.wait_for_timeout(700);g.screenshot(path=f"{n}.png");Image.open(f"{n}.png").convert('RGB').resize((1280,720),Image.LANCZOS).save(f"{n}.jpg",quality=92);g.close()
    b.close()
I=[Image.open(f"{n}.jpg") for n in sys.argv[1:]]
s=Image.new('RGB',(960,540*len(I)))
for i,m in enumerate(I):s.paste(m.resize((960,540)),(0,540*i))
s.save('s.jpg',quality=85)

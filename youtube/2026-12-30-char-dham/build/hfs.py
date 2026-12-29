import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox','--disable-gpu']);g=await b.new_page(viewport={'width':1920,'height':1080})
        for a in sys.argv[1:]:
            i,ts=a.split(':');await g.goto(f'file:///home/claude/cd/hf/compositions/{i}.html');await g.wait_for_timeout(700)
            for t in ts.split(','):
                await g.evaluate(f"window.__timelines.main.time({t})");await g.wait_for_timeout(120);await g.screenshot(path=f'/tmp/s_{i}_{t}.jpg',type='jpeg',quality=88)
        await b.close()
asyncio.run(m())

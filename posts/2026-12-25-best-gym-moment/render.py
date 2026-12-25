import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes = [
 ('hook', "<div class='k'>CHRISTMAS NIGHT</div><h1>Best gym<br>moment of<br><span class='a'>2026?</span></h1><p class='sub'>A few of mine <span class='a'>↓</span></p>"),
 ('intro', '<h2>Looking<br>back.</h2><p>Before the year ends,<br>I want to remember<br>the good bits.</p>'),
 ('s1', "<div class='n'>01</div><h2>Almost<br>skipped it.</h2><p>That session turned out<br>to be one of my best<br>of the whole year.</p>"),
 ('s2', "<div class='n'>02</div><h2>It finally<br>moved.</h2><p>A lift stuck at the same<br>weight for weeks, then<br>one day it just went.</p>"),
 ('s3', "<div class='n'>03</div><h2>At home<br>in the gym.</h2><p>The day it stopped<br>feeling like someone<br>else’s place.</p>"),
 ('turn', "<h2>Big or<br><span class='a'>small.</span></h2><p>They all count.<br>And I’d love to<br>read yours.</p>"),
 ('end', "<h1 class='e'>Tell me<br><span class='a'>yours.</span></h1><p class='sub'>Best moment of 2026? 👇<br>Follow @theconsistentrep</p>"),
]
CSS=f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{BG};color:{CREAM};font-family:Poppins;overflow:hidden;position:relative}}
.glow{{position:absolute;width:1200px;height:1200px;border-radius:50%;left:-60px;top:260px;background:radial-gradient(circle,rgba(255,107,61,.20),rgba(255,107,61,0) 62%)}}
.f{{position:absolute;left:100px;right:100px;top:420px;bottom:520px;display:flex;flex-direction:column;justify-content:center}}
.k{{font-family:Inter;font-weight:600;letter-spacing:8px;font-size:30px;color:{ACCENT};margin-bottom:50px}}
h1{{font-weight:800;font-size:150px;line-height:1.02;letter-spacing:-3px}}
h1.e{{font-size:108px}}
h2{{font-weight:800;font-size:132px;line-height:1.02;letter-spacing:-3px;margin-top:20px}}
.n{{font-weight:800;font-size:260px;line-height:.85;color:transparent;-webkit-text-stroke:5px {ACCENT}}}
p{{font-family:Inter;font-size:54px;line-height:1.35;opacity:.88;margin-top:50px}}
.sub{{color:{MUTED};opacity:1}}
.a{{color:{ACCENT}}}
.bar{{width:110px;height:12px;border-radius:6px;background:{ACCENT};margin-top:60px}}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        for name,inner in scenes:
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body><div class='glow'></div><div class='f'>{inner}<div class='bar'></div></div></body></html>")
            await pg.wait_for_timeout(150)
            await pg.screenshot(path=f"{name}.png")
        await b.close()
asyncio.run(m())

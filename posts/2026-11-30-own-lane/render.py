import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes=[
 ('hook', "<div class='k'>A REMINDER FOR ME</div><h1>Eyes on<br>my own<br>lane.</h1><p class='sub'>What I repeat on<br>scroll-heavy days <span class='a'>↓</span></p>"),
 ('intro', '<h2>Her journey<br>isn\'t mine.</h2><p>Different body, different life,<br>different starting line.</p>'),
 ('s1', "<div class='n'>01</div><h2>Last year's<br>me.</h2><p>She's the only person<br>I measure myself against.</p>"),
 ('s2', "<div class='n'>02</div><h2>My own<br>pace.</h2><p>Slower than some.<br>Still moving forward.</p>"),
 ('s3', "<div class='n'>03</div><h2>My own<br>wins.</h2><p>One more rep. One more week.<br>They count because they're mine.</p>"),
 ('turn', "<h2>Compare<br>less.<br><span class='a'>Train more.</span></h2><p>The energy I spent watching<br>others works better<br>in my own sessions.</p>"),
 ('end', "<h1 class='e'>My lane.<br>My pace.<br><span class='a'>Every day.</span></h1><p class='sub'>Follow @theconsistentrep</p>"),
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

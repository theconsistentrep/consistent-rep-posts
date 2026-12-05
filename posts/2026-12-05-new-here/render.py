import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes=[
 ('hook', "<div class='k'>NEW HERE?</div><h1>Hi.<br>Welcome.</h1><p class='sub'>Here's what this page is <span class='a'>↓</span></p>"),
 ('intro', '<h2>One woman.<br>One gym.</h2><p>Lisbon. Training most weeks<br>and writing down<br>what actually happens.</p>'),
 ('s1', "<div class='n'>01</div><h2>Real<br>sessions.</h2><p>The moves I actually did<br>that day. Nothing staged.</p>"),
 ('s2', "<div class='n'>02</div><h2>Honest<br>lessons.</h2><p>What I got wrong,<br>and learned the slow way.</p>"),
 ('s3', "<div class='n'>03</div><h2>Reminders.</h2><p>For the days I don't want<br>to go. I need them too.</p>"),
 ('turn', "<h2>No before<br><span class='a'>and after.</span></h2><p>No perfect plan.<br>Just showing up,<br>week after week.</p>"),
 ('end', "<h1 class='e'>Train<br><span class='a'>with me.</span></h1><p class='sub'>Follow @theconsistentrep</p>"),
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

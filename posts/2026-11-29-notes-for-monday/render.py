import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes=[
 ('hook', "<div class='k'>SAVE THIS</div><h1>Notes for<br>Monday<br>me.</h1><p class='sub'>Read them before<br>the alarm wins <span class='a'>↓</span></p>"),
 ('intro', '<h2>Sunday<br>night.</h2><p>I leave myself a few lines<br>for tomorrow morning.<br>Here are mine.</p>'),
 ('s1', "<div class='n'>01</div><h2>One at<br>a time.</h2><p>Not the whole week.<br>Just the first session.</p>"),
 ('s2', "<div class='n'>02</div><h2>Tired is<br>allowed.</h2><p>I can go lighter.<br>I just don't skip the start.</p>"),
 ('s3', "<div class='n'>03</div><h2>Last week<br>counts.</h2><p>I'm not starting over.<br>I'm carrying on.</p>"),
 ('turn', "<h2>Save it.<br><span class='a'>Read it<br>Monday.</span></h2><p>Future you will need it<br>around 6:30am.</p>"),
 ('end', "<h1 class='e'>Save this<br>for<br><span class='a'>Monday.</span></h1><p class='sub'>And share it with<br>your gym buddy.</p>"),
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

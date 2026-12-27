import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes = [
 ('hook', "<div class='k'>MY WORKOUT TODAY</div><h1>Empty<br><span class='a'>gym.</span></h1><p class='sub'>Sunday between the holidays <span class='a'>↓</span></p>"),
 ('intro', '<h2>Rare<br>chance.</h2><p>No queue for anything<br>today, so I picked the<br>three I always wait for.</p>'),
 ('s1', "<div class='n'>01</div><h2>Squat<br>rack.</h2><p>Barbell back squats,<br>a weight I know, taking<br>my time with each set.</p>"),
 ('s2', "<div class='n'>02</div><h2>Bench<br>press.</h2><p>Flat bench, and for once<br>no rushing between sets.<br>Nobody waiting.</p>"),
 ('s3', "<div class='n'>03</div><h2>Cable<br>station.</h2><p>Face pulls to finish,<br>light and slow, with<br>the whole station free.</p>"),
 ('turn', "<h2>Same<br><span class='a'>effort.</span></h2><p>Busy gym or empty one,<br>I train the same way.<br>Today was just quieter.</p>"),
 ('end', "<h1 class='e'>Enjoy the<br><span class='a'>quiet.</span></h1><p class='sub'>Busy or empty today? 👇<br>Follow @theconsistentrep</p>"),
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

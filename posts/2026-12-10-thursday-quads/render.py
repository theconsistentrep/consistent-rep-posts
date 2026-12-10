import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes=[
 ('hook', "<div class='k'>MY WORKOUT TODAY</div><h1>Thursday<br>legs.</h1><p class='sub'>Quads this time.<br>The 3 moves I use <span class='a'>↓</span></p>"),
 ('intro', '<h2>Front of<br>the legs.</h2><p>Last Thursday was<br>hamstrings. Today,<br>the other side.</p>'),
 ('s1', "<div class='n'>01</div><h2>Leg<br>press.</h2><p>Feet a little lower<br>on the platform.<br>Slow on the way down.</p>"),
 ('s2', "<div class='n'>02</div><h2>Heels&#8209;up<br>squats.</h2><p>Heels on a small plate,<br>dumbbell at my chest.<br>I can sit deeper this way.</p>"),
 ('s3', "<div class='n'>03</div><h2>Leg<br>extensions.</h2><p>Last, lighter, slow.<br>The burn I've learned<br>to like.</p>"),
 ('turn', "<h2>Front.<br>Back.<br><span class='a'>Both.</span></h2><p>Splitting them up means<br>I'm not wrecked for<br>the rest of the week.</p>"),
 ('end', "<h1 class='e'>Thursday.<br>Legs<br><span class='a'>done.</span></h1><p class='sub'>Follow @theconsistentrep</p>"),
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

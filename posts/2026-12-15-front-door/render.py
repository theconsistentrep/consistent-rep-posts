import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes = [
 ('hook', "<div class='k'>TUESDAY MORNING</div><h1>My hardest<br>rep is the<br><span class='a'>front door.</span></h1><p class='sub'>Not the squat <span class='a'>↓</span></p>"),
 ('intro', '<h2>It happens<br>at home.</h2><p>Shoes by the door, sofa<br>behind me. That’s where<br>most sessions are lost.</p>'),
 ('s1', "<div class='n'>01</div><h2>Shoes<br>first.</h2><p>I don’t think about<br>the workout yet. I just<br>put my shoes on.</p>"),
 ('s2', "<div class='n'>02</div><h2>Then the<br>street.</h2><p>Once I’m outside, going<br>back in feels sillier<br>than carrying on.</p>"),
 ('s3', "<div class='n'>03</div><h2>Then one<br>warm-up.</h2><p>By the time I’m moving,<br>the part of me that said<br>no has gone quiet.</p>"),
 ('turn', "<h2>The rest is<br><span class='a'>easier.</span></h2><p>I’ve regretted staying<br>in. I can’t remember<br>regretting going.</p>"),
 ('end', "<h1 class='e'>Get past<br><span class='a'>the door.</span></h1><p class='sub'>Save this for a sofa day.<br>Follow @theconsistentrep</p>"),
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

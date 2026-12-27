import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes = [
 ('hook', "<div class='k'>YOUR TURN</div><h1>One habit<br>you’re <span class='a'>keeping.</span></h1><p class='sub'>Into 2027 <span class='a'>↓</span></p>"),
 ('intro', '<h2>Not a new<br>one.</h2><p>Forget resolutions for<br>a second. What already<br>works for you?</p>'),
 ('s1', "<div class='n'>01</div><h2>Small is<br>fine.</h2><p>Packing your bag, a<br>ten-minute walk, the<br>same gym time each week.</p>"),
 ('s2', "<div class='n'>02</div><h2>Mine’s the<br>notebook.</h2><p>Every session written<br>down. It’s the one thing<br>I never dropped this year.</p>"),
 ('s3', "<div class='n'>03</div><h2>Say it<br>out loud.</h2><p>Write yours in the<br>comments. Reading them<br>keeps us all going.</p>"),
 ('turn', "<h2>Keep what<br><span class='a'>works.</span></h2><p>The habit you already<br>have is worth more than<br>the one you might start.</p>"),
 ('end', "<h1 class='e'>Which one<br>are you <span class='a'>keeping?</span></h1><p class='sub'>Comment below 👇<br>Follow @theconsistentrep</p>"),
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

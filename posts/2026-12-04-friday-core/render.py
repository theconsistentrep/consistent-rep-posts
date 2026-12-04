import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes=[
 ('hook', "<div class='k'>MY WORKOUT TODAY</div><h1>Friday<br>core.</h1><p class='sub'>The 3 moves I finish<br>my week with <span class='a'>↓</span></p>"),
 ('intro', '<h2>No<br>crunches.</h2><p>Not a rule. I just like<br>moves where I hold still<br>and breathe.</p>'),
 ('s1', "<div class='n'>01</div><h2>Dead<br>bugs.</h2><p>Lower back on the floor.<br>Slow arms, slow legs.</p>"),
 ('s2', "<div class='n'>02</div><h2>Pallof<br>press.</h2><p>Cable at chest height.<br>Press out and don't<br>let it turn me.</p>"),
 ('s3', "<div class='n'>03</div><h2>Side<br>planks.</h2><p>Both sides, same time.<br>Weaker side first.</p>"),
 ('turn', '<h2>Quiet<br>work.</h2><p>Ten minutes at the end.<br>I actually look forward<br>to it now.</p>'),
 ('end', "<h1 class='e'>Week<br>trained.<br><span class='a'>Weekend.</span></h1><p class='sub'>Follow @theconsistentrep</p>"),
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

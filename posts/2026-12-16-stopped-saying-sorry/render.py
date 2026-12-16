import asyncio, sys
from playwright.async_api import async_playwright
BG="#16161A"; CREAM="#F4EFE8"; ACCENT="#FF6B3D"; MUTED="#A7A29A"
scenes = [
 ('hook', "<div class='k'>THE CONSISTENT REP</div><h1>I stopped<br>saying<br><span class='a'>sorry.</span></h1><p class='sub'>For going to the gym <span class='a'>↓</span></p>"),
 ('intro', '<h2>I said it<br>a lot.</h2><p>“Sorry, I’ve got the gym.”<br>As if I’d been caught<br>doing something wrong.</p>'),
 ('s1', "<div class='n'>01</div><h2>It’s one<br>hour.</h2><p>The rest of the day<br>still gets plenty of me.<br>This bit is mine.</p>"),
 ('s2', "<div class='n'>02</div><h2>I come<br>back nicer.</h2><p>More patient, less<br>snappy. Everyone at home<br>gets that version.</p>"),
 ('s3', "<div class='n'>03</div><h2>Nobody<br>was upset.</h2><p>I was apologising to<br>people who had never<br>even complained.</p>"),
 ('turn', "<h2>Now I just<br>say <span class='a'>when.</span></h2><p>“I’m training at six,<br>I’ll call you after.”<br>No sorry in it.</p>"),
 ('end', "<h1 class='e'>My hour.<br><span class='a'>No apology.</span></h1><p class='sub'>Do you say sorry for yours?<br>Follow @theconsistentrep</p>"),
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

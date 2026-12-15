# Image LinkedIn vd_li_15 (15/12/2026) : PME, salariés en déplacement avec leur voiture personnelle, qui est assuré ?
# Format 09/12/2026 (skill marketing 1.12) : photo GPT Image (cover-photo.jpg) + titre court, sans logo, ~12 mots.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)
PHOTO = "data:image/jpeg;base64," + b64(os.path.join(OUT, "cover-photo.jpg"))

html = page(1080, 1350, "light", f"""
<img src="{PHOTO}" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:center 25%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.97) 0%,rgba(255,255,255,.94) 36%,rgba(255,255,255,.55) 48%,rgba(255,255,255,0) 60%)"></div>
<div style="position:relative;padding:110px 88px 0">
  <div class="eyebrow" style="font-size:28px">PME · Assurance</div>
  <h1 style="margin-top:44px;font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.025em">Rendez-vous client en voiture perso.<br><span class="or">Qui est assuré ?</span></h1>
</div>
<div style="position:absolute;left:88px;bottom:120px;background:{NAVY};color:#fff;border-radius:99px;padding:22px 38px;font-weight:800;font-size:34px">3 questions à poser →</div>
""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.set_content(html)
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}/linkedin.png")
        await b.close()
asyncio.run(main())
print("ok")

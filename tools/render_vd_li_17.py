# Image LinkedIn vd_li_17 (22/12/2026) : artisans du BTP, outillage laissé dans l'utilitaire pendant les congés, assuré contre le vol ?
# Format 09/12/2026 (skill marketing 1.12) : photo GPT Image (cover-photo.jpg) + titre court, sans logo, ~12 mots.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)
PHOTO = "data:image/jpeg;base64," + b64(os.path.join(OUT, "cover-photo.jpg"))

html = page(1080, 1350, "light", f"""
<img src="{PHOTO}" style="position:absolute;left:0;top:150px;width:1080px;height:1620px;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,1) 0%,rgba(255,255,255,1) 26%,rgba(255,255,255,.94) 38%,rgba(255,255,255,.6) 47%,rgba(255,255,255,0) 56%)"></div>
<div style="position:relative;padding:100px 88px 0">
  <div class="eyebrow" style="font-size:28px">BTP · Assurance</div>
  <h1 style="margin-top:40px;font-weight:800;font-size:88px;line-height:1.04;letter-spacing:-.025em">Vos outils passent les fêtes dans le camion.<br><span class="or">Assurés contre le vol ?</span></h1>
</div>
<div style="position:absolute;left:88px;bottom:110px;background:{NAVY};color:#fff;border-radius:99px;padding:22px 38px;font-weight:800;font-size:34px;box-shadow:0 8px 30px rgba(0,0,0,.25)">3 lignes à vérifier →</div>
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

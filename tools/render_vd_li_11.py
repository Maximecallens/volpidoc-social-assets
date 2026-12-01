# Image LinkedIn vd_li_11 (01/12/2026) : commerce, stock de décembre et capital marchandises de la multirisque. Réutilise l'en-tête de render_semaine1.py.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)

# Exemple illustratif, montants fictifs (en k€) : stock mensuel et capital marchandises déclaré
months = [("Sept.", 38), ("Oct.", 44), ("Nov.", 58), ("Déc.", 82)]
CAP = 50
MAXV = 90
H = 300  # hauteur de la zone du graphique (px)
def bar(label, v):
    h = int(H * v / MAXV)
    over = v > CAP
    col = ORANGE if over else TEAL
    return f"""<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:{H + 46}px">
  <div style="width:130px;height:{h}px;border-radius:16px 16px 6px 6px;background:{col};display:flex;justify-content:center;align-items:flex-end;padding-bottom:16px;font-weight:800;font-size:28px;color:{'#fff' if over else NAVY}">{v}&nbsp;k€</div>
  <div style="font-weight:700;font-size:26px;margin-top:12px;height:34px">{label}</div>
</div>"""
bars = "".join(bar(*m) for m in months)
cap_bottom = 46 + int(H * CAP / MAXV)  # 46 px = libellé du mois sous les barres

qs = [("Stock maximal de décembre", "en valeur d'achat"),
      ("Capital marchandises", "inscrit aux conditions particulières"),
      ("Franchise", "ce qui resterait à votre charge")]
qhtml = "".join(f"""<div style="display:flex;gap:22px;align-items:center;margin-top:18px">
  <div style="flex:none;width:44px;height:44px;border-radius:50%;background:{TEAL};color:{NAVY};font-weight:800;font-size:23px;display:flex;align-items:center;justify-content:center">{i+1}</div>
  <div style="font-size:28px;line-height:1.25"><span style="font-weight:800">{t}</span><span style="font-weight:500;color:rgba(0,48,70,.7)"> · {s}</span></div>
</div>""" for i, (t, s) in enumerate(qs))

html = page(1080, 1350, "dark", f"""
<img class="fox" src="{FOX}" style="right:-170px;top:-60px;width:760px;opacity:.12">
<div style="padding:80px 88px 0">
  <div class="eyebrow" style="font-size:26px">Commerce · Lire entre les lignes</div>
  <h1 style="margin-top:36px;font-weight:800;font-size:62px;line-height:1.08;letter-spacing:-.02em">
    En décembre, <span class="or">votre stock grimpe.</span> Le capital assuré, souvent, <span class="teal">reste celui de la signature.</span>
  </h1>
</div>
<div style="position:absolute;left:88px;right:88px;top:430px;height:420px;background:#fff;border-radius:28px;padding:24px 40px 16px;box-shadow:0 2px 0 rgba(0,48,70,.06)">
  <div style="font-weight:800;font-size:21px;letter-spacing:.1em;text-transform:uppercase;color:{TEAL2}">Stock en magasin · exemple illustratif</div>
  <div style="position:relative;margin-top:4px">
    <div style="position:absolute;left:-10px;right:-10px;bottom:{cap_bottom}px;border-top:4px dashed {BLUE};z-index:2"></div>
    <div style="position:absolute;left:0;bottom:{cap_bottom + 12}px;z-index:3;background:{BLUE};color:#fff;font-weight:800;font-size:22px;padding:6px 16px;border-radius:99px">Capital déclaré : {CAP} k€</div>
    <div style="display:flex;justify-content:space-around;align-items:flex-end">{bars}</div>
  </div>
</div>
<div style="position:absolute;left:88px;right:88px;top:890px">
  <div style="font-weight:800;font-size:25px;letter-spacing:.12em;text-transform:uppercase;color:{BLUE}">3 chiffres à comparer avant le pic</div>
  {qhtml}
</div>
<div style="position:absolute;left:88px;right:88px;bottom:72px;display:flex;align-items:flex-end;justify-content:space-between">
  <div style="font-weight:500;font-size:21px;line-height:1.4;color:rgba(0,48,70,.55);max-width:620px">Exemple illustratif, montants fictifs. Seul votre contrat fait foi : vérifiez-le avec votre assureur.</div>
  <img src="{LOGO_H}" style="height:60px">
</div>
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

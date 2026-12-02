# Visuel X vd_x_11 (02/12/2026) : commerce, stock de décembre vs capital marchandises de la multirisque. Réutilise l'en-tête de render_semaine1.py.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)

# Montants fictifs (k€), mêmes ordres de grandeur que vd_li_11
months = [("Sept.", 38), ("Oct.", 46), ("Nov.", 61), ("Déc.", 82)]
CAP = 50
H, MAXV = 330, 90          # hauteur utile du graphique (px) et valeur max de l'axe
bars = ""
for i, (m, v) in enumerate(months):
    h = round(v / MAXV * H)
    over = v > CAP
    col = ORANGE if over else BLUE
    bars += f"""<div style="position:absolute;bottom:52px;left:{60 + i*150}px;width:96px;height:{h}px;border-radius:14px 14px 4px 4px;background:{col};opacity:{1 if over else .85}"></div>
<div style="position:absolute;bottom:{52 + 18}px;left:{60 + i*150}px;width:96px;text-align:center;font-weight:800;font-size:25px;color:#fff">{v} k€</div>
<div style="position:absolute;bottom:8px;left:{60 + i*150}px;width:96px;text-align:center;font-weight:700;font-size:24px">{m}</div>"""
cap_y = 52 + round(CAP / MAXV * H)
chart = f"""<div style="position:relative;width:650px;height:{H + 110}px">
{bars}
<div style="position:absolute;left:30px;right:0;bottom:{cap_y}px;border-top:4px dashed {NAVY}"></div>
<div style="position:absolute;left:30px;bottom:{cap_y + 8}px;font-weight:800;font-size:22px;background:rgba(255,255,255,.9);padding:2px 10px;border-radius:8px">Capital déclaré : 50 k€</div>
</div>"""

checks = ""
for n, t, s in [("1", "Capital marchandises", "Couvre-t-il votre stock au pic ?"),
                ("2", "Règle proportionnelle", "Peut-elle réduire l'indemnité ?")]:
    checks += f"""<div style="display:flex;align-items:center;gap:24px;margin-top:30px">
<div style="width:60px;height:60px;border-radius:50%;background:{ORANGE};color:#fff;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
<div><div style="font-weight:800;font-size:30px">{t}</div><div style="font-weight:500;font-size:23px;color:rgba(0,48,70,.72);margin-top:4px">{s}</div></div></div>"""

x11 = page(1600, 900, "dark", f"""
<img class="fox" src="{FOX}" style="right:-140px;top:-90px;width:620px;opacity:.12">
<div style="position:absolute;left:96px;right:96px;top:70px">
  <div class="eyebrow" style="font-size:24px">Assurance : lire entre les lignes · Commerce</div>
  <h1 style="margin-top:18px;font-weight:800;font-size:58px;line-height:1.1;letter-spacing:-.02em">Votre stock de décembre est-il assuré<br>à sa <span class="or">vraie valeur</span> ?</h1>
</div>
<div style="position:absolute;left:96px;width:700px;top:300px;background:rgba(255,255,255,.88);border-radius:24px;padding:22px 25px 14px;box-shadow:0 2px 0 rgba(0,48,70,.06)">
  <div style="font-weight:800;font-size:20px;letter-spacing:.1em;text-transform:uppercase;color:rgba(0,48,70,.55);margin-bottom:6px;padding-left:15px">Stock en magasin / capital assuré</div>
  {chart}
</div>
<div style="position:absolute;left:880px;right:96px;top:320px">
  <div style="font-weight:800;font-size:20px;letter-spacing:.1em;text-transform:uppercase;color:rgba(0,48,70,.55)">Dans votre multirisque, 2 lignes à vérifier</div>
  {checks}
  <div style="margin-top:40px;font-weight:700;font-size:28px;line-height:1.35">Le stock suit la saison.<br><span class="teal">Le capital assuré, souvent pas.</span></div>
</div>
<div style="position:absolute;left:96px;top:840px;font-weight:500;font-size:20px;color:rgba(0,48,70,.5)">Exemple illustratif, montants fictifs. Volpidoc est une aide à la lecture : ni courtier, ni conseil juridique.</div>
<img src="{LOGO_H}" style="position:absolute;right:96px;bottom:44px;height:50px">
""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1600, "height": 900})
        await pg.set_content(x11)
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}/x.png")
        await b.close()
asyncio.run(main())
print("ok")

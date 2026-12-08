# Image LinkedIn vd_li_13 (08/12/2026) : libéraux de santé, prévoyance et charges fixes du cabinet pendant un arrêt. Réutilise l'en-tête de render_semaine1.py.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)

# Exemple illustratif, montants fictifs : charges fixes mensuelles du cabinet
charges = [("Loyer du cabinet", 1100), ("Leasing du matériel", 380), ("Assurances et abonnements", 250), ("Logiciel métier", 120)]
total = sum(v for _, v in charges)
def eur(v):
    return f"{v:,}".replace(",", "&#8239;") + "&nbsp;€"
rows = "".join(f"""<div style="display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:2px solid rgba(0,48,70,.08)">
  <div style="font-weight:600;font-size:28px">{l}</div><div style="font-weight:800;font-size:28px">{eur(v)}</div></div>""" for l, v in charges)

qs = [("Franchise", "jours avant le 1er versement"),
      ("Indemnité journalière", "montant, revu depuis l'installation ?"),
      ("Frais généraux", "couverts ? plafond mensuel, durée")]
qhtml = "".join(f"""<div style="display:flex;gap:22px;align-items:center;margin-top:16px">
  <div style="flex:none;width:44px;height:44px;border-radius:50%;background:{TEAL};color:{NAVY};font-weight:800;font-size:23px;display:flex;align-items:center;justify-content:center">{i+1}</div>
  <div style="font-size:28px;line-height:1.25"><span style="font-weight:800">{t}</span><span style="font-weight:500;color:rgba(0,48,70,.7)"> · {s}</span></div>
</div>""" for i, (t, s) in enumerate(qs))

html = page(1080, 1350, "dark", f"""
<img class="fox" src="{FOX}" style="right:-170px;top:-60px;width:760px;opacity:.12">
<div style="padding:80px 88px 0">
  <div class="eyebrow" style="font-size:26px">Santé libérale · Lire entre les lignes</div>
  <h1 style="margin-top:36px;font-weight:800;font-size:66px;line-height:1.08;letter-spacing:-.02em">
    Trois mois d'arrêt : <span class="or">plus de patients.</span> <span class="teal">Les charges du cabinet, elles, continuent.</span>
  </h1>
</div>
<div style="position:absolute;left:88px;right:88px;top:440px;background:#fff;border-radius:28px;padding:26px 40px 24px;box-shadow:0 2px 0 rgba(0,48,70,.06)">
  <div style="font-weight:800;font-size:21px;letter-spacing:.1em;text-transform:uppercase;color:{TEAL2}">Prélevé chaque mois · exemple illustratif</div>
  <div style="margin-top:6px">{rows}</div>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-top:18px">
    <div style="font-weight:800;font-size:30px;color:{NAVY}">Sur 3 mois d'arrêt</div>
    <div style="font-weight:800;font-size:40px;color:#fff;background:{ORANGE};padding:6px 22px;border-radius:16px">{eur(total*3)}</div>
  </div>
  <div style="margin-top:16px;font-weight:600;font-size:24px;color:{BLUE}">Garantie frais généraux dans votre contrat : à vérifier.</div>
</div>
<div style="position:absolute;left:88px;right:88px;top:960px">
  <div style="font-weight:800;font-size:25px;letter-spacing:.12em;text-transform:uppercase;color:{BLUE}">3 lignes à retrouver dans votre prévoyance</div>
  {qhtml}
</div>
<div style="position:absolute;left:88px;right:88px;bottom:64px;display:flex;align-items:flex-end;justify-content:space-between">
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

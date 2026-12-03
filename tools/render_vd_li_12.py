# Carrousel LinkedIn vd_li_12 (03/12/2026) : artisans du BTP, 6 lignes à comparer entre deux devis fournisseurs avant de signer pour 2027. Réutilise l'en-tête de render_semaine1.py.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)
N = 6

def footer(n):
    return f"""<div style="position:absolute;left:88px;right:88px;bottom:72px;display:flex;justify-content:space-between;align-items:center">
<img src="{LOGO_H}" style="height:48px"><div style="font-weight:700;font-size:26px;color:rgba(0,48,70,.5)">{n} / {N}</div></div>"""

def step_card(num, tag, title, txt, where):
    return f"""<div style="background:#fff;border-radius:28px;padding:36px 42px 38px;box-shadow:0 2px 0 rgba(0,48,70,.06)">
  <div style="display:flex;align-items:baseline;gap:22px">
    <div style="font-weight:800;font-size:86px;line-height:.9;color:{ORANGE}">0{num}</div>
    <div class="eyebrow" style="font-size:22px;color:{TEAL2}">{tag}</div>
  </div>
  <div style="margin-top:22px;font-weight:800;font-size:46px;line-height:1.12;letter-spacing:-.01em">{title}</div>
  <div style="margin-top:16px;font-weight:500;font-size:30px;line-height:1.38;color:rgba(0,48,70,.78)">{txt}</div>
  <div style="margin-top:20px;display:flex;gap:16px;align-items:flex-start;font-weight:700;font-size:26px;line-height:1.3;color:{BLUE}">
    <span style="flex:none;margin-top:2px;width:28px;height:28px;border-radius:8px;border:3px solid {TEAL}"></span><span>{where}</span></div>
</div>"""

def pair(n, a, b, cls):
    return page(1080, 1350, cls, f"""
<img class="fox" src="{FOX}" style="right:-200px;top:-120px;width:640px;opacity:.10">
<div style="position:absolute;inset:88px 88px 160px;display:flex;flex-direction:column;gap:34px;justify-content:center">
{step_card(*a)}{step_card(*b)}
</div>{footer(n)}""")

slides = []
slides.append(page(1080, 1350, "dark", f"""
<img class="fox" src="{FOX}" style="right:-220px;bottom:-160px;width:900px;opacity:.12">
<div style="padding:110px 88px 0">
  <div class="eyebrow" style="font-size:28px">BTP · le vrai coût de vos contrats</div>
  <h1 style="margin-top:56px;font-weight:800;font-size:84px;line-height:1.05;letter-spacing:-.025em">Artisans du BTP&nbsp;: <span class="or">6&nbsp;lignes</span> à comparer entre deux devis <span class="teal">avant de signer pour 2027</span>.</h1>
  <p style="margin-top:48px;font-weight:500;font-size:36px;line-height:1.4;color:rgba(0,48,70,.75);max-width:860px">Le total en bas de page est rarement la ligne qui pèse le plus sur l'année.</p>
</div>
<div style="position:absolute;left:88px;bottom:170px;font-weight:700;font-size:32px;color:{BLUE}">Faites défiler →</div>
{footer(1)}"""))

slides.append(pair(2,
  (1, "Durée d'engagement", "Pour combien de temps vous signez", "Un tarif bas sur 36&nbsp;mois vous engage plus qu'un tarif un peu plus haut sur 12. Comparez la durée avant le prix.", "Repérez la durée minimale de chaque devis"),
  (2, "Reconduction et préavis", "Ce qui se passe à la fin", "Le contrat peut se reconduire tout seul si personne ne prévient à temps. Le préavis est souvent de plusieurs mois.", "Notez la date limite pour prévenir"),
  "light"))
slides.append(pair(3,
  (3, "Indexation", "Le prix de l'année prochaine", "Une clause de révision peut faire évoluer le tarif chaque année, selon un indice ou un pourcentage fixé au contrat.", "Cherchez «&nbsp;révision&nbsp;» ou «&nbsp;indexation&nbsp;» dans les conditions"),
  (4, "Frais annexes", "Ce qui n'est pas dans le total", "Livraison, rotation, nettoyage, mise en service&nbsp;: facturés à l'usage, ils ne figurent pas toujours dans le montant affiché.", "Listez chaque frais à l'unité et estimez votre volume"),
  "dark"))
slides.append(pair(4,
  (5, "Pénalités", "Le prix pour sortir", "Résiliation anticipée, retard de restitution, casse ou perte&nbsp;: le coût d'une sortie ou d'un incident est fixé à la signature.", "Lisez les conditions de résiliation anticipée"),
  (6, "Services inclus", "Ce que vous ne paierez pas ailleurs", "Maintenance, assistance, remplacement en cas de panne&nbsp;: un devis plus cher peut inclure ce que l'autre facture en plus.", "Comparez ligne à ligne ce qui est compris"),
  "light"))

cols = ["Ligne", "Devis A", "Devis B"]
rows = [("Prix affiché", "420&nbsp;€&nbsp;HT / mois", "465&nbsp;€&nbsp;HT / mois"),
        ("Engagement", "36 mois", "12 mois"),
        ("Reconduction", "Tacite, préavis 3&nbsp;mois", "Tacite, préavis 1&nbsp;mois"),
        ("Indexation", "Révision annuelle", "Prix fixe 12&nbsp;mois"),
        ("Frais annexes", "Rotation 85&nbsp;€&nbsp;HT", "2 rotations / mois incluses"),
        ("Pénalités", "Mensualités restantes dues", "1 mois de loyer"),
        ("Services", "Maintenance en plus", "Maintenance incluse")]
th = "".join(f'<th style="text-align:left;padding:20px 18px;font-weight:800;font-size:24px;color:#fff;background:{NAVY}">{c}</th>' for c in cols)
def cell(v, j):
    w = 800 if j == 0 else 600
    return f'<td style="padding:15px 18px;font-weight:{w};font-size:24px;line-height:1.25;color:{NAVY};border-bottom:2px solid rgba(0,48,70,.08);height:74px">{v}</td>'
trs = "".join("<tr>" + "".join(cell(v, j) for j, v in enumerate(r)) + "</tr>" for r in rows)
tot = f"""<tr style="background:#FFF4EE"><td style="padding:20px 18px;font-weight:800;font-size:24px;line-height:1.25">Sur 12 mois*</td>
<td style="padding:20px 18px;font-weight:800;font-size:34px;color:{ORANGE}">7&nbsp;080&nbsp;€&nbsp;HT</td>
<td style="padding:20px 18px;font-weight:800;font-size:34px;color:{BLUE}">5&nbsp;580&nbsp;€&nbsp;HT</td></tr>"""
slides.append(page(1080, 1350, "dark", f"""
<img class="fox" src="{FOX}" style="right:-200px;top:-120px;width:640px;opacity:.10">
<div style="padding:84px 88px 0">
  <div class="eyebrow" style="font-size:26px">Exemple · location de bennes</div>
  <h2 style="margin-top:28px;font-weight:800;font-size:60px;line-height:1.07;letter-spacing:-.02em">Le moins cher affiché <span class="or">n'est pas toujours</span> le moins cher payé.</h2>
  <div style="margin-top:36px;background:#fff;border-radius:24px;overflow:hidden;box-shadow:0 2px 0 rgba(0,48,70,.06)">
    <table style="width:100%;border-collapse:collapse;table-layout:fixed">
      <colgroup><col style="width:30%"><col style="width:35%"><col style="width:35%"></colgroup>
      <tr>{th}</tr>{trs}{tot}
    </table>
  </div>
  <p style="margin-top:24px;font-weight:500;font-size:21px;line-height:1.4;color:rgba(0,48,70,.6)">* Exemple illustratif, montants fictifs, avec 2 rotations par mois&nbsp;: A = 420&nbsp;€ × 12 + 85&nbsp;€ × 24 rotations&nbsp;; B = 465&nbsp;€ × 12. Hors révision de prix. Clauses et tarifs varient selon chaque contrat.</p>
</div>{footer(5)}"""))

feat = ["Jusqu'à 5 devis importés comparés à votre contrat de référence", "Verdict IA et économies possibles estimées", "Clauses clés extraites&nbsp;: engagement, préavis, révision, pénalités", "Échéances et préavis exportables dans votre agenda"]
fhtml = "".join(f"""<li style="display:flex;gap:22px;align-items:center;margin-top:24px">
<span style="flex:none;width:40px;height:40px;border-radius:50%;background:{TEAL};color:{NAVY};font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center">✓</span><span>{f}</span></li>""" for f in feat)
slides.append(page(1080, 1350, "light", f"""
<img class="fox" src="{FOX}" style="right:-180px;top:-100px;width:700px;opacity:.12">
<div style="padding:100px 88px 0">
  <div class="eyebrow" style="font-size:26px">Votre copilote</div>
  <h2 style="margin-top:36px;font-weight:800;font-size:74px;line-height:1.06;letter-spacing:-.02em">Volpi ne décide pas à votre place. Il rend visible <span class="blue">ce que vous ne lisez pas</span>.</h2>
  <ul style="list-style:none;margin-top:36px;font-weight:700;font-size:32px;line-height:1.3">{fhtml}</ul>
  <div style="margin-top:48px;background:linear-gradient(120deg,{BLUE},{TEAL2});color:#fff;border-radius:28px;padding:34px 44px">
    <div style="font-weight:800;font-size:38px;line-height:1.25">Combien vos contrats mal suivis vous coûtent&#8209;ils&nbsp;?</div>
    <div style="margin-top:12px;font-weight:700;font-size:30px;color:#fff;opacity:.92">volpidoc.com/calculateur-roi</div>
  </div>
  <p style="margin-top:24px;font-weight:500;font-size:22px;line-height:1.4;color:rgba(0,48,70,.55)">Volpi compare les documents que vous importez&nbsp;: il ne cherche pas d'offres sur le marché. Volpidoc est une aide à la lecture, ni courtier ni conseil juridique.</p>
</div>{footer(6)}"""))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for i, html in enumerate(slides, start=1):
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            await pg.set_content(html)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{OUT}/li2-slide-{i}.png")
            await pg.close()
        await b.close()
asyncio.run(main())
print("ok")

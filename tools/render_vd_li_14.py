# Carrousel LinkedIn vd_li_14 (10/12/2026) : consultants et petits cabinets, 5 lignes à relire dans vos contrats de coworking et de domiciliation.
# Format 09/12/2026 (skill marketing 1.12) : 1re page = photo (GPT Image, cover-photo.jpg) + titre court, sans logo ; 15 mots max par page.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)
N = 7
PHOTO = "data:image/jpeg;base64," + b64(os.path.join(OUT, "cover-photo.jpg"))

def footer(n, logo=True):
    l = f'<img src="{LOGO_H}" style="height:48px">' if logo else "<span></span>"
    return f"""<div style="position:absolute;left:88px;right:88px;bottom:72px;display:flex;justify-content:space-between;align-items:center">
{l}<div style="font-weight:700;font-size:26px;color:rgba(0,48,70,.5)">{n} / {N}</div></div>"""

def line_page(n, num, tag, title, txt, ex_label, ex, cls):
    return page(1080, 1350, cls, f"""
<img class="fox" src="{FOX}" style="right:-220px;top:-140px;width:700px;opacity:.10">
<div style="position:absolute;inset:110px 88px 170px;display:flex;flex-direction:column">
  <div class="eyebrow" style="font-size:26px">Ligne {num} sur 5</div>
  <div style="margin-top:30px;font-weight:800;font-size:190px;line-height:.85;color:{ORANGE}">0{num}</div>
  <div class="eyebrow" style="margin-top:44px;font-size:28px;color:{TEAL2}">{tag}</div>
  <h2 style="margin-top:22px;font-weight:800;font-size:76px;line-height:1.08;letter-spacing:-.02em">{title}</h2>
  <p style="margin-top:30px;font-weight:500;font-size:40px;line-height:1.35;color:rgba(0,48,70,.8)">{txt}</p>
  <div style="margin-top:auto;background:#fff;border-radius:26px;padding:30px 38px;box-shadow:0 2px 0 rgba(0,48,70,.06)">
    <div style="font-weight:800;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:rgba(0,48,70,.5)">{ex_label}</div>
    <div style="margin-top:12px;font-weight:700;font-size:34px;line-height:1.3;color:{BLUE}">{ex}</div>
  </div>
</div>{footer(n)}""")

slides = []
slides.append(page(1080, 1350, "light", f"""
<img src="{PHOTO}" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:center 80%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.97) 0%,rgba(255,255,255,.93) 38%,rgba(255,255,255,.55) 55%,rgba(255,255,255,0) 70%)"></div>
<div style="position:relative;padding:110px 88px 0">
  <div class="eyebrow" style="font-size:28px">Consultants · coworking · domiciliation</div>
  <h1 style="margin-top:44px;font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.025em">Votre coworking se reconduit. <span class="or">Votre usage, lui, a changé.</span></h1>
</div>
<div style="position:absolute;left:88px;bottom:120px;background:{NAVY};color:#fff;border-radius:99px;padding:22px 38px;font-weight:800;font-size:34px">5 lignes à relire →</div>
<div style="position:absolute;right:88px;bottom:132px;background:rgba(0,48,70,.78);color:#fff;border-radius:99px;padding:10px 22px;font-weight:700;font-size:26px">1 / {N}</div>
"""))

slides.append(line_page(2, 1, "Durée et reconduction", "Signé pour un an. Reconduit pour un an.",
  "Souvent tacite&nbsp;: sans action de votre part, vous repartez.",
  "À retrouver", "La durée d'engagement et la date d'échéance", "dark"))
slides.append(line_page(3, 2, "Préavis", "Le préavis tombe avant l'échéance.",
  "Raté de quelques jours, il vous engage pour une période de plus.",
  "Exemple fictif", "Échéance 31&nbsp;mars, préavis 2&nbsp;mois&nbsp;: prévenir avant le 31&nbsp;janvier", "light"))
slides.append(line_page(4, 3, "Révision du prix", "Le tarif signé n'est plus le tarif payé.",
  "Une clause peut réviser le prix chaque année.",
  "Exemple fictif", "Poste signé 320&nbsp;€&nbsp;HT, facturé 345&nbsp;€&nbsp;HT deux ans plus tard", "dark"))
slides.append(line_page(5, 4, "Options en plus", "Le forfait n'est pas la facture.",
  "Salles, impressions, courrier&nbsp;: comparez trois factures au forfait signé.",
  "Exemple fictif", "Forfait 320&nbsp;€ + 4&nbsp;h de salle à 25&nbsp;€ + scans 15&nbsp;€ = 435&nbsp;€&nbsp;HT", "light"))
slides.append(line_page(6, 5, "Doublons", "Payez-vous deux fois le même service&nbsp;?",
  "Adresse, courrier, salles&nbsp;: comparez vos abonnements entre eux.",
  "À vérifier", "Domiciliation et coworking qui gèrent tous deux votre courrier", "dark"))

feat = ["Clauses clés extraites de vos contrats", "Échéances et préavis dans votre agenda (.ics)", "Doublons repérés entre vos contrats"]
fhtml = "".join(f"""<li style="display:flex;gap:22px;align-items:center;margin-top:26px">
<span style="flex:none;width:44px;height:44px;border-radius:50%;background:{TEAL};color:{NAVY};font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center">✓</span><span>{f}</span></li>""" for f in feat)
slides.append(page(1080, 1350, "light", f"""
<img class="fox" src="{FOX}" style="right:-180px;top:-100px;width:700px;opacity:.12">
<div style="padding:110px 88px 0">
  <div class="eyebrow" style="font-size:26px">Votre copilote</div>
  <h2 style="margin-top:36px;font-weight:800;font-size:80px;line-height:1.06;letter-spacing:-.02em">Volpi lit vos contrats. <span class="blue">Et vous prévient avant le préavis.</span></h2>
  <ul style="list-style:none;margin-top:40px;font-weight:700;font-size:36px;line-height:1.3">{fhtml}</ul>
  <div style="margin-top:56px;background:linear-gradient(120deg,{BLUE},{TEAL2});color:#fff;border-radius:28px;padding:36px 44px">
    <div style="font-weight:800;font-size:40px;line-height:1.25">Combien vos contrats mal suivis vous coûtent&#8209;ils&nbsp;?</div>
    <div style="margin-top:12px;font-weight:700;font-size:32px;color:#fff;opacity:.92">volpidoc.com/calculateur-roi</div>
  </div>
  <p style="margin-top:26px;font-weight:500;font-size:22px;line-height:1.4;color:rgba(0,48,70,.55)">Exemples illustratifs, montants fictifs&nbsp;; clauses et tarifs varient selon chaque contrat. Volpidoc est une aide à la lecture, ni courtier ni conseil juridique.</p>
</div>{footer(7)}"""))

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

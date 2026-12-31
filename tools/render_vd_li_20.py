# Carrousel LinkedIn vd_li_20 (31/12/2026) : libéraux de santé, 5 lignes à relire dans votre contrat de collecte des déchets de soins.
# GPT Image indisponible ce jour (organisation Make en pause) : 1re page = illustration CSS générique (contenant jaune) + titre court, sans logo ; 15 mots max par page.
import asyncio, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_semaine1.py")
src = open(SRC, encoding="utf-8").read().split("# ---------- LI-1")[0]
exec(src)
N = 7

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
box = f"""
<div style="position:absolute;left:50%;transform:translateX(-50%);bottom:250px;width:520px;height:560px">
  <div style="position:absolute;left:30px;right:30px;bottom:0;height:470px;border-radius:30px 30px 40px 40px;background:linear-gradient(180deg,#FFD84A,#F5C20F);box-shadow:0 30px 60px rgba(0,48,70,.18)"></div>
  <div style="position:absolute;left:0;right:0;bottom:440px;height:110px;border-radius:30px;background:linear-gradient(180deg,#FFE27A,#F7C824);box-shadow:0 10px 20px rgba(0,48,70,.12)"></div>
  <div style="position:absolute;left:190px;right:190px;bottom:530px;height:30px;border-radius:15px 15px 0 0;background:#E3B10A"></div>
  <div style="position:absolute;left:110px;right:110px;bottom:150px;height:170px;border-radius:20px;background:#fff;transform:rotate(-4deg);box-shadow:0 8px 24px rgba(0,48,70,.15);padding-top:34px">
    <div style="margin:0 36px;height:14px;border-radius:7px;background:rgba(0,48,70,.18)"></div>
    <div style="margin:18px 36px 0;height:22px;border-radius:7px;background:rgba(241,90,36,.55)"></div>
    <div style="margin:18px 36px 0;width:60%;height:14px;border-radius:7px;background:rgba(0,48,70,.18)"></div>
  </div>
</div>"""
slides.append(page(1080, 1350, "dark", f"""
<img class="fox" src="{FOX}" style="right:-240px;top:520px;width:760px;opacity:.10">
<div style="position:relative;padding:110px 88px 0">
  <div class="eyebrow" style="font-size:28px">Libéraux de santé · déchets de soins</div>
  <h1 style="margin-top:44px;font-weight:800;font-size:96px;line-height:1.04;letter-spacing:-.025em">La boîte jaune part chaque mois. <span class="or">Son contrat, relu ?</span></h1>
</div>
{box}
<div style="position:absolute;left:88px;bottom:120px;background:{NAVY};color:#fff;border-radius:99px;padding:22px 38px;font-weight:800;font-size:34px">5 lignes à relire →</div>
<div style="position:absolute;right:88px;bottom:132px;background:rgba(0,48,70,.78);color:#fff;border-radius:99px;padding:10px 22px;font-weight:700;font-size:26px">1 / {N}</div>
"""))

slides.append(line_page(2, 1, "Durée", "Votre contrat finit quand&nbsp;?",
  "Souvent pluriannuel, parfois reconduit sans vous.",
  "À retrouver", "La date de fin et la clause de reconduction", "dark"))
slides.append(line_page(3, 2, "Préavis", "Le préavis tombe bien avant l'échéance.",
  "Raté, le contrat peut repartir pour un an.",
  "Exemple fictif", "Échéance le 30&nbsp;juin, préavis 3&nbsp;mois&nbsp;: prévenir avant fin mars", "light"))
slides.append(line_page(4, 3, "Fréquence", "Des passages payés, contenants pleins ou non.",
  "Comparez la fréquence facturée à votre volume réel.",
  "Exemple fictif", "1&nbsp;passage facturé par mois, 1&nbsp;contenant rempli par trimestre", "dark"))
slides.append(line_page(5, 4, "Frais à côté", "Minimum facturé, frais fixes, contenants.",
  "Ils s'ajoutent souvent au prix du passage.",
  "À vérifier", "Chaque ligne de la facture face au contrat signé", "light"))
slides.append(line_page(6, 5, "Doublons", "Nouvel associé, nouveau local&nbsp;: nouveau contrat&nbsp;?",
  "L'ancien peut continuer d'être prélevé.",
  "À vérifier", "Un seul contrat actif par lieu de collecte", "dark"))

feat = ["Clauses clés extraites de vos contrats", "Échéances et préavis dans votre agenda (.ics)", "Doublons repérés entre vos contrats", "Lettre de résiliation pré-remplie"]
fhtml = "".join(f"""<li style="display:flex;gap:22px;align-items:center;margin-top:24px">
<span style="flex:none;width:44px;height:44px;border-radius:50%;background:{TEAL};color:{NAVY};font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center">✓</span><span>{f}</span></li>""" for f in feat)
slides.append(page(1080, 1350, "light", f"""
<img class="fox" src="{FOX}" style="right:-180px;top:-100px;width:700px;opacity:.12">
<div style="padding:110px 88px 0">
  <div class="eyebrow" style="font-size:26px">Votre copilote</div>
  <h2 style="margin-top:36px;font-weight:800;font-size:80px;line-height:1.06;letter-spacing:-.02em">Volpi lit vos contrats. <span class="blue">Et vous prévient avant le préavis.</span></h2>
  <ul style="list-style:none;margin-top:36px;font-weight:700;font-size:34px;line-height:1.3">{fhtml}</ul>
  <div style="margin-top:48px;background:linear-gradient(120deg,{BLUE},{TEAL2});color:#fff;border-radius:28px;padding:36px 44px">
    <div style="font-weight:800;font-size:40px;line-height:1.25">Combien vos contrats mal suivis vous coûtent&#8209;ils&nbsp;?</div>
    <div style="margin-top:12px;font-weight:700;font-size:32px;color:#fff;opacity:.92">volpidoc.com/calculateur-roi</div>
  </div>
  <p style="margin-top:24px;font-weight:500;font-size:22px;line-height:1.4;color:rgba(0,48,70,.55)">Exemples illustratifs, montants fictifs&nbsp;; clauses et tarifs varient selon chaque contrat. Volpidoc est une aide à la lecture, ni courtier ni conseil juridique.</p>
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

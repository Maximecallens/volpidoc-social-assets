"""Ajoute VD_SH_25 à VD_SH_36 (18/01 → 24/02/2027) au planning motion design.
Usage : python3 planning/add_rows_2027-02.py <planning_source.xlsx> <sortie.xlsx>
Copie la mise en forme de VD_SH_23 (lundi) et VD_SH_24 (mercredi), décale la légende.
"""
import sys, copy, datetime as dt
import openpyxl

src, out = sys.argv[1], sys.argv[2]
NB = "\u00a0"

def fr(t):
    for ch in "?:!;":
        t = t.replace(" " + ch, NB + ch)
    return t

CTA = "Bloc final (fond dégradé bleu, texte blanc) : « Combien vos angles morts vous coûtent‑ils ? » + « volpidoc.com ». Tenue 3 s minimum."
EX = "Petite mention « Exemple illustratif »."

# n, date, dépôt, série, message, s1, s2, s3, phrase Volpi (s4), animations, titre YouTube
NEW = [
 (25, "2027-01-18", "2027-01-15", "Volpi en action",
  "Quand le préavis approche, la lettre de résiliation est pré-remplie en un clic ; l'envoi reste à faire par vous.",
  "« Préavis dans 10 jours. » puis « Votre lettre est prête ? » (10 jours en orange)",
  "Écran Échéances : une carte de contrat glisse dans la lane « À résilier » ; clic sur « Lettre de résiliation » ; les champs se remplissent un à un (société, n° de contrat, date d'échéance, tous fictifs). " + EX,
  "« Vérifiez la forme d'envoi exigée au contrat. »",
  "Volpi pré-remplit la lettre. Vous l'envoyez.",
  "Carte qui glisse de lane, champs qui se remplissent un à un, compteur de jours.",
  "Préavis dans 10 jours : votre lettre de résiliation est prête ? #Shorts"),
 (26, "2027-01-20", "2027-01-15", "Assurance : lire entre les lignes",
  "Après un sinistre, le matériel est souvent indemnisé à sa valeur d'usage, vétusté déduite, et non à son prix de remplacement.",
  "« Ordinateur volé. Acheté 1 500 €. » puis « Remboursé : 600 €. » (600 € en orange)",
  "Une ligne du contrat se surligne : « Indemnisation : valeur d'usage, vétusté déduite » ; une barre fond de 1 500 € à 600 €. " + EX,
  "« Cherchez “valeur à neuf” dans vos garanties. »",
  "Volpi résume les garanties de vos contrats.",
  "Surlignage progressif, barre qui se vide, chiffre qui décompte.",
  "Matériel volé : remboursé au prix d'achat ? Pas toujours #Shorts"),
 (27, "2027-01-25", "2027-01-22", "Volpi en action",
  "Avant de renouveler, comparez jusqu'à 5 devis reçus à votre contrat actuel, clause par clause.",
  "« Trois devis reçus. » puis « Lequel vaut votre contrat actuel ? »",
  "Comparateur : le contrat de référence à gauche, 3 devis importés à droite (icône d'import visible) ; les lignes « Prix », « Franchise », « Plafond », « Préavis » s'alignent ; verdict + « Économie estimée : 320 € par an ». " + EX,
  "« Comparez les clauses, pas seulement le prix. »",
  "Volpi compare jusqu'à 5 devis à votre contrat.",
  "Colonnes qui glissent côte à côte, lignes qui s'alignent, verdict qui apparaît. Ne pas laisser entendre que Volpi cherche des offres : les devis sont importés par l'utilisateur.",
  "3 devis reçus : lequel vaut vraiment votre contrat ? #Shorts"),
 (28, "2027-01-27", "2027-01-22", "Le vrai coût de vos contrats",
  "Un contrat de maintenance continue souvent de courir après le remplacement ou la vente du matériel.",
  "« Équipement remplacé il y a un an. » puis « Sa maintenance ? Toujours payée. » (« Toujours payée » en orange)",
  "Liste de contrats : « Maintenance standard téléphonique — 45 € par mois » se surligne, l'équipement est barré « remplacé » ; compteur « 540 € payés pour rien ». " + EX,
  "« Matériel vendu ? Résiliez sa maintenance. »",
  "Volpi liste vos contrats et leurs échéances.",
  "Ligne qui se surligne, équipement qui se barre, compteur qui monte.",
  "Matériel remplacé, maintenance toujours payée ? #Shorts"),
 (29, "2027-02-01", "2027-01-29", "Par métier",
  "Libéraux de santé : en prévoyance, la franchise et la garantie des frais généraux décident de ce qui reste payé pendant un arrêt.",
  "« Trois mois d'arrêt. » puis « Le loyer du cabinet continue. » (loyer en orange)",
  "Carte d'un contrat de prévoyance ; deux lignes se surlignent : « Franchise : 90 jours » (orange) et « Frais généraux : non couverts » ; un calendrier compte 90 jours sans versement. " + EX,
  "« Vérifiez la franchise et les frais généraux. »",
  "Volpi extrait franchises et garanties de vos contrats.",
  "Surlignage ligne par ligne, calendrier qui défile, fondus enchaînés.",
  "Libéraux de santé : 3 mois d'arrêt, qui paie le loyer ? #Shorts"),
 (30, "2027-02-03", "2027-01-29", "Reprendre la main",
  "Un contrat sans responsable, c'est une échéance que personne ne surveille.",
  "« Un salarié part. » puis « Ses contrats, qui les suit ? »",
  "Liste schématique de 5 contrats (pas un écran de l'application) avec une colonne « Responsable » ; deux cases se vident et s'allument en orange « Personne ». " + EX,
  "« Un contrat, un responsable, une échéance. »",
  "Volpi rassemble vos contrats au même endroit.",
  "Noms qui s'effacent, cases qui passent à l'orange, liste qui se recompose.",
  "Un salarié part : qui suit ses contrats ? #Shorts"),
 (31, "2027-02-08", "2027-02-05", "Le vrai coût de vos contrats",
  "Des options s'ajoutent à un abonnement au fil des mois, et le prix suit sans qu'on le remarque.",
  "« Abonnement signé : 39 € par mois. » puis « Aujourd'hui : 61 €. » (61 € en orange)",
  "Écran Mes abonnements : une ligne télécom ; trois options s'empilent une à une (« Ligne supplémentaire », « Option sécurité », « Assistance premium ») ; le montant monte de 39 € à 61 €. " + EX,
  "« Relisez chaque option. Gardez celles utilisées. »",
  "Volpi réunit vos abonnements et leurs montants.",
  "Options qui s'empilent, compteur qui monte, une seule option en orange.",
  "Abonnement à 39 €, facture à 61 € : d'où viennent les options ? #Shorts"),
 (32, "2027-02-10", "2027-02-05", "Assurance : lire entre les lignes",
  "Si l'activité a grandi depuis la signature, ce que l'assureur connaît de l'entreprise n'est souvent plus à jour.",
  "« Votre activité a grandi. » puis « Votre assureur le sait ? »",
  "Deux colonnes « Déclaré à la signature » / « Aujourd'hui » : chiffre d'affaires 200 k€ → 350 k€, effectif 3 → 7 (écarts en orange) ; une ligne apparaît : « En cas de sinistre, l'indemnité peut être réduite. » " + EX,
  "« Mettez à jour chiffre d'affaires et effectif déclarés. »",
  "Volpi croise votre profil d'entreprise et vos contrats.",
  "Colonnes qui se remplissent, chiffres qui montent, écarts qui clignotent une fois.",
  "Votre entreprise a grandi : votre assurance le sait-elle ? #Shorts"),
 (33, "2027-02-15", "2027-02-12", "Volpi en action",
  "Un contrat de 40 pages se résume en un écran : coûts, garanties, exclusions, préavis.",
  "« Contrat de 40 pages. » puis « L'essentiel tient sur un écran. »",
  "Des pages défilent puis se replient en une carte « Résumé Volpi » ; quatre lignes apparaissent une à une : « Coûts », « Garanties », « Exclusions », « Préavis » (valeurs fictives). " + EX,
  "« Avant de signer, notez coût, durée et préavis. »",
  "Volpi résume chaque contrat que vous importez.",
  "Pages qui se replient en carte, lignes qui apparaissent une à une.",
  "Un contrat de 40 pages résumé en un écran #Shorts"),
 (34, "2027-02-17", "2027-02-12", "Par métier",
  "Restaurateurs : nuisibles, extincteurs, nettoyage de hotte… ces contrats de prestataires se reconduisent souvent sans être relus.",
  "« Restaurateurs : trois contrats tournent en fond. »",
  "Trois cartes : « Lutte contre les nuisibles », « Extincteurs », « Nettoyage de hotte », chacune avec « Reconduction : tacite » et une date d'échéance ; la plus proche passe en orange. " + EX,
  "« Notez leurs échéances. Comparez avant de reconduire. »",
  "Volpi suit les échéances de vos contrats prestataires.",
  "Cartes qui se retournent, dates qui apparaissent, une seule en orange.",
  "Restaurateurs : 3 contrats qui se reconduisent sans vous #Shorts"),
 (35, "2027-02-22", "2027-02-19", "Le vrai coût de vos contrats",
  "Un prix d'énergie fixé a une date de fin : après, le contrat prévoit souvent un autre prix.",
  "« Prix de l'électricité fixé… » puis « …jusqu'au 31 mars. Et après ? » (31 mars en orange)",
  "Frise : « Prix fixe » en turquoise jusqu'au 31/03, puis bascule sur « Prix révisé » en orange ; une clause se surligne : « À l'issue de la période, le prix évolue selon… ». " + EX,
  "« Notez la fin du prix fixe. Comparez avant. »",
  "Volpi extrait coûts, durées et préavis de vos contrats.",
  "Frise qui se trace, bascule de couleur, clause surlignée.",
  "Énergie : votre prix fixe s'arrête quand ? #Shorts"),
 (36, "2027-02-24", "2027-02-19", "Volpi en action",
  "Une échéance qui n'est pas dans l'agenda finit souvent oubliée : on l'y met.",
  "« Vos échéances sont dans un tableur ? » puis « Personne ne l'ouvre. »",
  "Écran Échéances ; clic sur « Exporter (.ics) » ; un agenda mensuel se remplit : « Préavis : assurance du local », « Échéance : maintenance » (dates fictives). " + EX,
  "« Mettez chaque préavis dans votre agenda. »",
  "Volpi exporte vos échéances dans votre agenda.",
  "Tableur qui s'efface, export, cases d'agenda qui se remplissent une à une.",
  "Vos échéances de contrats, directement dans votre agenda #Shorts"),
]

wb = openpyxl.load_workbook(src)
ws = wb["Planning"]
row_of = {ws.cell(r, 1).value: r for r in range(2, ws.max_row + 1)}
last = row_of["VD_SH_24"]
tpl = {"lundi": row_of["VD_SH_23"], "mercredi": row_of["VD_SH_24"]}
assert "VD_SH_25" not in row_of
n_new = len(NEW)

# 1. Décaler la légende (lignes après VD_SH_24) de n_new lignes
legend_rows = list(range(last + 1, ws.max_row + 1))
merged = [m for m in ws.merged_cells.ranges if m.min_row > last]
for m in merged:
    ws.unmerge_cells(str(m))
saved = []
for r in legend_rows:
    saved.append((r, ws.row_dimensions[r].height,
                  [(c.column, c.value, copy.copy(c._style)) for c in ws[r]]))
    for c in ws[r]:
        c.value = None
        c.style = "Normal"
for r, h, cells in saved:
    nr = r + n_new
    ws.row_dimensions[nr].height = h
    for col, v, st in cells:
        c = ws.cell(nr, col); c.value = v; c._style = st
for m in merged:
    ws.merge_cells(start_row=m.min_row + n_new, start_column=m.min_col, end_row=m.max_row + n_new, end_column=m.max_col)

# 2. Écrire les nouvelles lignes avec le style du lundi / mercredi
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
for i, (n, d, dep, serie, msg, s1, s2, s3, volpi, anim, yt) in enumerate(NEW):
    jour = JOURS[dt.date.fromisoformat(d).weekday()]
    assert jour in ("lundi", "mercredi"), (n, d, jour)
    assert dt.date.fromisoformat(dep).weekday() == 4, (n, dep)
    assert len(yt) <= 100 and yt.endswith("#Shorts") and "<" not in yt and ">" not in yt
    s4 = f"Renard plein + « {volpi} » + " + CTA
    vals = [f"VD_SH_{n:02d}", d, jour, dep, f"VD_SH_{n:02d}_{d}.mp4", serie, fr(msg), fr(s1), fr(s2), fr(s3), fr(s4),
            anim, "20 à 24 s", "—", fr(yt), "À produire", None]
    r = last + 1 + i
    t = tpl[jour]
    ws.row_dimensions[r].height = ws.row_dimensions[t].height
    for col, v in enumerate(vals, start=1):
        c = ws.cell(r, col); c.value = v; c._style = copy.copy(ws.cell(t, col)._style)

# 3. Étendre la validation de la colonne Statut
for dv in ws.data_validations.dataValidation:
    if "P2" in str(dv.sqref):
        dv.sqref = openpyxl.worksheet.cell_range.MultiCellRange(f"P2:P{last + n_new}")

# 4. Mettre à jour la note des fêtes (obsolète) en note de livraison
for r in range(last + n_new + 1, ws.max_row + 1):
    v = ws.cell(r, 1).value
    if isinstance(v, str) and v.startswith("Fêtes de fin d'année"):
        ws.cell(r, 1).value = fr("Lignes VD_SH_25 à VD_SH_36 ajoutées le 28/12/2026 (publications du 18/01 au 24/02/2027). Livrer en avance est toujours possible (idéalement 4 vidéos par vendredi).")

wb.save(out)
print("OK", out, "lignes", last + 1, "à", last + n_new)

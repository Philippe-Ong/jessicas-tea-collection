"""Baut aus seiten.py und shop.py die Aufrufe für das Odoo-Werkzeug «Traduire les textes du site».
Aufruf: python3 erzeugen.py pages.json prod.json ziel/   (Texte vorher von der öffentlichen Website gelesen)"""
import json, os, sys
import seiten, shop
SPR = ("fr_FR", "en_GB", "it_IT")
SEITEN = {"startseite": 26, "finde-deinen-tee": 27, "uber-mich": 28, "allergie-hinweis": 29, "impressum": 30, "datenschutz": 31, "agb": 32, "bestellung-versand": 33, "ruckgabe": 34, "teewissen": 36, "geschenke": 37, "treueprogramm": 38, "abholung": 39}
def nb(t, i):
    if i == 0:
        for z in "?!:;»": t = t.replace(" " + z, "\u00a0" + z)
        t = t.replace("« ", "«\u00a0").replace(" %", "\u00a0%")
    return t
def finde(seite, term):
    if term in seiten.G: return seiten.G[term]
    S = seiten.S[seite]
    if "=" + term in S: return S["=" + term]
    if term in S: return S[term]
    h = [p for p in S if p[0] != "=" and term.startswith(p)]
    return S[max(h, key=len)] if h else None
def main(pages, prod, ziel):
    P, T = json.load(open(pages)), json.load(open(prod)); A = []
    def ruf(modell, feld, ids, paare):
        for i, l in enumerate(SPR):
            terms = [{"src": s, "dst": nb(v[i], i)} for s, v in paare if v and v[i]]
            A.append({"action_type": "ecrire", "lang": l, "model_name": modell, "field_name": feld, "ids": ids, "source_lang": "de_CH", "terms": terms})
    for s, nr in SEITEN.items():
        ts = list(dict.fromkeys(P[{"startseite": "start"}.get(s, s)]))
        if s == "startseite": ts += ["Klassische Tees", "Uralte Teebäume &amp; Teegeschichten", "Mini-Teekuchen &amp; Dragon Balls", "Blüten-, Früchte- &amp; Kräutertees", "Gefriergetrocknete Früchtetees", "Tee nach energetischem Charakter &amp; fünf Jahreszeiten", "Make your own Tea", "Gastronomie &amp; Geschäftskunden", "Tee-Geschenke &amp; kleine Aufmerksamkeiten"]
        paare = [(t, finde(s, t)) for t in ts]
        ruf("website.page", "arch_db", [nr], [x for x in paare if x[1]])
    f = P["finde-deinen-tee"]
    ruf("website.page", "arch_db", [41], [(t, finde("finde-deinen-tee", t)) for t in ["Im Shop ansehen", "Ausverkauft", "Zuordnung der Tees folgt"] + [x for x in f if x.startswith("Entdecken Sie meine")][:1]])
    ids = sorted(int(i) for i in T)
    ruf("product.template", "name", ids, list(shop.NAMEN.items()))
    ruf("product.template", "description_sale", ids, list(shop.KURZ.items()))
    ab = sorted({t for v in T.values() for t in v["terms"]} | {"Gefriergetrocknete Mischung · 20 g"})
    ruf("product.template", "description_ecommerce", ids, [(t, tuple(shop.absatz(t, i) for i in range(3))) for t in ab])
    ruf("website.menu", "name", [4, 13, 14, 15, 10], list(shop.MENUES.items()))
    ruf("product.public.category", "name", [12, 23, 24, 19, 15, 14, 25, 22], list(shop.KATEGORIEN.items()))
    ruf("product.attribute", "name", [9, 11, 12], list(shop.ATTRIBUTE.items()))
    ruf("product.attribute.value", "name", [21, 1, 3, 2, 22] + list(range(12, 21)) + list(range(23, 28)), list(shop.WERTE.items()))
    ruf("product.tag", "name", [51, 52, 53, 54], list(shop.STICHWOERTER.items()))
    os.makedirs(ziel, exist_ok=True)
    for a in A: json.dump(a, open(os.path.join(ziel, "%s_%s_%s_%s.json" % (a["model_name"], a["field_name"], a["ids"][0], a["lang"][:2])), "w"), ensure_ascii=False)
    print(len(A), "Aufrufe,", sum(len(json.dumps(a, ensure_ascii=False)) for a in A), "Zeichen")
main(*sys.argv[1:])

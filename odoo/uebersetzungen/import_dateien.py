"""Schreibt die CSV-Dateien für Odoo: externe IDs (ir.model.data) und je Sprache ein Übersetzungsimport.
Kein Server-Code nötig, darum kein Tarifwechsel. Aufruf: python3 import_dateien.py quellen.json ziel/
quellen.json: {"seiten": {Schlüssel: [Begriffe wie Odoo sie trennt]}, "tees": {id: {"name", "terms"}}}"""
import csv, json, os, sys
import seiten, shop
SPR = ("fr_FR", "en_GB", "it_IT")
def nb(t, i):
    if i == 0:
        for z in "?!:;»": t = t.replace(" " + z, "\u00a0" + z)
        t = t.replace("« ", "«\u00a0").replace(" %", "\u00a0%")
    return t
def finde(seite, term):
    if term in seiten.G: return seiten.G[term]
    if seiten.gutschein(term): return seiten.gutschein(term)
    S = seiten.S[seite]
    if "=" + term in S: return S["=" + term]
    if term in S: return S[term]
    h = [p for p in S if p[0] != "=" and term.startswith(p)]
    return S[max(h, key=len)] if h else None
# Seite -> (website.page, ir.ui.view)
IDS = {"startseite": (26, 4050), "finde-deinen-tee": (27, 4051), "uber-mich": (28, 4052), "allergie-hinweis": (29, 4053), "impressum": (30, 4054), "datenschutz": (31, 4055), "agb": (32, 4056), "bestellung-versand": (33, 4057), "ruckgabe": (34, 4058), "teewissen": (36, 4061), "geschenke": (37, 4062), "treueprogramm": (38, 4063), "abholung": (39, 4064), "tee-daten": (41, 4066)}
NAMEN = {
    "website.menu": {4: "Startseite", 13: "Alle Tees", 14: "Finden Sie Ihren Tee", 15: "Teewissen", 10: "Über mich"},
    "product.public.category": {12: "Klassische Tees", 23: "Matcha", 24: "Uralte Teebäume & Teegeschichten", 19: "Mini-Teekuchen & Dragon Balls", 15: "Blüten-, Früchte- & Kräutertees", 14: "Gefriergetrocknete Früchtetees", 25: "Make your own Tea", 22: "Zubehör"},
    "product.attribute": {9: "Teecharakter", 11: "Worauf haben Sie heute Lust?", 12: "Jahreszeit", 13: "Motiv"},
    "product.attribute.value": {21: "Heiss", 1: "Warm", 3: "Neutral", 2: "Kühl", 22: "Kalt", 12: "Ein genussvoller Start in den Morgen", 13: "Fruchtiger Teegenuss", 14: "Duftende Blütenaromen", 15: "Würzig & aromatisch", 16: "Mild & fein", 17: "Kräftig & intensiv", 18: "Erfrischender Teegenuss", 19: "Eine gemütliche Auszeit", 20: "Tee nach fünf Jahreszeiten", 23: "Frühling", 24: "Sommer", 25: "Spätsommer", 26: "Herbst", 27: "Winter"},
    "delivery.carrier": {2: "Abholung in Luzern (nach Terminvereinbarung)", 3: "Abholung in Kriens (nach Terminvereinbarung)"},
    "loyalty.program": {2: "5 % Rabatt ab CHF 100"},
    "product.tag": {51: "Teebeutel", 52: "Gefriergetrocknete Früchte", 53: "Gepresster Tee", 54: "Loser Tee"},
}
WOERTER = {"delivery.carrier": shop.NAMEN, "loyalty.program": shop.NAMEN, "website.menu": shop.MENUES, "product.public.category": shop.KATEGORIEN, "product.attribute": shop.ATTRIBUTE, "product.attribute.value": shop.WERTE, "product.tag": shop.STICHWOERTER}
def xid(modell, nr): return "jtc_%s_%s" % (modell.replace(".", "_"), nr)
def zeilen(q):
    """(Art, Modell, Feld, id, Quelle, (fr, en, it))"""
    for s, (seite, ansicht) in IDS.items():
        for t in dict.fromkeys(q["seiten"][s]):
            v = finde("finde-deinen-tee" if s == "tee-daten" else s, t)
            if v:  # über MCP geschriebene Seiten verlieren geschützte Leerzeichen, darum beide Formen
                for q_ in dict.fromkeys((t, t.replace("\u00a0", " "))): yield "model_terms", "ir.ui.view", "arch_db", ansicht, q_, v
        for feld, texte in (("website_meta_title", seiten.META_TITEL), ("website_meta_description", seiten.META_TEXT)):
            if s in texte:
                de, *v = texte[s]
                yield "model", "ir.ui.view", feld, ansicht, de, v
                yield "model", "website.page", feld, seite, de, v
    for nr, p in q["tees"].items():
        yield "model", "product.template", "name", nr, p["name"], shop.NAMEN[p["name"]]
        if p.get("kurz"): yield "model", "product.template", "description_sale", nr, p["kurz"], shop.KURZ[p["kurz"]]
        for t in p["terms"]: yield "model_terms", "product.template", "description_ecommerce", nr, t, [shop.absatz(t, i) for i in range(3)]
    for modell, d in NAMEN.items():
        for nr, de in d.items(): yield "model", modell, "name", nr, de, WOERTER[modell][de]
    yield "model", "loyalty.reward", "description", 2, "5 % Rabatt ab CHF 100", shop.NAMEN["5 % Rabatt ab CHF 100"]
def main(quelle, ziel):
    Z = list(zeilen(json.load(open(quelle)))); os.makedirs(ziel, exist_ok=True)
    def datei(name, kopf, reihen):
        with open(os.path.join(ziel, name), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f); w.writerow(kopf); w.writerows(reihen)
    ids = list(dict.fromkeys((m, int(n)) for _, m, _, n, _, _ in Z))
    datei("1-identifiants.csv", ["module", "name", "model", "res_id"], [("jtc", xid(m, n), m, n) for m, n in ids])
    for i, (l, n) in enumerate(zip(SPR, ("2-francais", "3-anglais", "4-italien"))):
        datei("%s.csv" % n, ["module", "type", "name", "res_id", "src", "value", "comments"],
              [("jtc", a, "%s,%s" % (m, f), "jtc." + xid(m, nr), de, nb(v[i], i), "") for a, m, f, nr, de, v in Z if v[i]])
    print(len(ids), "Kennungen,", len(Z), "Übersetzungen je Sprache")
if __name__ == "__main__": main(*sys.argv[1:])

# Design in Odoo (online seit 27.12.2026: Teetöne und eigene Symbole)

| Datei | Ziel in Odoo |
|---|---|
| `kopf.html` | Website, Feld `custom_code_head` (Schriften, Verweise auf `symbole.css` und `stil.css`) |
| `fuss.html` | Website, Feld `custom_code_footer` (Etiketten, Siegel, Karussell, «Preis folgt», Teecharakter auf der Teeseite, Fusszeile) |
| `stil.css`, `symbole.css` | bleiben im Repository, werden über jsDelivr mit festem Commit geladen |
| `startseite.qweb.xml`, `finde-deinen-tee.qweb.xml` | so stehen die beiden Seiten in Odoo (Listen statt Wiederholungen); die `.html` gleichen Namens zeigen das Ergebnis |
| übrige `*.html` | je eine Seite, Inhalt von `<div id="wrap">`; Adresse = Dateiname, `startseite.html` = `/` |
| `einrichtung.json` | Zuordnung der Tees zu Kategorien und zu «Worauf haben Sie heute Lust?», dazu die alten Kategorien |

- **jsDelivr verweigert grosse Pakete (403), das ganze Repository ist zu gross.** `stil.css` und `symbole.css` kommen darum aus dem kleinen Commit `72fcdca`, der nur diese Dateien und `odoo/fotos/web` enthält. Nach einer Änderung einen neuen kleinen Commit dieser Art anlegen (`git commit-tree`), mit `git merge -s ours` anhängen, die Adresse in `kopf.html` und in Odoo anpassen und die Adresse wirklich abrufen.
- Seiten in Odoo: 26 Startseite, 27 Finden Sie Ihren Tee, 28 Über mich, 29 bis 34 Rechtliches, 36 Teewissen, 37 Geschenke, 38 Treueprogramm, 39 Abholung. `/infokasten` leitet auf `/teewissen` um.
- Kategorien: 12, 23 (Matcha), 24 (Uralte Teebäume, leer), 19, 15, 14, 25 (Make your own Tea, leer), 22. Leere Kategorien zeigt Odoo nicht (404), ihre Schubladen führen darum auf `/shop`, bis Tees drin sind.
- Attribut 9 Teecharakter, 11 «Worauf haben Sie heute Lust?», 10 Empfindung ausgeblendet, Zeilen archiviert.
- Etiketten, Siegel und Teecharakter hängen an den Produkt-IDs 69 bis 126 (Liste `T` in `fuss.html`). Neue Produkte erhalten kein Etikett. Ein eigenes Foto in Odoo ersetzt das Etikett.
- Sobald ein Preis über 0 gesetzt ist, erscheinen Preis und Warenkorb-Knopf von selbst.
- Karussell: `DAUER` in `fuss.html` und `30s` in `stil.css` gemeinsam ändern.
- Menünamen lassen sich über MCP nicht auf Deutsch ändern (nur die französische Fassung); darum wurden zwei Menüpunkte neu angelegt.
- Zurück zur Fassung vom 22.12.2026: Commit `25a0f8b` für Startseite, Finde, Kopf und Fuss; übrige alte Seiten in der Sicherung vom 27.12.2026 (Projektordner `odoo-2026-12-27/sauvegarde`); alte Kategorien in `einrichtung.json`.

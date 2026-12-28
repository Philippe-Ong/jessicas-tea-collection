# Design in Odoo (online seit 27.12.2026: Teetöne und eigene Symbole)

| Datei | Ziel in Odoo |
|---|---|
| `kopf.html` | Website, Feld `custom_code_head` (Schriften, Verweise auf `symbole.css` und `stil.css`) |
| `fuss.html` | Website, Feld `custom_code_footer` (Etiketten, Siegel, Karussell, «Preis folgt», Teecharakter auf der Teeseite, Fusszeile) |
| `stil.css`, `symbole.css` | bleiben im Repository, werden über jsDelivr mit festem Commit geladen |
| `tees.qweb.xml` | Seite 41 `/tee-daten` (nicht im Menü, nicht indexiert), Schlüssel `website.jtc_tees`: liest die Produktblätter und liefert Karussell, Teelisten und die Daten für Shop und Teeseite |
| `startseite.qweb.xml`, `finde-deinen-tee.qweb.xml` | so stehen die beiden Seiten in Odoo (Tees über `t-call="website.jtc_tees"`); die `.html` gleichen Namens zeigen den Stand vom 27.12.2026 |
| übrige `*.html` | je eine Seite, Inhalt von `<div id="wrap">`; Adresse = Dateiname, `startseite.html` = `/` |
| `einrichtung.json` | Zuordnung der Tees zu Kategorien und zu «Worauf haben Sie heute Lust?», dazu die alten Kategorien |

- **jsDelivr verweigert grosse Pakete (403), das ganze Repository ist zu gross.** `stil.css` und `symbole.css` kommen darum aus dem kleinen Commit `72fcdca`, der nur diese Dateien und `odoo/fotos/web` enthält. Nach einer Änderung einen neuen kleinen Commit dieser Art anlegen (`git commit-tree`), mit `git merge -s ours` anhängen, die Adresse in `kopf.html` und in Odoo anpassen und die Adresse wirklich abrufen.
- Seiten in Odoo: 26 Startseite, 27 Finden Sie Ihren Tee, 28 Über mich, 29 bis 34 Rechtliches, 36 Teewissen, 37 Geschenke, 38 Treueprogramm, 39 Abholung, 43 Kontakt. `/infokasten` leitet auf `/teewissen` um.
- Botschaftskarte: Produkt 265, Attribut «Motiv» 13, Werte 28 bis 36 (Motive 1 bis 9). `KARTE=265` in `fuss.html` verlinkt die Karten auf `/geschenke`; `jtc-karte-stil` in `kopf.html` zeigt die Karte ganz statt quadratisch beschnitten.
- Kategorien: 12, 23 (Matcha), 24 (Uralte Teebäume, leer), 19, 15, 14, 25 (Make your own Tea, leer), 22. Leere Kategorien zeigt Odoo nicht (404), ihre Schubladen führen darum auf `/shop` und wechseln von selbst, sobald ein Tee darin veröffentlicht ist.
- `kontakt.qweb.xml` = Seite 43 `/contactus`. Jeder Text steht dort in vier Sprachen (de, fr, en, it) direkt im Code, es braucht keinen Import. Die Vorlage von Odoo (Seite 3, gleiche Adresse) bleibt als Rückweg: Seite 43 eine andere Adresse geben. Das Formular schickt an die E-Mail der Firma in Odoo.
- `jtc-nachtrag` in `kopf.html` lässt «gemäss Kalkulation» beim Gewicht von acht Tees weg und übersetzt zwei Wörter der Gutscheine. Nach dem nächsten Übersetzungsimport (Beschriebe ohne Zusatz, richtige Quelltexte in `quellen.json`) entfernen.
- `/terms` zeigt das Feld `invoice_terms_html` der Firma: ein Verweis auf die AGB in vier Sprachen.
- Attribut 9 Teecharakter, 11 «Worauf haben Sie heute Lust?», 10 Empfindung ausgeblendet, Zeilen archiviert.
- **Alles über einen Tee kommt aus seinem Produktblatt**, es gibt keine Listen mit Produktnummern mehr. Teecharakter = Attribut 9, Lust = Attribut 11, Jahreszeit = Attribut 12 (je Wert eine eigene Zeile, sonst muss die Kundschaft wählen). Stern = zuerst im Karussell. Kategorie 22 = Zubehör, kommt nicht ins Karussell.
- «Finden Sie Ihren Tee» zeigt jeden Tee als Karte mit dem Foto aus dem Produktblatt: `bilder()` in `fuss.html` baut die Liste aus `tees.qweb.xml` im Browser um. So bleibt Seite 41 unberührt; ein Schreiben über MCP würde ihre Übersetzungen ersetzen. Tees ohne Foto erhalten das gezeichnete Etikett.
- `jtc-drawer-seasons` in `fuss.html` ersetzt in der Schublade «Tee nach fünf Jahreszeiten» die Listen durch fünf Links auf `/tee-nach-jahreszeiten`.
- Das Symbol wird aus dem Namen erkannt (`REGELN` in `tees.qweb.xml`), Stichwörter «Symbol: …» gehen vor. Ohne Treffer ein Teeblatt. Ein eigenes Foto ersetzt das Symbol.
- «Ausverkauft» erscheint, wenn der Bestand verfolgt wird, der Weiterverkauf aus ist und nichts mehr verfügbar ist.
- `t-call` nur mit Attribut aufrufen (`modus="'karussell'"`); `t-set` im Inneren kommt nicht an. Wer den Namen der Seite 41 ändert, ändert auch ihren Schlüssel: danach `key` wieder auf `website.jtc_tees` setzen, sonst antworten Startseite und Finde mit Fehler 500.
- Die Daten bleiben im Browser fünf Minuten gespeichert.
- Sobald ein Preis über 0 gesetzt ist, erscheinen Preis und Warenkorb-Knopf von selbst. Bei Preis 0 verhindert Odoo den Kauf (Website, `prevent_sale` mit `zero_price`): im Shop steht «Preis folgt», auf der Teeseite «Kontaktieren Sie uns» (Link `contact_us_link_url`, muss `/contactus` sein, `/Kontakt` gibt es nicht).
- Jahreszeiten auf «Finden Sie Ihren Tee» kommen aus dem Attribut Jahreszeit im Produktblatt, nicht aus dem Seitentext.
- Karussell: `DAUER` in `fuss.html` und `30s` in `stil.css` gemeinsam ändern.
- Menünamen lassen sich über MCP nicht auf Deutsch ändern (nur die französische Fassung); darum wurden zwei Menüpunkte neu angelegt.
- Zurück zur Fassung vom 22.12.2026: Commit `25a0f8b` für Startseite, Finde, Kopf und Fuss; übrige alte Seiten in der Sicherung vom 27.12.2026 (Projektordner `odoo-2026-12-27/sauvegarde`); alte Kategorien in `einrichtung.json`.

## Mehrsprachig (Französisch, Englisch, Italienisch)

- Deutsch (de_CH) bleibt die Hauptsprache. Übersetzungen: `odoo/uebersetzungen/seiten.py` (Seiten) und `shop.py` (Tees, Menüs, Kategorien, Filter), je Eintrag deutsch → (fr, en, it).
- `import_dateien.py quellen.json ziel/` schreibt vier CSV-Dateien: zuerst `1-identifiants.csv` unter Einstellungen > Technisch > Externe IDs importieren, dann je Sprache eine Datei unter Einstellungen > Übersetzungen > Importieren/Exportieren > Übersetzung importieren (Entwicklermodus). `quellen.json` enthält die deutschen Begriffe, wie Odoo sie trennt. Kein Server-Code: eine Serveraktion mit Code hebt das Abo auf den Custom-Tarif. Das MCP-Werkzeug zum Aktualisieren schreibt nur Französisch und überschreibt bei Seiten auch den deutschen Text.
- Online seit 27.12.2026 in Fr/En/It (Website 1, `language_ids` 34, 30, 22, 41).
- Texte aus dem Skript (Fusszeile, Produktseite, Karussell) stehen im Wörterbuch `W` von `fuss.html`.
- `tees.qweb.xml` liest Attribute und Zeichnungen immer aus den deutschen Namen, damit sie in jeder Sprache stimmen.
- Wird ein deutscher Text geändert, muss seine Übersetzung nachgeführt werden, sonst erscheint er in den anderen Sprachen deutsch.

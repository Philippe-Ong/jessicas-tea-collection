# Design für Odoo (Stand 27.12.2026: Teetöne und eigene Symbole)

| Datei | Ziel in Odoo |
|---|---|
| `kopf.html` | Website, Feld `custom_code_head` (Schriften, Stil, Verweis auf `symbole.css`) |
| `fuss.html` | Website, Feld `custom_code_footer` (Etiketten, Siegel, Karussell, «Preis folgt», Teecharakter auf der Teeseite, Fusszeile) |
| `symbole.css` | bleibt im Repository, wird über jsDelivr mit festem Commit geladen |
| übrige `*.html` | je eine Seite, Inhalt von `<div id="wrap">`; Adresse = Dateiname, `startseite.html` = `/` |
| `einrichtung.json` | Zuordnung der Tees zu den neuen Kategorien und zu «Worauf haben Sie heute Lust?» sowie die alten Kategorien |

- Zwischen dem 24. und dem 27.12.2026 wurden in Odoo Startseite, Über mich und Bestellung/Versand offline genommen und der Cookie-Hinweis eingeschaltet, nicht aus diesem Repository heraus.
- Etiketten, Siegel und Teecharakter hängen an den Produkt-IDs 69 bis 126 (Liste `T` in `fuss.html`: k kühl, n neutral, w warm, danach die Symbole). Neue Produkte erhalten kein Etikett.
- Ein Etikett erscheint nur, solange das Produkt in Odoo kein eigenes Foto hat. Das Karussell übernimmt ein neues Foto von selbst.
- Sobald ein Preis über 0 gesetzt ist, erscheinen Preis und Warenkorb-Knopf wieder von selbst.
- Karussell: `DAUER` in `fuss.html` und `30s` in `kopf.html` gemeinsam ändern.
- Wird `symbole.css` geändert, muss der Commit in der Adresse in `kopf.html` angepasst werden.
- Die Zuordnung in `einrichtung.json` ist ein Vorschlag, Jessica prüft sie noch.
- Vorherige Fassung: Commit 25a0f8b.

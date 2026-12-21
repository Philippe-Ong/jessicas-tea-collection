# Neues Design für Odoo (Dezember 2026)

| Datei | Ziel in Odoo |
|---|---|
| `kopf.html` | Website, Feld `custom_code_head` (Schriften und Stil für Kopfzeile, Shop, Seiten) |
| `fuss.html` | Website, Feld `custom_code_footer` (Tee-Etiketten, Siegel, «Preis folgt», Fusszeile) |
| `startseite.html` | neue Seite, Inhalt von `<div id="wrap">` |
| `finde-deinen-tee.html` | neue Seite, Inhalt von `<div id="wrap">` |

Die alten Seiten (website.page 5 und 15) nicht überschreiben: URL ändern und unveröffentlicht lassen.
Zurück zur alten Version: beide Felder leeren und die alten URLs wiederherstellen.

`fuss.html` ordnet die Etiketten über die Produkt-IDs 69 bis 126 zu. Neue Produkte erhalten kein Etikett.
Sobald ein Preis über 0 gesetzt ist, erscheinen Preis und Warenkorb-Knopf wieder von selbst.
Die Bilder kommen aus `odoo/fotos/web` über jsDelivr, mit festem Commit in der Adresse.

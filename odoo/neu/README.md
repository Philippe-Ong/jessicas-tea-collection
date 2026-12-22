# Neues Design für Odoo (Dezember 2026)

| Datei | Ziel in Odoo |
|---|---|
| `kopf.html` | Website, Feld `custom_code_head` (Schriften und Stil für Kopfzeile, Shop, Seiten) |
| `fuss.html` | Website, Feld `custom_code_footer` (Tee-Etiketten, Siegel, «Preis folgt», Fusszeile) |
| `startseite.html` | neue Seite, Inhalt von `<div id="wrap">` |
| `finde-deinen-tee.html` | neue Seite, Inhalt von `<div id="wrap">` |

Installiert am 22.12.2026. Neue Seiten: website.page 26 bis 34.
Die alten Seiten (5, 7 bis 12, 14, 15) sind unveröffentlicht erhalten, mit Namen «ALT …» und Adresse `/alt-…`.
Zurück zur alten Version: beide Felder leeren, neue Seiten zurückziehen, alte Adressen und das Menü wiederherstellen.
Impressum, Datenschutz, AGB, Versand, Rückgabe, Allergie-Hinweis und Über mich stehen nur in Odoo.

`fuss.html` ordnet die Etiketten über die Produkt-IDs 69 bis 126 zu. Neue Produkte erhalten kein Etikett. Ein Etikett erscheint nur, solange das Produkt kein eigenes Foto hat.
Sobald ein Preis über 0 gesetzt ist, erscheinen Preis und Warenkorb-Knopf wieder von selbst.
Die Bilder kommen aus `odoo/fotos/web` über jsDelivr, mit festem Commit in der Adresse.

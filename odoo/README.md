# Passage sur Odoo

Contenu prêt à poser sur https://jessicas-tea-collection.odoo.com/. Les textes viennent du site Astro de ce dépôt. État de la boutique relevé le 21 décembre 2026, sans être connecté.

## Pages

Dans Odoo, créer la page, ouvrir l'éditeur HTML et coller le fichier à l'intérieur de `<div id="wrap">`.

| Fichier (`seiten/`) | Adresse Odoo | Aujourd'hui |
|---|---|---|
| `startseite.html` | `/` | erreur 404 pour les visiteurs |
| `finde-deinen-tee.html` | `/finde-deinen-tee` | absente |
| `ueber-mich.html` | `/ueber-mich` | absente |
| `infokasten.html` | `/infokasten` | absente |
| `bestellung-versand.html` | `/bestellung-versand` | absente |
| `rueckgabe.html` | `/rueckgabe` | absente |
| `allergie-hinweis.html` | `/allergie-hinweis` | absente |
| `impressum.html` | `/impressum` | absente |
| `datenschutz.html` | `/privacy` | page vide |
| `allgemeine-geschaeftsbedingungen.html` | `/terms` | modèle Odoo au nom de « My Company » ; se modifie dans les conditions générales des réglages |
| `kontakt-zusatz.html` | `/contactus`, sous le formulaire | textes de démonstration, à supprimer |
| `fusszeile.html` | pied de page | seulement le copyright |

Menu : Startseite `/`, Shop `/shop`, Finde deinen Tee, Über mich, Infokasten.

Les liens vers les catégories et les filtres « Empfindung » contiennent les identifiants de cette base Odoo. Ils changent si une catégorie ou une valeur d'attribut est recréée.

## Réglages à corriger

- Fiche produit : retirer « 30-Tage-Geld-zurück-Garantie » (la page Rückgabe exclut les retours) et « Versand: 2-3 Geschäftstage » (envoi le mercredi, puis 3 à 7 jours ouvrables).
- Tant qu'un prix manque, empêcher la vente des produits à CHF 0.
- Livraison : CHF 9, gratuite dès CHF 80. Remise de 5 % dès CHF 100. Retrait au cabinet gratuit.
- TVA réduite : 2.6 % depuis le 1er janvier 2024, et non 2.5 % comme sur le site Astro. À n'afficher que si l'entreprise est assujettie.

## Photos

`fotos/` contient les photos de Chrysantheme et de Rosenblüten, qui existent dans le dépôt mais manquent sur Odoo. La photo `-1` est la principale.

## À fournir par Jessica

- Prix et poids des 58 produits
- Description, préparation et ingrédients (avec allergènes) des 58 produits
- Photos des 50 produits qui n'en ont aucune
- Portrait pour « Über mich »
- Numéro IDE (UID) et inscription au registre du commerce, laissés hors de l'Impressum pour l'instant
- Relecture de « Datenschutz » : les passages sur l'hébergement et les cookies ont été réécrits pour Odoo

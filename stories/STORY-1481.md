# STORY-1481 : front du cabinet, la monnaie s'écrit « F CFA » partout, par une seule fonction

Status: in-progress — écrite et codée par A le 31/12/2026.

**App :** `prospera-frontend-expert-comptable` (affichage seul) · **Pour :** v1.0 · **Points :** 3
**Branche :** `a-front-fcfa`, partie de `a-front-suite`. Aucun service, aucun contrat ne change.

## Pourquoi

Les écrans écrivent la même monnaie « FCFA », « F CFA » ou « XOF », et une dizaine de copies locales mettent les montants en forme.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Toute monnaie affichée en francs CFA s'écrit « F CFA » : ni « FCFA », ni « XOF » dans une phrase lue par l'utilisateur |
| AC-2 | « F CFA » ne se coupe pas, ni ne se sépare de son montant : espaces insécables, dans le code, les libellés et les messages |
| AC-3 | Les montants suivis de « F CFA » passent par une fonction commune (`src/lib/montant-fcfa.ts`) |
| AC-4 | Aucune valeur, aucun arrondi, aucun signe ne change |
| AC-5 | Un essai lit les sources et refuse un « FCFA » affiché neuf, avec une liste d'exceptions courte et nommée |

## Hors périmètre

Codes de l'API (`devise: "XOF"`, `unite: "FCFA"`), types générés, textes venus d'une pièce ou d'un service, fichiers exportés,
noms qui distinguent les deux francs CFA (« Franc CFA (XOF) » et « (XAF) »), écrans qui écrivent « F » seul.

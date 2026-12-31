# STORY-1479 : déclarer la TVA des prestations de services au règlement

Status: draft — réservée par A le 2026-12-31, **rédigée par C** le même jour. ⛔ **À confirmer par un fiscaliste avant tout code.**

**Dépôt :** `balance-service` (C). `fiscal-service` lit la déclaration et ne change pas, à vérifier.
**Origine :** relecture de STORY-1477 par B (point 5). **Après :** STORY-1478 (règlement d'un client ou d'un fournisseur de l'année).

---

## Ce que dit la loi (CGI du Togo, `referentiels/corpus-complet-cgi-lpf-togo.json`)

- **Art. 191** : pour une livraison de biens, la TVA est due à la livraison. Pour une prestation de services, travaux immobiliers compris, elle est due « lors de
  l'encaissement des acomptes, du prix, de la rémunération ou sur autorisation du Commissaire des impôts, sur les débits ».
- **Art. 199** : la TVA d'un achat se déduit dans le mois où la facture est comptabilisée. Pour les prestations de services et les travaux immobiliers, « dans le mois de paiement ».

## L'état réel (lu dans le code le 31/12/2026, rien d'exécuté)

- La déclaration de TVA des cahiers range chaque ligne au mois de **sa date**, réglée ou non (`tva.regles.ts`, recettes et dépenses).
- Une ligne ne dit pas s'il s'agit d'un bien ou d'un service.
- Elle ne porte qu'une date : une facture de mars encaissée en juin n'a pas de mois d'encaissement.

**Exemple.** Un cabinet d'études facture 1 000 000 F et 180 000 F de TVA en mars, payés en juin. Prospera déclare 180 000 F en mars : le client avance la TVA
trois mois. À l'inverse, un achat de services non payé est déduit trop tôt, ce que l'administration peut refuser.

## Ce qui doit être vrai à la fin (si l'expert confirme)

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Une ligne dit « bien » ou « service ». La valeur est proposée depuis le compte (racine 706, 61 à 63…), modifiable, et la liste est une donnée par pays |
| AC-2 | TVA d'un service vendu : déclarée au mois de chaque encaissement, à proportion pour un règlement partiel ou un acompte |
| AC-3 | TVA d'un service acheté : déduite au mois de chaque paiement, à proportion |
| AC-4 | Le dossier peut être « sur les débits », avec la date de l'autorisation. La règle des ventes suit alors la facture, sauf un acompte reçu avant elle |
| AC-5 | La TVA facturée et pas encore due se voit : montant, client, facture. Elle reste au bilan à la clôture |
| AC-6 | Une facture de décembre encaissée en janvier se déclare en janvier de l'année suivante, une seule fois |
| AC-7 | Une déclaration déjà déposée ne change pas. L'écart se montre et se traite dans la suivante |
| AC-8 | La règle est une donnée du paquet fiscal, par pays et par année. Un pays qui ne la déclare pas garde le comportement actuel et l'écran le dit |

## Questions pour le fiscaliste

1. L'article 191 s'applique-t-il tel quel en 2026 et 2027 : service dû à l'encaissement, sauf autorisation « sur les débits » ?
2. L'acheteur attend-il d'avoir **payé** un service pour déduire sa TVA, même si le vendeur est sur les débits ?
3. Une vente mixte (bien et pose) suit-elle deux règles, ou celle du principal ?
4. Quel compte porte la TVA facturée et pas encore due : 443 avec un détail, ou un compte d'attente ?
5. En pratique, les petits cabinets de Lomé déclarent-ils à la facture ? Si oui, faut-il un réglage par dossier dès le départ ?

## En attendant

Rien ne change dans le calcul. Un essai de STORY-1477 et de STORY-1478 garantit qu'un règlement ne touche jamais la TVA : elle ne peut pas être comptée deux fois.

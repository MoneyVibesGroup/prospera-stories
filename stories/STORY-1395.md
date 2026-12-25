# STORY-1395 : la charge et la réassurance pour la direction

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le 2026-12-25 : assurance PR **#35** (`MNV-1395`, tête `b492f12`, base `MNV-1394`), non fusionnée.

**Complexité :** moyenne (lecture seule sur les mouvements et les cessions).

**Épic :** EPIC-215 / EPIC-216 — **Dépôt :** `prospera-assurance-service` (module `assurance`).
**Dépend de :** 994, 1337, 1338, 1339, 1367, 1394. Base `MNV-1394`.
**Ancrage :** FR-189 → FR-192, AD-11 (l'assurance seule écrit les provisions), AD-12, AD-26 ; demande de PRA-109 (la page « La compagnie » dit « Qui porte la charge : non disponible ») ; maquette du directeur général.
**Hors story :** `paiement`, tout fait de paiement, `prospera-sinistres-service`, tout écran, tout fichier Docker.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | `GET /api/v1/assurance/charge` : 12 mois glissants ; `?mois=AAAA-MM` : ce mois ; mois invalide ou à venir : 400 | tests, e2e, mutations |
| AC-2 | La charge brute d'une période = provisions en vigueur à l'arrêté des sinistres **survenus** dans la période ; le payé est `NON_DISPONIBLE` (module Paiement) et la charge est dite partielle | tests, mutations |
| AC-3 | Part conservée, part des réassureurs (par traité : clé, version, millésime, type, réassureur, origine) et des coassureurs (par compagnie), montants et pourcentages de la base décomposée ; les lignes sans cession lisible sont comptées à part, jamais à 0 % | tests, mutations |
| AC-4 | Provisions ouvertes à l'arrêté, tous exercices : brutes, part des coassureurs, récupérable sur les traités, nettes, non décomposées, part de l'automobile | tests, mutations |
| AC-5 | Évolution des 4 derniers mois (brute et nette, chaque mois arrêté à sa fin ou à l'instant), écart au mois précédent | tests, mutations |
| AC-6 | Recours à encaisser et sinistres sur primes : `NON_DISPONIBLE` avec la raison ; les sinistres sans date de survenance sont dits à part | tests |
| AC-7 | Chaque bloc porte son arrêté et sa source | tests |
| AC-8 | Droit `assurance:etats:consulter` jugé par `peut()` (DG, DT, RESP, AUD, CPT) ; refus `DROIT_INSUFFISANT_CHARGE` ; `auth-service` muet : refus | tests, e2e, mutations |
| AC-9 | La lecture n'écrit rien et ne publie rien ; autre organisation : rien | tests, mutations |

## Décisions retenues (contestables)

- **D-1395-1** : un sinistre appartient à la période de sa **survenance** (contexte lu de `sinistres.dossier.changed`). Sans survenance connue : hors des périodes, compté à part ; il reste dans les provisions ouvertes. Jamais deviné.
- **D-1395-2** : une période est valorisée à son arrêté (sa fin, ou l'instant si elle est en cours) : derniers mouvements et dernière cession enregistrés au plus tard à cet instant, **rien de recalculé**. La branche et la survenance sont celles connues aujourd'hui.
- **D-1395-3** : 12 mois glissants = survenance dans les douze mois qui précèdent l'instant.
- **D-1395-4** : aucun droit neuf : la charge est un état ; `assurance:etats:consulter` couvre exactement DG, DT, RESP, contrôle et comptable.
- **D-1395-5** : les pourcentages sont sur la base décomposée, à une décimale ; `null` si la base est nulle.
- **D-1395-6** : automobile = branche `AUTO` ou `AUTOMOBILE` (clé normalisée).
- **D-1395-7** : 20 000 dossiers au plus par arrêté ; au-delà `tronque: true`.

## Questions au PO (défaut appliqué)

- **Q-PO-1395-1 — La charge d'une période sans le payé ?** Un dossier clos vaut 0 : sa charge réelle est dans les paiements. Défaut : provisions seules, dite `partielle`.
- **Q-PO-1395-2 — Rattacher par survenance ou par déclaration ?** Défaut : survenance.

## Contrat

`GET /api/v1/assurance/charge[?mois=AAAA-MM]` → `{periode: {type, du, au, arrete, provisoire}, devise, produitLe, charge: {brute, dossiers, partielle, paye, repartition: {base, conservee, reassureurs: {montant, pourcent, parTraite}, coassureurs: {montant, pourcent, parCompagnie}}, nonDecomposee: {montant, dossiers}, source}, provisionsOuvertes: {brutes, dossiers, partCoassureurs, recuperableTraites, nettes, nonDecomposees, automobile: {montant, pourcent, sansBranche}, source}, recoursAEncaisser, evolution: [{mois, arrete, provisoire, brute, nette, brutSansDecomposition, ecartBrute, ecartNette, source}], sinistresSurPrimes, sansSurvenance: {dossiers, brut}, tronque}`. Aucune collection, aucun fait.

---

## Livraison (poste 2)

**Base :** `origin/MNV-1394` (tête `e033509`).

**Prouvé (sans Docker) :** `tsc` 0, lint 0, `nest build` ; unitaires 143 suites, 2 806 tests (client Kafka doublé hors dépôt) ; e2e 20 suites, 437 tests (dont `assurance-charge`) ; 31 mutations sur 31 rouges. Aucune collection ni requête Mongo neuve (`alArrete`, `contextesDe` de 1337 et 1339) : pas de mongod pour cette story.

**Écarts**

- La maquette montre « recours à encaisser » : `assurance` n'en reçoit aucun montant, la lecture le dit.
- « 3 509 sinistres » de la maquette : `charge.dossiers` compte les sinistres de la période qui ont une provision ; un sinistre jamais provisionné n'est pas connu ici.
- Les pourcentages portent sur la base décomposée : avec des lignes sans traité, ils ne somment pas la charge entière (`nonDecomposee` le dit).
- Un mois passé n'a de chiffres que depuis que les mouvements sont tenus par Prospera.
- Les trois invariants du service (portée dossier, périmètre `compta-cima`, devise) ont été complétés pour le contrôleur neuf.

**Demande à `auth-service`** (déjà au journal pour STORY-1367, non livrée) : `assurance:etats:consulter` pour `DG`, `DT`, `RESP`, `AUD`, `CPT`. **Bloquante** : sans elle, la route répond 403 à tous.

**Reste au poste 1 :** pile assurance jusqu'à #34 ; rebase ; droits dans `auth-service` ; `docker compose up` (câblage de `ChargeService`), e2e sur vrai MongoDB, temps de réponse à volume (cinq arrêtés au plus, 20 000 dossiers chacun).

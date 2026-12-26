# STORY-1429 : les barèmes d'honoraires datés, et les notes d'honoraires comparées au convenu

Status: in-progress (poste 2, 2026-12-26).

**Complexité :** moyenne. **Épic :** EPIC-215 (expertises) — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2. **Dépend de :** 1428 (tête de pile `MNV-1428`). **Écran :** PRA-114.
**Ancrage :** FR-68, FR-179, FR-182, FR-185 ; AD-5, AD-26.
**Hors story :** visa des honoraires et comité (FR-182, avec le fait `expertises.honoraires.vises@1` à créer), tout
paiement, budget calculé par mission (l'enjeu du dossier n'est pas lu), grille de complétude (FR-64), tout écran.

## Ce qui existait

Le tarif de référence et le mode d'honoraires sur la fiche de l'expert. Les droits `honoraires:noter` et `honoraires:viser`
au catalogue, sans route. Aucun barème, aucune note.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | Les barèmes (budget indicatif, coefficients, tolérance, délais) se lisent, versionnés et datés ; chaque valeur non confirmée est marquée « à confirmer » ; aucune valeur réglementaire inventée |
| AC-2 | Les honoraires convenus (lettre de mission) se notent sur la mission d'un expert externe |
| AC-3 | La note d'honoraires (numéro, date, montant, pièce) se rattache à la mission ; l'écart au convenu, sinon au tarif du référentiel, est signalé ; rien ne se refuse ni ne se décide sur lui |
| AC-4 | Une note déjà reçue pour la mission, ou de même numéro chez le même expert, est signalée |
| AC-5 | La liste des notes à viser ; le règlement se lit « non installé · module Paiement », jamais 0 |
| AC-6 | Droits par `peut()` ; portée ; schémas publiés |

## Contrat

- `GET /api/v1/expertises/baremes?roleExerce&le=AAAA-MM-JJ` : `{version, applicableDepuis, devise, budgetIndicatif,
  delaisDeRapportJours, baremeCorporel}`, chaque bloc avec `aConfirmer` et `source`.
- `POST …/missions/{id}/honoraires-convenus` `{roleExerce, cleIdempotence, versionLue, montant, reference?}`.
- `POST …/missions/{id}/notes-honoraires` `{…, numeroFacture, dateFacture, montant, pieceId, versionPiece}`.
- Mission : `+honoraires {convenu|null, facture, notes[{…, ecart, signaux}], reglement {etat: NON_INSTALLE, module}}`.
- `GET /api/v1/expertises/honoraires?roleExerce&page&limite` : `{total, page, limite, lignes}`.
- Collections : `expertises_missions` (`+honorairesConvenus`, `notes`). Aucun droit neuf, aucun fait Kafka neuf.

## Décisions retenues (contestables)

- **D-1429-1** : le barème convenu est le montant de la lettre de mission ; à défaut le tarif de référence de la fiche ;
  à défaut « sans référence ».
- **D-1429-2** : la note en double est signalée, jamais refusée.
- **D-1429-3** : les valeurs de la démo (H-148, H-055) sont publiées avec `aConfirmer` ; le barème corporel CIMA n'est pas
  servi ici (validation du juriste due, annexe F).
- **D-1429-4** : qui vise sans lire les missions (comptable) voit les notes sans le nom de l'assuré.
- **D-1429-5** : un expert interne ne note aucun honoraire (FR-182).

## Questions au PO

- **Q-PO-1429-1** : quel tarif des experts de la compagnie remplace les valeurs de la démo ? *Défaut appliqué : les
  valeurs de la démo, marquées « à confirmer ».*

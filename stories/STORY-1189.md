# STORY-1189 : les ventes de la PME arrivent dans la comptabilité de son dossier

Status: in-progress — fiche et contrat annoncés avant le code (2026-12-08) — lot 8 de D, n° 19

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 19. « Fini quand » : la PME est rattachée au dossier
de son cabinet ; ses faits de facture, d'avoir et d'encaissement portent ce dossier ; 1143 et 1144 de B en font des
écritures proposées (prouvé dès que 1143 est sur `dev` ; sinon dette nommée).
**Épic :** EPIC-280 (CH-P5, « la PME cliente facture ses propres clients ») · **Points :** 5 · **Dépend de :** 1185
(ventes #18, `dev` `62e77ef`) ; **1143 de B** pour la preuve (comptabilité #26, `dev` `7278bd2`, fusionnée), 1144 de B
(comptabilité #27, `dev` `0a541df`).
**Maquette :** FE-177 (validée le 30/11, bloc FE-173 → 178), bloc 7 « Ses ventes dans la comptabilité du dossier » :
une écriture **proposée** par facture (411, 70x, 443), en tête de « Écritures proposées » (FE-159) et au Brouillard
(FE-171), provenance « Ventes de l'entreprise » ; rien n'est passé sans le cabinet ; montants de FE-176 au franc près.
Choix par défaut Q5 retenu (écritures proposées, le cabinet valide). Écart 2 servi (une facture sans commande porte son
dossier, en ajouts facultatifs du `@1` : pas de `@2`, contrat de 1143).
**Dépôt :** `prospera-ventes-service` (D titulaire ; worktree `_wt-d-ventes`, branche `MNV-1189` depuis `origin/dev`
`0432d8c`). Aucun autre dépôt de D : aucun droit neuf, aucun modèle de message, manifeste `facturation` inchangé (1.3.0).

**Rituel (08/12)** : demande de B « → D (01/12, STORY-1143) » (journal de B, « Demandes ») — `dossierId`, `client`,
`lignes[]`, `tva[]`, `nature` sur les faits de vente — **servie ici** pour la facture de la PME. Aucune autre demande
neuve à D sur ce dépôt chez A, B, C.

## Ce qui existait déjà

- **1185 → 1188** : la PME est un **dossier client du cabinet** (D-1185-1) : sa facture vit dans l'organisation du
  cabinet, sous son `dossierId` (série `factures@<dossierId>`) ; quatre chemins d'émission (directe, devis accepté,
  brouillon, échéance planifiée) passent par `FacturationsDesPme.emettreLaDemande`, dans la transaction du numéro. La
  facture de la PME ne publiait **aucun fait** (D-1185-5, D-1188-13) et n'a pas de Créance (D-1185-2) ; son reste dû
  et ses paiements sont tenus par `ventes` (D-1188-4, Q-D-53).
- **La facture du distributeur** publie `facturation.facture.emise@1` (17 champs, sans dossier, lignes ni TVA par taux) ;
  `paiement` en ouvre la Créance **pour tout fait lisible** (aucun filtre) ; `commande` y lit l'engagement.
- **1143 de B** (comptabilité) : consomme `facturation.facture.emise@1` et `facturation.avoir.emis@1` ; lit s'ils sont là
  `dossierId`, `client { nom, nif }`, `lignes[]`, `tva[]`, `nature` ; un fait sans dossier reste `EN_ATTENTE`
  `DOSSIER_NON_RATTACHE` ; le dossier doit être tenu au journal chez elle. **1144** : l'encaissement affecté de
  `paiement` propose son écriture de trésorerie, le dossier pris de la facture gardée.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Le fait de la facture de la PME** : chaque facture émise de la PME (les quatre chemins) écrit, dans la
  transaction de son numéro, **un** `facturation.facture.emise@1` qui porte `dossierId` (celui de la PME), `client`
  `{ nom, nif }`, `lignes[]` (`ligne`, `articleId: null`, `quantite`, `prixUnitaireHtMineur`, `tauxTvaPourDixMille`,
  `montantHtMineur`, `nature`) et `tva[]` par taux, avec les 17 champs d'aujourd'hui (`commandeId` et `livraisonId`
  `null`, `perimetre` `SOCIETE`, `tiersId` `pme:<clientCle>`). Un refus (mention, taux, devis déjà facturé) n'écrit aucun
  fait ; un rejeu de la même clé n'en écrit pas un second ; quatre émissions concurrentes de la même clé ⇒ un fait.
- **AC-2 — Le schéma** : `contrat/schemas/facturation.facture.emise.json` et `facturation.avoir.emis.json` gagnent ces
  champs, **facultatifs** (BACKWARD, modèle fermé) ; le fait du distributeur reste valide tel quel ; le fait de la PME est
  valide contre le schéma amendé (test).
- **AC-3 — La nature des ventes** : l'associé la règle pour la PME (`natureDesVentes` sur `PUT …/pme/{dossierId}`, une
  des sept natures du compte 70, ou `null`) ; elle est figée sur chaque ligne à l'émission ; `null` ⇒ la comptabilité
  propose une ligne à compléter (`IMPUTATION_A_CHOISIR`), jamais un compte de repli.
- **AC-4 — Une vente de dossier client n'est pas une vente de l'organisation** : un fait qui porte `dossierId` n'ouvre
  pas de Créance ni ne touche l'engagement d'un tiers : `commande` (ventes) l'écarte (test) ; `paiement` : → B.
- **AC-5 — Lecture croisée** : le fait porte le seul dossier de sa facture ; deux PME du même cabinet ⇒ deux dossiers ;
  une facture d'une autre PME ou d'un autre cabinet reste 404 (inchangé).
- **AC-6 — Preuve de bout en bout (1143 sur `dev`)** : le fait produit par `ventes` est lu par la comptabilité
  (`lireFaitDeVente` de `dev`) : dossier, lignes avec nature, TVA par taux, client ; consommé par le vrai consommateur
  (Kafka, MongoDB), il devient une écriture `FLUX` **proposée et complète** au journal des ventes du dossier (débit 411
  du client au TTC, crédit 70x par nature, crédit 443x par taux), visible par `GET …/ecritures?origine=FLUX`.

## Décisions retenues par défaut (contestables)

- **D-1189-1 — Le rattachement est celui de 1185** : la PME est un dossier client de l'organisation du cabinet ; le
  `dossierId` du fait est celui de sa facture (posé à l'ouverture par l'associé). Aucun lien neuf entre organisations.
  L'`organisationId` du fait est donc celui du cabinet ; la comptabilité prend l'organisation de sa tenue (D-1143-1).
- **D-1189-2 — Un seul topic, des ajouts facultatifs** (contrat de 1143) : pas de `@2`, pas de topic à part (un topic
  neuf passerait par le catalogue des faits `contrats-distributeur`, copie épinglée, et par un consommateur neuf chez B).
  **Règle écrite au schéma** : un fait qui porte `dossierId` est la vente d'une PME cliente du cabinet, pas une vente de
  l'organisation : il n'ouvre pas de Créance, ne touche pas l'engagement d'un tiers et ne compte pas dans le chiffre
  d'affaires de l'organisation. `commande` l'écarte ici ; → B : `paiement` l'écarte (demande, avant que la PME n'émette
  en production ; sur `dev`, une Créance de la PME s'ouvrirait chez `paiement` du cabinet tant qu'elle n'est pas servie).
- **D-1189-3 — La forme** : `tiersId` = `pme:<clientCle>` (la clé du client de 1188 : un client, un auxiliaire ; jamais
  deux au même NIF, AC-3 de 1143) ; `client` = `{ nom, nif }` seulement (ni adresse, ni téléphone, ni e-mail) ; lignes
  sans désignation (texte libre, comme l'avoir) ; `articleId: null` (lignes libres, D-1185-5).
- **D-1189-4 — La nature des ventes, une par PME** : la facture de la PME est à lignes libres, sans article ; le
  cabinet connaît l'activité de son client et la règle avec l'ouverture (`natureDesVentes`, facultatif, `null` par
  défaut ; un `PUT` sans le champ la remet à `null`, comme les autres réglages). Figée sur les lignes de la facture à
  l'émission (le fait se rejoue à l'identique). Une nature par ligne au choix du dirigeant : nommée.
- **D-1189-5 — Pas de rattrapage** : aucune facture de PME n'est en production avant 1189 (lot 8 non livré) ; celles
  des recettes restent sans fait.
- **D-1189-6 — Les paiements saisis de la PME ne publient pas de fait** (Q-D-55) : 1144 lit les encaissements de
  `paiement`, que la PME n'emploie pas (Q-D-53) ; un fait de paiement de `ventes` serait un topic neuf (catalogue des
  faits) et un consommateur neuf chez B. Le cabinet saisit l'encaissement au vu du reste dû. Nommé.
- **D-1189-7 — Pas de `facturation.serie.changed`** pour la série d'une PME (`factures@<dossierId>`) : ses lecteurs
  suivent la série de l'organisation ; nommé avec le contrôle de numérotation de la PME.

## Contrat (annoncé avant le code)

- `facturation.facture.emise@1` (schéma de `ventes`, `contrat/schemas/`) **+ facultatifs** : `dossierId`
  (`^[0-9a-f]{24}$`), `client` `{ nom (1 → 200), nif (string | null) }`, `lignes[]` (`ligne` ≥ 1, `articleId`
  string | null, `quantite` ≥ 1, `prixUnitaireHtMineur` ≥ 0, `tauxTvaPourDixMille` ≥ 0, `montantHtMineur` ≥ 0, `nature`
  une des sept natures | null), `tva[]` (`tauxTvaPourDixMille`, `baseHtMineur`, `montantMineur`).
- `facturation.avoir.emis@1` **+ facultatifs** : `dossierId`, `client`, `nature` sur chaque ligne (schéma seulement : la
  PME n'a pas encore d'avoir, 1188 « nommé »).
- `PUT /api/v1/facturation/pme/{dossierId}` **+** `natureDesVentes` (facultatif) ; `GET` et la réponse le rendent ;
  `400 OUVERTURE_INVALIDE` pour une autre valeur. Facture de la PME : `lignes[].nature`.
- **→ B** : (1) `paiement` écarte un `facturation.facture.emise@1` qui porte `dossierId` (aucune Créance) ; (2) recopie à
  l'octet des deux schémas amendés dans `contrat/consommes/` de la comptabilité (et de `paiement` s'il en garde une).

## Hors périmètre (nommé)

- Le fait des paiements saisis de la PME et son écriture de trésorerie (D-1189-6, Q-D-55) ; les avoirs de la PME.
- Une nature par ligne choisie par le dirigeant ; le contrôle de numérotation de la série de la PME (D-1189-7).
- La facture du distributeur avec `lignes`, `tva`, `client` (sans dossier, la comptabilité ne la propose pas).

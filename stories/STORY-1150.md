# STORY-1150 : La dépréciation des créances clients par ancienneté

Status: done — **livrée le 2026-12-02** : comptabilité **#38** (`dev` `000cea5`), catalogue **#117** (`dev` `ced1bfe`),
source du manifeste stories **#1223** (`main` `91f87ce`) ; fiche et contrat annoncés avant le code (stories **#1220**). Lot 8 de B, n° 13,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 13 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-272 · **Points :** 8 · **Dépôt :** `prospera-comptabilite-service` (dossier neuf `src/depreciations`,
servi par le module des écritures ; `app.module.ts` inchangé). **Dépend de :** STORY-1147 (périodes, `PERIODE_CLOSE`),
968 (balance âgée : lignes de tiers, échéance, tranches), 969 (lettrage : montants lettrés, référence), 1142 (plan
2.4), 1143 (origine, écritures proposées par la machine, référence de la ligne de vente), 1146 (journal de nature
`OPERATIONS_DIVERSES`), 1148 (un brouillard du mois bloque la clôture ; `CLIENT_CREDITEUR`), 1149 (bloc porté par
l'écriture, refus de correction). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1150, AC-1 →
AC-6 ; §3 règles communes ; §5 Q-4) ; `frontend-stories/FE-161.md` (attendu 3, « Routes », « Écarts » 1 → 4 et 7,
questions 2 → 4) ; le livre (« La Boîte à outils du comptable », chap. 11.3, tableau 11.3 et l'exemple des pages 118 →
119) ; `referentiels/ecritures-cloture-syscohada-revise.json` (règles `DEP-CREANCE-*`, ERR-04) ; code relu sur
`origin/dev` de la comptabilité **`4c97605`**.

---

## Pourquoi

À la clôture, le comptable déprécie les créances que leur ancienneté rend douteuses. Aujourd'hui il sort la balance
âgée, applique un barème sur un tableur (sur le TTC, comme le livre, ce qui déprécie aussi la TVA), compare avec le
491 et passe trois écritures à la main. Rien ne garde le calcul ni ne sait, client par client, ce qui est déjà déprécié.

## Ce qui existait (relu avant d'écrire)

- 968 : lignes de tiers des collectifs (`comptes-collectifs@1` : 411, 416, 419 en `CLIENT`), échéance figée à la ligne,
  balance âgée par tranches de retard (`indiceDeTranche` : non échu, puis `0-b1`, `(b1+1)-b2`… ; le jour 30 reste dans
  `0-30`). Une ligne **hors collectif ne porte pas de tiers** (`TIERS_HORS_COLLECTIF`) : 491 n'en porte pas.
- 969 : montants lettrés par ligne (`montantsLettres`, clé `<ecritureId>:<rang>`), lettrage proposé par **référence**.
- 1143 : la ligne 411 d'une vente porte la référence de la facture ; la TVA facturée est en 4431 → 4433 (table
  `imputation-des-flux@1`) ; écritures proposées par la machine (`PROPOSE_PAR_LA_MACHINE`, piste `ECRITURE_PROPOSEE`).
- 970 : les pièces ouvertes passent en à-nouveaux **ligne à ligne** (tiers, échéance, référence), sans leur TVA.
- 1149 : le calcul est un bloc de l'écriture (`regularisation`), qui ne se corrige pas (409).
- Plan 2.4 (SN) : 4162 Créances douteuses (sous 416), 4912 Créances douteuses (sous 491), 6594 Charges pour
  dépréciations sur créances, 7594 Reprises sur créances, 6511 Pertes sur créances clients.
- Rien n'existe de la dépréciation : ni barème, ni calcul, ni route (FE-161 : « aucune trace de 491, 6594, 7594 »).

## Contrat annoncé avant le code (2026-12-02)

Routes neuves (comptabilité, OpenAPI vivant) :

| Route | Droit | Réponse |
|---|---|---|
| `GET /api/v1/cabinet/depreciations/bareme` | lecture (membre du cabinet) | le barème en vigueur |
| `PUT /api/v1/cabinet/depreciations/bareme` `{ tranches: [{ retardMax, tauxPointsDeBase }] }` | `comptabilite:periode:cloturer` | 200 le barème, version + 1, `VALIDE` |
| `PUT /api/v1/dossiers/{d}/depreciations/procedures/{tiersId}` `{ tauxPointsDeBase \| null, motif, pieceId? }` | `comptabilite:ecriture:saisir` | 200 le cas par cas du client |
| `GET /api/v1/dossiers/{d}/exercices/{e}/depreciations/creances?au=` | lecture (portée du dossier) | le calcul, client par client |
| `POST …/exercices/{e}/depreciations/creances/proposition` `{ au? }` | `comptabilite:ecriture:saisir` | 201 `{ ecritures: [vue] }` (une à trois) |
| `POST …/exercices/{e}/depreciations/creances/{tiersId}/irrecouvrable` `{ motif, pieceId, tvaRegularisee?, date? }` | `comptabilite:ecriture:saisir` | 201 la vue de l'écriture |

**Barème** : `{ version, statut: PROPOSE | VALIDE, source, tranches: [{ code, retardMin, retardMax, tauxPointsDeBase }],
validePar?, valideLe? }`. Sans version écrite par le cabinet : le barème proposé de la table, `PROPOSE` (« à valider
par un expert »), version 0.

**Le calcul** (`GET …/creances`) : `{ au, devise, bareme, clients: [{ tiers: { id, code, nom }, ttc, ht, tranches: [{
code, ttc, ht, tauxPointsDeBase }], procedure?, besoin, existant, dotation, reprise, aReclasser, alertes: [] }],
totaux: { ttc, ht, besoin, existant, dotation, reprise, aReclasser }, existantNonVentile, propositionsEnCours: [{
ecritureId, nature, numeroProvisoire }] }`. `au` : par défaut la fin de l'exercice (la clôture).

**Les écritures** : au brouillard du journal de nature `OPERATIONS_DIVERSES`, `origine` **`DEPRECIATION`** (valeur
**ajoutée** à `OrigineDEcriture` et au filtre `origine` de `GET …/ecritures`), bloc **`depreciation`** sur la vue :
`{ nature: DOTATION | REPRISE | RECLASSEMENT | IRRECOUVRABLE, au, bareme: { version, statut }, clients: [{ tiersId,
ht, besoin, existant, montant }], lignes?: [{ rang, source?, ttc, ht }], motif?, tvaRegularisee? }`.

| Nature | Lignes |
|---|---|
| Dotation | D 6594 ; C 4912 — la somme des dotations par client |
| Reprise | D 4912 ; C 7594 — la somme des reprises par client |
| Reclassement | par ligne reclassée : D 4162 ; C le compte 411x d'origine — tiers, échéance, référence de la ligne |
| Irrécouvrable | D 6511 (HT, ou TTC sans régularisation de TVA) ; D 443x (TVA, si `tvaRegularisee`) ; C chaque ligne ouverte du client ; D 4912 / C 7594 (l'existant du client) |

Refus neufs : 422 `REFERENTIEL_SANS_DEPRECIATIONS`, `DEPRECIATION_SANS_OBJET`, `CREANCE_SOLDEE`, `BAREME_INVALIDE`,
`TIERS_D_UNE_AUTRE_CATEGORIE` (repris de 1149) ; 409 `DEPRECIATION_DEJA_PROPOSEE`, `DEPRECIATION_NON_CORRIGEABLE`
(`PUT …/ecritures/{id}`). Repris : `PERIODE_INVALIDE`, `PERIODE_HORS_EXERCICE`, `PERIODE_CLOSE`,
`JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT`, `TIERS_INTROUVABLE`, `PIECE_JUSTIFICATIVE_INCONNUE`, refus du plan du
dossier.

**Données** : `depreciations-des-creances@1` (SN version 1, `a-valider-par-expert`) ; collections
`baremes_de_depreciation` (par cabinet) et `procedures_de_clients` (par dossier), en ajout seul, au plan d'effacement.
Piste : `ECRITURE_PROPOSEE` (dotation, reprise, reclassement), `ECRITURE_SAISIE` (irrécouvrable),
`BAREME_DE_DEPRECIATION_REGLE`, `PROCEDURE_DE_CLIENT_DECLAREE`. **Aucun droit neuf, aucun fait.** Manifeste **0.16.0**
(les deux `GET` en `routesLectureSeule`) : recopie au catalogue et aux sources.

## Ce qui doit être vrai à la fin

| AC | Critère | Où c'est prouvé |
|---|---|---|
| AC-1 | Barème du cabinet par tranche (0/25/50/75/100 proposés, `a-valider-par-expert`) ; client en procédure au cas par cas avec motif | `depreciation.spec.ts`, `bareme.spec.ts`, socle |
| AC-2 | Base hors taxe ; cas à deux bases (TTC du livre, HT) | `depreciation.spec.ts` (cas du livre), socle |
| AC-3 | Besoin comparé à l'existant par client : dotation ou reprise de la seule différence ; cas du livre (1 382 500 / 950 000) | `depreciation.spec.ts`, socle |
| AC-4 | Créance dépréciée reclassée en 416 par une écriture proposée | `depreciation.spec.ts`, socle |
| AC-5 | Irrécouvrable : 651, TVA si déclarée, reprise ; motif et pièce exigés | `irrecouvrable.spec.ts`, socle |
| AC-6 | Rien d'office : calcul servi, écritures proposées au brouillard | socle |

## Décisions retenues par défaut (contestables)

- **D-1150-1 — La table `depreciations-des-creances@1`**, SN seul (le SMT tient la trésorerie, pas les créances ; CIMA
  et SFD : aucune, `REFERENTIEL_SANS_DEPRECIATIONS`) : racines des créances 411 et 416 (419, avances reçues, n'est pas
  un règlement) ; douteux 4162 (racine 416) ; dépréciation 4912 (racine 491) ; dotation 6594, reprise 7594 ; perte
  6511 ; TVA facturée : racine 443 ; journal `OPERATIONS_DIVERSES`. Le livre écrit 659/759 et 491 : le plan 2.4 a les
  subdivisions (ERR-04 : reprise en 491, pas 492). HAO (839/849) : non outillé, nommé.
- **D-1150-2 — Le barème est celui du cabinet** (FE-161, question 2) : versions en ajout seul par organisation. Sans
  version écrite : le barème proposé de la table (0 % jusqu'à 30 jours, 25 % de 31 à 90, 50 % de 91 à 180, 75 % de 181
  à 365, 100 % au-delà), statut `PROPOSE`, « à valider par un expert » (le livre donne 10 à 25 % de 31 à 90 jours ;
  l'épic retient 25 %). L'associé (`comptabilite:periode:cloturer`) l'écrit ou le confirme : la version écrite est
  `VALIDE` par lui. On propose les écritures avant validation (question 2). Taux en points de base (0 → 10 000), bornes
  croissantes, taux non décroissants, 2 → 7 tranches, la dernière sans borne (`BAREME_INVALIDE`).
- **D-1150-3 — L'ancienneté** est le retard depuis l'échéance de la ligne à la date d'arrêté, rangé comme la balance
  âgée de 968 ; une ligne non échue ne se déprécie pas.
- **D-1150-4 — La base hors taxe** (AC-2, écart 2 de FE-161) : la part HT d'une ligne est lue sur l'écriture qui la
  porte — TVA facturée = ses lignes 443, au prorata du TTC de ses lignes de créance, compte par compte, arrondie au
  franc (la demie vers le haut) ; HT = TTC − TVA (somme exacte). Juste avec des taux mêlés, contrairement à « ÷ 1,18 ».
  Une ligne sans TVA lue (à-nouveau de 970, saisie sans 443) : HT = TTC, alerte `TVA_NON_LUE` sur le client. Le
  reclassement et l'irrécouvrable gardent la part HT de chaque ligne dans leur bloc (`lignes`).
- **D-1150-5 — Les crédits non lettrés d'un client** (règlements, avoirs) s'imputent d'abord sur ses débits de même
  référence, puis sur l'échéance la plus ancienne (règle d'usage de l'imputation des paiements : la dette échue, puis la
  plus ancienne ; à valider par un expert). Un client créditeur net n'a aucun besoin (1148 : `CLIENT_CREDITEUR`).
- **D-1150-6 — Le besoin** : par client, la somme sur ses tranches de HT × taux, arrondie au franc (la demie vers le
  haut) ; un client en procédure : HT total × son taux, avec motif (pièce facultative, vérifiée). La procédure est tenue
  par dossier (versions en ajout seul ; `null` la lève, avec un motif).
- **D-1150-7 — L'existant par client** : les écritures de dépréciation **validées** du dossier, datées au plus tard à la
  date d'arrêté (dotation +, reprise −, reprise de l'irrécouvrable −) — 491 ne porte pas de tiers. Le reste du solde de
  491 (saisi à la main, à-nouveau d'avant Prospera) est servi en `existantNonVentile`, jamais touché par la proposition ;
  le ventiler par client est nommé pour plus tard.
- **D-1150-8 — Trois écritures proposées par la machine** (AC-6, « Passer les 3 écritures ») : dotation, reprise,
  reclassement, chacune si elle n'est pas nulle, au brouillard OD, datées de `au` (fin de l'exercice par défaut),
  `provenance: PROPOSE_PAR_LA_MACHINE`, piste `ECRITURE_PROPOSEE` (origine `REGLE`, capacité
  `comptabilite/depreciations-des-creances@1`). Pièce interne `DEPRECIATION-<id>` (la note de calcul). Une proposition
  encore au brouillard ⇒ 409 `DEPRECIATION_DEJA_PROPOSEE` (l'abandonner d'abord) ; rien à proposer ⇒ 422
  `DEPRECIATION_SANS_OBJET`.
- **D-1150-9 — Le reclassement** (AC-4) : chaque ligne 411x d'un client, dans une tranche à taux non nul (ou de tout
  client en procédure à taux non nul), pour son reste TTC ; la ligne 4162 garde l'échéance, le tiers et la référence
  (celle de la ligne d'origine, sinon le numéro de sa pièce) : le lettrage par référence de 969 propose de solder la
  ligne d'origine avec le crédit, et le calcul les impute ensemble d'ici là (D-1150-5).
- **D-1150-10 — L'irrécouvrable** (AC-5) : tout l'encours ouvert du client, motif et pièce exigés (pièce vérifiée chez
  document-service). La TVA facturée n'est régularisée que si le comptable le déclare (`tvaRegularisee`), compte par
  compte d'origine : les conditions du paquet fiscal ne sont pas écrites (écart 7 de FE-161, à D) ; jamais d'office.
  La reprise de l'existant du client est dans la même écriture. Saisie humaine : `CHOISI_PAR_L_UTILISATEUR`,
  `ECRITURE_SAISIE`.
- **D-1150-11 — Une écriture de dépréciation ne se corrige pas** (409 `DEPRECIATION_NON_CORRIGEABLE`), comme 1149 : le
  bloc et les lignes restent d'accord ; on l'abandonne et on repropose.
- **D-1150-12 — Aucun droit neuf** : lire (portée), proposer, procédure, irrécouvrable (`ecriture:saisir`), barème
  (`periode:cloturer`, l'associé), valider (`ecriture:valider`). Écart 4 de FE-161 servi sans droit neuf.
- **D-1150-13 — Les montants** sont en francs entiers, l'unité de tenue de la comptabilité (l'unité mineure du XOF) ;
  l'exposant de balance-service (× 100) ne s'applique pas : rien n'y est lu. Les taux sont en points de base.

## Réponse aux « Écarts » de FE-161 (part de 1150)

- Écart 1 (backend non commencé ; comptes à confirmer) : servi ; 4162, 4912, 6594, 7594, 6511 à la table, confirmés au
  plan 2.4.
- Écart 2 (hors taxe) : D-1150-4 — la part HT est lue sur l'écriture de la facture, taux mêlés compris.
- Écart 3 (barème : cabinet ou dossier ; qui valide) : le cabinet ; l'associé valide (D-1150-2).
- Écart 4 (droits) : aucun droit neuf (D-1150-12).
- Écart 7 (TVA d'une créance perdue) : déclarée par le comptable ; les conditions restent à D (paquet fiscal).
- Routes « à confirmer » : `GET …/depreciations/creances`, `POST …/proposition`, `POST …/{client}/irrecouvrable` telles
  quelles ; le barème est sous `/cabinet/depreciations/bareme` (pas sous le dossier).

## Livraison (2026-12-02)

- **comptabilité #38** : `dev` **`000cea5`** (avec `ab43d0f`, `c80e645`), `headRefOid` `c9f3d4a`, arbres identiques ;
  `dev` n'avait pas bougé depuis `4c97605`. **catalogue #117** : `dev` `ced1bfe` (`comptabilite` 0.16.0 seul ;
  `financement` 0.11.0 de C non recopié). **stories #1223** : source du manifeste 0.16.0 (`main` `91f87ce`).
- Dossier `src/depreciations`, servi par le module des écritures (`app.module.ts` inchangé) : la table
  `depreciations-des-creances@1` et le calcul pur (`depreciation.ts`), les deux collections (`depreciation.schema.ts`),
  le service (lectures, proposition, créance perdue), trois contrôleurs (barème du cabinet, procédures, créances).

### Preuves

- Node 24 (image `verification`, depuis `origin/MNV-1150` `c9f3d4a`) : **105/105 suites, 1 612 tests** (3 ignorés).
- `docker compose up` sain ; socle sur pile `grp-b` neuve : **`depreciations` 5/5** (neuve, au premier passage : barème
  proposé puis réglé, calcul au 30/06, proposition, refus, validation, calcul au 31/12 avec la différence, procédure,
  créance perdue), `ecritures` 19/19, `instance` 12/12 (plan d'effacement), `regularisations` 7/7.
- Mutation : **59/59** sur la logique neuve (barème, base hors taxe, imputation, calcul, écritures, lignes lues) : 52/58
  au premier passage, six survivants tués par six cas ajoutés (bornes égales, non échu sous un barème dont la première
  tranche a un taux, TVA corrigée dans la pièce, TTC nul, procédure sur le hors taxe, référence de la ligne), un mutant
  réécrit pour compiler ; un écarté (« ligne sans tiers admise » : la garde est aussi celle du typage).
- Cas du livre (chap. 11.3) : base TTC 1 382 500, dotation 1 042 500, reprise 610 000 ; base HT (TVA à 18 % lue)
  1 171 611, dotation 883 475, reprise 661 864.
- Catalogue : `manifeste` 97/97 ; garde contre `origin/main` : rouge sur `financement` seul (attendu). Lint, `tsc` 0.
- **Verrou Docker** 03:08 → 03:18 (une fenêtre), rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- Les deux lectures exigent `comptabilite:dossier:consulter` (comme 1149), le barème du cabinet compris.
- Le barème et la procédure ne s'écrivent pas à la piste (elle est tenue par exercice) : leurs versions en ajout seul
  portent l'auteur, la date et le motif (comme les réglages de 1148). Pas d'actes `BAREME_DE_DEPRECIATION_REGLE` ni
  `PROCEDURE_DE_CLIENT_DECLAREE`.
- `DEVISE_A_PRECISER` (409, de 966) peut répondre aux trois routes de l'exercice.
- Un client soldé, sans existant ni crédit, n'est pas dans la liste.
- Le bloc `lignes` porte les lignes 4162 du reclassement et les lignes créditées de la créance perdue.


HAO (839/849) ; ventilation de l'existant non ventilé ; part HT d'un à-nouveau (970 ne la reporte pas) ; barème par
dossier ; l'écran (FE-161, A) ; provisions (1151) ; travaux d'inventaire (1152).

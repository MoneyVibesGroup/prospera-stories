# STORY-1152 : Les travaux d'inventaire, dans l'ordre, avant la centralisation

Status: done — **livrée le 2026-12-02** : comptabilité **#41** (`dev` `dc8c6e9`), catalogue **#119** (`dev` `4ac99ca`),
source du manifeste stories **#1234** (`main` `2a5ed2c`) ; fiche et contrat annoncés avant le code (stories **#1231**). Lot 8 de B, n° 15,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 15 ; identifiant réservé le 26/11, D-L8B-1. Clôt EPIC-272.

**Épic :** EPIC-272 · **Points :** 5 · **Dépôt :** `prospera-comptabilite-service` (dossier neuf
`src/travaux-inventaire`, servi par le module des écritures ; `app.module.ts` inchangé) ; `platform-catalog-service`
(recopie du manifeste `comptabilite`). **Dépend de :** 1146 (dotations et cessions, `origine: FLUX`), 1149
(régularisations), 1150 (dépréciations), 1151 (revue des provisions, `REVUE_DES_PROVISIONS_MANQUANTE`), 1147 et 970
(mois clos, clôture de l'exercice). **Complète :** STORY-970. **Sources :** `epics-comptabilite-complements-2026-11-26.md`
(STORY-1152, AC-1 → AC-4) ; `frontend-stories/FE-161.md` (attendu 1 et 2, « Routes », « Écarts » 4, 5, 6, 8 ; question
5) ; plan `syscohada-revise@2.4` (603, 73, 89, 891, 895, 441 du plan publié) ; `balance-service` (liquidation
`GET …/fiscal/liquidation` : `impotDu` = max(IS ; MFP), `baseRetenue`) ; code relu sur `origin/dev` de la comptabilité
**`e366476`**.

---

## Pourquoi

À la fin de l'exercice, le comptable enchaîne des travaux qui se tiennent : les régularisations, les amortissements,
le stock final, les créances douteuses, les risques, puis l'impôt, calculé sur le résultat qu'ils ont arrêté. Chacun
existe déjà (1146, 1149, 1150, 1151) ; rien ne dit lesquels sont faits, ni n'empêche de centraliser l'exercice quand
l'un manque. Et l'impôt de l'exercice n'a aucune écriture : il se passerait à la main, au risque d'un taux appliqué au
résultat au lieu du montant liquidé.

## Ce qui existait (relu avant d'écrire)

- Les écritures des travaux, proposées par la machine et marquées : `REGULARISATION` (1149 ; la contrepassation de N-1
  porte `contrePasse`), `FLUX` avec le fait `DOTATIONS_D_INVENTAIRE` et `CESSION_*` (1146), `DEPRECIATION` (1150),
  `PROVISION` (1151). La revue des provisions de l'exercice (`revues_des_provisions`, piste `PROVISIONS_REVUES`) et sa
  garde à la clôture (`GardeDesProvisions`, D-1151-8).
- La clôture de l'exercice (970) refuse tôt ce qui manque : `PERIODES_NON_CLOSES` (1147),
  `REVUE_DES_PROVISIONS_MANQUANTE` (1151). La centralisation n'est pas un geste à part : elle est figée par la clôture
  (`POST …/cloture`) ; `GET …/centralisation` n'est qu'une lecture.
- `comptes-de-cloture@1` (970) : les racines de gestion (SN : 6, 7, 8). Plan 2.4 (SN) : 603 et 73 (variations des
  stocks), 89 « Impôts sur le résultat », 891 « Impôts sur les bénéfices de l'exercice », 895 « Impôt minimum
  forfaitaire (I.M.F.) », 441 « État, impôt sur les bénéfices ».
- Rien des travaux d'inventaire : aucune route, aucune collection (FE-161 : « travaux : n'existe pas »). Aucune écriture
  d'impôt ; l'inventaire de clôture de STORY-534 (stock final) vit dans `balance-service` et n'écrit rien ici ; la
  liquidation de l'impôt (STORY-092) est une lecture de `balance-service`, calculée sur la dernière balance publiée.

## Contrat annoncé avant le code (2026-12-02)

Routes neuves (comptabilité, OpenAPI vivant), sous `/api/v1/dossiers/{d}/exercices/{e}` :

| Route | Droit | Réponse |
|---|---|---|
| `GET …/travaux-inventaire` | `comptabilite:dossier:consulter` | les huit étapes dans l'ordre, leur statut, leurs écritures, les deux résultats |
| `PUT …/travaux-inventaire/{etape}` `{ statut, motif?, aucuneOperation?, ecritures? }` | `comptabilite:ecriture:saisir` | 200 l'étape (version + 1 ; rejouée à l'identique : la même, rien d'écrit) |
| `POST …/travaux-inventaire/impot` `{ impotDu, base, reference }` | `comptabilite:ecriture:saisir` | 201 `{ ecriture }` : l'écriture d'impôt au brouillard |

**Les étapes**, dans l'ordre (AC-1) : `REGULARISATIONS`, `AMORTISSEMENTS`, `STOCKS`, `DEPRECIATIONS`, `PROVISIONS`,
`RESULTAT_AVANT_IMPOT`, `IMPOT`, `RESULTAT_NET`. **Statuts** (AC-2) : `A_FAIRE`, `FAIT`, `SANS_OBJET`.

**La vue** (`GET`) : `{ exerciceId, au, devise, complet, manquantes: [etape], resultatAvantImpot, resultatNet, etapes:
[{ rang, etape, statut, calculee, raison?, montant?, declaration?: { version, statut, motif?, aucuneOperation,
ecritures, declareePar, declareeLe }, ecritures: [{ ecritureId, numero, dateEcriture, libelle, origine?, total, lien:
ORIGINE | COMPTE | DECLAREE }] }], propositionDImpot?: { ecritureId, numeroProvisoire } }`.

**Le corps d'une déclaration** (`PUT`) : `statut: FAIT | SANS_OBJET | A_FAIRE` ; `motif` (1 → 500) exigé pour
`SANS_OBJET`, pour `A_FAIRE` (une étape qu'on rouvre) et avec `aucuneOperation: true` ; `ecritures` : des identifiants
d'écritures validées de l'exercice que le comptable rattache à l'étape (une écriture saisie à la main, la variation des
stocks d'une autre forme). Une étape `FAIT` exige au moins une écriture liée ou `aucuneOperation: true` (AC-2).

**L'impôt** (AC-4) : `impotDu` (francs entiers, > 0 : le montant liquidé, lu par l'écran sur
`GET {BALANCE}/dossiers/{d}/fiscal/liquidation`), `base: IS | MFP` (la `baseRetenue` de la liquidation), `reference`
(1 → 200 : d'où vient le montant). L'écriture : D 891 (base IS) ou 895 (base MFP) / C 441, du montant liquidé, datée
de la fin de l'exercice, au brouillard du journal `OPERATIONS_DIVERSES`, `origine` **`IMPOT`** (valeur **ajoutée** à
`OrigineDEcriture` et au filtre `origine` de `GET …/ecritures`), bloc **`impot`** sur la vue : `{ base, montant,
reference, resultatAvantImpot }`. Aucun taux n'est appliqué ici.

Refus neufs : 422 `REFERENTIEL_SANS_TRAVAUX`, `ETAPE_INCONNUE` (404), `ETAPE_CALCULEE` (409 : les deux résultats ne se
déclarent pas), `PREUVE_DE_L_ETAPE_ABSENTE` (422 : `FAIT` sans écriture liée ni `aucuneOperation`),
`ECRITURE_NON_LIABLE` (422, `details.ecritures` : inconnue, d'un autre exercice ou au brouillard),
`RESULTAT_AVANT_IMPOT_NON_ARRETE` (409, `details.etapes` : l'impôt attend les cinq premières étapes),
`IMPOT_DEJA_PROPOSE`, `IMPOT_DEJA_PASSE`, `IMPOT_NON_CORRIGEABLE` (409, ce dernier sur `PUT …/ecritures/{id}`) ;
**clôture de l'exercice (970)** : 409 **`TRAVAUX_INVENTAIRE_INCOMPLETS`** (`details.etapes`, dans l'ordre) (AC-3).
Repris : `PERIODE_CLOSE`, `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT`, `DEVISE_A_PRECISER`, refus du plan du dossier,
`EXERCICE_CLOS`.

**Données** : `travaux-d-inventaire@1` (SN version 1, `a-valider-par-expert`) ; collection `travaux_d_inventaire`
(par exercice, une version par déclaration, en ajout seul), au plan d'effacement. Piste de l'exercice :
`TRAVAIL_D_INVENTAIRE_DECLARE` (la déclaration), `ECRITURE_PROPOSEE` (l'écriture d'impôt). **Aucun droit neuf, aucun
fait.** Manifeste **0.18.0** (le `GET` en `routesLectureSeule` ; la mineure suivante si 1173 de D fusionne avant) :
recopie au catalogue et aux sources.

## Ce qui doit être vrai à la fin

| AC | Critère | Où c'est prouvé |
|---|---|---|
| AC-1 | Les huit étapes, dans l'ordre | `travaux-inventaire.spec.ts`, socle |
| AC-2 | Statut `A_FAIRE`, `FAIT`, `SANS_OBJET` motivé ; lien vers les écritures ; `FAIT` exige une écriture validée ou « aucune opération » | `travaux-inventaire.spec.ts`, socle |
| AC-3 | La clôture (centralisation de 970) refuse `TRAVAUX_INVENTAIRE_INCOMPLETS`, étapes nommées | `travaux-inventaire.spec.ts`, socle `travaux-inventaire` et `cloture` |
| AC-4 | L'écriture d'impôt (891, ou 895 si c'est le minimum forfaitaire) reprend le montant liquidé, jamais un taux | `travaux-inventaire.spec.ts`, socle |

## Décisions retenues par défaut (contestables)

- **D-1152-1 — La table `travaux-d-inventaire@1`**, SN seul (le SMT tient la trésorerie ; CIMA et SFD : aucune,
  `REFERENTIEL_SANS_TRAVAUX`, et leur clôture n'exige rien) : l'ordre des huit étapes, ce qui lie une écriture à chacune
  (l'origine, le fait source, les racines de comptes), les racines de l'impôt sur le résultat (89), l'imputation de
  l'impôt (IS : 891, MFP : 895, contrepartie 441, journal `OPERATIONS_DIVERSES`). Valeurs proposées, **à valider par un
  expert**.
- **D-1152-2 — Ce qui lie une écriture à une étape** : validée, de l'exercice, ni contre-passation ni contre-passée par
  une contre-passation validée. Par l'origine : `REGULARISATION` → régularisations ; `FLUX` au fait
  `DOTATIONS_D_INVENTAIRE` ou `CESSION_*` → amortissements ; `DEPRECIATION` → dépréciations ; `PROVISION` → provisions ;
  `IMPOT` → impôt. Par le compte : une écriture qui mouvemente 603 ou 73 → stocks (l'inventaire de 534 n'écrit rien
  ici) ; 891 ou 895 → impôt (une écriture d'impôt saisie à la main). Par la déclaration : les écritures que le
  comptable rattache (`ecritures`). La vue dit d'où vient chaque lien.
- **D-1152-3 — Le statut est déclaré, la preuve est vérifiée** (AC-2) : rien n'est `FAIT` tout seul — une
  régularisation de mars ne dit pas que celles de décembre sont faites. Le comptable déclare l'étape ; `FAIT` est refusé
  sans écriture liée ni `aucuneOperation` (motif exigé) ; `SANS_OBJET` et la réouverture (`A_FAIRE`) exigent un motif.
  Une version par déclaration, en ajout seul, à la piste.
- **D-1152-4 — La preuve est relue à chaque lecture** : une étape déclarée `FAIT` redevient `A_FAIRE` (avec sa
  `raison`) quand sa preuve tombe — `ECRITURES_CONTREPASSEES` (toutes ses écritures liées sont contre-passées),
  `REVUE_DES_PROVISIONS_A_REFAIRE` (un risque ouvert à la fin de l'exercice n'est pas revu à sa dernière version, la
  règle de D-1151-8), `RESULTAT_CHANGE_DEPUIS_L_IMPOT` (le résultat avant impôt n'est plus celui sur lequel l'impôt a été
  proposé).
- **D-1152-5 — Les deux résultats sont calculés, pas déclarés** : `RESULTAT_AVANT_IMPOT` est `FAIT` quand les cinq
  premières étapes le sont (ou sont sans objet), `RESULTAT_NET` quand l'impôt l'est aussi ; leurs montants sont lus sur
  les écritures validées de l'exercice (Σ crédit − débit des comptes de gestion de `comptes-de-cloture@1`, hors racine
  de l'impôt pour le premier). Un `PUT` sur eux : 409 `ETAPE_CALCULEE`.
- **D-1152-6 — L'ordre est libre, sauf pour l'impôt** (FE-161 question 5) : les cinq premières étapes se font dans
  n'importe quel ordre ; l'impôt se calcule sur le résultat arrêté, donc proposer l'écriture d'impôt ou déclarer l'étape
  `IMPOT` exige les cinq premières (409 `RESULTAT_AVANT_IMPOT_NON_ARRETE`, étapes nommées).
- **D-1152-7 — L'impôt reprend le montant liquidé, jamais un taux** (AC-4) : la comptabilité ne lit pas
  `balance-service` (aucune dépendance de service à service de plus) ; l'écran lit la liquidation et la transmet
  (`impotDu`, `base`, `reference`). La comptabilité n'applique aucun taux : elle passe le montant reçu, le compte de la
  base retenue (IS → 891, MFP → 895 : tout le minimum dû, pas d'éclatement IS / complément), contre 441, et garde
  le résultat avant impôt du moment (D-1152-4). Une écriture d'impôt ne se corrige pas (`IMPOT_NON_CORRIGEABLE`) : on
  l'abandonne, ou on la contre-passe, et on repropose. Une proposition au brouillard ⇒ `IMPOT_DEJA_PROPOSE` ; une
  écriture d'impôt liée et non contre-passée ⇒ `IMPOT_DEJA_PASSE`.
- **D-1152-8 — La centralisation refuse tant qu'une étape manque** (AC-3) : `POST …/cloture` (970), qui fige la
  centralisation, refuse 409 `TRAVAUX_INVENTAIRE_INCOMPLETS` avec les étapes `A_FAIRE` dans l'ordre, après
  `PERIODES_NON_CLOSES` et `REVUE_DES_PROVISIONS_MANQUANTE` (gardées telles quelles). Refus tôt, hors transaction, comme
  `exigerToutesCloses`. `GET …/centralisation` reste une lecture. SN seul.
- **D-1152-9 — Aucun droit neuf** (écart 4 de FE-161) : lire, `comptabilite:dossier:consulter` ; déclarer, proposer
  l'impôt, `comptabilite:ecriture:saisir` ; valider l'écriture d'impôt, `comptabilite:ecriture:valider` ; centraliser,
  `comptabilite:exercice:cloturer` (inchangé).
- **D-1152-10 — Une déclaration ne porte pas de date** : elle n'est pas une écriture ; elle se fait mois clos (les
  travaux se déclarent souvent après la clôture de décembre). La chaîne de piste scellée par la clôture la refuse
  (`EXERCICE_CLOS`), comme tout acte.

## Réponse aux « Écarts » de FE-161 (part de 1152)

- Écart 4 (droits) : aucun droit neuf (D-1152-9).
- Écart 5 (état du stock final et de l'impôt) : le stock est `FAIT` sur une écriture qui mouvemente 603 ou 73, ou sur
  une écriture rattachée, ou « aucune opération » ; l'impôt sur l'écriture proposée depuis la liquidation (D-1152-2, 7).
  L'état de l'écran de l'inventaire (FE-084, `balance-service`) n'est pas relu : nommé pour plus tard.
- Écart 6 (impôt) : `POST …/travaux-inventaire/impot` reprend le montant liquidé (D-1152-7).
- Écart 8 (centralisation) : l'écran de 970 reste le sien ; le bouton lit `complet` et `manquantes` du `GET`, et la
  clôture refuse avec les étapes nommées (D-1152-8).
- Routes « à confirmer » : `GET …/travaux-inventaire` sous l'exercice ; `TRAVAUX_INVENTAIRE_INCOMPLETS` sur `POST
  …/cloture`.

## Livraison (2026-12-02)

- **comptabilité #41** : `dev` **`dc8c6e9`** (avec `7873f74`), `headRefOid` `133b5e8`, arbres identiques ; rebasée sur
  `f3db4eb` (STORY-1173 de D, #40, fusionnée avant) : manifeste **0.19.0** (0.18.0 est celui de 1173 ; la branche
  poussée d'abord, `MNV-1152`, a été remplacée par `MNV-1152-b`, sans push forcé). **catalogue #119** : `dev` `4ac99ca`
  (`comptabilite` 0.19.0, qui porte aussi le droit et les quatre lectures de 1173 : demande (2) de D servie ;
  `financement` de C non recopié). **stories #1234** : source du manifeste 0.19.0 (`main` `2a5ed2c`).
- Dossier `src/travaux-inventaire` : la table et les règles pures (`travaux.ts`), la collection (`travaux.schema.ts`),
  `GardeDesTravaux` (l'état relu, servi au module de la clôture et au service), le service, le contrôleur, les corps.
  `GardeDesProvisions.nonRevus` (la règle de D-1151-8 en lecture ; `exigerLaRevue` inchangé). `origine` += `IMPOT`,
  bloc `impot` sur l'écriture ; `IMPOT_NON_CORRIGEABLE` dans `BrouillardService.corriger`.

### Preuves

- Node 24 (image `verification`, depuis `origin/MNV-1152-b` `133b5e8`) : **114/114 suites, 1 744 tests** (3 ignorés).
- `docker compose up` sain ; socle sur pile `grp-b` neuve : **`travaux-inventaire` 4/4** (neuve : les huit étapes et
  leurs refus ; stock lié par ses comptes, avance rattachée à la main, sans objet, aucune opération, provisions par la
  revue ; résultat avant impôt 4 300 000 ; impôt 1 290 000 en 891 / 441, une seule à la fois, non corrigeable ;
  résultat net 3 010 000 ; la preuve qui tombe : autre résultat, impôt contre-passé puis reproposé en 895, revue à
  refaire), **`cloture` 31/31** (les travaux déclarés avant de centraliser, et le refus `TRAVAUX_INVENTAIRE_INCOMPLETS`),
  `provisions` 6/6, `ecritures` 19/19, `instance` 12/12 (plan d'effacement, première passe).
- Première passe (`c50913b`) : `travaux-inventaire` 1/4 — une déclaration ne lisait pas les écritures qu'elle
  rattachait (`ECRITURE_NON_LIABLE` à tort ; voir « Pièges » du journal) ; corrigé (`0abc6f3`), 4/4 ensuite. `cloture`
  30/31 : la course D-970-10 (dix lettrages), rouge connue sous la charge (la mutation tournait) ; 31/31 seule.
- Mutation : **49/49** sur la logique neuve (table, liens, résultats, statut, état, garde, déclaration, impôt, corps),
  un à la fois ; quatre survivants au premier tour, tués par quatre cas de plus.
- Unitaires Node 25 : `travaux.spec` 21, `travaux.dto.spec` 2 ; lint des fichiers touchés, `tsc` 0. Catalogue :
  `manifeste` 99/99 ; garde contre `origin/main` : rouge sur `financement` seul (attendu).
- **Verrou Docker** 05:30 → 05:42 et 05:48 → 05:58, rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- Manifeste **0.19.0** (1173 a fusionné avant, en 0.18.0).
- Les refus de l'impôt sur un mois clos et sur un compte absent du plan sont ceux de la saisie : 422 `PERIODE_CLOSE`,
  `COMPTE_INCONNU`, `COMPTE_SANS_RACINE`, `COMPTE_DESACTIVE` ; `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT` est un 409.
- Un `PUT` qui déclare `PROVISIONS` faite sans revue à jour : 409 `REVUE_DES_PROVISIONS_MANQUANTE` (la garde de 1151).
- `ECRITURE_NON_LIABLE` refuse aussi une écriture contre-passée ou une contre-passation.

## Nommé pour plus tard

L'écriture de variation des stocks proposée depuis l'inventaire de clôture de 534 (`balance-service`) ; la relecture
directe de la liquidation par la comptabilité (service à service) ; l'éclatement IS / complément de minimum en 891 et
895 si un expert le demande ; l'écran (FE-161, A).

# STORY-1159 : La revue analytique d'une balance contre N-1

Status: done — **livrée le 2026-12-02** : balance **#186** (`dev` `6028cdd`) ; fiche et contrat annoncés avant le code
(stories **#1244**). Lot 8 de B, n° 17,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 17 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-274 · **Points :** 5 · **Dépôt :** `balance-service` (dossier neuf `src/modules/revision`, module
`RevisionModule` ; `app.module.ts` touché : fichier commun, D-L8-1). **Dépend de :** 1117 (la balance de référence d'une
date). **Lit :** la liquidation (le chiffre d'affaires du référentiel du dossier, `etablirChiffreAffairesSource`).
**Ouvre** la série 1159 → 1162 (le dossier de révision, FE-164). **Sources :** `epics-comptabilite-complements-2026-11-26.md`
(STORY-1159, AC-1 → AC-4) ; `frontend-stories/FE-164.md` (attendu 1, « Routes », « Écarts » 1 et 2, questions 1 et 3) ;
le générateur de la maquette `prototypes/exemples/generer-compta-fe164.py` (règle du double seuil et ses cas limites) ;
code relu sur `origin/dev` de balance **`95ce641`**.

---

## Pourquoi

Le réviseur compare la balance de l'exercice à celle de l'an dernier, compte par compte, pour trouver ce qui a bougé
plus que d'habitude et dire pourquoi. Il le fait dans un tableur : rien ne garde les seuils retenus, ni les explications,
ni la balance sur laquelle la revue a porté. La revue analytique est la première pièce du dossier de révision (FE-164,
partie « Ce qui a bougé ») et la preuve que 1161 liera au programme de travail.

## Ce qui existait (relu avant d'écrire)

- `GET …/balances/reference?au=` (1117) : la balance complète qui couvre une date — la dernière VALIDÉE, à défaut le
  dernier BROUILLON — **sans ses lignes** (écart 2 de FE-164). `BalanceRepository.trouverReference` la sert.
- Une balance porte ses lignes (`soldeDebiteur`, `soldeCrediteur` en unités mineures, × 100), sa `version` et son
  `checksum` (SHA-256 du contenu scellé).
- Le chiffre d'affaires d'une balance se lit au référentiel du dossier (`etablirChiffreAffairesSource`, partagé par la
  liquidation et la TPU : le poste `XB` en SN, `CR1 + CR2` en SMT ; refus nommé si le référentiel ne le désigne pas).
- `:exercice` d'une route de balance-service est l'année civile (`resoudreExercice`, `exercices/:exercice/ouvrir`).
- Aucun droit de tenant : `TENANT_ADMIN` (l'administrateur du cabinet, l'associé) et `TENANT_USER` (le collaborateur).
- Aucune revue analytique, aucune collection de révision : **rien n'était livré**.

## Contrat annoncé avant le code (2026-12-02)

Routes neuves de `balance-service` (gate `balance`, rôles `TENANT_ADMIN` | `TENANT_USER`, portée du dossier) :

- `GET /api/v1/dossiers/{d}/exercices/{e}/revue-analytique` — n'écrit rien. Réponse :
  `{ dossierId, exercice, statut: EN_COURS | TERMINEE, version, balanceN, balanceN1, seuils, comptes[], compteurs,
  aExpliquer[], terminee?, precedente? }` ; `balanceN` / `balanceN1` : `{ id, version, etat, checksum, source }` ;
  `seuils` : `{ pourcentage, partDuChiffreDAffaires (null si montant fixé), montant, chiffreDAffaires (null si montant
  fixé), origine: PROPOSE | CABINET | DOSSIER, aValiderParExpert }` ; chaque compte :
  `{ compte, libelle, soldeN, soldeN1, variation, variationPourcentage (null si N-1 nul), nature: VARIATION | NOUVEAU |
  DISPARU, signale, explication? { texte, par, le } }` (soldes signés, débiteur positif, unités mineures) ;
  `compteurs` : `{ comptes, signales, expliques, aExpliquer }` ; `terminee` : `{ le, par, empreinte }` ; `precedente`
  (une revue figée sur d'autres balances) : `{ version, le, empreinte, balanceN, balanceN1 }`.
- `PUT …/revue-analytique/explications/{compte}` `{ texte }` (1 à 1 000 caractères) → la revue.
- `POST …/revue-analytique/terminer` → la revue figée (201).
- `PUT …/revue-analytique/seuils` `{ pourcentage, partDuChiffreDAffaires? | montant? }` et `DELETE …/revue-analytique/seuils`
  (retour aux seuils du cabinet) : **`TENANT_ADMIN` seul** → la revue.
- `GET /api/v1/revue-analytique/seuils` (le cabinet) et `PUT /api/v1/revue-analytique/seuils`
  `{ pourcentage, partDuChiffreDAffaires }` (**`TENANT_ADMIN` seul**) → `{ pourcentage, partDuChiffreDAffaires, origine:
  PROPOSE | CABINET, aValiderParExpert, modifiesLe? }`.

Refus neufs : 404 `BALANCE_INTROUVABLE` (aucune balance de l'exercice N), `COMPTE_HORS_REVUE` ; 409
`BALANCE_N_NON_VALIDEE`, `BALANCE_N1_INTROUVABLE`, `SEUIL_DE_SIGNIFICATION_INDETERMINE`, `REVUE_TERMINEE` ; 422
`EXPLICATIONS_MANQUANTES` (`details.comptes`) ; 400 `EXERCICE_INDETERMINE` (année invalide), corps invalide.
Collections neuves : `revues_analytiques` (une par dossier et exercice : seuils du dossier, explications en ajout seul,
versions figées) et `seuils_revue_analytique` (une par cabinet), au plan d'effacement et au plan d'export (34 objets).
Aucun droit, aucun fait, aucune migration ; **manifeste `balance` inchangé** (D-1159-13). **A** : FE-164 (attendu 1), types
à générer. **D** : rien (écart 8 de FE-164, les droits nommés, reste à D).

## Ce qui doit être vrai à la fin

- AC-1 : pour la balance validée de N et la balance de référence de N-1, par compte : soldes N et N-1, variation en
  valeur et en pourcentage.
- AC-2 : double seuil proposé (15 %, 0,5 % du chiffre d'affaires), réglé par le cabinet, modifiable par dossier ; un
  compte n'est signalé que s'il dépasse les deux — cas limites du générateur FE-164 rejoués.
- AC-3 : compte nouveau (N-1 nul) ou disparu (N nul) signalé au-delà du seuil en montant.
- AC-4 : `TERMINEE` exige une explication par compte signalé ; la revue se fige avec les balances (version, empreinte).
- Preuves : unitaires, e2e (contrat OpenAPI observé), lint, build, mutation sur les règles ; Node 24 (étage
  `verification`) ; `compose up` sain (module Nest neuf).

## Décisions retenues par défaut (contestables)

- **D-1159-1 — un module `revision`** dans `balance-service` (épic : la révision vit à côté de la balance) ; 1160 → 1162 y
  entreront. Il lit `BalanceRepository` et `ContexteFiscalService` ; aucun cycle.
- **D-1159-2 — l'exercice est l'année civile** (comme `exercices/:exercice/ouvrir`) ; N-1 est l'année d'avant. Un
  exercice décalé : nommé pour plus tard.
- **D-1159-3 — les deux balances** : N est la balance de référence au 31/12/N (1117), **VALIDÉE exigée** (409
  `BALANCE_N_NON_VALIDEE` sur un brouillon ; 404 sans balance). N-1 est la référence au 31/12/N-1, validée ou, à défaut,
  brouillon (son `etat` est servi) ; absente ⇒ 409 `BALANCE_N1_INTROUVABLE` (premier exercice : pas de revue contre N-1).
- **D-1159-4 — le solde comparé** : `soldeDebiteur − soldeCrediteur` (débiteur positif), compte par compte au numéro
  exact de la balance (aucun regroupement par racine : une balance qui change de détail montre un compte disparu et un
  nouveau, ce que le réviseur doit voir). Libellé de N, à défaut de N-1.
- **D-1159-5 — la règle du double seuil**, celle du générateur FE-164 : `|variation| ≤ seuil en montant` ⇒ non signalé ;
  sinon N-1 nul (`NOUVEAU`) ou N nul (`DISPARU`) ⇒ signalé ; sinon signalé si `|variation| × 100 > pourcentage × |N-1|`.
  Bornes strictes : exactement au seuil en montant, ou exactement au pourcentage, n'est pas signalé.
- **D-1159-6 — les seuils sont une donnée réglable, à valider par un expert** : 15 % et 0,5 % du chiffre d'affaires sont
  les valeurs **proposées** par l'épic et la maquette, aucune norme ; servies avec `aValiderParExpert: true`. Le cabinet
  les règle (`PUT /revue-analytique/seuils`, l'associé) ; le dossier les modifie pour sa revue d'un exercice (l'associé),
  avec un pourcentage et soit une part du chiffre d'affaires, soit un montant fixe (unités mineures).
- **D-1159-7 — le seuil en montant** = arrondi(chiffre d'affaires de N × part / 100), en unités mineures ; le chiffre
  d'affaires est **celui de la liquidation** (`etablirChiffreAffairesSource`, référentiel du dossier à l'exercice) : une
  seule définition. Référentiel qui ne le désigne pas (SFD, CIMA) et aucun montant fixé ⇒ 409
  `SEUIL_DE_SIGNIFICATION_INDETERMINE` (« fixez un seuil en montant pour ce dossier »), jamais un seuil inventé.
- **D-1159-8 — les explications** : en ajout seul (la dernière d'un compte vaut ; auteur et date) ; tout compte de la revue
  peut en recevoir une, seuls les signalés l'exigent ; elles survivent à une nouvelle version de balance.
- **D-1159-9 — terminer** fige : les deux balances (`id`, `version`, `etat`, `checksum`), les seuils appliqués, les comptes
  et leurs explications, l'auteur, la date, une version et l'**empreinte SHA-256** de la revue figée. Ensuite, toute
  écriture (explication, seuils du dossier, terminer) répond 409 `REVUE_TERMINEE`.
- **D-1159-10 — pas de réouverture** (question 3 de FE-164) : si la référence N ou N-1 change (nouvelle version validée),
  la revue repasse `EN_COURS` en version suivante, recalculée, avec les explications reprises ; `precedente` dit la revue
  figée. La revue figée reste servie telle quelle tant que ses balances sont les références.
- **D-1159-11 — aucune explication proposée par le serveur** (la maquette en montre) : écrire une phrase à la place du
  réviseur serait inventer ; l'écran laisse le champ vide. Nommé pour plus tard (un assistant).
- **D-1159-12 — rôles** : aucun droit neuf (le service n'en lit aucun) ; seuils du cabinet et du dossier : `TENANT_ADMIN`
  (l'associé, maquette) ; expliquer et terminer la revue : tout membre (la maquette ne réserve à l'associé que « Terminer
  le dossier », 1161).
- **D-1159-13 — manifeste `balance` inchangé** : routes de travail du cabinet, pas la matière d'une liasse
  (`routesLectureSeule`) ; un `GET` passe la lecture seule d'office. Pas de recopie au catalogue.
- **D-1159-14 — le `GET` n'écrit rien** : une revue jamais touchée n'a pas de document ; le premier geste le crée.

## Réponse aux « Écarts » de FE-164 (part de 1159)

- Écart 1 (backend non commencé) : 1159 servie ; 1160 → 1162 suivent dans l'ordre.
- Écart 2 (balance de référence sans lignes) : la revue sert, par compte, les soldes N et N-1 ; les lignes complètes
  d'une version restent à `GET …/balances/{id}`.
- Question 1 (seuils) : proposés, modifiables par dossier par un associé (D-1159-6) ; question 3 : pas de réouverture,
  nouvelle version (D-1159-10).

## Livraison (2026-12-02)

- **balance #186** : `dev` **`6028cdd`** (avec `911ef67`, `e64a4c8`, `6e57560`), `headRefOid` `0e09bfd`, arbres
  identiques ; `origin/dev` n'avait pas bougé depuis `95ce641`. Manifeste `balance` inchangé : pas de recopie au catalogue.
- Dossier `src/modules/revision` : les règles pures (`revue-analytique.regles.ts` : double seuil, nature, pourcentage,
  comparaison, dernière explication, empreinte canonique), le dépôt (gardes « couple de balances non figé » et nombre de
  versions, en une écriture conditionnelle), le service, deux contrôleurs, les corps et réponses, les refus ;
  `RevisionModule` dans `app.module.ts`. Plans d'effacement et d'export : 34 objets.

### Preuves

- Node 24 (image `verification`, archive de `6171c55`) : **308/309 suites, 6 184 tests** (21 ignorés) ; la suite rouge
  (`portee-cabinet.invariant` : le contrôleur des seuils du cabinet, non niché, devait être justifié) corrigée dans
  `0e09bfd` et rejouée verte (5/5) ; elle ne lit que des métadonnées.
- `docker compose up` sain (pile `grp-b` : mongo, kafka, balance-service, module Nest neuf) : santé 200, les deux
  routes neuves montées (401 sans jeton ; une route inconnue 404).
- e2e Node 25 : **39 suites, 2 390 tests** (la portée par collaborateur rejouée après le passage à 36 contrôleurs : 877/877),
  dont `revue-analytique` (neuve : 401, portée du dossier, lecture sans écriture, 400, 403, 404, 409, 422, parcours jusqu'à
  la revue figée) et le contrat OpenAPI (le 422 de « terminer » vérifié à part de `BalanceDesequilibree`).
- Unitaires : `revue-analytique.regles.spec` 12 (les 14 comptes signalés et les cas limites du générateur FE-164),
  `revue-analytique.service.spec` 12 ; lint des fichiers touchés, `tsc`, `nest build` 0.
- Mutation : **40/42** sur les règles et le service, une à la fois ; deux survivants **équivalents** : « nouveau ignoré »
  (N-1 nul : le pourcentage est franchi d'office) et « cabinet avant dossier » (les seuils du cabinet ne sont pas lus quand
  le dossier a les siens).
- **Verrou Docker** 08:14 → 08:23, rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- Aucun sur le contrat. Le contrôleur des seuils du cabinet est déclaré « sans lecture de dossier » à l'invariant de
  portée (STORY-694) : un collaborateur lit les deux nombres, seul l'associé les règle.

## Nommé pour plus tard

- Les explications proposées (D-1159-11) ; l'exercice décalé (D-1159-2) ; le regroupement par racine au choix du cabinet
  (D-1159-4) ; un droit nommé pour la révision (écart 8 de FE-164, à D).

# STORY-1234 : SYCEBNL, projets de développement — tableau emplois-ressources, réconciliation de trésorerie, bilan, compte d'exploitation, notes

Status: done — fiche écrite le 2026-12-16 **avant le code** ; livrée le 2026-12-16 : bilan-service #225 (`dev`
`bfe0ef8`), sans CI GitHub, sur preuves locales.

**Épic :** EPIC-284 (`epics-sycebnl-2026-12-09.md`). **Points :** 8. **Lot :** 9 (plan §5.3, n° 12).
**Dépôt :** `bilan-service` seul. **Dépend de :** STORY-1232 (paquet d'états, pont `référentiel@version|famille`,
`409 ETATS_EBNL_NON_SERVIS` ; bilan-service #221) ; STORY-1233 (système `SN` | `SMT`, règle de l'art. 6,
`LiasseDto.systemeEbnl` ; bilan-service #223, `dev` `1f39842`).
**Débloque :** STORY-1237 (liasse SYCEBNL figée), STORY-1262 (tableau d'exécution budgétaire), STORY-1263 (états par
bailleur), STORY-1264 (contributions en nature, note 1 zone D), FE-180 et FE-189 (écrans), STORY-1238 (recette).

**Sources** (`prospera-stories/referentiels/`) : `acte-sycebnl-articles.json` (**art. 4** : le jeu des projets ;
art. 5 et 6 : SMT ; **art. 13** : la réconciliation de trésorerie) ; `etats-sycebnl-projets-smt.json`, bloc `projets`
(JO OHADA, numéro spécial du 22 février 2023, chapitre 3, p. 397-432 : tableau emplois-ressources p. 398, réconciliation
p. 400, **bilan p. 401 et sa table p. 430**, **compte d'exploitation p. 402 et sa table p. 431**, fiche des notes p. 403,
notes 1 à 24 p. 404-429 ; `ecartsAvecLeGuide`, `alertes`) ; `sycebnl-amorce.json` (`tableauEmploisRessources` :
formules et ajustements (a) à (g) du guide, **non confirmés par le JO** ; cas `APP08_PROJET_DE_DEVELOPPEMENT`) ;
`plan-comptable-sycebnl.json` ; maquette FE-188 / FE-189 (prototype, « SYCEBNL, projet ») et arbitrages de Fable du
16/12 (Q-PO-189-1 → 9) ; plan du lot 9, §5.5.

## Pourquoi

Depuis 1232, un dossier `EBNL` de famille `PROJET` reçoit `409 ETATS_EBNL_NON_SERVIS` : aucune liasse. Or l'art. 4
donne aux projets de développement un jeu propre : « le Tableau emplois-ressources, le Tableau d'exécution budgétaire,
le Tableau de réconciliation de trésorerie, le Bilan, le Compte d'exploitation, et les Notes annexes ». Cette story sert
ce jeu, sauf le tableau d'exécution budgétaire (STORY-1262 : il demande un budget saisi). C'est l'état que lit le
bailleur : ce qu'il a versé, ce qui en a été fait, ce qui reste en caisse.

## Décisions retenues par défaut (contestables)

- **D-1234-1 — Un troisième paquet d'états, `etats-sycebnl-projets@1.0`, qui REMPLACE au lieu de compléter.** Le bilan
  (p. 401) et le compte d'exploitation (p. 402) des projets n'ont ni les postes ni la table des associations. Comme le
  paquet SMT de 1233, l'artefact `_meta` à part (`familleEbnl: PROJET`, manifeste `EtatsSycebnlRegistry`, sha256 vérifié
  au chargement, générateur `build-etats-sycebnl.mjs`) porte ses postes et sa table ; le moteur les substitue à ceux de
  `sycebnl@1.0`, dont le plan, les règles et le `meta` restent servis. `sycebnl@1.0`, `etats-sycebnl-associations@1.0` et
  `etats-sycebnl-smt@1.0` ne changent pas d'un octet. Pont : `sycebnl@1.0|PROJET`.
- **D-1234-2 — Bilan et compte d'exploitation : les postes et les tables du JO, telles qu'imprimées.**
  - Bilan, actif `AA` → `AH`, `AZ`, `BA` → `BE`, `BF`, `BV`, `BW`, `BX`, `BY`, `BZ` ; passif `CA` → `CD`, `CZ`, `DA`,
    `DB`, `DC`, `DD`, `DE` → `DI`, `DJ`, `DW`, `DX`, `DY`, `DZ`. Table p. 430, plus les amortissements et dépréciations
    de chaque poste d'actif (`28`, `29`, `39`, `49`, `59` correspondants), que la règle `NET_ACTIF` du plan déduit.
    Soldes débiteurs et créditeurs des `42`, `43`, `44`, `47`, `52`, `53` ventilés au solde (`BE` / `DH`, `BW` / `DW`),
    comme `sycebnl@1.0`. `CC` (« Solde des opérations de l'exercice », `131`, `139`) reçoit le résultat (rôle
    `RESULTAT_BILAN`). Totaux non imprimés, posés selon la structure : `AZ` = `AA` → `AH` ; `BF` = `BA` → `BE` ; `BX` =
    `BV` + `BW` ; `BZ` = `AZ` + `BF` + `BX` + `BY` ; `CZ` = `CA` → `CD` ; `DC` = `DA` + `DB` ; `DD` = `CZ` + `DC` ; `DJ` =
    `DE` → `DI` ; `DX` = `DW` ; `DZ` = `DD` + `DJ` + `DX` + `DY`. `DI` n'a aucun compte (le JO n'en imprime pas).
  - Compte d'exploitation : `RA` (`702`), `RB` (`705`), **`RC` (`71`)**, `RD` (`707`, `72`, `73`, `75`, `77`, `78`),
    `RE` (`79`), `XA` ; `TA` → `TI`, `TJ` (`66`), `TK` (`67`), **`TJ2`** (`69`, dotations aux provisions), **`TK2`**
    (`82`, `84`, `86`, `88`, produits HAO), `TL` (`81`, `83`, `85`, `87`), `XB`, `XC` = `XA` − `XB`. `XB` soustrait `TK2`
    (signe `+` de la colonne imprimée).
  - Les comptes que le JO ne range nulle part (`10`, `11`, `15`, `17`, `20`, `35`, `411`, `45`, `50`, `58`, `68`, `701`,
    `703`, `704`, `706`, `708`, classe 9…) restent hors table : `COMPTES_NON_AFFECTES` les nomme, comme partout.
  **Q-PO-1234-1** (défauts : `RC` repris de la table p. 431 bien qu'absent de la p. 402, et `XA` = `RA` → `RE` ; les
  codes imprimés deux fois deviennent `TJ2` et `TK2`, posés par Prospera, avec `repere` = le code imprimé ; aucune ligne
  inventée pour les comptes hors table).
- **D-1234-3 — Les renvois de notes suivent la fiche récapitulative (p. 403), pas la colonne « Note » des états.** Le JO
  décale d'un rang la colonne « Note » du bilan et du compte d'exploitation (`alertes` : `AA` → 2 alors que la fiche dit
  3A, `RB` → 13 au lieu de 14…). Les 26 notes du JO (1, 2, 3A, 3B, 4 → 19, 20A, 20B, 21 → 24) sont déclarées ; renvois :
  `AA` → `AH` → 3A (3B en plus sur `AB`, `AD`, `AE`) ; `BA`, `DE` → 4 ; `BB`, `TC` → 5 ; `BC` → `BE` → 6 ; `BV`, `BW` → 7 ;
  `BY`, `DY` → 8 ; `CA`, `DF`, `RA` → 9 ; `CD` → 10 ; `DA`, `DB` → 11 ; `DG`, `DH` → 12 ; `DW` → 13 ; `RB` → `RD` → 14 ;
  `TA`, `TB` → 15 ; `TD` → 16 ; `TG` → 17 ; `TH` → 18 ; `TI` → 19 ; `TJ` → 20A et 20B ; `TK` → 21 ; `RE`, `TJ2` → 22 ;
  `TK2`, `TL` → 23. Notes 1, 2 et 24 autonomes. Modes : ventilation par compte pour 4 → 7, 10 → 19, 20A, 21, 23 ;
  trame (colonnes du JO) pour 1, 2, 3A, 3B, 8, 9, 20B, 22, 24. **Q-PO-1234-2** (défaut : la numérotation de la fiche).
- **D-1234-4 — Le tableau emplois-ressources (p. 398), reconstitué des balances N et N-1, en trésorerie.** Les 35 lignes
  du JO, dans son ordre, et ses égalités : `GR` = `FA` + `FB` + `FC` + `FD` ; `GS` = `FE` → `FL` ; `GT` = `FM` → `FT` ;
  `GU` = `GS` + `GT` ; `GV` = `GR` − `GU` ; `GW` = `FU` + `FV` + `FW` ; `GX` = `GV` + `GW` ; `GY` = `FX` + `FY` + `FZ` ;
  `GZ` : contrôle V = VI. Un compte de bilan entre par sa variation (N − N-1), un compte de gestion (classes 6, 7, 8) par
  son solde N ; une ressource se lit au crédit, un emploi au débit. Table d'amorce, **à valider par un expert** (le JO
  n'imprime aucun compte pour ce tableau ; le guide donne des formules en mouvements, que la balance ne porte pas) :

  | Ligne | Comptes (préfixe le plus long) |
  |---|---|
  | `FA` fonds reçus, bailleurs | `161`, `162`, `165`, `168`, `169`, `46` (hors `463`, `4693`, `464`, `4694`), `702`, `792` |
  | `FB` second bailleur | — (`null`, à compléter : suivi par suffixe, STORY-1263) |
  | `FC` contrepartie de l'État | `163`, `463`, `4693` |
  | `FD` autres fonds reçus | `10`, `14`, `164`, `167`, `17`, `18`, `20`, `41`, `45`, `464`, `4694`, `484`, `485`, `486`, `488`, `56`, `70` (hors `702`), `71`, `72`, `75` (hors `759`), `77` (hors `779`), `78`, `796`, `799`, `81`, `82`, `84` (hors `849`), `88` |
  | `FE` → `FL` immobilisations | `21` + `4811` ; `22` ; `23` ; `234`, `235`, `238`, `2394`, `2395`, `2398` ; `24` ; `245`, `2495` ; `25` ; `26`, `27`, `4813` |
  | `FM` → `FS` fonctionnement | `60` (hors `603`) ; `61` ; `62`, `63` ; `64`, `44` ; `65`, `47` (hors `478`, `479`), `83` ; `66`, `42`, `43` ; `67` (hors `679`) |
  | `FT` avances sur charges | `4091`, `4093` |
  | `FLN` fournisseurs d'immobilisations, non ventilé (posé par Prospera) | `481` (hors `4811`, `4813`) |
  | `FTN` fournisseurs, non ventilé (posé par Prospera) | `40` (hors `4091`, `4093`) |
  | trésorerie (`FU`, `FX`) | `50`, `51`, `52`, `53`, `55`, `57`, `58`, en net |
  | hors tableau, nommés | `11`, `12`, `13` (résultat) ; `15`, `85`, `86` ; `19`, `28`, `29`, `39`, `49`, `59`, `68`, `69`, `659`, `679`, `759`, `779`, `79` (hors `792`, `796`, `799`), `839`, `849` (amortissements, provisions, dépréciations) ; `3`, `603`, `73`, `87` (stocks) ; `478`, `479` (écarts de conversion) |

  Les ajustements du guide (a), (c) à (f) sont des comptes de tiers rangés avec l'emploi qu'ils paient : une dette
  non payée réduit l'emploi de trésorerie de l'exercice. Quand le compte de tiers ne dit pas quel emploi il paie (`40`
  pour `FM`, `FN`, `FO` ; `481` pour `FF` → `FJ`), **aucune clé de répartition d'office** : sa variation va sur une
  rangée « non ventilé » posée par Prospera dans son bloc (`FLN` avant `GS`, `FTN` avant `GT`), que les totaux
  comptent ; les lignes du JO restent en montants bruts. C'est la règle de Fable pour le tableau d'exécution
  (Q-PO-189-4, « Fournisseurs, non ventilé ») et pour les bailleurs (Q-PO-189-5). Donc `GS` = `FE` → `FL` + `FLN` et
  `GT` = `FM` → `FT` + `FTN`.
  Toute la trésorerie (`50` → `58`, nette) va en `FU` / `FX` (« fonds bailleur ») ; `FV`, `FW`, `FY`, `FZ` = 0 ; `FX`
  est `ESTIME` quand `FC` ou `FD` n'est pas nul (comptes de trésorerie non séparés par origine : la limite du guide).
  **Contrôle V = VI** : l'écart `GX` − `GY` est **nommé**, jamais absorbé ; il vaut la somme des comptes hors tableau et
  du résultat de N-1 non affecté, publiés poste par poste (`horsTableau`) ; informatif, il ne bloque pas la liasse
  (comme la variation de trésorerie au TFT). **Q-PO-1234-3** (défaut : cette table, les rangées non ventilées `FLN` et
  `FTN`, la trésorerie en `FU` / `FX`).
- **D-1234-5 — Les colonnes du tableau.** Le JO imprime « solde cumulé début exercice N », « exercice N », « solde cumulé
  fin exercice N ». La colonne N est servie. Les colonnes cumulées demandent l'historique du projet : sans balance N-1
  (premier exercice), cumul début = 0 et cumul fin = N, et l'ouverture est dite « supposée nulle » ; avec une balance
  N-1, elles sont `null` (« à compléter » : la liasse N-1 figée, STORY-1237, les fournira). Les lignes de trésorerie
  (`FU` → `GZ`) n'ont que la colonne N. **Q-PO-1234-4** (défaut : ces trois règles).
- **D-1234-6 — La réconciliation de trésorerie (p. 400, art. 13), lue sur le tableau emplois-ressources.** `A` = `GW` ;
  `B` (fonds reçus des bailleurs) = `FA` + `FB` ; `C` (intérêts reçus) = solde créditeur de `77` (hors `779`) ; `D` =
  `FC` + `FD` − `C` ; `E` (virements sur comptes opérationnels) = 0, la trésorerie du projet étant prise en bloc (les
  virements entre ses comptes s'y compensent) ; `F` (dépenses) = `GU` ; `G` = `A` + `B` + `C` + `D` − `E` − `F` ; `H`
  (paiements en instance) = `null`, à compléter (hors balance) ; `I` = `G` − `H`, à compléter tant que `H` l'est. Contrôle :
  `G` face à la trésorerie de fin de la balance (`GY`), écart nommé. **Q-PO-1234-5** (défaut : `E` = 0, `H` à compléter).
- **D-1234-7 — Un projet peut être au SMT (art. 6, 4° : « ressources du projet de développement »).** Pont
  `sycebnl@1.0|PROJET|SMT` → `etats-sycebnl-smt@1.0` (le chapitre 4 du JO ne distingue pas les familles) ; la règle de
  taille de 1233 s'applique telle quelle et `systemeEbnl` est servi pour un projet comme pour une association. Déclaré
  `SMT` et éligible → états SMT ; seuil franchi, `SN` ou sans décision → les états des projets. **Q-PO-1234-6** (défaut :
  ce pont ; sinon un projet serait toujours au système normal, contre l'art. 6).
- **D-1234-8 — Contrat : un bloc `LiasseDto.projetEbnl`, facultatif, extensible.** Servi pour un dossier `EBNL` /
  `PROJET` au système normal, absent sinon. `{ paquet, tableauEmploisRessources: { ouvertureN1: BALANCE |
  SUPPOSEE_NULLE, lignes: [{ code, libelle, type: detail | total | controle, montantN | null, cumulDebut | null,
  cumulFin | null, statut: CALCULE | ESTIME | A_COMPLETER, posteeParProspera: bool, comptes: [{ compte, montant }],
  motif | null }], horsTableau: [{ code, libelle, comptes, montant }], controleVVI: { ok, ecart } },
  reconciliationTresorerie: { lignes: [{ code, libelle, montant | null, statut, motif | null }], controle: {
  tresorerieFin, ecart, ok } } }`. Montants entiers en unités mineures, comme les états. **Points d'extension, sans les
  faire** : STORY-1262 y ajoute `executionBudgetaire` (et le refus de figer sans budget, Q-PO-189-2) ; STORY-1263
  `parBailleur` et `FB` par suffixe (Q-PO-189-5) ; STORY-1264 les contributions en nature en note 1, zone D, en texte et
  totaux (Q-PO-189-8) ; STORY-1237 la liasse figée et les colonnes cumulées.
- **D-1234-9 — Gardes au générateur** (refus en erreur, en nommant) : les postes du bilan et du compte d'exploitation
  du JO dans leur ordre ; chaque préfixe des tables connu du plan ; une opérande vise un poste déclaré avant elle ;
  aucun préfixe sur deux lignes de détail, sauf les paires actif / passif ventilées au solde ; tableau emplois-ressources :
  les 35 codes du JO dans l'ordre (plus `FLN`, `FTN`), ses égalités, aucun préfixe deux fois, et **chaque compte du
  plan des classes 1 à 8** rangé à une seule destination (ligne, trésorerie ou hors tableau) ; notes et renvois comme en 1232.
- **D-1234-10 — Hors 1234.** Le tableau d'exécution budgétaire et la note 24 alimentée (1262) ; les états par bailleur
  et `FB` (1263) ; les contributions en nature (1264) ; la liasse figée, les exports et les colonnes cumulées (1237) ;
  les écrans (FE-180, FE-189). Le défaut connu du moteur (poste présent en N-1 et absent de N) n'est pas corrigé ici.

## Critères d'acceptation

1. **Artefact** : le générateur écrit `etats-sycebnl-projets-1.0.json` ; les trois autres assets SYCEBNL et tous les
   autres assets restent identiques à l'octet ; sha256 au manifeste ; `_meta` : code, version `1.0`, `sycebnl@1.0`,
   famille `PROJET`, statut `amorce`, mise en garde (JO scanné, table du tableau emplois-ressources non imprimée, codes
   `TJ2` / `TK2`, `FLN` / `FTN`, `RC`, renvois décalés) ; chaque garde de D-1234-9 fait lever le générateur quand on la viole.
2. **Choix par famille et système** : `EBNL` / `PROJET` → paquet des projets composé ; décidé `SMT` et éligible → états
   SMT et `systemeEbnl` ; seuil franchi → projets ; `ASSOCIATION` inchangé (SN et SMT) ; famille inconnue → toujours
   `409 ETATS_EBNL_NON_SERVIS` ; les autres types d'entité exactement comme avant.
3. **Cas APP08 du guide** (balance N = écritures de l'exercice N, fonctionnement 28 M payé par la banque, N-1 absente) :
   bilan équilibré (`BZ` = `DZ`), compte d'exploitation à résultat nul (`XA` = `XB` = 28 M, `RA` = 28 M) ; tableau
   emplois-ressources `FA` = 150 M, `GR` = 150 M ; `FF` → `FJ` = 112 M bruts (`FF` 10, `FG` 50, `FI` 17, `FJ` 35) et
   `FLN` = −112 M (dette `4812`), donc `GS` = 0 tant que la dette n'est pas payée, et 112 M une fois payée ; `GT` = 28 M ; `GZ` OK ; réconciliation `G` =
   trésorerie de fin. Exercice N+1 (N-1 = clôture N) : ouverture lue sur la balance, colonnes cumulées `null`.
4. **Écart nommé** : un compte hors tableau (dotation `68` / `28`) n'altère pas le contrôle ; une dotation `10` reçue en
   banque va en `FD` ; un compte hors plan ou un résultat N-1 non affecté fait un écart `GZ` égal à la somme publiée dans
   `horsTableau`.
5. **Non ventilé** : une dette `401` de 3 M laisse `FM`, `FN`, `FO` à leurs montants bruts et met −3 M en `FTN` ;
   `GT` et le contrôle restent exacts ; `FLN` et `FTN` portent `posteeParProspera: true`.
6. **Contrat** : `LiasseDto.projetEbnl` documenté dans `openapi.json` (régénéré) ; absent pour une association, un SMT,
   une entreprise.
7. **Non-régression** : suites unitaire et e2e complètes de `bilan-service`, repères MongoDB, `nest build`, lint, `tsc`.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

`bilan-service` : additif facultatif `LiasseDto.projetEbnl` (`ProjetEbnlDto`, D-1234-8), servi par les routes
existantes du jeu d'états ; `systemeEbnl` servi aussi pour un projet ; `409 ETATS_EBNL_NON_SERVIS` ne sort plus pour
`PROJET` (il reste pour une famille inconnue). Un dossier `EBNL` / `PROJET` reçoit son bilan, son compte d'exploitation
et ses notes par les DTO existants (TFT `NON_APPLICABLE`). Ni route, ni topic, ni paquet de référentiel au catalogue (le
paquet d'états est interne). **→ A (FE-180 et FE-189, portés par C)** : `projetEbnl` et la liasse des projets.

## Preuves attendues

Specs : paquet (octets, `_meta`, postes, tables, notes, renvois), gardes (générateur sur sources de test), tableau et
réconciliation (fonction pure : APP08, N+1, hors tableau, non ventilé, écart), moteur (choix par famille et système,
liasse complète APP08), DTO ; `syscohada-2.5.spec`, `meta-complete`, `notes-meta-coherence` et le registre connaissent
l'asset ; mutations sur les gardes et les opérandes. Suite unitaire complète (`--maxWorkers=3`), e2e, repères MongoDB
sous verrou, `nest build`, lint, `tsc`, `openapi:snapshot`. Sans CI GitHub : commentaire « Preuves locales (sans CI
GitHub) » sur la PR.

## Livraison (2026-12-16)

- **bilan-service #225, `dev` `bfe0ef8`** :
  - Le paquet `etats-sycebnl-projets@1.0` a le sha `8d8ec5f7…`. Il est produit par le générateur depuis
    `scripts/referentiels/sources/etats-sycebnl-projets.json`, avec 59 postes, 59 lignes de table et 26 notes.
  - Les paquets des associations (`54cf7038…`) et du SMT (`3d6ed34f…`) sont inchangés à l'octet.
  - Les ponts `sycebnl@1.0|PROJET` et `sycebnl@1.0|PROJET|SMT` sont posés.
  - Le chargeur refuse un paquet de projets qui n'a ni TER ni réconciliation.
  - Le TER et la réconciliation de trésorerie sont calculés dans `etats-projet-sycebnl.ts`, par des fonctions pures.
    Le moteur les sert dans `LiasseDto.projetEbnl`, qui figure dans `openapi.json` (9 DTO ajoutés, sans retrait).
  - Gardes du générateur :
    - postes du JO dans leur ordre, préfixes connus du plan, un seul usage par nature ;
    - formules du TER, couverture exhaustive des classes 1 à 8, motif sur les lignes nulles ou posées par Prospera ;
    - réconciliation.
    Chaque garde a sa mutation dans `gardes-etats-sycebnl-projets.spec.ts`.
  - Le contrôle `etatSource` du générateur suit maintenant la convention de `sycebnl@1.0` : un total qui renvoie à un
    autre total se passe d'`etatSource`. Les sha SN et SMT sont inchangés.
- **Recette** (`etats-sycebnl-projets.spec.ts`) :
  - l'exemple APP08 du JO, soit FA 150 M, FLN −112 M, GT 28 M et FX 122 M ;
  - le fournisseur payé (GX = GY) ;
  - l'exercice N+1 ;
  - les comptes hors tableau, les comptes non rangés et la gestion N-1 ;
  - la liasse complète par le vrai moteur : bilan, compte d'exploitation, 26 notes, TFT `NON_APPLICABLE` ;
  - la bascule SMT, et l'absence de `projetEbnl` pour une association.
- **Preuves** : voir le commentaire « Preuves locales (sans CI GitHub) » de #225. Elles couvrent :
  - le lint, `tsc`, le build, les suites unitaires et e2e ;
  - les repères MongoDB (`mongo:7`, sous verrou), 15/15.

## Suite du 16/12 (arbitrage de Fable sur Q-PO-1234-1 → 6)

- **Q-PO-1234-1, 2, 4, 5 et 6 : CONFIRMÉES** (défauts livrés).
- **Q-PO-1234-3 : CHANGÉE sur un point**, livrée par bilan-service #229, `dev` `e465088`. Dès qu'un compte de fonds de
  l'État ou d'autres financeurs (`163`, `463`, `4693`, `164`, `464`, `4694`) a bougé (solde N ≠ solde N-1), `FA`, `FC`
  et `FD` passent en `ESTIME`, avec un motif. La raison : tout le `702` et le `792` vont en `FA`, y compris la
  consommation des fonds de l'État ou d'autres financeurs. Par exemple, l'État verse 100 en `463` et 60 sont consommés :
  le tableau affiche `FC` = 40 et `FA` = 60 au lieu de 100 et 0. Seul le total est exact, donc `GR` reste `CALCULE`.
  Dans la réconciliation, `B` et `D` héritent de l'estimation. `G` couvre `FA`, `FC` et `FD` : elle reste calculée, sauf
  une autre cause. **Contrat inchangé** (`statut` et `motif` existaient). Le test : `etats-sycebnl-projets.spec.ts`,
  « Suite du 16/12 (Q-PO-1234-3 CHANGÉE) ».
- À faire relire par l'expert : `C` lit tout le `77` hors `779` (donc aussi `773` et `776`) sous « intérêts reçus », sans
  effet sur `G` ; `FT` = `4091`/`4093` ; le `20` en `FD`. Le paquet `etats-sycebnl-projets@1.0` reste une « amorce ».

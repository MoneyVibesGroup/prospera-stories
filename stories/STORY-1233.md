# STORY-1233 : SYCEBNL, le SMT des EBNL — règle de taille par ressource (art. 6), journal de trésorerie, états SMT

Status: done — fiche écrite le 2026-12-15 **avant le code** ; livrée le 2026-12-16 : balance-service #212 (`dev`
`b3fd9e3`), bilan-service #223 (`dev` `1f39842`), sans CI GitHub, sur preuves locales.

**Épic :** EPIC-284 (`epics-sycebnl-2026-12-09.md`). **Points :** 5. **Lot :** 9 (plan §5.3, n° 11).
**Dépôts :** `bilan-service`, `balance-service`. **Dépend de :** STORY-1232 (paquet d'états
`etats-sycebnl-associations@1.0`, pont `référentiel@version|famille`, `409 ETATS_EBNL_NON_SERVIS` ; bilan-service #221)
et STORY-1231 (type `EBNL`, tag `SYCEBNL`, refus nommé `SYCEBNL-SMT`, Q-PO-1231-1 ; balance-service #204).
**Débloque :** FE-180 (SMT à l'écran), STORY-1237 (liasse SYCEBNL figée), STORY-1238 (recette « petite association »).

**Sources** (`prospera-stories/referentiels/`) : `acte-sycebnl-articles.json` (art. 5 et **art. 6** : seuils de
30 000 000 FCFA par ressource, cumul sur deux exercices) ; `etats-sycebnl-projets-smt.json`, bloc `smt` (JO OHADA,
numéro spécial du 22 février 2023, chapitre 4, p. 433-438 : bilan SMT p. 434, compte de résultat SMT p. 435, fiche des
notes p. 435, notes 1 à 5 p. 436-438 dont la **note 4, journal unique de trésorerie**, p. 437) ; `sycebnl-amorce.json`
(bloc `systemes` : la règle et son ambiguïté) ; plan du lot 9, §5.5, **D-L9-3**. Modèle : `smt-togo@1.0` (STORY-494).

## Pourquoi

Une petite association relève, sauf option, du Système minimal de trésorerie (art. 6). Aujourd'hui `balance-service`
refuse tout dossier `EBNL` dont la décision d'axes dit `SMT` (`SYSTEME_COMPTABLE_INDETERMINE`, valeur `SYCEBNL-SMT`,
Q-PO-1231-1) : ni sa balance, ni ses cahiers de recettes et de dépenses ne passent, et `bilan-service` ne connaît que les
états du Système normal. Cette story ouvre le SMT des EBNL de bout en bout : la balance et les cahiers passent, la règle
de taille de l'art. 6 est appliquée et affichée, et la liasse SMT (bilan, compte de résultat, notes 1 à 5) sort.

## Décisions retenues par défaut (contestables)

- **D-1233-1 — Le SMT des EBNL se tient sur le plan SYCEBNL.** Le JO n'imprime ni plan de comptes ni table de
  correspondance pour le SMT (p. 433-438, `tableDePassage: null`) ; comme `smt-togo` pour le SYSCOHADA, c'est un régime
  de présentation, pas un autre plan. `balance-service` : un dossier `EBNL` dont la décision dit `SMT` résout `SYCEBNL`
  (`sycebnl@1.0`), comme `SN` ou l'absence de décision. Le refus de 1231 est levé (résolveur, agrégation des cahiers,
  vérification d'instance) ; la constante `SYSTEME_EBNL_SMT_NON_SERVI` disparaît. Aucun tag de balance neuf : le tag
  reste `SYCEBNL`, et `sycebnl@1.0`, recopié chez trois voisins, ne change pas d'un octet.
- **D-1233-2 — Le journal de trésorerie.** Le journal unique de trésorerie de la note 4 (« un journal par banque et un
  pour la caisse ») est, dans Prospera, la chaîne des **cahiers de recettes et de dépenses** de `balance-service`, que
  l'agrégation ventile en balance : elle est désormais ouverte à un EBNL au SMT et produit une balance `SYCEBNL`.
  `bilan-service` rend la note 4 en mode `MIXTE` : la ventilation par compte des postes qu'elle justifie (`GD`, `GE`,
  `KA`, `KB`, `JA` → `JF`, regroupement sur l'exercice, que la NB du JO permet) et la trame des colonnes du JO (dates,
  libellés, recettes, dépenses, solde ; recettes : cotisations, subventions, autres ; dépenses : matériel, mobilier et
  autres, achats de biens liés à l'activité, autres achats, transport, services extérieurs, salaires, autres).
- **D-1233-3 — `bilan-service` lit le système déclaré du dossier.** Il projette `dossier.axes.decides` (producteur
  `dossier-service`, topic existant, consommé déjà par `balance-service`), **le seul champ `systemeComptable`** avec
  `decisionId`, `dossierId`, `orgId`, `effetADater` : collection `dossiers_systeme_comptable`, groupe `bilan-axes`,
  upsert absolu par `decisionId` (rejouable), message illisible ignoré en le disant. Le système en vigueur se lit comme
  chez `balance-service` : la décision la plus récente dont `effetADater` ≤ la date, la date étant **le début de
  l'exercice** de la balance pour un jeu d'états (celle qui a tagué la balance), aujourd'hui pour les routes de
  diagnostic. Aucune décision → système normal (D-1231-7).
- **D-1233-4 — La règle de taille de l'art. 6 (D-L9-3).** Cinq ressources, chacune au seuil de 30 000 000 FCFA :
  subventions, cotisations et autres revenus, dons et legs, ressources du projet de développement, autres ressources.
  **Bascule en système normal** si une ressource de l'exercice dépasse le seuil, **ou** si le total dépasse le seuil
  deux exercices de suite (N et N-1). Montant d'une ressource = solde créditeur net de ses comptes de produits
  (classe 7 et 8, balance N) + hausse nette de ses comptes de fonds (N − N-1, si positive ; sans N-1, le solde N).
  Table d'amorce, **à valider par un expert**, portée par le paquet SMT :

  | Ressource | Produits | Fonds (hausse) |
  |---|---|---|
  | subventions | `71` | `14` |
  | cotisations et autres revenus | `701`, `705`, `706`, `707`, `708`, `77` | `103` |
  | dons et legs | `704`, `752`, `754` | `167` |
  | ressources du projet de développement | — | `161`, `162`, `163`, `164` |
  | autres ressources | `751`, `758`, `82`, `84`, `86`, `88` | `101`, `102`, `104`, `165`, `168` |

  Hors ressources, nommés : `702`, `703` (transferts internes), `72`, `73` (production), `759`, `78`, `79` (reprises
  et transferts de charges), `1049`, `106`, `11`, `12`, `13`, `15`, `17` (ni apport ni revenu). Le total N-1 se lit sur
  les produits de N-1 seulement (les fonds reçus en N-1 demandent N-2) : c'est un minorant, et la règle le dit. Le
  seuil vaut pour le franc CFA (`XOF`, `XAF`) ; une autre devise rend la règle **non évaluable** (aucune conversion
  inventée). Sans soldes (route qui ne produit pas d'état), non évaluable aussi.
  **Q-PO-1233-1** (défaut : cette table et ce calcul).
- **D-1233-5 — Le système appliqué, et la règle affichée.** Déclaré `SMT` et éligible → **SMT** ; déclaré `SMT` et
  seuil franchi → **système normal** (bascule : les états de 1232) ; déclaré `SMT` et règle non évaluable → SMT (la
  déclaration) ; déclaré `SN` ou sans décision → système normal (option de l'art. 6, ou défaut de D-1231-7), la règle
  étant calculée pour information. La liasse d'un dossier `EBNL` / `ASSOCIATION` porte un bloc neuf, facultatif,
  `systemeEbnl` : `declare` (`SN` | `SMT` | `null`), `applique` (`SN` | `SMT`), `verdict` (`ELIGIBLE_SMT` |
  `SYSTEME_NORMAL_OBLIGATOIRE` | `NON_EVALUABLE`), `critere` (`RESSOURCE` | `TOTAL_DEUX_EXERCICES` | `null`), `seuil`,
  `devise`, `ressources[]` (code, libellé, montant N, montant N-1, dépassement), `totalN`, `totalN1`, `motif` (phrase
  qui cite l'art. 6 et le chiffre qui décide). Absent pour toute autre liasse. **Q-PO-1233-2** (défaut : la bascule
  sert le système normal en le disant, au lieu de refuser).
- **D-1233-6 — Les états SMT : un paquet d'états `etats-sycebnl-smt@1.0`.** Artefact `_meta` à part, comme 1232
  (manifeste `EtatsSycebnlRegistry`, sha256, générateur `build-etats-sycebnl.mjs` qui écrit désormais deux paquets,
  l'ancien à l'octet près). `_meta.systeme: 'SMT'`. Pont : `sycebnl@1.0|ASSOCIATION|SMT` ; la clé sans système reste
  celle du système normal (1232 inchangée). Composition : le paquet SMT **remplace** les postes et la table de passage
  de `sycebnl@1.0` (le plan, les règles et le `meta` restent ceux de `sycebnl@1.0`). Postes du JO : bilan `GA` → `GE`,
  `GZ` ; `HA` → `HD`, `HZ` ; compte de résultat `KA`, `KB`, `KX`, `JA` → `JF`, `JX`, `KZ`, `VA`, `VB`, `VC`, `JG`, `KZC`.
  Table de passage : le **regroupement** de celle de `sycebnl@1.0` (chaque compte qu'elle range va à une seule ligne
  SMT ; ceux qu'elle laisse hors table, `46`, `702`, `58`, classe 9, restent hors table et nommés) :

  | SMT | Lignes de `sycebnl@1.0` regroupées |
  |---|---|
  | `GA` immobilisations | `AB` → `AY` (classe 2, nettes) |
  | `GB` stocks | `BB` |
  | `GC` adhérents, clients-usagers et autres débiteurs | `BA`, `BC`, `BD`, `BE`, `BY` |
  | `GD` caisse | `57` (de `BW`) |
  | `GE` banque (en + ou en −) | `BU`, `BV`, `BW` hors `57` |
  | `HA` dotations | `CA`, `CB`, `CC`, `CD` |
  | `HB` résultat net | `CH` (rôle `RESULTAT_BILAN`) |
  | `HC` autres fonds propres | `CE`, `CF`, `CG`, `CI`, `CJ`, `CW`, `CX` |
  | `HD` fournisseurs et autres créditeurs | `DA`, `DB`, `DC`, `DF`, `DG`, `DH`, `DI`, `DW`, `DY` |
  | `KA` revenus encaissés | `RA` → `RF` |
  | `KB` autres recettes sur activités | `RG`, `RH`, `TM` |
  | `JA` achats | `TA` → `TE` |
  | `JB` loyers | `622` (de `TG`) |
  | `JC` salaires | `TJ` |
  | `JD` impôts et taxes | `TH` |
  | `JE` charges d'intérêts | `TK` |
  | `JF` autres dépenses | `TF`, `TG` hors `622`, `TI`, `TN` |
  | `JG` dotations aux amortissements | `TL` |

  Formules : `GZ` (rôle `TOTAL_ACTIF`), `HZ` (`TOTAL_PASSIF`), `KX` = `KA` + `KB`, `JX` = `JA` + … + `JF`, `KZ` = `KX`
  − `JX`, `KZC` = `KZ` + `VA` + `VB` − `VC` − `JG`. **`VA`, `VB`, `VC` sont nommées et vides**, comme `CRD` → `CRF` de
  `smt-togo` : la balance SYCEBNL est tenue en engagements, les variations y sont déjà dans `603`, `73` et les comptes
  de tiers ; les remplir les compterait deux fois. Ainsi `KZC` = résultat de la balance = `HB`. Pas de TFT au SMT
  (`NON_APPLICABLE`, onglet visible). Notes du JO : 1 (immobilisations, trame, renvoi `GA`), 2 (stocks, trame, `GB`),
  3 (créances et dettes, ventilation, `GC`, `HD`), 4 (journal unique de trésorerie, `MIXTE`, D-1233-2), 5 (dotation,
  trame, `HA`).
- **D-1233-7 — Gardes au générateur** (refus en erreur, en nommant) : `_meta.systeme` ∈ { `SN` (défaut), `SMT` } ; un
  paquet SMT déclare le bilan et le compte de résultat du JO dans l'ordre, chaque opérande vise un poste du paquet
  déclaré avant ; **regroupement exhaustif** : chaque préfixe de compte de la table de `sycebnl@1.0` est rangé à une
  seule ligne SMT de même nature (actif, passif, produit, charge), et rien d'autre ; règle de taille : cinq ressources,
  préfixes connus du plan, aucun préfixe dans deux ressources ni à la fois ressource et exclu ; notes et renvois comme
  en 1232.
- **D-1233-8 — Hors 1233.** Les projets (1234 : `sycebnl@1.0|PROJET` et `…|PROJET|SMT` restent refusés en
  `ETATS_EBNL_NON_SERVIS`, le message nomme le système) ; la liasse figée et l'épingle du système dans le jeu d'états
  (1237 : un brouillon relu après un changement de décision suit la décision du jour) ; le détail daté du journal dans
  la liasse (les cahiers vivent dans `balance-service`) ; la conversion du seuil hors franc CFA.

## Critères d'acceptation

1. **`balance-service`** : un dossier `EBNL` décidé `SMT` résout `sycebnl@1.0` (tag `SYCEBNL`) au résolveur, à
   l'agrégation des cahiers (la balance agrégée porte `SYCEBNL`) et à la vérification d'instance ; plus aucun refus
   `SYCEBNL-SMT`. `SN`, sans décision, et les autres types sont inchangés.
2. **Read-model** : `dossier.axes.decides` projeté (`systemeComptable`, `effetADater`), rejouable ; message illisible
   ignoré en le disant ; décision en vigueur à une date = la plus récente dont l'effet la précède ou l'égale.
3. **Artefact** : `etats-sycebnl-smt-1.0.json` écrit par le générateur, sha256 au manifeste ; tous les autres assets
   identiques à l'octet (dont `etats-sycebnl-associations-1.0.json` et `sycebnl-1.0.json`) ; chaque garde de D-1233-7
   fait lever le générateur quand on la viole.
4. **Règle (D-1233-4)** : chacun des cinq critères chiffrés — une ressource à 30 000 001 (bascule, critère
   `RESSOURCE`) ; toutes à 30 000 000 exactement (éligible) ; total N et N-1 au-delà du seuil, chaque ressource en deçà
   (bascule, `TOTAL_DEUX_EXERCICES`) ; total N seul au-delà (éligible) ; devise `CDF` (non évaluable) — et la hausse des
   fonds (N − N-1, jamais négative).
5. **États SMT** (liasse complète, dossier `EBNL` / `ASSOCIATION` décidé `SMT`) sur une petite association chiffrée
   (cotisations, subvention, dons, achats, loyer, salaires, amortissement, caisse, banque, un fournisseur) : bilan SMT
   équilibré (`GZ` = `HZ`), `KZC` = `HB` = résultat de la balance, `EQUILIBRE_BILAN` et `COHERENCE_RESULTAT` `OK`, TFT
   `NON_APPLICABLE`, notes 1 à 5 (la note 4 ventile la caisse, la banque, les recettes et les dépenses par compte), et
   `systemeEbnl` = { `declare: SMT`, `applique: SMT`, `verdict: ELIGIBLE_SMT` }.
6. **Bascule** : le même dossier avec une subvention de 35 000 000 → les états de 1232 (TFT, 45 notes) et
   `systemeEbnl` = { `declare: SMT`, `applique: SN`, `verdict: SYSTEME_NORMAL_OBLIGATOIRE`, `critere: RESSOURCE` }, le
   motif citant la subvention et l'art. 6. Déclaré `SN` → états de 1232, `applique: SN`, règle calculée.
7. **Non-régression** : un dossier `EBNL` sans décision reçoit exactement la liasse de 1232 (plus le bloc
   `systemeEbnl`) ; `PROJET` reste `409 ETATS_EBNL_NON_SERVIS` (aussi au SMT) ; les autres familles ne lisent ni le
   paquet d'états ni le read-model des axes ; suites unitaires, e2e et repères MongoDB verts dans les deux dépôts.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

- `balance-service` : un dossier `EBNL` décidé `SMT` n'est plus refusé (`SYSTEME_COMPTABLE_INDETERMINE` avec
  `SYCEBNL-SMT` ne sort plus) ; ses balances portent le tag `SYCEBNL`. Aucune route, aucun champ, aucun topic.
- `bilan-service` : additif `LiasseDto.systemeEbnl` (facultatif, schéma `SystemeEbnlDto`, `openapi.json`) ; nouveau
  consommateur de `dossier.axes.decides` (groupe `bilan-axes`, producteur inchangé) ; les états d'un dossier `EBNL` /
  `ASSOCIATION` au SMT sont les états SMT du JO (mêmes DTO). **→ A (FE-180, via C)** : le bloc `systemeEbnl` et la
  liasse SMT. **→ B (pour information)** : un consommateur de plus sur `dossier.axes.decides`.

## Preuves attendues

Specs : règle de taille (critères et bords), paquet SMT (octets, `_meta`, postes, regroupement, notes), gardes (`node`
fils, mutations), composition (remplacement), moteur (choix SN / SMT / bascule, `PROJET`, autres familles), read-model
(payload, projection, résolution datée), `balance-service` (résolveur, agrégation, instance) ; `meta-complete` et
`syscohada-2.5` connaissent le nouvel asset. Suites unitaires et e2e des deux dépôts, `nest build`, lint, `tsc`, repères
MongoDB de `bilan-service` (sous verrou) ; `bilan-service` démarre en Docker (un module change : un consommateur neuf).

## Livraison (2026-12-16)

- **balance-service #212, `dev` `b3fd9e3`** : `SYSTEME_EBNL_SMT_NON_SERVI` est retiré. Un EBNL se résout en `SYCEBNL`,
  qu'il soit SN ou SMT (résolveur, agrégation des cahiers et vérification d'instance : même fonction). Specs du type
  d'entité, du résolveur (SMT → `sycebnl@1.0`) et de l'agrégation (cahiers d'un EBNL SMT sous `SYCEBNL`).
- **bilan-service #223, `dev` `1f39842`** :
  - Paquet `etats-sycebnl-smt@1.0`, sha `3d6ed34f…`. Le paquet des associations est inchangé à l'octet (`54cf7038…`).
  - Gardes SMT du générateur, avec une mutation par garde.
  - Règle de l'art. 6 dans `regle-taille-sycebnl.ts`.
  - Read-model `dossiers_systeme_comptable` (groupe `bilan-axes`). La collection est ajoutée aux plans d'effacement et
    d'export C13 : l'invariant C13 l'a exigé.
  - `LiasseDto.systemeEbnl` dans `openapi.json`.
- **Écart à AC-5, sans effet sur les chiffres** : `HB` ne lit que `131`/`139`. Avant affectation, le moteur y **place**
  le résultat (rôle `RESULTAT_BILAN`, comme `CH` en 1232). `HB` n'est donc pas une ligne émise. Le résultat (5 M)
  ferme l'équilibre `GZ = HZ` et se lit au contrôle (`resultatNetN`, `equilibreN`). `posteResultatBilan` reste `null`,
  car le poste a deux racines (règle de STORY-426).
- **Preuves** : voir les commentaires « Preuves locales (sans CI GitHub) » de #212 et #223.
  - Lint, `tsc`, build et suites unitaires et e2e ont été joués dans les deux dépôts. Les rouges étaient des délais ou
    des budgets de temps, sur un poste chargé par trois suites jest à la fois. Chacun est vert rejoué seul.
  - Repères MongoDB (`mongo:7`, sous verrou) : 10/10, dont le nouveau `systemes-comptables-dossier.mongo-spec.ts`.
  - L'application compilée démarre contre `mongo:7` : modules initialisés, routes montées, `/api/v1/health` répond
    (503 sans Kafka, attendu).

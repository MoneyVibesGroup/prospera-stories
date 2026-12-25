# STORY-1263 : SYCEBNL, le suivi par bailleur : suffixe de compte accepté à l'import, compte racine pour la table de passage, états par bailleur

Status: done — intégrée le 2026-12-21 (fiche écrite le 2026-12-19 **avant le code**, docs #1623 ; codée par le poste 2,
`REGLES-DES-GROUPES.md` §1.11 ; intégrée par le poste 1 : balance-service #219 → `dev` `836a23c`, bilan-service #237 → `dev`
`9fc92a3`). Deux défauts corrigés à l'intégration, dont un de **STORY-1237 déjà sur `dev`** (les saisies d'un projet perdues par
`PUT …/complements`, voir « Livraison (poste 1) »). **Q-PO-1263-7 tranchée par Fable le 21/12 : CHANGÉE** ; correctif
fusionné le 23/12 : bilan-service #238 → `dev` `c98dddc` (section « Correctif Q-PO-1263-7 »).

**Épic :** EPIC-284 (`epics-sycebnl-2026-12-09.md`). **Points :** 5. **Lot :** 10 (plan §5.3, n° 36). **Dépôts :**
`balance-service` (dossier local `balance-service`) et `bilan-service` (module `ebnl`, D-L9-4). **Dépend de :** STORY-1232
(états des associations, pont « référentiel → paquet d'états », D-1232-8), STORY-1234 (le tableau emplois-ressources du projet,
bilan-service #225, `dev`), STORY-1235 (registre des donateurs, patron du module `ebnl`), STORY-1262 (budget, bilan #231) et
STORY-1264 (contributions en nature, bilan #236) : **cette story s'empile sur `origin/MNV-1264`** pour le module `ebnl`.
**Débloque :** FE-189 (onglet « États par bailleur », qui lit ce contrat : **pas d'écran ici**), STORY-1238 (recette).
**Hors 1263 :** les écrans (FE-189) ; le gel et l'export de la liasse (1237, DONE : la liasse figée ne bouge pas) ; l'export PDF et
Excel de l'état d'un bailleur (suite de FE-189, voir Q-PO-1263-6) ; le rapprochement des contributions en nature avec les
comptes 90/91 d'une balance (Q-PO-1264-4 : le suffixe de bailleur ne s'applique pas à la classe 9, voir D-1263-9).

**Sources** (`prospera-stories/referentiels/` et plan) : `sycebnl-amorce.json`, `mecanismes.suiviParBailleur` — **la seule
description de la convention** : « Le guide (p. 18) propose de suffixer le numéro de compte par un identifiant de bailleur ou de
sous-projet (ex. 245125 et 625225 pour le bailleur 25, 245142 et 625242 pour le bailleur 42) ; dans ce cas les états
financiers COMBINÉS sont obligatoires. Le plan publié prévoit aussi des comptes distincts par origine : 462 bailleurs, 463
État, 464 autres organismes ; 162, 163, 164 pour les fonds d'investissement ; note 9 « Fonds du bailleur » » ;
`plan-comptable-sycebnl.json` (1 130 comptes de 2 à 5 caractères : `2451` et `6252` y sont, `245125`, `24512`, `62525` n'y sont
pas) ; `etats-sycebnl-projets-smt.json` (tableau emplois-ressources p. 398 : `FA` « Fonds reçus, bailleurs », `FB` « second
bailleur », contrôle V = VI) ; `PLAN-LOT-9-2026-12-08.md` §5.2 (« Balance : le suffixe de bailleur » manque), §5.5 D-L9-2 (« le
suffixe de bailleur accepté à l'import et lu sur le compte racine ») ; `frontend-stories/FE-189.md` (contrat attendu, Q-PO-189-5,
tranchée par Fable le 16/12) ; `stories/STORY-1234.md` (D-1234-8 et 10 : `FB` « à compléter : suivi par suffixe, STORY-1263 ») ;
`stories/STORY-1232.md` (D-1232-8) ; `stories/STORY-1264.md` (« pour 1263 ») ; `stories/STORY-1250.md` (rattachement d'un compte
inconnu côté IA : voir D-1263-10).

## Pourquoi

Un projet financé par deux bailleurs rend des comptes à chacun : ce qu'il a versé, ce qui en a été fait, ce qui reste en caisse.
Le guide d'application propose, pour cela, de **suffixer le numéro de compte** : `2451` (matériel de transport) devient `245125`
pour le bailleur 25 et `245142` pour le bailleur 42. Aujourd'hui rien ne sait lire ce suffixe : `balance-service` accepte ces
numéros par hasard (référentiel `sycebnl@1.0` sans niveau de détail, rattachement au préfixe le plus court), sans jamais dire
que c'est un suffixe ; `bilan-service` les range par préfixe le plus long, sans savoir quel bailleur ils portent ; le tableau
emplois-ressources garde `FB` (« second bailleur ») vide, « à compléter par la STORY-1263 ». Le guide ajoute que, **dès qu'on
suffixe, les états COMBINÉS sont obligatoires** : la vue par bailleur ne remplace jamais la liasse, elle la complète.

## La convention de suffixe, telle que les sources la décrivent

- **Forme** : le numéro d'un compte suffixé est le **numéro d'un compte du plan** suivi, **sans séparateur**, de l'identifiant du
  bailleur (`2451` + `25` = `245125`). Les quatre exemples du guide ont un suffixe de **deux chiffres**.
- **Ce que les sources ne disent pas** : la longueur permise du suffixe, s'il peut être alphanumérique, s'il peut y avoir un
  séparateur, si le sous-projet se suffixe comme le bailleur, et comment lever l'ambiguïté quand `racine + suffixe` est lui-même
  un compte du plan. **Rien de cela n'est inventé** : ce sont les défauts D-1263-1 → 3, tous **« à valider par un
  expert-comptable »** (Q-PO-1263-1).

## Décisions retenues par défaut (contestables)

- **D-1263-1 — La convention retenue : racine du plan + suffixe de 1 à 4 chiffres, sans séparateur.** Un numéro se décompose
  en `(racine, suffixe)` quand `racine` est un compte **exact** du plan du référentiel (`planDeComptes`) et que le reste est
  1 à 4 chiffres. Un numéro qui est **lui-même** un compte du plan n'est jamais lu comme suffixé (`2451` est `2451`, pas
  `24` + `51`). Les 4 chiffres sont une borne technique (les exemples du guide en ont 2), pas une règle du guide. Un séparateur
  (`658100-BAI01`) ou des lettres ne sont **pas** reconnus comme suffixes (rien ne les décrit) ; ces numéros restent ce qu'ils
  sont aujourd'hui : acceptés tels quels par l'import (voir D-1263-2) et jamais attribués à un bailleur.
- **D-1263-2 — À l'import (`balance-service`) : aucun refus de plus, un « compte racine » de plus.** Le référentiel
  `sycebnl@1.0` n'a pas de `longueurCompteDetail` (D-1230-12 : le suffixe allonge les numéros) : tout numéro rattachable à une
  racine du plan est déposable, dont les suffixés. La story **ne resserre pas** cette acceptation (un cabinet à plan de travail de
  8 chiffres dépose aujourd'hui `60100000` : le refuser casserait ses imports) ; elle la **prouve** (un test nomme `245125`,
  `625242`) et ajoute une fonction pure `decomposerCompteSuffixe` (même règle des deux côtés) que le paquet SYCEBNL expose
  (`decomposerCompte`), pour que tout lecteur de balance nomme la racine et le suffixe.
- **D-1263-3 — Lever l'ambiguïté : un suffixe déclaré d'abord, puis la racine la plus longue.** Quand plusieurs
  décompositions sont possibles (`245125` = `2451` + `25` = `245` + `125` = `24` + `5125`), on retient celle dont le suffixe est
  **déclaré** pour le dossier (registre des bailleurs, D-1263-4), la racine la plus longue d'abord ; sans suffixe déclaré
  qui s'applique, la racine la plus longue, **sans bailleur** (le numéro est « non affecté », D-1263-6). Limite connue : un
  suffixe qui compose un compte du plan (suffixe `1` sur `245` → `2451`) est indiscernable du compte du plan : il est lu comme le
  compte du plan. Le cabinet choisit des suffixes de deux chiffres ou plus ; la création d'un bailleur ne peut pas le vérifier
  (elle ne connaît pas les racines que la balance utilisera).
- **D-1263-4 — Le registre des bailleurs du dossier (`bilan-service`, module `ebnl`, `bailleurs/`).** Une collection neuve
  `ebnl_bailleurs` (plans C13 d'effacement et d'export), `DossierScopedRepository`, une entrée par bailleur :
  `{ code, nom, suffixe, creePar, creeLe, modifiePar, modifieLe }`. Routes `GET|POST /dossiers/{dossierId}/ebnl/bailleurs`
  et `PATCH …/bailleurs/{id}`, gardées comme les autres routes `ebnl` (jeton, `TENANT_ADMIN` ou `TENANT_USER`, accès au bilan,
  portée du dossier). **Aucun droit neuf.** Dossier non EBNL → `409 BAILLEURS_HORS_EBNL`. Pas de suppression (FE-189 : GET, POST,
  PATCH) : retirer un bailleur se fait en changeant son suffixe ; ses comptes deviennent « non affectés ». Le registre des
  donateurs (art. 17) reste distinct : un donateur est une personne qui verse, un bailleur est un financeur suivi par suffixe ;
  le rapprochement des deux n'est pas dans cette story (Q-PO-1263-5).
- **D-1263-5 — Les codes des bailleurs : `FA`, `FB`, puis `B3`, `B4`…** FE-189 écrit `code: FA | FB | …` ; le tableau emplois-
  ressources du JO n'a que `FA` et `FB`. Le code est attribué **dans l'ordre de création** et ne change plus. Au-delà de deux,
  `B3`, `B4`… (invention de Prospera, nommée comme telle : le JO ne va pas plus loin). **Le tableau combiné ne change pas** : `FB`
  y reste nul et `FA` y garde la somme des fonds reçus (la liasse figée est inchangée, mutation exigée) ; la ventilation
  par bailleur est dans la vue par bailleur seulement.
- **D-1263-6 — Une ligne sans bailleur connu est « non affectée », jamais attribuée au hasard (Q-PO-189-5, confirmée par Fable
  le 16/12).** Sont non affectés : un compte sans suffixe ; un compte dont le suffixe n'est déclaré pour aucun bailleur
  (nommé en plus dans `suffixesNonDeclares`, l'« avertissement nommé » de FE-189, jamais un refus muet) ; un numéro ambigu sans
  suffixe déclaré (D-1263-3). Aucune clé de répartition. Le cabinet répartit (en suffixant) ou corrige la balance.
- **D-1263-7 — Les états par bailleur sont une vue de lecture, par une route, jamais dans la liasse.** `GET
  /dossiers/{dossierId}/ebnl/par-bailleur?jeuEtatsId=` lit les soldes N et N-1 **du jeu** (comme l'exécution budgétaire de 1262 :
  quel que soit son statut, une liasse figée se relit à l'identique), recompose le **tableau emplois-ressources** du projet
  (le paquet `etats-sycebnl-projets@1.0`, via `projetEbnl.paquet`) **une fois par bailleur** sur les seules lignes de son
  suffixe, ramenées à leur racine, plus une fois sur les lignes non affectées, et rend le tableau **combiné** de la liasse. La
  forme est celle de `parBailleur` de FE-189 (contrat ci-dessous), **servie à une route** et non dans `LiasseDto` (même raison
  qu'en 1262 et 1264 : le cycle de modules, et une liasse figée ne doit pas changer d'octet). Aucune écriture, aucun nouveau
  jeu d'états.
- **D-1263-8 — Le tableau est additif : la somme exacte, et un contrôle nommé.** Chaque ligne de détail du tableau est une somme
  sur les comptes, chaque total une combinaison linéaire : **total des bailleurs + non affecté = combiné, ligne par ligne, au
  franc**. La vue le **contrôle** et publie `controleSomme: { ok, ecarts: [{ code, ecart }] }` : un écart (qui ne peut venir que
  d'un défaut) est nommé, jamais absorbé. La trésorerie n'étant pas séparée par origine des fonds (limite du guide, D-1234-4),
  celle d'un bailleur est celle de **ses** comptes de trésorerie suffixés ; les comptes de banque sans suffixe restent « non
  affectés », et le contrôle V = VI d'un bailleur dit l'écart tel qu'il est.
- **D-1263-9 — Hors 1263 : la classe 9.** Les contributions en nature (comptes 90/91) ne se suivent pas par bailleur dans
  les sources ; `ContributionsService` ne lit toujours aucun solde. La comparaison avec les comptes 90/91 d'une balance
  (Q-PO-1264-4) reste une suite, non demandée ici.
- **D-1263-10 — Rapport avec STORY-1250 (poste 2, `prospera-ia-service`).** 1250 propose, côté IA, le compte du plan d'un compte
  **inconnu**. Un compte suffixé d'un dossier SYCEBNL n'est pas inconnu (il se décompose) : 1250 ne le verra pas comme tel
  tant que l'import l'accepte, et rien ici ne le modifie. Si le poste 1 resserre un jour l'acceptation SYCEBNL, 1250 devra
  recevoir la décomposition (`decomposerCompte`) pour ne pas proposer un rattachement à un suffixe. Aucun recoupement de code.
- **D-1263-11 — Le rattachement à la table de passage se fait sur la racine (`bilan-service`).** Pour un paquet SYCEBNL,
  `TableDePassageService.mapComptes` cherche le poste (et les surcharges) sur la **racine** du numéro (D-1263-1) et non plus sur
  son préfixe le plus long ; le résultat garde le numéro **tel qu'écrit** (`compte`) ; la racine n'est pas ajoutée au résultat (le contrat des rattachements ne change pas). Un compte
  sans décomposition se range comme avant. Une surcharge `COMPTE` posée sur `2451` vaut donc aussi pour `245125`.
- **D-1263-12 — Branches.** `bilan-service` : empilée sur `origin/MNV-1264` (module `ebnl` des stories 1262 et 1264, PR #231 puis
  #236 ; **base `MNV-1264`**, « à rebaser sur `dev` après #231 puis #236 ») ; fichiers de `a-ecarts-lot9-v2` (A) **non touchés**
  (`bilan/referentiel` n'est touché que par un export de plus dans `etats-projet-sycebnl.ts`, voir le corps de la PR).
  Fichiers communs touchés : `ebnl.module.ts`, `bilan.module.ts` (une ligne d'export de `EtatsSycebnlLoader`), plans C13,
  `openapi.json`, compteurs des gardes de portée. `balance-service` : depuis `origin/dev`, base `dev` ; la branche
  `MNV-1239` (#215) touche `profil-societe` et les indicateurs, pas `referentiel`.

## ⚠ Contrats (annoncés avant les PR de code)

**`bilan-service`** — trois routes neuves sous `/api/v1/dossiers/{dossierId}/ebnl`, une de lecture :

- `GET /bailleurs` → `{ bailleurs: [{ id, code: FA | FB | B3…, nom, suffixe, creePar, creeLe, modifiePar, modifieLe }] }` (ordre
  de création).
- `POST /bailleurs` `{ nom, suffixe }` → `201` ; `PATCH /bailleurs/{id}` `{ nom?, suffixe? }` → `200`. `nom` : texte rogné, 1 à
  120 caractères ; `suffixe` : 1 à 4 chiffres, **pas tout en zéros** (Q-PO-1263-7), unique dans le dossier. Refus : `422 BAILLEUR_INVALIDE` (`details: [{ champ, code,
  raison }]`, codes `NOM_VIDE`, `NOM_TROP_LONG`, `SUFFIXE_VIDE`, `SUFFIXE_FORME`, `SUFFIXE_EN_DOUBLE`), `404 BAILLEUR_INTROUVABLE`,
  `409 BAILLEURS_HORS_EBNL`, `409 BAILLEUR_CONCURRENT` (course perdue sur l'unicité du suffixe). L'auteur (`creePar`,
  `modifiePar`) est le `sub` du jeton : l'écran affiche « par Prénom Nom ».
- `GET /par-bailleur?jeuEtatsId=` → `{ exercice, jeuEtatsId, parBailleur: null | { paquet, bailleurs: [{ code, nom, suffixe,
  ressources, emplois: { FE, FF, … }, debut, encaisseCalculee, fondsFin, controleVVI: { ok, ecart }, tableau }], nonAffecte: {
  montant, comptesTotal, comptes: [{ compte, racine, poste, montant }], tableau }, combine, suffixesNonDeclares: [{ suffixe,
  comptes }] (sans les suffixes tout en zéros, Q-PO-1263-7), controleSomme: { ok, ecarts } }, motif }`. `ressources` = `GR`, `debut` = `GW`, `encaisseCalculee` = `GX`, `fondsFin`
  = `GY`, `controleVVI` = `GZ`, `emplois` = les lignes de détail `EMPLOI` (code → montant) ; `tableau`, `combine` = la forme de
  `projetEbnl.tableauEmploisRessources` (inchangée) ; montants en unités mineures × 100 comme les états ; `comptes` plafonné à
  200 (le total est dans `comptesTotal`). `parBailleur: null` avec `motif: AUCUN_BAILLEUR` (aucun bailleur déclaré) ou
  `PAS_DE_TABLEAU_EMPLOIS_RESSOURCES` (une association : les états par bailleur se lisent sur le tableau du projet). Refus : `404 JEU_ETATS_INTROUVABLE` (jeu d'une autre
  organisation compris), `409 PAR_BAILLEUR_HORS_SYCEBNL`, `409 BAILLEURS_HORS_EBNL`. `LiasseDto` **ne change pas**.

**`balance-service`** — aucune route, aucun refus de plus. Le paquet de référentiel `sycebnl@1.0` expose `decomposerCompte(compte)` →
`{ racine, suffixe } | null` (sans suffixe déclaré : la racine la plus longue) ; l'import accepte les numéros suffixés
(prouvé, D-1263-2). **→ A (FE-189, porté par C)** : lire ces routes ; `suffixesNonDeclares` est l'avertissement nommé,
`nonAffecte` la colonne « Non affecté ». **→ B** : aucune demande (1250 : voir D-1263-10).

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1263-1** — la convention (D-1263-1 → 3) : **à valider par un expert-comptable** (suffixe de 1 à 4 chiffres sans
  séparateur ; lettres et séparateur non reconnus ; ambiguïté levée par le suffixe déclaré puis la racine la plus longue).
  Défaut : cela.
- **Q-PO-1263-2** — codes `FA`, `FB`, `B3`… (D-1263-5) : le JO ne connaît que `FA` et `FB`. Défaut : cela.
- **Q-PO-1263-3** — un suffixe qui compose un compte du plan (D-1263-3) : indiscernable, lu comme le compte du plan. Défaut : cela
  et le cabinet prend un suffixe de deux chiffres ou plus.
- **Q-PO-1263-4** — trésorerie par bailleur : seuls les comptes de trésorerie suffixés (D-1263-8). Défaut : cela.
- **Q-PO-1263-5** — rapprocher bailleur et donateur du registre (art. 17) : non, deux objets (D-1263-4). Défaut : cela.
- **Q-PO-1263-6** — export PDF et Excel de l'état d'un bailleur et du combiné (FE-189) : non fait ici, la route sert les chiffres
  que les exports liront ; à ouvrir avec FE-189. Défaut : cela.
- **Q-PO-1263-7** (ajoutée à l'intégration) — un numéro du plan complété par des zéros (`521100` = `5211` + `00`) se lit comme un
  suffixe `00` non déclaré. Défaut proposé : il est « non affecté » et nommé dans `suffixesNonDeclares`. **Tranchée par Fable le
  21/12 : CHANGÉE.** Les cabinets d'Afrique de l'Ouest complètent couramment les comptes à 6 ou 8 chiffres par des zéros
  (D-1263-2 : `60100000`) : nommer `00` ou `0000` noierait le vrai avertissement (un suffixe `99` non déclaré, faute de frappe).
  Règle : (a) un suffixe non déclaré fait **uniquement de zéros** (`^0{1,4}$`) laisse la ligne « non affectée », comptée dans
  `nonAffecte` (bailleurs + non affecté = combiné, AC-5), mais **n'est pas nommé** dans `suffixesNonDeclares` ; tout autre suffixe
  non déclaré reste nommé ; (b) `decomposerCompte` / `decomposerCompteSuffixe` **inchangées** (`521100` → racine `5211`, suffixe
  `00`) : le filtre ne porte que sur la liste ; aucun changement pour B ; (c) `POST` ou `PATCH` d'un bailleur au suffixe tout en
  zéros → `422 BAILLEUR_INVALIDE`, code `SUFFIXE_FORME` (sinon tous les comptes complétés seraient attribués à ce bailleur, en
  silence). **Limite** : un bailleur ne peut pas porter un suffixe fait de zéros (`0`, `00`, `000`, `0000`).

## Critères d'acceptation

- **AC-1 (import)** : une balance SYCEBNL portant `245125` et `245142`, `625225` et `625242` est acceptée par le contrôleur de comptes
  du paquet réel (`sycebnl@1.0`) ; un numéro dont aucune racine n'est au plan (`004525`) reste refusé ; les autres référentiels
  (`syscohada-revise`) gardent leur règle (un suffixe n'y est pas lu).
- **AC-2 (décomposition)** : `245125` → racine `2451`, suffixe `25` ; `2451` → racine `2451`, sans suffixe (un compte du plan n'est
  jamais suffixé) ; suffixe déclaré préféré à la racine la plus longue ; séparateur, lettres, suffixe de plus de 4 chiffres → `null` ;
  la même règle des deux côtés (copies, même suite de tests).
- **AC-3 (table de passage)** : sous `sycebnl@1.0`, `245125` est rattaché au poste de `2451`, jamais à un préfixe plus long qu'un
  suffixe fabrique ; une surcharge `COMPTE` sur `2451` vaut pour `245125` ; hors SYCEBNL, rattachement inchangé.
- **AC-4 (registre)** : création, lecture, modification, par dossier et par organisation (un autre dossier, une autre
  organisation ne les voit pas) ; refus nommés ; code `FA`, `FB`, `B3` dans l'ordre ; suffixe en double refusé ; suffixe fait de zéros (`00`) refusé à la
  création et à la modification (`422 BAILLEUR_INVALIDE`, `SUFFIXE_FORME`, Q-PO-1263-7) ; dossier non EBNL refusé ;
  auteur et date.
- **AC-5 (états par bailleur)** : le tableau d'un bailleur est la somme **exacte** des lignes de son suffixe ; la somme des
  bailleurs et du non affecté vaut le combiné, ligne par ligne ; le combiné est celui de la liasse.
- **AC-6 (non affecté)** : un compte sans suffixe, ou au suffixe non déclaré, est non affecté et jamais attribué ; le suffixe
  non déclaré est nommé dans `suffixesNonDeclares`, **sauf s'il est fait de zéros** (Q-PO-1263-7) : `521100` est non affecté et
  absent de la liste, `521199` est non affecté et nommé (`99`).
- **AC-7 (liasse figée)** : la liasse figée (snapshot, empreinte) est inchangée par la lecture ; la route n'écrit rien ; `LiasseDto`
  inchangé.
- **AC-8 (isolation)** : un jeu d'une autre organisation → `404` ; la lecture ne sort jamais les bailleurs d'une autre organisation ou d'un
  autre dossier.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, tests unitaires (règles pures, décomposeur, service, contrôleur) dans les deux dépôts, mutations rouges sur
chaque assertion ci-dessus. **À prouver sur le poste 1** : tests avec vrai MongoDB (index uniques de `ebnl_bailleurs`, isolation),
`docker compose up` (câblage de `BailleursController`, `ParBailleurService`, `EtatsSycebnlLoader` exporté), e2e `instance-c13`
(14 objets) et de portée du collaborateur, `dossier-scope.invariant` rejoué en LF, `openapi.json` à régénérer après rebase.

## Livraison (poste 2)

PR de code : **balance-service #219** (`MNV-1263`, tête `cb0c4c25`, base `dev`) et **bilan-service #237** (`MNV-1263`, tête
`a849dc0b`, base `MNV-1264` : à rebaser sur `dev` après #231 puis #236), non fusionnées.

- **Écarts à la fiche** : le motif sans vue d'une association est `PAS_DE_TABLEAU_EMPLOIS_RESSOURCES` (et non
  `FAMILLE_ASSOCIATION` : la route ne juge pas la famille, elle constate qu'il n'y a pas de tableau) ; la table de passage ne
  publie pas la racine (le contrat des rattachements, lu par beaucoup de producteurs, ne change pas) ; **le rangement du
  tableau emplois-ressources reste celui de la liasse** (préfixe le plus long sur le numéro écrit) : le même pour le combiné et
  pour chaque bailleur, donc la somme est exacte par construction ; sa lecture par la racine est une suite (le défaut ne se voit
  que si un suffixe compose un compte plus long du tableau, ce que `controleSomme` ne peut pas détecter, la liasse étant juge et
  partie). Fichiers communs touchés : `ebnl.module.ts`, `bilan.module.ts` (une ligne), `table-de-passage.service.ts`,
  `etats-projet-sycebnl.ts` (+ `posteDuCompte`), plans C13, gardes de portée (46 contrôleurs dont 40 niches ; e2e 40 et 28),
  `openapi.json` (+587 lignes). Aucun fichier de `a-ecarts-lot9-v2`.
- **Prouvé sans Docker** : eslint (prettier `endOfLine auto`), `tsc --noEmit`, `nest build` dans les deux dépôts, `openapi.json`
  régénéré (10/10). Balance : 1 suite neuve, 8 tests verts ; `referentiel` + `balance` : 74 suites vertes sur 81, les 7 autres sont
  l'environnement (2 binding Kafka ; `referentiel-assets-coherence`, rouge aussi sur `origin/dev` ; 4 suites xlsx et export
  en dépassement de délai sous charge, **rejouées seules : 87 verts**). Bilan : 7 suites neuves, 40 tests verts ; ebnl +
  instance-c13 + gardes + table de passage + referentiel + jeu-etats : 111 suites vertes de 122 au premier passage, les 11
  autres étant 2 binding Kafka, `dossier-scope.invariant` « ApiParam » (CRLF), `export-c13.spec` (corrigé, 31/31) et 7 délais
  sous charge **rejoués seuls : 7 suites vertes**. Mutations rouges : 7 en balance, 17 en bilan (racine de la table de passage
  ignorée ou lue hors SYCEBNL ; ligne sans bailleur attribuée ; ligne non affectée perdue ; contrôle de somme toujours vert ;
  suffixe non déclaré non nommé ; plafond ; suffixe d'un autre bailleur ; lecture qui modifie les soldes ; combiné qui n'est plus
  celui de la liasse ; organisation perdue ; dossier non EBNL admis ; suffixe en double ; code du rang ; 5 chiffres ; compte du
  plan lu comme suffixé).
- **Reste au poste 1** : tests avec vrai MongoDB (index uniques de `ebnl_bailleurs`, isolation organisation et dossier),
  `docker compose up` (câblage de `BailleursController`, `ParBailleurService`, `EtatsSycebnlLoader` exporté), e2e
  `instance-c13` (14 objets) et de portée du collaborateur, `dossier-scope.invariant` et `referentiel-assets-coherence` en LF,
  `openapi.json` à régénérer après rebase (conflits attendus avec `MNV-1239` sur `bilan.module.ts`, `plan-d-*.ts`), suites Kafka
  (`balance.module.spec`, `controles.module.spec`, `declaration-deposee-consumer.bootstrap.spec`, `referentiel-catalogue.spec`).
- **Pour FE-189** : la route `par-bailleur` sert `ressources`, `emplois`, `debut`, `encaisseCalculee`, `fondsFin`,
  `controleVVI`, `nonAffecte`, `combine`, `suffixesNonDeclares` ; les exports PDF et Excel par bailleur (Q-PO-1263-6) restent à
  faire. **Pour 1250** : voir D-1263-10.

## Livraison (poste 1, intégration du 21/12/2026)

**balance-service #219 fusionnée** (rebase) → `dev` `836a23c` (arbre identique au SHA testé `5d338d1`), puis **bilan-service #237
fusionnée** → `dev` `9fc92a3` (arbre identique au SHA testé `844ef5c`). Aucune des deux ne dépend du code de l'autre (la fonction
`decomposerCompteSuffixe` est copiée des deux côtés) ; titres sans `[poste 2]` ; commentaires « Preuves locales (sans CI GitHub) ».
Balance rebasée sur `dev` `2ec517f` sans conflit ; bilan rebasée par `rebase --onto origin/dev b99d5f9` (`b99d5f9` = ancienne tête
de `MNV-1264`, vérifiée dans l'historique de la branche) sur `dev` `986bc70`.

- **Conflits résolus à la source (bilan)** : `BailleursController` est le **47ᵉ contrôleur, 41ᵉ niché** (`dossier-scope.invariant`)
  et porte les comptes à **41 contrôleurs, 29 hors consolidation** (portée du collaborateur) ; `bilan.module.ts` garde les deux
  exports (`PortExecutionBudgetaire` et `EtatsSycebnlLoader`) ; `etats-projet-sycebnl.ts` garde les cumuls saisis et `posteDuCompte` ;
  `openapi.json` pris de `dev` puis régénéré (+587, additif). `openapi.json` de balance : inchangé.
- **Défaut de STORY-1237, déjà sur `dev`, corrigé dans #237** : le contrôleur de `PUT …/bilan/etats/{id}/complements` ne
  transmettait pas `projet` au service. L'API répondait 200 et perdait `H`, l'attestation du premier exercice et la reprise des
  cumuls : **la liasse d'un projet SYCEBNL ne pouvait pas être figée par l'API** (`422 LIASSE_NON_VALIDABLE`). Les tests de 1237
  appelaient le service directement. Trouvé par `gate-1263`, corrigé, test du contrôleur **rouge sur l'ancien code**. Contrat
  inchangé (`projet` y était déjà décrit).
- **Défaut de 1263 corrigé** : le tableau de chaque bailleur disait `premierExerciceAtteste: false` alors que le combiné disait
  `true` ; l'attestation vaut pour le projet entier et chaque tableau la porte. Test neuf, mutation rouge.
- **Preuves balance** (Node 24) : lint, `tsc`, build 0 ; unitaires 338 suites, 6 912 verts (2 suites sautées sans `MONGO_URI`) ; e2e
  42 suites, 2 661 ; `gate-1263` **11/11** (les quatre numéros du guide acceptés, rangés et relus tels quels ; `004525` refusé en
  nommant `sycebnl@1.0` ; `60100000` toujours accepté ; dossier SN inchangé) ; `decomposer-1263` **9/9** dans l'image de production.
- **Preuves bilan** : lint 0, typecheck 0, build 0 ; unitaires 460 suites, 16 042 verts, 6 sautés : chaque suite est verte dans au moins un des deux passages complets, qui ont eu chacun un seul rouge par délai sous charge, différent à chaque fois, dans des fichiers non touchés (`rendu-excel` AC-4, `homogeneisation.regles` « à la borne »), tous deux verts rejoués seuls ; e2e 54 suites, 4 181/4 181 ; **MongoDB réel** (`mongo:7`, sur `6943da8`, avant les deux correctifs, qui ne touchent pas
  au dépôt) : 9 suites, 46/46, dont `test/mongo/bailleurs-ebnl.mongo-spec.ts` 6/6 (neuf : index uniques, dix créations
  simultanées, même suffixe disputé, isolation organisation et dossier) ; **pile `grp-c-1263`** (`scripts/recette/1263/`, images
  de production, sur `844ef5c`) : `docker compose up`, 0 erreur de dépendance, **`gate-1263` 30/30** : dossiers, exercices et
  balances validées lus sur Kafka, vrai jeu d'états, FA et FB recomposés, suffixe 99 nommé, bailleurs + non affecté = combiné sur
  37 lignes, liasse figée et empreinte inchangées par la lecture, association, hors EBNL, isolation, course.
- **Reste** : FE-189 (écran et exports PDF et Excel par bailleur, Q-PO-1263-6). Aucune demande → B ni → D.

## Correctif Q-PO-1263-7 (poste 1, 21/12/2026)

Verdict de Fable appliqué par un correctif de `bilan-service` (module `ebnl` : `par-bailleur.ts`, règles du bailleur), branche
depuis `dev` `9fc92a3`. `balance-service` : rien (la décomposition ne change pas).

**Fusionné le 23/12/2026** : bilan-service #238 → `dev` `c98dddc`, sans CI GitHub (preuves locales sur `d84f1fc`) :

- lint, tsc et build à 0 ; unitaires 459 suites sur 460, `rendu-excel` (délai de 5 s dépassé sous charge) verte seule, 8/8 ;
  e2e 54 suites, 4 181 tests ; vrai MongoDB 9 suites, 46/46 ; client Kafka natif (image Linux) 8 suites, 69/69 ;
- tests neufs rouges sur l'ancien code (3), verts après ;
- pile réelle, `gate-1263` **31/31** : POST `00` et PATCH `0000` → 422 `SUFFIXE_FORME` ; `521100` non affecté mais pas nommé,
  `521199` nommé ; bailleurs + non affecté = combiné sur 37 lignes.

## Amendement du 24/12/2026 : les bailleurs du jour du gel sont scellés dans la liasse

Écrit par A pour C, à la demande de C, en écrivant l'écran FE-189. bilan-service #251 (`c-ebnl-suivi-corrections`,
**brouillon** : lot de tests déposé, résultat non connu ; vrai MongoDB et recette réelle à jouer par C). C remet la PR sur
`dev` après #250 et régénère `openapi.json`. L'écran (front #162) se fusionne après elle.

- **Le défaut** : la vue par bailleur d'une liasse figée lisait le registre du jour. Changer un nom ou un suffixe, ou ajouter
  un bailleur, changeait le tableau d'une liasse déjà validée.
- **Au gel**, la liste `{ code, nom, suffixe }` est rangée dans la liasse figée, à côté de l'exécution budgétaire : l'empreinte
  la couvre. SYCEBNL seulement. Elle est lue avant la transaction, par un port (`bilan` n'importe pas `ebnl`).
- **`GET …/par-bailleur`** lit cette liste quand la liasse en porte une (liste vide : `AUCUN_BAILLEUR`), sinon le registre.
  Rouvrir la liasse revient au registre du jour. Une liasse figée avant ce changement lit le registre, comme avant.
- **Pas de `409` sur le registre** : un bailleur appartient au dossier, pas à un exercice ; il reste modifiable.

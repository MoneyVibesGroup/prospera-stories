# STORY-1237 : la liasse SYCEBNL figée et versionnée, exportée en PDF et en XLSX

Status: done — fiche écrite le 2026-12-16 **avant le code** ; livrée le 2026-12-17 : bilan-service #230 (`dev`
`e2206e4`), sans CI GitHub, sur preuves locales.

**Épic :** EPIC-285 (`epics-sycebnl-2026-12-09.md`). **Points :** 5. **Lot :** 9 (plan §5.3, n° 15). **Risque :** R3.
**Dépôt :** `bilan-service` seul. **Dépend de :** STORY-1232 (paquet d'états des associations, pont
`référentiel@version|famille` ; bilan-service #221) ; STORY-1233 (système `SN` | `SMT`, règle de l'art. 6,
`LiasseDto.systemeEbnl` ; #223) ; STORY-1234 (projets : `LiasseDto.projetEbnl`, colonnes cumulées laissées à
compléter avec une balance N-1 ; #225, `dev` `bfe0ef8`).
**Débloque :** FE-180 (onglet « Liasse » du dossier EBNL), STORY-1238 (recette SYCEBNL), STORY-1262 → 1264 (leurs blocs
se figent et s'exportent par le même chemin).

**Sources** : `acte-sycebnl-articles.json` (art. 4 : le jeu complet, « un tout indissociable » ; art. 6 : la règle de
taille ; art. 13 : la réconciliation) ; `etats-sycebnl-projets-smt.json` (tableau emplois-ressources p. 398 : colonnes
« solde cumulé début exercice N », « exercice N », « solde cumulé fin exercice N ») ; fiches 1232 (D-1232-2 : « la
version du paquet d'états sera figée avec la liasse par STORY-1237 »), 1233 (D-1233-8 : « la liasse figée et l'épingle du
système »), 1234 (D-1234-5 : « la liasse N-1 figée, STORY-1237, les fournira ») ; plan du lot 9, §5.2 (« Liasse : export
figé PDF et XLSX ») et D-L9-3 (« la règle appliquée s'affiche »).

## Pourquoi

Le gel d'un jeu d'états (`POST …/bilan/etats/:id/valider`) et l'export (`GET …/bilan/export/etats/:jeuEtatsId`) existent
depuis les stories 065 et 073 : la liasse entière se fige dans un snapshot immuable et numéroté, et l'export la restitue
sans recalcul. Une liasse SYCEBNL y passe déjà, mais trois choses lui manquent :

- **le paquet d'états n'est pas scellé** : le snapshot porte `sycebnl@1.0` et son checksum, pas le paquet
  (`etats-sycebnl-associations@1.0`, `…-smt@1.0`, `…-projets@1.0`) qui a donné le TFT, les notes et les tableaux ;
- **le document exporté est muet** sur ce que SYCEBNL ajoute : le système appliqué et la règle de l'art. 6 (D-L9-3), le
  tableau emplois-ressources, la réconciliation de trésorerie d'un projet ;
- **les colonnes cumulées du tableau emplois-ressources** restent `null` dès qu'une balance N-1 existe.

## Décisions retenues par défaut (contestables)

- **D-1237-1 — Un seul geste de gel, celui de toutes les liasses.** Pas de route neuve : une liasse SYCEBNL se fige par
  `POST …/valider` (contrôles bloquants, snapshot append-only numéroté, `liasse.etat.change` `FIGEE`), se rouvre par
  `POST …/rouvrir` (motif exigé) et se re-fige en version N+1. Chaque version s'exporte par
  `GET …/bilan/export/etats/:jeuEtatsId?format=pdf|xlsx[&version=N]`, nommée `liasse-<exercice>-vN`. **Q-PO-1237-1**
  (défaut : ce chemin commun ; une route « liasse SYCEBNL » à part ferait deux chemins de gel).
- **D-1237-2 — Le paquet d'états est scellé avec la liasse.** Un bloc `etatsEbnl` neuf, facultatif, est produit pour
  toute liasse d'un dossier `EBNL` servie par un paquet d'états : `{ paquet: 'code@version', checksum: sha256 de
  l'artefact vérifié au chargement, famille: ASSOCIATION | PROJET, systeme: SN | SMT }`. Comme il est dans la liasse, le
  snapshot le fige et l'empreinte du snapshot le couvre. Absent pour toute autre liasse (aucune clé `null` inventée).
- **D-1237-3 — Le système est épinglé par le gel.** Une version figée garde son `systemeEbnl` (déclaration, règle,
  système appliqué, motif) tel qu'il était au gel, même si la décision d'axes du dossier change ensuite ; un brouillon,
  lui, suit la décision du jour (D-1233-8). **Q-PO-1237-2** (défaut : épingle par le snapshot ; on ne stocke pas le
  système sur le jeu).
- **D-1237-4 — Les colonnes cumulées du tableau emplois-ressources viennent de la liasse N-1 figée.** Pour un projet
  dont la balance N-1 existe (`ouvertureN1: BALANCE`) et dont l'exercice N-1 est **désigné** (`bornesN1.exerciceId`), le
  moteur cherche, dans le même dossier, la **dernière version figée** d'un jeu de cet exercice qui porte un `projetEbnl`.
  Trouvée : pour chaque ligne de flux (avant `FU`), `cumulDebut(N)` = `cumulFin(N-1)` de la ligne de même code, et
  `cumulFin(N)` = `cumulDebut(N)` + `montantN` ; une ligne dont le `cumulFin(N-1)` est `null` reste `null`. Le tableau dit
  sa source : `cumulsDepuis: { jeuEtatsId, version, exercice } | null`. Introuvable (N-1 non figée, comparatif anonyme,
  N-1 au SMT) : les cumuls restent `null`, « à compléter », comme en 1234. Le gel de N fige les cumuls lus ce jour-là ;
  une N-1 re-figée plus tard ne réécrit pas une version N déjà figée. **Q-PO-1237-3** (défaut : cette règle ; la ligne se
  retrouve par son code, la dernière version figée fait foi).
- **D-1237-5 — L'export dit ce qui est SYCEBNL, sans branche sur le référentiel.** Le modèle d'export ajoute, s'ils sont
  présents dans la liasse (et seulement alors) :
  - en métadonnées : « Paquet d'états » (`code@version`), son checksum, « Système appliqué » (normal ou SMT) ;
  - une section « Système et règle de taille (art. 6) » : déclaration, système appliqué, motif, seuil, chaque ressource
    (N, N-1, dépassement), totaux N et N-1 ;
  - une section « Tableau emplois-ressources » : code, poste, cumul début, exercice N, cumul fin, statut, et la source
    des cumuls ; puis « Hors tableau » (écart V = VI nommé) s'il y a lieu ;
  - une section « Réconciliation de trésorerie » (art. 13) : lignes, statut, contrôle `G` face à la trésorerie de fin.
  Un `null` s'imprime « à compléter », jamais 0. Une liasse SYSCOHADA, CIMA, SFD ou un projet sans ces blocs sort
  exactement comme avant (non-régression). L'invariant P7 tient : le modèle itère sur les blocs reçus et n'écrit aucun
  code de référentiel.
- **D-1237-6 — Le registre des donateurs n'est pas joint à la liasse.** Il a son propre export (STORY-1235 : PDF et
  XLSX, mention « brouillon » tant qu'une écriture est à signer, pied de l'art. 17) ; le joindre exigerait de le figer
  avec la liasse, ce que l'art. 17 ne demande pas. **Q-PO-1237-4** (défaut : non joint ; l'écran FE-180 propose les deux
  exports côte à côte).
- **D-1237-8 — Choix de Fable du 16/12 (Q-PO-1234-4 et 1234-5, précisions pour 1237), appliqués.**
  - **Premier exercice attesté.** `SUPPOSEE_NULLE` se déduit de la seule absence de balance N-1. Au gel de la liasse
    d'un projet sans balance N-1, le cabinet doit **attester** qu'il s'agit du premier exercice du projet, ou fournir
    N-1. L'attestation est un complément du jeu (`PUT …/complements`, `projet.premierExercice: true`), recopié dans le
    snapshot avec son auteur et sa date ; la liasse la rend (`tableauEmploisRessources.premierExerciceAtteste`,
    `null` quand une balance N-1 existe). Attester avec une balance N-1 : 422 `COMPLEMENT_NON_COMPLETABLE`.
  - **`H` se saisit, et un gel sans `H` est refusé.** Les lignes de la réconciliation que le paquet déclare hors
    balance (`lecture: A_COMPLETER`, aujourd'hui `H`, paiements en instance) se saisissent par
    `projet.reconciliation: [{ code, montant }]` (entier, 0 accepté) ; la ligne devient `CALCULE` avec le motif « saisi
    par le cabinet » et `I` = `G` − `H` se calcule. Toute autre ligne est refusée (422 `COMPLEMENT_NON_COMPLETABLE`).
    Valider une liasse de projet dont une telle ligne est vide, ou sans attestation quand l'ouverture est supposée
    nulle, rend 422 `LIASSE_NON_VALIDABLE`, le message nommant `RECONCILIATION_A_COMPLETER` (`H`) ou
    `PREMIER_EXERCICE_NON_ATTESTE` (art. 4 et 13, même logique que Q-PO-189-2).
  - **`ESTIME` s'imprime avec son motif.** La liasse figée et son export rendent le statut et le motif de chaque ligne
    du tableau emplois-ressources et de la réconciliation : `FA`, `FC`, `FD` passent en `ESTIME` quand 163, 463, 4693,
    164, 464 ou 4694 bougent (lot bilan en parallèle, Q-PO-1234-3 changée), et `B`, `D` en héritent.
- **D-1237-7 — Hors 1237.** L'exécution budgétaire (1262), les états par bailleur (1263), les contributions en nature
  (1264) : leurs blocs entreront dans la liasse, donc dans le gel, et leur section d'export se posera dans le même
  module. Les écrans (FE-180). Le défaut connu du moteur (poste présent en N-1 et absent de N).

## Critères d'acceptation

1. **Scellement** : la liasse d'un dossier `EBNL` porte `etatsEbnl` (association SN, association SMT, projet SN, projet
   SMT : le bon paquet, son sha au manifeste, la famille et le système) ; une liasse SYSCOHADA n'en porte pas. Le gel le
   recopie dans le snapshot et l'empreinte du snapshot change si on l'altère.
2. **Épingle** : un jeu figé au SMT puis dont la décision passe à `SN` rend, à la consultation et à l'export de sa
   version, le système d'alors ; un brouillon rend celui du jour.
3. **Cumuls** : projet N+1 avec N figée → `cumulDebut(N+1)` = `cumulFin(N)` ligne à ligne, `cumulFin` = début + N,
   `cumulsDepuis` nomme le jeu, la version et l'exercice ; N rouverte puis re-figée → le brouillon N+1 suit la nouvelle
   version ; sans N-1 figée, comparatif anonyme ou N-1 sans `projetEbnl` → `null`, `cumulsDepuis: null` ; premier
   exercice → début 0, fin N (inchangé).
4. **Export** : PDF et XLSX d'une liasse d'association, d'association au SMT et de projet portent les métadonnées et les
   sections de D-1237-5 ; un `null` s'imprime « à compléter » ; brouillon nommé `…-brouillon` et marqué non figé, version
   nommée `…-vN` ; la version `N` exportée après un changement de décision garde son système ; une liasse SYSCOHADA a
   exactement les sections d'avant.
5. **Choix de Fable** : projet sans N-1 non attesté, ou `H` vide → 422 `LIASSE_NON_VALIDABLE` nommant la cause ; `H`
   saisi à 0 et attestation posée → gel accepté, saisies dans le snapshot ; `H` saisi sur une association ou un code
   non déclaré, attestation avec une N-1 → 422 `COMPLEMENT_NON_COMPLETABLE` ; une ligne `ESTIME` s'imprime avec son
   motif en PDF et en XLSX.
6. **Contrat** : `LiasseDto.etatsEbnl` et `TableauEmploisRessourcesDto.cumulsDepuis` documentés dans `openapi.json`
   (régénéré, sans retrait).
7. **Non-régression** : suites unitaire et e2e complètes de `bilan-service`, repères MongoDB sous verrou, `nest build`,
   lint, `tsc`.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

`bilan-service`, additif facultatif sur les routes existantes du jeu d'états : `LiasseDto.etatsEbnl` (`EtatsEbnlDto` :
`paquet`, `checksum`, `famille`, `systeme`) ; `ProjetEbnlDto.tableauEmploisRessources.cumulsDepuis`
(`{ jeuEtatsId, version, exercice } | null`) ; les colonnes `cumulDebut` / `cumulFin` sont désormais remplies quand la
liasse N-1 est figée ; `tableauEmploisRessources.premierExerciceAtteste` (`boolean | null`). `PUT …/complements` accepte
`projet: { reconciliation?: [{ code, montant }], premierExercice?: boolean }` (rendu dans `complements.projet` avec
`saisiPar`, `saisiAt`) ; `POST …/valider` refuse en 422 `LIASSE_NON_VALIDABLE` un projet à `H` vide ou à premier
exercice non attesté. L'export PDF / XLSX gagne des métadonnées et des sections pour une liasse SYCEBNL (aucune pour les
autres). Ni route, ni topic, ni paquet au catalogue. **→ A (FE-180, porté par C)** : `etatsEbnl`, `cumulsDepuis`.

## Preuves attendues

Specs : moteur (bloc `etatsEbnl` par famille et système, absent hors EBNL), service des jeux (cumuls depuis la N-1
figée : trouvée, absente, anonyme, sans `projetEbnl`, re-figée ; gel qui fige les cumuls), modèle d'export (sections et
métadonnées SYCEBNL, « à compléter », non-régression SYSCOHADA), rendus PDF et XLSX, DTO. Repère MongoDB réel : gel d'une
liasse de projet N puis N+1, cumuls lus de la version figée. Suite unitaire complète (2 workers au plus), e2e, repères
MongoDB sous verrou, `nest build`, lint, `tsc`, `openapi:snapshot`. Sans CI GitHub : commentaire « Preuves locales (sans
CI GitHub) » sur la PR.

## Arbitrages de Fable (17/12)

- **Q-PO-1237-1, 2 et 4 : CONFIRMÉES.** Une réserve sur Q1 est à traiter dans **STORY-1262** (voir sa fiche) : `valider`
  refuse un projet sans budget (refus sur `figeable.ok`, comme Q-PO-189-2), et le tableau d'exécution budgétaire est joint
  à l'export figé par un port, sans importer `EbnlModule`.
- **Q-PO-1237-3 : CHANGÉE sur trois points.** La règle de base ne change pas : on prend la dernière N-1 figée, ligne par
  code, et les cumuls sont figés au gel.
  1. **La reprise saisie.** `PUT …/complements` accepte `projet.cumulsDebut: [{ code, montant }]` pour les lignes de flux
     (`cumulable`). Elle n'est permise qu'avec `ouvertureN1: BALANCE` et sans liasse N-1 figée. Sinon, la réponse est un
     422 `COMPLEMENT_NON_COMPLETABLE` (ligne de trésorerie ou inconnue, premier exercice, N-1 figée), ou
     `COMPLEMENT_DUPLIQUE` si le même code est saisi deux fois. Le tableau rend `cumulsOrigine: LIASSE_N1 | SAISIE | null`.
     Pour une saisie, le motif est « Saisi par le cabinet (reprise). ». Une liasse N-1 figée remplace la reprise sur
     toute la colonne.
  2. **Gel refusé, `CUMULS_A_COMPLETER`**, en 422 `LIASSE_NON_VALIDABLE` : avec une balance N-1, une ligne de flux garde
     un `cumulDebut` nul. Le message nomme les lignes.
  3. **Gel refusé, `N1_ROUVERTE`** : le jeu N-1 lu n'est plus figé (rouvert, donc `BROUILLON`). Un jeu introuvable est
     traité comme rouvert (fail-closed). Le statut est lu sur le jeu, car `derniereFigeeDeProjet` ne le regarde pas. Le
     tableau le dit : `cumulsDepuis.rouverte`.
- **Valeurs provisoires, à confirmer par l'utilisateur** :
  - la source admise pour la reprise : les derniers états arrêtés du projet, saisis par le cabinet, sans pièce exigée ;
  - le refus de figer N tant que N-1 est rouverte. On pourra l'assouplir en simple avertissement si les tests réels le
    montrent trop strict.
- **Limite connue** : une liasse N-1 figée avant ce correctif peut garder des cumuls nuls. Pour lever le blocage, la
  rouvrir puis la figer de nouveau, une fois ses cumuls complets.

## Livraison (2026-12-17)

- **bilan-service #230, `dev` `e2206e4`** :
  - `LiasseDto.etatsEbnl` (`EtatsEbnlDto`) produit par le moteur pour toute liasse `EBNL` servie par un paquet d'états :
    `etats-sycebnl-associations@1.0`, `…-smt@1.0` ou `…-projets@1.0`, avec le sha vérifié au chargement, la famille et
    le système. Il est dans la liasse, donc dans le snapshot et sous son empreinte.
  - `avecCumulsDeLaLiasseN1` (fonction pure) et `JeuEtatsService.avecCumulsDeN1`, seul point de passage
    (consultation, recalcul, saisie, gel) ; `SnapshotLiasseRepository.derniereFigeeDeProjet` lit la dernière liasse
    figée de l'exercice N-1 désigné qui porte un `projetEbnl`, dans le dossier courant. Les lignes de trésorerie
    restent sans cumul (leur cumul N-1 l'est toujours).
  - Choix de Fable : `ComplementsLiasse.projet` (`reconciliation`, `premierExercice`), persisté avec `saisiPar` et
    `saisiAt`, rendu dans `complements.projet` ; lignes `saisissable` de la réconciliation ; refus de saisie en 422
    `COMPLEMENT_NON_COMPLETABLE` (ligne calculée, liasse sans projet, attestation avec N-1) ou `COMPLEMENT_DUPLIQUE` ;
    `obstaclesAuGelDuProjet` au gel (422 `LIASSE_NON_VALIDABLE`, avant toute transaction).
  - Export : `sections-ebnl.ts` (métadonnées et sections, statut en clair et motif) ajouté par `modeleLiasse` ; un montant
    absent reste une cellule vide (jamais 0) et la colonne « Statut » dit « à compléter ». Empreinte d'un export SYSCOHADA
    inchangée (filet de STORY-528).
  - `openapi.json` régénéré : `EtatsEbnlDto`, `SourceCumulsDto`, `ComplementsProjetDto`, `ComplementReconciliationDto`,
    `ComplementProjetSaisiDto`, `ComplementReconciliationSaisiDto` ajoutés, sans retrait.
- **Preuves locales (sans CI GitHub)** : lint plein 0, tsc 0, build 0 ; unitaires 433 suites / 15 749 tests ; e2e 54 suites / 4 104 tests ; repères MongoDB 4 suites / 18 tests (dont `liasse-sycebnl-n1`) sous verrou ; après rebase sur `36f50f0` (syscohada-revise@2.6) : référentiel, liasse, export et `openapi.spec` 72 suites / 2 282 tests, e2e liasse, export, contrat et catalogue 4 suites / 720 tests ; `openapi.json` additif. Commentaire « Preuves locales (sans CI GitHub) » sur la PR.
- **Correctif Q-PO-1237-3 (Fable, 17/12) : bilan-service #233, `dev` `7c1a31d`.**
  - `avecCumulsSaisis` (fonction pure) : la reprise `projet.cumulsDebut`, avec `cumulsOrigine: SAISIE`.
  - `avecCumulsDeLaLiasseN1` : `cumulsOrigine: LIASSE_N1`. Elle remplace la reprise sur toute la colonne.
  - `cumulable` est posé sur chaque ligne du tableau.
  - `obstaclesAuGelDuProjet` ajoute deux refus : `CUMULS_A_COMPLETER` et `N1_ROUVERTE`.
  - `avecCumulsDeN1` lit le statut du jeu N-1 par `JeuEtatsRepository.findById`, dans le dossier courant. Un jeu
    introuvable est traité comme rouvert.
  - `exigerSaisiesDeProjet` contrôle la reprise sur la liasse après lecture de N-1.
  - L'export affiche « saisi par le cabinet (reprise) » ou « rouverte depuis, à figer de nouveau ».
  - Le repository n'est pas modifié.
  - Preuves locales sur `1f741da` : lint plein 0, tsc 0, build 0, unitaires 434 suites / 15 806 tests, e2e 54 suites /
    4 104 tests ; `openapi.json` additif.
- **Hors 1237, inchangé** : exécution budgétaire (1262), états par bailleur (1263), contributions en nature (1264) ;
  le statut `ESTIME` de `FA`, `FC`, `FD` vient du lot bilan en parallèle (Q-PO-1234-3 changée) et s'imprime déjà.

## Correctif du 18/12 (FE-180)

- **Défaut constaté par FE-180** (PR front #111) : après une reprise (balance N-1, aucune liasse N-1 figée), le gel
  exigeait aussi le cumul de début des **totaux** cumulables (`GR`, `GS`, `GT`, `GU`, `GV`), que l'écran ne demande pas :
  le gel était impossible après une reprise.
- **Règle** : seules les lignes de flux **de détail** (`cumulable` et `type: detail`) se saisissent. Le cumul de début
  d'un total se **calcule** à partir de ses composantes, comme son montant N ; `cumulFin` = début + N. Il reste `null`
  tant qu'une de ses composantes l'est.
- **Un total saisi** : refusé en 422 `COMPLEMENT_NON_COMPLETABLE` par `PUT …/complements` (même voie qu'une ligne de
  trésorerie : le contrat refusait déjà toute ligne qui ne se reprend pas) ; dans une saisie enregistrée avant ce
  correctif, il est ignoré (le calcul l'emporte).
- **Gel** : `CUMULS_A_COMPLETER` ne nomme que les lignes de flux de détail sans cumul de début ; un total n'est jamais
  nommé. Les cumuls repris d'une liasse N-1 figée sont inchangés (totaux compris, lus sur `cumulFin` N-1).
- **Code** : bilan-service #235, `dev` `30fe7d8` — `avecCumulsSaisis` (reçoit la définition du tableau), `obstaclesAuGelDuProjet`,
  `exigerSaisiesDeProjet`, descriptions des DTO. `openapi.json` : trois descriptions, aucun schéma changé (FE-180 n'a pas
  à recopier `bilan.json`). Repository inchangé.
- **Tests** : reprise des seules lignes de flux (fonction pure et moteur réel) → `GR` … `GV` calculés, gel sans obstacle ;
  un total saisi ignoré, une composante manquante laisse son total vide ; obstacles limités aux lignes de détail ; 422
  sur un total ; N-1 figée inchangée.
- **Preuves locales (sans CI GitHub)** sur `bbed509` : lint plein 0, tsc 0, build 0, unitaires 435 suites / 15 840 tests,
  e2e 54 suites / 4 104 tests ; MongoDB non rejoué (aucun repository touché).

# STORY-1290 : envoyer en validation avec une fiche de décision préparée ; tolérances affichées au signataire, renvoi motivé

Status: code (poste 2) — fiche écrite le 2026-12-19 **avant le code** ; code rendu le 2026-12-19 : sinistres PR **#34**
(`MNV-1290`, tête `459ba43`, base `dev`), non fusionnée, à intégrer par le poste 1.

**Complexité :** moyenne (une fiche pure et datée, un branchement dans la seule route qui écrit le statut, une lecture, deux paramètres)

**Épic :** EPIC-209 (décider et offrir) — **Dépôt :** `prospera-sinistres-service` (module `sinistres`, dossier `decision/`) ; une route de lecture au manifeste `sinistres` ; aucun fait neuf.
**Lot :** lot 6 du poste 2, n° 1 (1290 → 1299). **Dépend de :** STORY-988 (machine, table `2026.2`, transitions 8, 11, 12, 13), 1003 (délégation, partie), 1009 (demande de pièces), 1013 (évaluation arrêtée), 1070 (alertes levées), 1071 (chiffrage d'expertise), 1068 (provision lue chez `assurance`).
**Débloque :** 1291 (matrice appliquée à la décision : lit `validation.fiches` et le niveau requis), 1292 (le comité lit la fiche), 1293 (l'offre part d'une décision validée), FE de la validation (écran « À valider »).
**Ancrage :** FR-77 (fiche de décision, points forts et vigilances, motif humain), FR-80 (tolérances non bloquantes, renvoi motivé 11, 12, 13), FR-71 (jamais de montant ni d'écart en pourcentage au corporel), FR-75 (cinq montants), FR-81 (le gestionnaire voit la décision en lecture), défauts H-016 (frontière 1 000 000), tolérances de l'annexe D (`tolerance_expert_pct` 10, `tolerance_provision_pct` 25) ; spine AD-4 (une seule écriture du statut), AD-12 (paramètres datés), AD-17 (piste chaînée).
**Hors 1290 :** la matrice de délégation appliquée à la décision et « celui qui décide ne paie pas » (1291) ; le comité (1292) ; l'offre (1293) ; la proposition de motif par l'IA commune et le taux de motifs identiques (capacité FR-83, voir D-1290-9) ; les écrans.

---

## Pourquoi

La transition 8 (`EVALUE → EN_VALIDATION`) existe dans la table depuis 988, mais elle ne fait que changer le statut : le signataire (RESP, comité, DT, DG) recevrait un dossier sans rien de préparé, sans savoir ce qui est solide ni ce qui mérite son attention, et les renvois 11, 12, 13 se perdraient dans la piste d'audit sans que le gestionnaire retrouve le motif dans sa file. Cette story prépare la décision : à l'envoi, le serveur **fige une fiche** (points forts, vigilances, tolérances, niveau de délégation requis, chacun avec sa source), le signataire la lit avec ses tolérances (réserves **non bloquantes**), et un renvoi (réévaluation, pièces, refus) porte un motif écrit que le gestionnaire retrouve.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **Envoyer en validation fige une fiche de décision au dossier**, dans la même transaction que la transition 8 ; sans montant arrêté, refus `MONTANT_EVALUE` et aucune fiche | test de service (deux dépôts) ; mutation (fiche non écrite) |
| AC-2 | **La fiche liste points forts et vigilances, chacun avec sa source** (pièce, police, mission, décompte, garantie, déclaration, provision) ; elle ne contient aucun montant produit par l'IA | tests purs |
| AC-3 | ⛔ **Tolérance « chiffrage de l'expert »** : un montant arrêté à 12 % de la proposition de l'expert affiche la réserve `ECART_AU_CHIFFRAGE_DE_L_EXPERT` ; la décision reste possible (rien n'est refusé) ; 10 % pile n'en est pas une | tests purs ; mutation (seuil `>=`) |
| AC-4 | ⛔ **Tolérance « indemnité / provision »** (25 %) : réserve `ECART_A_LA_PROVISION` affichée pour le matériel et les risques divers seulement ; **au corporel, aucun pourcentage n'est calculé ni affiché** (ni écart expert, ni écart provision, ni comparable) ; provision non lue : écart non évalué, jamais zéro | tests purs ; mutation (corporel calculé) |
| AC-5 | **Un signal de fraude bloquant** est montré en tête des vigilances ; **seul lui** est dit bloquant (`fraude.bloquant`) ; tolérances et vigilances n'interdisent rien | test pur |
| AC-6 | **Les tolérances sont des paramètres datés** (`decision/tolerances-2026.1.json`, empreinte testée) ; la fiche copie la version et les seuils appliqués : **publier d'autres seuils ne change pas une fiche déjà figée** | test de service ; test d'empreinte ; mutation (seuil relu à la lecture) |
| AC-7 | **Renvoyer en validation → instruction, pièces, ou refuser (11, 12, 13) exige un motif écrit** (`MOTIF_ECRIT`, déjà dans la machine) ; le renvoi est rangé au dossier (`validation.renvois`, ajout seul : issue, motif, auteur, rôle, date) et **le motif est affiché au gestionnaire dans sa file** tant que le dossier attend sa reprise | tests de service ; test de file |
| AC-8 | **Chaque envoi est une fiche de plus** (rang 1, 2, 3…) : un dossier renvoyé puis réévalué et renvoyé en validation garde l'ancienne fiche, intacte ; la dernière fait foi | test de service ; mutation (écraser) |
| AC-9 | **Lecture `GET …/dossiers/{id}/decision`** : la fiche en vigueur, l'historique, les renvois ; rôles GEST, GREC, RESP, COMITE, DT, DG, AUD (le gestionnaire voit la décision en lecture, FR-81) ; **un rôle qui ne lit pas la provision ne voit ni l'écart de provision ni la provision** (annexe B, ligne 12) ; portée du dossier appliquée ; route déclarée en lecture seule au manifeste | test de service ; invariant de route ; e2e HTTP |
| AC-10 | **Le même résultat par la route unique des transitions** : la fiche et le renvoi sont des effets de la transition elle-même (8, 11, 12, 13), jamais d'une route à côté : aucune voie ne contourne la fiche | test de service (transition par la route générique) |
| AC-11 | ⛔ **Aucun fait neuf** : seul `sinistres.dossier.changed@1` part (sans fiche, sans motif, sans montant de tolérance) | test de service (faits comparés) |

## Décisions retenues par défaut (contestables)

- **D-1290-1 — Pas de route d'envoi à côté : la fiche est un effet de la transition 8.** La route `POST …/transitions` reste **la seule** qui écrit le statut (AD-4, constat de `dossiers.controller.ts`) ; `transitionner` compose la fiche (8) ou range le renvoi (11, 12, 13) dans l'écriture même du dossier. Une route « envoyer en validation » séparée aurait doublé la table des transitions ou laissé une voie sans fiche. L'écran de 1291/FE appelle la transition avec `transition: "8"`.
- **D-1290-2 — La fiche se fige à l'envoi et ne se recalcule jamais** (même discipline que 1013) : elle copie le montant arrêté, la version d'évaluation, la provision lue, le chiffrage d'expertise, les tolérances appliquées (version, seuils), le niveau de délégation requis ce jour-là. Un changement de seuil, de provision ou de table ne la modifie pas ; un nouvel envoi en produit une autre.
- **D-1290-3 — Les tolérances sont deux paramètres datés** (`tolerance_expert_pct` = 10, `tolerance_provision_pct` = 25, annexe D) dans `decision/tolerances-2026.1.json`, avec la liste blanche des volets (`MATERIEL`, `RISQUES_DIVERS`), version et date de validité ; sélection par la date d'envoi. Comparaison en entiers (`|a − b| × 100 > seuil × b`) : 10 % pile n'est pas une réserve ; le pourcentage affiché est arrondi au dixième.
- **D-1290-4 — Au corporel (et au recours), aucun pourcentage** : la liste blanche s'applique aux **deux** tolérances (FR-71 : « jamais d'écart sur un dossier de volet corporel » ; FR-80 le dit pour la provision, FR-77 pour les comparables). Au corporel, la fiche porte le montant arrêté et, s'il existe, le chiffrage d'expertise **en francs**, sans écart ni réserve. À confirmer avec le juriste : Q-PO-1290-1.
- **D-1290-5 — Les tolérances sont des vigilances de la fiche, pas des réserves du dossier.** Elles ne s'ajoutent pas à `dossier.reserves` (réserves de déclaration, FR-39) : une réserve de tolérance ne vaut que pour la décision qu'elle éclaire, et reste lisible dans la fiche figée.
- **D-1290-6 — Les lacunes se nomment, elles ne se devinent pas.** `nonDisponibles` liste ce que la fiche ne peut pas encore dire, avec la raison : comparables (`SOURCE_ABSENTE` au matériel et aux risques divers tant que l'analyse des comparables, FR-65, n'est pas câblée ; `CORPOREL` : jamais), part du tiers et recours (`SOURCE_ABSENTE`, EPIC recours), provision (`NON_LUE`, `NON_INSTALLE`, `SANS_MOUVEMENT`), offre sous le barème au corporel (arrive avec l'offre, 1293). Un point fort n'est jamais affirmé sans source.
- **D-1290-7 — La prescription de deux ans est toujours une vigilance**, avec la date de survenance et le repère « survenance + 2 ans » ; texte : « à vérifier par le juriste pour chaque cas » (art. 28 du Code CIMA, SÛR). Le serveur ne calcule aucune déchéance.
- **D-1290-8 — La provision de la fiche est lue pour le signataire** (rôle `RESP`, qui la lit) à l'envoi ; **à la lecture, elle est retirée** pour un rôle qui ne la lit pas (GREC, COMITE sans autre rôle) : ni montant, ni écart, ni point de provision.
- **D-1290-9 — La proposition de motif par l'IA et le taux de motifs identiques restent à la capacité FR-83.** `sinistres` n'a pas encore de `PropositionPort` : coder ici le texte proposé serait coder un modèle. Ce que 1290 garantit côté serveur : un motif est toujours un texte humain de 10 caractères au moins (`MOTIF_ECRIT`), rangé avec son auteur ; la fiche ne contient aucune proposition IA. Le blocage « jamais confirmé d'un clic », la proposition interdite au-dessus du seuil du `RESP` et la vue du taux pour `AUD` viennent avec FR-83 (à noter dans « Reste »).
- **D-1290-10 — Le renvoi est rangé en ajout seul et affiché dans la file** : `validation.renvois[]` (rang, transition, issue `REEVALUATION` | `PIECES` | `REFUS`, motif, par, rôle, date, statut d'arrivée). La ligne de file du gestionnaire porte `renvoi` (issue, motif, par, date) quand le dossier est encore au statut d'arrivée du dernier renvoi (`EN_INSTRUCTION` ou `PIECES_ATTENDUES`).
- **D-1290-11 — Le refus de prise en charge (13) ne touche pas le « reste à payer » ici.** Aucun reste à payer n'existe encore (il naît de l'accord, 1295, et de l'ordre, 1296) : le refus range le dossier en `REJETE` (déjà dans la machine) et la fiche du refus porte `restePayer: 0` dans le renvoi comme **constat**, à relire par 1296. Écart nommé, pas de champ inventé.
- **D-1290-12 — Une fiche par envoi, jamais vide.** Même sans aucun point fort, la fiche est écrite ; une fiche qui échoue à se composer fait échouer la transition (l'envoi sans fiche n'existe pas).

## Questions au PO (défaut appliqué)

- **Q-PO-1290-1 — Au corporel, faut-il montrer l'écart entre le montant arrêté et le chiffrage du médecin-expert, en francs ?** Défaut appliqué : les deux montants en francs, **sans écart ni pourcentage ni réserve** (D-1290-4). À trancher avec le juriste et la compagnie à la séance d'immersion.
- **Q-PO-1290-2 — Les tolérances (10 % et 25 %) s'appliquent-elles au volet recours ?** Défaut appliqué : non (liste blanche = matériel et risques divers, comme FR-80).
- **Q-PO-1290-3 — La fiche d'un dossier au-dessus du seuil du `RESP` doit-elle porter une ligne « décision attendue du comité » ?** Défaut appliqué : oui, via `delegation.instance` (niveau requis copié de la matrice du jour, STORY-1003), sans rien décider : 1291 et 1292 en font la règle.

## Contrat

**Aucune route d'écriture neuve.** `POST /api/v1/sinistres/dossiers/{id}/transitions` (existant) :
- `transition: "8"` (GEST, GREC, RESP ; `EVALUE → EN_VALIDATION`, condition `MONTANT_EVALUE`) : écrit une fiche dans `validation.fiches[]` ; la réponse de la transition est inchangée.
- `transition: "11" | "12" | "13"` (RESP, COMITE, DT, DG ; refus 13 : RESP, DG, DT ; motif obligatoire `MOTIF_ECRIT`, 10 caractères) : range un renvoi dans `validation.renvois[]`.

**Lecture neuve.** `GET /api/v1/sinistres/dossiers/{id}/decision` (déclarée en lecture seule au manifeste, copie `prospera-stories/manifestes/sinistres.manifest.ts`) :
`{ dossierId, version, statut, fiche: FicheDeDecision | null, fiches: FicheDeDecision[], renvois: Renvoi[] }` ; `FicheDeDecision` = `{ rang, composeeLe, composeePar, roleExerce, evaluation: { rang, montant }, volet, pointsForts[], vigilances[], tolerances: { version, toleranceExpertPct, toleranceProvisionPct, ecartExpert?, ecartProvision? }, fraude: { bloquant, signaux[] }, delegation: { version, niveau, signataires[], instance?, cumul }, nonDisponibles[] }` ; chaque point : `{ code, libelle, source: { type, ref? }, detail? }`. Codes de refus : ceux de la machine (`MONTANT_EVALUE`, `MOTIF_ECRIT`, `DROIT_INSUFFISANT`, `ETAT_PERIME`, `CLE_REUTILISEE`, `TRANSITION_INCONNUE`), `DOSSIER_INTROUVABLE` ; la lecture : `DROIT_INSUFFISANT`.
**Ligne de file** (`GET /api/v1/sinistres/files/{file}`) : champ neuf optionnel `renvoi: { issue, motif, par, role, le }`.
**Faits :** aucun neuf ; `sinistres.dossier.changed@1` seul, à la version du dossier. **Table :** inchangée (`2026.2`).
**Données :** `Dossier.validation?: { fiches: FicheDeDecision[]; renvois: RenvoiDeValidation[] }` (Mixed au schéma, ajout seul).

## Reste (hors 1290)

- 1291 : la matrice appliquée à la décision, la séparation « celui qui décide ne paie pas », le montant validé du signataire.
- 1292 : le comité, son quorum, ses votes (lit `fiche.delegation.instance`).
- FR-83 : la proposition de motif par l'IA, le blocage du clic seul, le taux de motifs identiques pour `AUD`.
- Les comparables du matériel (FR-65), la part du tiers et le recours (EPIC recours), l'offre sous le barème au corporel (1293) : `nonDisponibles` se vide à mesure.
- Le « reste à payer à zéro » du refus (11 → 13) : 1295, 1296.

---

## Livraison (poste 2)

**2026-12-19** — `prospera-sinistres-service` **#34** (`MNV-1290`, tête `459ba43`, base `dev`, non fusionnée) :

- `src/modules/sinistres/decision/` : `decision.ts` (pur : `composerLaFiche`, `ecartDeTolerance`, `tolerancesEnVigueur`, `fichePourLeLecteur`, `renvoiDeLaTransition`, `renvoiAMontrer`), `tolerances-2026.1.json` (empreinte `a34b1f96…` testée), `decision.spec.ts` (17), `decision.invariant.spec.ts` (2). Dossier : `validation { fiches[], renvois[] }` (Mixed, ajout seul). Service : `transitionner` compose la fiche (8) ou range le renvoi (11, 12, 13) dans l'écriture même du statut ; `decision()` lit. Route `GET …/dossiers/{id}/decision` ; ligne de file : `renvoi`. Manifeste `sinistres` : le GET en lecture seule (copie à l'octet de `manifestes/sinistres.manifest.ts`, empreinte `5e289df5…` dans `sources-des-manifestes.ts`).
- **Prouvé sans Docker** : 17 purs, 2 d'invariant, 8 de service (dépôt mémoire), 1 e2e HTTP ; suite complète 72 suites vertes, 1277 tests (2 suites rouges : `app.module.invariant` et `app-cablage.invariant`, binding Kafka natif absent) ; e2e `dossiers.e2e-spec` 13/13 avec un stub du binding Kafka (hors dépôt) ; eslint des fichiers touchés, `tsc --noEmit`, `npm run build` : 0. **8 mutations**, toutes rouges sur l'assertion : seuil `>=`, corporel calculé, fraude jamais bloquante, provision non retirée au lecteur, renvoi montré partout, fiche non écrite, fiche écrasée, renvoi non rangé.
- **Écart au PRD, nommé** : FR-77 « proposition de motif par l'IA » et le taux de motifs identiques (D-1290-9) ne sont pas codés ici ; le reste à payer d'un refus (11 → 13) est un constat zéro (D-1290-11).

**Reste à prouver sur le poste 1**
- `docker compose up` du service ; les suites de câblage (`app.module.invariant`, `app-cablage.invariant`, Kafka) ; le banc MongoDB réel de `dossiers.service.spec` (`MONGODB_URI_TEST`) : la fiche et les renvois passent par `validation` (Mixed) ; l'e2e sans stub.
- **Recopier le manifeste `sinistres` depuis le SHA fusionné** de la PR de docs de 1290 : `sources-des-manifestes.ts` vise `8a128ba1` (SHA de la branche `docs-1290` avant fusion en « Rebase and merge », qui le réécrit) ; l'empreinte `5e289df5…` reste la bonne.
- Rebase de la PR sur `origin/dev`, puis les PR empilées 1291 → 1299.

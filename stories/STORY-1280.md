# STORY-1280 : le lettrage proposé — rapprochements suggérés (règle ou IA), décidés par un humain, acceptés en lot

Status: done — livrée le 2026-12-19 (prospera-comptabilite-service #68, dev `47a8224` ; prospera-ia-service #12 et #15, dev `6f1da24`) ; fiche et contrat annoncés avant le code le 2026-12-16 — lot 9 de D, n° 10 (voie IA, n° 2)

**Plan :** `coordination/PLAN-LOT-9-2026-12-08.md` §6.2, ligne n° 10 : « lettrage proposé : rapprochements suggérés,
acceptés en masse » ; §2.1 étape 3 (« imputation et lettrage proposés ») ; §2.3 P4 (« l'IA propose, le cabinet
signe »). Recette intermédiaire du 19/12 : 1279 → **1280** → FE-191.
**Épic :** EPIC-117 (assistance à l'imputation et au lettrage : proposition d'appariement ; DO-1 : une suggestion en
échec ne bloque jamais ; Q3 : la piste distingue « proposé par la machine » de « choisi par l'utilisateur ») ; au-dessus
d'EPIC-116 (le lettrage de B, STORY-969 et 1144). · **Points :** 8 · **Dépend de :** STORY-1279 (D, même dossier
`src/propositions/`, PR comptabilité #63 et ia-service #4, empilée dessus) ; STORY-1246 de B ✅ (`contrats-ia-v2`, puis
v3 de 1268). **Rempart :** aucun (P4).
**Écran :** FE-191 (maquette validée le 16/12, point 5 « Le lettrage » ; D-191-4 : un lettrage ne se modifie pas, avec
un écart il ne part qu'à l'unité, en partiel).
**Dépôts :**
- `prospera-comptabilite-service` (B titulaire) — **passation limitée de B à D pour 1279 et 1280**, rendue à la fusion
  de 1280 ; worktree `_wt-d-compta`, branche `MNV-1280` **empilée sur `MNV-1279`**. Dossier de D : `src/propositions/`.
  Deux retouches du lettrage de B (`src/lettrage/`), dans la passation (« imputation, lettrage », plan §6.1), annoncées
  en fichiers communs (D-1280-5).
- `prospera-ia-service` (B titulaire) — prêt de `src/modules/ia/capacites/` (réponse de B du 16/12) : une fiche neuve
  `comptabilite-lettrage.ts` et sa règle N0, une ligne dans `index.ts` ; `fiche.ts` inchangé ; **déclarée mais
  fermée** jusqu'à 1248 ; branche empilée sur `MNV-1279-capacite`.

**Rituel (16/12)** : aucune PR de B ouverte sur la comptabilité ; #63 (1279) ouverte, non fusionnée (pause Docker) ;
aucune migration en vol ; aucune demande « → D » sur le lettrage chez A, B ou C.

## Ce qui existait déjà

- B (STORY-969, 1144) : le lettrage (`LettrageService.lettrer` : verrou du compte de tiers, restes relus, équilibre,
  écart sous le seuil soldé par une écriture d'écart validée, piste chaînée, provenance Q3 de la proposition reprise) ;
  le **lettrage automatique** qui PROPOSE (`proposerDesLettrages` : par RÉFÉRENCE, puis par MONTANT_ET_DATE dans une
  fenêtre de 90 jours ; au-delà du seuil, une proposition PARTIELLE) sur les lignes de tiers **validées** et non
  lettrées ; collection `propositions_de_lettrage` en ajout seul, sans statut ni décision ; routes `…/lettrages/
  propositions` et `…/propositions/{id}/acceptation` (`comptabilite:lettrage:realiser`).
- D (1279) : `src/propositions/` — provenance « Règle » ou « IA », port vers `prospera-ia-service` (jamais bloquant),
  décision humaine et fait `ia.proposition.decidee@1` par l'outbox, « prête » et réserves, acceptation en lot (25),
  statuts lus (`EXPIREE`), refus nommés.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Proposer.** Pour un exercice (un tiers facultatif), les lignes de tiers validées qui gardent un reste sont
  rapprochées en **propositions de lettrage** : un compte de tiers (racine 411, 401…, tiers, devise), des lignes au
  débit et au crédit avec le montant proposé de chacune, les totaux, l'écart, et la **provenance** — « Règle » (le
  lettrage automatique de B, son critère cité : même référence ; même montant à moins de n jours) ou « IA » (la capacité
  `comptabilite/lettrage@1`, sa version, sa confiance, son explication). Une ligne n'entre que dans une proposition à
  décider. Rien n'est lettré.
- **AC-2 — Jamais bloquant.** L'IA absente, lente, en panne, qui refuse ou répond hors contrat : les propositions des
  règles sont rendues, et la réponse dit l'état de l'IA (`etat`, `raison`) ; aucune erreur.
- **AC-3 — Jamais validé seul.** Une proposition ne change rien tant qu'un humain ne l'a pas décidée. **Accepter**
  lettre les lignes par le geste de B (`LettrageService.lettrer` : mêmes contrôles et refus ; le lettrage dit
  `PROPOSE_PAR_LA_MACHINE` et reprend la proposition, son origine `REGLE` ou `MODELE`). **Rejeter** ne lettre rien.
  Une proposition ne se **modifie** pas (D-191-4) : le lettrage à la main reste la route de 969. Une décision n'est
  prise qu'une fois (409 `PROPOSITION_DEJA_DECIDEE`).
- **AC-4 — Le fait de la décision.** La décision humaine d'une proposition « IA » publie `ia.proposition.decidee@1`
  par l'outbox, dans la transaction de la décision (`decideur: HUMAIN`, `motifCode` de la liste de la capacité), validé
  par Ajv contre la copie épinglée. Une proposition « Règle » n'a pas de fait IA.
- **AC-5 — Caduque, échue.** Une proposition dont une ligne a vu son reste changer depuis (lettrée ailleurs, délettrée)
  est **caduque** : sa décision est refusée (409 `PROPOSITION_CADUQUE`) et une nouvelle demande la remplace. Une
  proposition « IA » passée son `expireLe` est **échue** (`EXPIREE` en lecture, 409 `PROPOSITION_EXPIREE`).
- **AC-6 — Prête ou à relire.** `prete` sur des critères factuels servis par le serveur (aucun seuil de confiance) :
  à décider, non caduque, **sans réserve**. Réserves : `ECART_A_SOLDER` (débit et crédit diffèrent d'un écart sous le
  seuil, que l'acceptation soldera par une écriture d'écart) et `LETTRAGE_PARTIEL` (une ligne n'est prise qu'en
  partie : un reste demeure dû, « les 50 000 F restent dus »).
- **AC-7 — En lot.** 25 propositions **prêtes** au plus par geste, du même dossier et exercice ; chacune décidée et
  tracée une à une (« acceptée en lot »), son fait pour l'IA ; une non prête : 409 `PROPOSITION_NON_PRETE` pour elle ;
  un refus nommé n'arrête pas le lot, une panne l'arrête (`NON_TRAITEE`).
- **AC-8 — Lire.** Les propositions d'un exercice, filtrées par tiers et par statut, avec leurs lignes (écriture,
  numéro, journal, date, libellé, référence, sens, montant, reste), leur provenance, leurs réserves et leur décision
  (« par » l'identifiant, « le » la date, le lettrage fait et son code) ; lecture seule.
- **AC-9 — Cloisonnement.** Tout est borné à l'organisation du jeton et au dossier résolu : une autre organisation ne
  lit ni ne décide une proposition (404), même avec son identifiant.
- **AC-10 — La capacité.** `comptabilite/lettrage@1` est déclarée au manifeste (C11) et, dans `prospera-ia-service`,
  par sa fiche et sa règle N0, **fermée** jusqu'à 1248 ; la comptabilité fonctionne sans elle (AC-2).

## Décisions retenues par défaut (contestables)

- **D-1280-1** — Le lettrage proposé vit dans `src/propositions/` (dossier de D, objet commun de D-1279-1 : nature
  `LETTRAGE`, provenance, port, décision, fait, « prête », lot, statuts), mais dans **sa propre collection**
  `lettrages_proposes` et non dans `propositions_au_brouillard` : sa cible n'est pas une ligne d'une écriture du
  brouillard mais un **rapprochement de lignes validées de plusieurs écritures** (le lettrage de 969 ne lettre que des
  écritures validées). Un index unique partiel garde « une ligne dans une seule proposition à décider ».
- **D-1280-2** — **Les sources, dans l'ordre** : (1) les **règles du lettrage automatique de B** (`proposerDesLettrages`,
  969 et 1144 : RÉFÉRENCE, puis MONTANT_ET_DATE ; fenêtre de 90 jours par défaut, seuil d'écart de B), provenance
  `REGLE`, source `REGLE_DU_LETTRAGE`, le critère cité ; (2) l'**IA**, seulement pour les comptes de tiers où il reste,
  après les règles, des lignes ouvertes au débit **et** au crédit. Aucune mémoire des lettrages (il n'en existe pas).
  *Au PO* : l'IA n'est demandée que là où les règles n'ont rien trouvé (sobriété, patron de D-1279-2). **Tranché par Fable (PO délégué), 16/12.**
- **D-1280-3** — Une demande porte sur l'exercice ouvert et tenu au journal (refus de B sinon), un `tiersId` facultatif
  et une `fenetreJours` facultative (0 à 366). L'IA est demandée pour **20 comptes de tiers au plus** par demande, **40
  lignes au plus** par compte (les plus anciennes) ; à la première panne, on s'arrête (patron de 1279).
- **D-1280-4** — Une proposition `PROPOSEE` encore valable est **rendue telle quelle** (aucune nouvelle demande à l'IA)
  et ses lignes ne sont pas reproposées ; une caduque ou échue devient `REMPLACEE` (gardée, jamais rendue). Caduque :
  l'**empreinte** du rapprochement (les clés des lignes et leur reste, triées) n'est plus celle du moment.
- **D-1280-5** — **Accepter passe par le geste de B**, `LettrageService.lettrer`, avec l'écart soldé si la proposition
  en a un. Deux retouches du lettrage de B, dans la passation, sans changer ses routes : (a) `DemandeDeLettrage.reprise`
  (interne, jamais lue du corps HTTP) : la proposition de 1280 reprise, son origine (`REGLE` ou `MODELE`) et sa
  capacité ; `choixDuLettrage` en tire la provenance Q3 (aujourd'hui figée à `REGLE`) ; (b) une lecture publique des
  lignes ouvertes (`lignesOuvertes`, la lecture en instantané de `proposer`). Puis, dans une seconde transaction
  conditionnée au statut `PROPOSEE`, la décision et le fait (patron de D-1279-5). Un refus du lettrage (ligne déjà
  lettrée, exercice clos…) laisse la proposition `PROPOSEE`.
- **D-1280-6** — **Pas de modification** (D-191-4, tranché par Fable pour FE-191) : `decision` vaut `ACCEPTEE` ou
  `REJETEE` ; `MODIFIEE` est refusée (400 `DECISION_NON_PERMISE`). Motifs (liste fermée de la fiche) : `CORRECTE`
  (accepter), `INCORRECTE` ou `NON_PERTINENTE` (rejeter, défaut `INCORRECTE`). Commentaire libre dans la comptabilité
  seulement. *Au PO* : modifier un rapprochement proposé (retirer une ligne, changer un montant) se fait en lettrant à
  la main, hors de la proposition. **Tranché par Fable (PO délégué), 16/12.**
- **D-1280-7** — **Prête et réserves** (patron de D-1279-13, 14) : `prete = PROPOSEE ∧ non caduque ∧ reserves = []`.
  `ECART_A_SOLDER` quand débit ≠ crédit ; `LETTRAGE_PARTIEL` quand une ligne n'est prise qu'en partie. Une proposition
  avec réserve ne part qu'à l'unité. *Au PO* : un écart sous le seuil est « à relire » (FE-191 : « il manque … »), même
  quand la règle de B l'aurait soldé seule. **Tranché par Fable (PO délégué), 16/12.**
- **D-1280-8** — **La demande à l'IA** : `POST {IA_SERVICE_URL}/ia/{organisationId}/propositions` au jeton du membre,
  une par compte de tiers, `capacite` `comptabilite/lettrage@1`, `versionParametres` `lettrage@1`, `mode`
  `SUGGESTION`, `objetRef { type: 'compte-de-tiers', id: tiersId }`, `cleIdempotence` `lettrage-<empreinte>`. Données
  **minimisées** (AD-1) : `racine`, `devise`, `fenetreJours`, `seuil`, `lignes` (une référence locale `l1…ln`, le sens,
  le reste, la date, la référence de pièce) — jamais le nom ni le NIF du tiers, jamais un identifiant d'écriture. Le
  contenu rendu, `{ lignes: [{ ref, montant }] }`, est **contrôlé** par la comptabilité : références connues et
  distinctes, montants entiers de 1 au reste, un débit et un crédit au moins, 2 à 50 lignes, écart sous le seuil ;
  sinon la proposition est écartée (comptée dans `rapprochementsEcartes`).
- **D-1280-9** — **La capacité `comptabilite/lettrage@1`** (famille `recommandation`, niveau `RECOMMANDATION`, maturité
  `N0`, origine `REGLE`, **`JURIDIQUE_OU_FINANCIER`**, `SYNC`, droit `ia:capacite:consulter`) : une règle N0 pure, deux
  rapprochements que les règles de B ne font pas : (1) **la somme** — un règlement égal à la somme de 2 ou 3 lignes
  ouvertes de l'autre sens, datées à moins de `fenetreJours` (« la somme de deux factures ouvertes égale le
  virement ») ; (2) **la seule ligne ouverte** — un seul débit et un seul crédit ouverts sur le compte, à moins de
  `fenetreJours` : le plus fort pris à hauteur du plus faible (un règlement partiel). **Plusieurs solutions ou aucune :
  pas de proposition** (contenu vide, confiance 0 ; principe de Fable pour le lexique de 1279). Confiance : 0,8 (somme),
  0,6 (seule ligne). `regleAppliquee` toujours rempli (1247). Déclarée mais **fermée** jusqu'à 1248. *Au PO* : ces deux
  rapprochements et leurs confiances. **Tranché par Fable (PO délégué), 16/12.** Précisions de Fable : une somme exacte sans réserve est « prête », donc
  acceptable en lot ; la seule ligne ouverte (lettrage partiel) prend la réserve `LETTRAGE_PARTIEL` et ne s'accepte
  qu'à l'unité ; un écart retombe sous D-1280-7 ; la confiance reste indicative et n'entre pas dans « prête ».
- **D-1280-10** — Les droits : demander et décider sous `comptabilite:lettrage:realiser` (le geste de lettrer, celui de
  969) ; lire sous `comptabilite:dossier:consulter`. Aucun droit neuf. Côté `ia`, `ia:capacite:consulter` (demande de
  1279 à B, avec 1248).
- **D-1280-11** — Les routes de 969 (`…/lettrages/propositions`, `…/acceptation`) **restent** : rien ne les retire.
  FE-191 lit les routes de 1280. *Au PO* : retirer ou aligner les routes de 969 après FE-191 (→ B, son choix). **Tranché par Fable (PO délégué), 16/12.**
- **D-1280-12** — Les propositions sont effacées avec l'organisation (plan d'effacement) et ne sont pas exportées
  (calculées, redemandables).

## Contrat (annoncé avant le code)

`prospera-comptabilite-service`, manifeste **0.26.0** (après 0.25.0 de 1279), sous `/api/v1/dossiers/{dossierId}/
exercices/{exerciceId}/lettrages-proposes` :

| Route | Droit | Corps / réponse |
|---|---|---|
| `POST …/lettrages-proposes` | `comptabilite:lettrage:realiser` | `{ tiersId?, fenetreJours? }` → `200 { propositions: LettragePropose[], ia: { etat, raison? }, lignesOuvertes: number, lignesSansProposition: number, rapprochementsEcartes: number }` |
| `GET …/lettrages-proposes?tiersId=&statut=` | `comptabilite:dossier:consulter` (lecture seule) | `200 { propositions: LettragePropose[] }` (500 au plus, les plus récentes d'abord) |
| `POST …/lettrages-proposes/{propositionId}/decision` | `comptabilite:lettrage:realiser` | `{ decision: 'ACCEPTEE' \| 'REJETEE', motif?: 'INCORRECTE' \| 'NON_PERTINENTE', commentaire?: string ≤ 500 }` → `200 { proposition: LettragePropose }` |
| `POST …/lettrages-proposes/acceptation-en-lot` | `comptabilite:lettrage:realiser` | `{ propositionIds: string[1..25], distincts }` → `200 { resultats: Array<{ propositionId, issue: 'ACCEPTEE' \| 'REFUSEE' \| 'NON_TRAITEE', proposition?, refus? }>, acceptees, refusees }` |

- `LettragePropose` : `{ propositionId, nature: 'LETTRAGE', racine, devise, tiers: { id, code, nom }, lignes:
  LigneProposee[], totalDebit, totalCredit, ecart, provenance, statut: 'PROPOSEE' | 'ACCEPTEE' | 'REJETEE' | 'EXPIREE',
  caduque, prete, reserves: Reserve[], proposeeLe, proposeePar, decision?: { decision, par, le, motif, commentaire?,
  enLot?, lettrage?: { id, code } } }` (montants en entiers, unité de la devise).
- `LigneProposee` : `{ cle, ecritureId, ligne, numero, journal, dateEcriture, libelle, reference | null, sens, montant,
  reste, montantPropose }` (`reste` : le reste à lettrer à la lecture, 0 pour une ligne lettrée entièrement ; les
  autres champs sont ceux du moment de la proposition).
- `Provenance` : `{ type: 'REGLE', source: 'REGLE_DU_LETTRAGE', critere: 'REFERENCE' | 'MONTANT_ET_DATE', fenetreJours,
  explication }` ou `{ type: 'IA', source: 'IA', ia: { propositionId, capacite: 'comptabilite/lettrage@1', version,
  confiance, expireLe }, explication, article? }`.
- `Reserve` : `{ code: 'ECART_A_SOLDER' | 'LETTRAGE_PARTIEL', message }`.
- Refus : 400 `IDENTIFIANT_MALFORME`, corps invalide, `DECISION_NON_PERMISE`, `MOTIF_INATTENDU`, `FENETRE_INVALIDE` ;
  404 `PROPOSITION_INTROUVABLE`, `TIERS_INTROUVABLE` ; 409 `PROPOSITION_DEJA_DECIDEE`, `PROPOSITION_CADUQUE`,
  `PROPOSITION_EXPIREE`, `PROPOSITION_NON_PRETE` (en lot) ; et les refus de `LettrageService.lettrer`
  (`LIGNE_DEJA_LETTREE`, `EXERCICE_CLOS`, `ECART_AU_DELA_DU_SEUIL`…).
- **Fait publié** : `ia.proposition.decidee@1` (déjà publié par 1279, même copie épinglée) pour une proposition « IA ».
- **Manifeste 0.26.0** : `routesLectureSeule` + la lecture ; `ia.capacites` + `comptabilite/lettrage@1`, `finalites` +
  `lettrage`. Aucun droit neuf, aucun fait neuf, aucune configuration neuve (`IA_SERVICE_URL`, `IA_DELAI_MS` de 1279).
- **Pour A et D (FE-191)** : quatre routes ; « Règle » ou « IA » de `provenance` ; « prêt » ou « à relire » de `prete`
  et `reserves` (le message de la réserve en phrase) ; « par Prénom Nom » de `decision.par` et `proposeePar`.

## Fichiers communs (D-L8-1)

- `prospera-comptabilite-service` : `src/lettrage/lettrage.service.ts` (B : `DemandeDeLettrage.reprise`, origine reprise
  dans `choixDuLettrage`, lecture publique `lignesOuvertes`) ; `src/lettrage/lettrage.module.ts` (B : `exports:
  [LettrageService]`, complément du 16/12) ; `src/module.manifest.ts` et sa garde (0.26.0) ;
  `src/instance/effacement/plan-d-effacement.ts` (une collection) ; `openapi.json` (cliché). Source du manifeste :
  `manifestes/comptabilite.manifest.ts` 0.26.0 (cette PR) ; recopie au catalogue → B.
- `prospera-ia-service` : `src/modules/ia/capacites/index.ts` (une ligne, prêt de B).

## Demandes

- → B : relire la PR ia-service de la capacité (prêt de `capacites/`) et les deux retouches de `src/lettrage/` ;
  recopie du manifeste 0.26.0 au catalogue.

## Preuves (2026-12-17 → 19, sans CI GitHub)

- Comptabilité `492c8d5` (sur `dev` `7f5a785`, rebasée sans push forcé ; #64 → #65 → #67 → #68) : `npm test -- --ci`
  dans l'image de vérification Linux 143/143 suites, 2318 passés ; build et `eslint src test` 0 ; tsc 0 ; openapi 8/8.
- Socle Docker : `lettrage-propose` 9/9 ; `lettrage.socle` de B vert (26) ; `imputation-proposee` et `instance` verts
  (passe du 17/12) ; `schemas:compatibilite` 0. La passe réelle a trouvé une erreur de la fixture (« fv 311 » ne vaut
  pas « FV-311 » pour `referenceNormalisee` de B, qui garde le tiret) : corrigée dans le test, pas dans la règle.
- Condition de B : `lettrage.controller.spec` (configuration réelle du service) — un `reprise` dans le corps de
  POST …/lettrages est refusé en 400 et jamais transmis.
- Preuve réelle `test/socle/ia-reelle-lettrage` contre `prospera-ia-service` `dev` `6f1da24` (cas 1248 : état publié
  `ia` et `comptabilite` EN_SERVICE, capacité ouverte sans essai) : 5/5 (somme prête, partiel `LETTRAGE_PARTIEL`,
  rien de sûr ⇒ `RIEN_A_PROPOSER` ou contenu vide, jeton sans droit dit par un état, fait décidé ACCEPTEE au registre).
- ia-service #12 (capacité N0, `dev` `893c464`) puis #15 (ambigu ⇒ `rienAProposer(motif)`, `dev` `6f1da24`) :
  suite complète 381 passés, tsc, build, lint 0. Un gabarit de langage, ajouté puis retiré avant la relecture : la
  capacité reste déterministe (D-1280-9 ; le niveau « modèle » vient après le socle « documents et lots », Fable).

### Preuve « langage » avec un vrai modèle (2026-12-18)

- Modèle : `ai/qwen3:4b-instruct-2507-q4_K_M`, moteur **Docker Model Runner** (llama.cpp, CPU, hôte, port 7777),
  recette de 1279 (`travail-1279-dmr.sh`, `LLM_HOTES_INTERNES`). Testé : comptabilité `63e5b22`, ia `99e3e02`.
- Temps : chauffe 17,2 s (modèle déjà chargé par 1279) ; `ia-reelle-lettrage` **6/6 en 9,8 s**.
- Résultat attendu et constaté : le lettrage **n'appelle pas le modèle** (`origine` REGLE, `versionLangage` nul, pas de
  `redaction`) ; le vrai appel au modèle est prouvé par `essai/redaction@1` dans la preuve de 1279 (13,7 s).

## Nommé pour plus tard

- Les routes de 969 retirées ou alignées (D-1280-11) ; une mémoire des lettrages (rapprochements déjà acceptés pour
  un tiers) ; un modèle (`MODELE`) au-delà de la règle N0 ; l'ouverture de la capacité après 1248 ; FE-191.

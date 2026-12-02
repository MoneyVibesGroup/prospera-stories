# STORY-1161 : Le programme de travail de la clôture du dossier

Status: done — **livrée le 2026-12-02** : balance **#190** (`dev` `e1b9ff7`) ; manifeste `balance` inchangé ; fiche
et contrat annoncés avant le code (stories **#1262**). Lot 8 de B, n° 19,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 19 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-274 · **Points :** 5 · **Dépôt :** `balance-service` (module `revision` de 1159, D-1159-1 ; aucun module
Nest neuf, `app.module.ts` intact). **Dépend de :** 1160 (les feuilles), 1159 (la revue analytique, l'empreinte
canonique), 1148 (les contrôles avant de clore un mois, comptabilité), 453/492 (l'échéance de dépôt lue au paquet
fiscal, `EcheanceDepotService`). **Lit :** les contrôles d'un mois de la comptabilité (`GET
…/exercices/{exerciceId}/periodes/{periode}/controles`, 1148, jeton du membre) et une version de pièce de la GED (1119,
comme 1160). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1161, AC-1 → AC-4) ;
`frontend-stories/FE-164.md` (attendu 3 « Le travail », « Routes », « Écarts » 6, 8, 11) ; le livre (hors dépôt) :
`39_Checklist_cloture_annuelle_50_points.docx`, `28_Programme_de_controle_mensuel.xlsx` (20 contrôles),
`37_Retroplanning_de_cloture_annuelle.xlsx` (J-30 → J+60) ; code relu sur `origin/dev` de balance **`b5512c6`**.

---

## Pourquoi

L'associé veut voir, pour chaque dossier, ce qui reste à faire avant le dépôt, qui le fait et pour quand. Aujourd'hui,
c'est une checklist papier de cinquante points et un rétroplanning dont les dates sont écrites à la main (« avant J+120
(30/04) »). Le programme de travail est la troisième partie du dossier de révision (FE-164, « Le travail ») : il relie
les travaux à leurs preuves — la revue analytique (1159), les feuilles (1160), les contrôles du mois (1148), une pièce.

## Ce qui existait (relu avant d'écrire)

- Le module `revision` : revue analytique (1159 : figée quand une version porte les balances N et N-1 de référence),
  feuilles de justification (1160 : `REVUE` sur la balance de référence courante), empreinte canonique
  (`empreinteDeLaRevue`), adaptateur de la GED au jeton du membre (`SourceGedHttp`), portée du portefeuille
  (`PorteeDossiersService`).
- `EcheanceDepotService` (`modules/balance`, 453 → 492) résout la date limite de dépôt de la DSF depuis le **calendrier
  du paquet fiscal** du pays du dossier, le régime et le type d'entité ; il ne lève jamais (date ou motif). Il n'était
  pas exporté par `BalanceModule`.
- La comptabilité sert `GET /api/v1/dossiers/{d}/exercices/{exerciceId}/periodes/{AAAA-MM}/controles` (1148,
  `comptabilite:dossier:consulter`) : `statutDeLaPeriode`, `peutEtreClos`, `bloquants[]`, `aExpliquer[]`, `leves[]`.
  `balance-service` ne l'appelait pas.
- Aucun programme de travail : **rien n'était livré**.

## Contrat annoncé avant le code (2026-12-02)

Routes neuves de `balance-service` (gate `balance`, rôles `TENANT_ADMIN` | `TENANT_USER`, portée du dossier ; `{e}` =
année civile, clôture au 31/12 comme 1159 et 1160) :

- `GET /api/v1/programme-de-travail/referentiel` — le référentiel publié (`programme-de-travail@1`, version, travaux
  annuels et contrôles mensuels : `{ code, cycle, libelle, periodicite: ANNUELLE | MENSUELLE, preuveAttendue { type,
  cycle? }, automatique, echeance { depuis: CLOTURE | DEPOT | FIN_DU_MOIS, jours }, points[] }`).
- `GET /api/v1/dossiers/{d}/exercices/{e}/programme` — n'écrit rien : `{ dossierId, exercice, referentiel { contrat,
  version }, cloture, depot { date | null, motif? }, statut: EN_COURS | TERMINE, taches[], avancement, terminaison? }`.
  Une tâche : `{ code, cycle, libelle, periodicite, preuveAttendue, automatique, echeance (AAAA-MM-JJ | null),
  echeanceMotif?, enRetard, responsable? { userId, par, le }, statut: A_FAIRE | FAIT | SANS_OBJET, motif?, preuve?,
  fait? { par, le } }`. `avancement` : `{ total, faites, sansObjet, aFaire, enRetard, taux }`.
- `PUT …/programme/{code}` `{ statut, motif?, preuve? }` — `FAIT` exige la preuve attendue (`NOTE { texte }`,
  `PIECE_GED { pieceId, version }` vérifiée à la GED, `CONTROLES_DU_MOIS { exerciceId }` vérifiée à la comptabilité sur
  le dernier mois de l'exercice) ; `SANS_OBJET` exige un motif ; `A_FAIRE` rouvre. Les deux rôles.
- `PUT …/programme/{code}/responsable` `{ userId | null }` — l'associé (`TENANT_ADMIN`).
- `POST …/programme/terminer` — l'associé : toutes les tâches `FAIT` ou `SANS_OBJET` ; le programme se fige (tâches,
  preuves, empreinte SHA-256).
- `GET /api/v1/programme-de-travail/portefeuille?exercice=` — l'avancement de chaque dossier commencé de la portée, et
  la charge par responsable (`{ userId, aFaire, enRetard, faites }`).

Refus neufs : 404 `TACHE_INCONNUE` ; 409 `TACHE_AUTOMATIQUE`, `PROGRAMME_TERMINE`, `PROGRAMME_MODIFIE` ; 422
`MOTIF_EXIGE`, `PREUVE_EXIGEE`, `PREUVE_NON_ATTENDUE`, `TACHES_A_FAIRE`, `CONTROLES_NON_PASSES`,
`CONTROLES_INTROUVABLES`, `CONTROLES_NON_CONSULTABLES` (et ceux de la GED de 1160) ; 503 `COMPTABILITE_INDISPONIBLE`
(et `DOCUMENTS_INDISPONIBLES`).

**Manifeste `balance` inchangé** (D-1161-12). **Appel sortant neuf** : la comptabilité (1148), jeton du membre réémis ;
variable `COMPTABILITE_SERVICE_URL` (défaut `http://comptabilite-service:3420`).

## Ce qui doit être vrai à la fin

- AC-1 : un référentiel versionné (`programme-de-travail@1`), relu du livre : chaque tâche a un libellé, un cycle, une
  périodicité, la preuve attendue (et sa source dans le livre).
- AC-2 : pour un dossier et un exercice, les tâches instanciées, leur responsable, leur statut (`SANS_OBJET` motivé) et
  leur preuve liée (feuille 1160, revue 1159, contrôles 1148, pièce de la GED).
- AC-3 : les échéances se calculent depuis la clôture et la date de dépôt lue au paquet ; aucune date en dur.
- AC-4 : l'avancement se lit au portefeuille, avec la charge par responsable (que 319 lira).

## Décisions retenues par défaut (contestables)

- **D-1161-1 — dans le module `revision`**, une collection neuve `programmes_de_travail` (une par dossier et
  exercice) ; au plan d'effacement et d'export (36 objets). `EcheanceDepotService` est exporté par `BalanceModule`.
- **D-1161-2 — le référentiel est une donnée versionnée livrée avec le service** (`programme-de-travail.json`, contrat
  `programme-de-travail@1`, version 1.0.0, vérifiée au chargement ; patron des anomalies du journal, 1157) et publié
  par une route. Le programme retient la version de son instanciation.
- **D-1161-3 — relecture du livre** : les 50 points deviennent **35 travaux annuels** (regroupés quand ils se prouvent
  ensemble ; chaque travail cite ses points). Non repris : le point 1 (note de cadrage interne à l'entreprise) et le
  point 5 (calendrier diffusé : c'est ce programme) ; le point 48 (dossier complet) est le geste « terminer ». Les
  dates en dur du rétroplanning (« J+120 (30/04) », « J+180 (30/06) ») ne sont pas reprises : la date de dépôt vient
  du paquet (AC-3) ; l'approbation et le greffe, après le dépôt, sortent du programme. Deux travaux viennent du
  programme mensuel pour le dernier mois (paie et dettes sociales ; déclarations déposées), comme dans la maquette. Les
  20 contrôles mensuels sont au référentiel (`MENSUELLE`), publiés, **pas instanciés** : le programme d'un mois est
  nommé pour plus tard (la clôture d'un mois a déjà ses contrôles, 1148). Libellés et délais à valider par un expert.
- **D-1161-4 — la preuve attendue** : `REVUE_ANALYTIQUE` et `FEUILLES` / `FEUILLE {cycle}` sont **automatiques** (la
  tâche est faite quand la revue est figée sur les balances de référence N et N-1, quand chaque feuille de solde non nul
  — ou la feuille du cycle — est `REVUE` sur la balance courante) ; on ne les coche pas (409 `TACHE_AUTOMATIQUE`),
  mais on peut les dire `SANS_OBJET`. Les autres se cochent avec leur preuve : `NOTE` (texte), `PIECE_GED` (vérifiée au
  jeton du membre, empreinte gardée, D-1160-6), `CONTROLES_DU_MOIS` (vérifiés à la comptabilité, D-1161-5).
- **D-1161-5 — les contrôles du mois (1148)** : la preuve cite l'`exerciceId` de la comptabilité ; le mois lu est le
  dernier de l'exercice (`{e}-12`) ; acceptée si le mois est clos ou `peutEtreClos` (aucun bloquant, tout « à
  expliquer » levé) ; sinon 422 `CONTROLES_NON_PASSES` (bloquants et à expliquer comptés). 404 ⇒ `CONTROLES_INTROUVABLES`,
  403 ⇒ `CONTROLES_NON_CONSULTABLES`, délai ou réponse hors contrat ⇒ 503 `COMPTABILITE_INDISPONIBLE`. Le constat est
  gardé (mois, statut, compteurs, version des contrôles, lu le).
- **D-1161-6 — les échéances** (AC-3) : `CLOTURE + jours` (délais du rétroplanning du livre : J-15 → J+45) ou
  `DEPOT + jours` (jours ≤ 0) ; la date de dépôt est celle d'`EcheanceDepotService` (calendrier du paquet, régime, type
  d'entité). Une échéance depuis la clôture qui tomberait après le dépôt est ramenée au dépôt. Sans date de dépôt
  (motif du paquet), les tâches `DEPOT` n'ont pas d'échéance (`echeanceMotif`). `enRetard` : `A_FAIRE` et échéance
  passée (jour UTC). Les délais du cabinet, réglables : nommés pour plus tard.
- **D-1161-7 — `SANS_OBJET` exige un motif** (422 `MOTIF_EXIGE`) ; `FAIT` exige la preuve du type attendu (422
  `PREUVE_EXIGEE`, `PREUVE_NON_ATTENDUE`) ; `A_FAIRE` efface preuve et motif.
- **D-1161-8 — le responsable** se nomme par l'associé seul (maquette FE-164, écart 8) ; un `userId` (le nom est à
  l'écran, depuis l'annuaire du cabinet) ; `null` le retire.
- **D-1161-9 — terminer** : l'associé ; refus 422 `TACHES_A_FAIRE` (codes) ; le programme se fige (tâches calculées,
  preuves, responsables, empreinte SHA-256) ; ensuite tout geste rend 409 `PROGRAMME_TERMINE` ; le `GET` sert le figé.
- **D-1161-10 — l'avancement** (AC-4) = faites / (total − sans objet), en % à deux décimales (`null` si tout est sans
  objet) ; au portefeuille, les dossiers qui ont un programme écrit pour l'exercice (comme D-1160-11), et la charge par
  responsable (tâches `A_FAIRE`, en retard, faites) que la vue de 319 lira.
- **D-1161-11 — le `GET` n'écrit rien** (D-1159-14) ; le premier geste crée le programme ; concurrence par `rev`
  (409 `PROGRAMME_MODIFIE`, D-1160-5).
- **D-1161-12 — manifeste `balance` inchangé** : aucun droit (D-1160-13), aucun fait ; les `GET` passent déjà en lecture
  seule (la garde lit la méthode). Les lectures du programme entreront à `routesLectureSeule` avec 1162 (une seule
  recopie au catalogue, que tient pour l'heure une autre sous-session de B).
- **D-1161-13 — balance non exigée** : le programme se lit sans balance de référence validée (les tâches automatiques
  restent `A_FAIRE`, la raison dite dans `automatiqueMotif`).

## Réponse aux « Écarts » de FE-164 (part de 1161)

- **1** (backend) : 1161 servi.
- **6** (horloge de la démonstration) : sans objet côté B ; `enRetard` se calcule à la date du serveur.
- **8** (droits) : aucun droit ; responsable et terminer à l'associé, cocher aux deux rôles.
- **11** (charge par collaborateur, avancement au portefeuille) : servis par `GET …/programme-de-travail/portefeuille`.
- Écart neuf : la maquette montre 13 travaux ; le référentiel en tient 35 (les 50 points relus, D-1161-3).

## Livraison (2026-12-02)

- **balance #190** (`dev` **`e1b9ff7`**, `headRefOid` `1dfccfd`, arbres identiques) : conforme au contrat
  annoncé. Module `revision` : `programme-de-travail.json` (référentiel `programme-de-travail@1` 1.0.0, 35 + 20 tâches),
  `programme.regles.ts` (lecture vérifiée du référentiel, échéances, avancement, charge, geste), `source-controles.ts`
  (port et adaptateur HTTP des contrôles du mois de la comptabilité), `programme.service.ts`, deux contrôleurs,
  collection `programmes_de_travail` (plan d'effacement et d'export : 36 objets) ; `EcheanceDepotService` exporté par
  `BalanceModule` ; `COMPTABILITE_SERVICE_URL` (défaut `http://comptabilite-service:3420`).
- **Preuves** : Node 24 (étage `verification`, sur `289c7fa`) 315/315 suites (2 sautées), 6 423 tests — les invariants de
  câblage et de portée compris ; e2e (Node 25) 41 suites, 2 493 tests ; unitaires du programme 91 (référentiel,
  échéances, avancement, geste ; service en mémoire) et de l'adaptateur de la comptabilité ; `compose up` sain (délai de
  démarrage à 5 min par la surcharge de 1160), routes neuves montées (401) ; mutation : 44 mutants, 42 tués (4 survivants
  tués par 4 cas), 2 équivalents (dont un retiré du code) ; lint, `tsc` 0 ; CI GitHub verte.
- **Verrou Docker** : 12:27 → 12:36, 12:37 → 12:41 ; rendu, aucun conteneur `grp-b`.
- **Écart à la fiche annoncée** : D-1161-3 disait « point 4 » non repris ; c'est le point 5 (le calendrier) — le
  point 4 (les confirmations) est repris par CA-02 ; corrigé ci-dessus. Quatre tâches automatiques, pas trois (CA-15,
  CA-24 : feuille du cycle ; CA-26 : revue ; CA-27 : toutes les feuilles).

## Nommé pour plus tard

- Le programme d'un mois (contrôles `MENSUELLE` instanciés par mois).
- Les délais du cabinet réglables (par cabinet, par dossier).
- La lettre de recommandations comme preuve automatique (1162).
- Les lectures du programme dans `routesLectureSeule` (avec 1162).

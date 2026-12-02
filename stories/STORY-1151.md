# STORY-1151 : Les provisions pour risques et charges ont un registre

Status: done — **livrée le 2026-12-02** : comptabilité **#39** (`dev` `e366476`), catalogue **#118** (`dev` `67219cb`),
source du manifeste stories **#1229** (`main` `0443c4b`) ; fiche et contrat annoncés avant le code (stories **#1226**). Lot 8 de B, n° 14,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 14 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-272 · **Points :** 5 · **Dépôt :** `prospera-comptabilite-service` (dossier neuf `src/provisions`,
servi par le module des écritures ; `app.module.ts` inchangé) ; `platform-catalog-service` (recopie du manifeste
`comptabilite`). **Dépend de :** STORY-1147 (périodes), 970 (clôture de l'exercice, piste par exercice), 1142 (plan
2.4), 1149 et 1150 (écriture proposée au brouillard OD, bloc porté par l'écriture, refus de correction, existant lu sur
les écritures validées). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1151, AC-1 → AC-4) ;
`frontend-stories/FE-161.md` (attendu 4, « Routes », « Écarts » 1 et 4) ; maquette
`prototypes/exemples/generer-compta-fe161.py` (risques P-1 → P-4 : dotation 950 000, reprise 400 000) ; plan
`syscohada-revise@2.4` (comptes 19, 691, 697, 791, 797, 854, 864 du plan publié) ; code relu sur
`origin/dev` de la comptabilité **`000cea5`**. **Demande de D ajoutée** (session de groupe, 02/12) : `origine`
facultative dans `DemandeDeSaisie` (STORY-1173, D-1173-11).

---

## Pourquoi

Le comptable connaît les risques du client (un procès, une garantie donnée, une amende contestée). Aujourd'hui il les
tient sur un tableur, décide à la clôture s'il faut doter, maintenir ou reprendre, et passe les écritures à la main ;
rien ne garde les trois conditions qui justifient une provision, ni ce qui est déjà provisionné risque par risque, ni la
trace de la revue.

## Ce qui existait (relu avant d'écrire)

- Rien des provisions : aucune route, aucune table, aucune collection (FE-161 : « registre des provisions : n'existe
  pas »).
- 1150 : le patron complet d'une écriture de fin d'exercice proposée par la machine — table d'imputation déclarée par
  référentiel (une donnée), calcul pur, existant lu sur les écritures validées (moins les contre-passées), au brouillard
  du journal `OPERATIONS_DIVERSES`, bloc sur l'écriture, `…_DEJA_PROPOSEE`, `…_NON_CORRIGEABLE`, versions en ajout seul
  pour ce que règle le comptable (procédures).
- 970 : la clôture de l'exercice refuse tôt ce qui manque (`exigerToutesCloses` de 1147) ; la piste est une chaîne par
  exercice.
- Plan 2.4 (SN) : 191 litiges, **192 garanties données aux clients** (l'écart 1 de FE-161 le disait absent : il est au
  plan officiel), 197 restructuration, 1981 amendes et pénalités, 1988 divers ; 6911 / 7911 (exploitation), 6971 / 7971
  (financières), 854 / 864 (HAO).
- `BrouillardService.saisir` n'écrit aucune `origine` (une saisie humaine : `SAISIE` par absence) ; D pose
  `origine: IMPORT` par une mise à jour juste après (D-1173-11).

## Contrat annoncé avant le code (2026-12-02)

Routes neuves (comptabilité, OpenAPI vivant) :

| Route | Droit | Réponse |
|---|---|---|
| `GET /api/v1/dossiers/{d}/provisions` | `comptabilite:dossier:consulter` | `{ risques: [vue] }` (dernière version de chaque risque) |
| `POST /api/v1/dossiers/{d}/provisions` | `comptabilite:ecriture:saisir` | 201 la vue du risque (version 1) |
| `PUT /api/v1/dossiers/{d}/provisions/{risqueId}` | `comptabilite:ecriture:saisir` | 200 la vue (version + 1) ; `motif` exigé |
| `POST /api/v1/dossiers/{d}/provisions/{risqueId}/fin` `{ cause, date, motif, pieceId }` | `comptabilite:ecriture:saisir` | 200 la vue (version + 1, close) |
| `GET /api/v1/dossiers/{d}/exercices/{e}/provisions?au=` | `comptabilite:dossier:consulter` | le calcul, risque par risque, et l'état de la revue |
| `POST /api/v1/dossiers/{d}/exercices/{e}/provisions/revue` `{ au?, decisions }` | `comptabilite:ecriture:saisir` | 201 `{ revue, ecritures }` |

**Un risque** (création et `PUT`) : `{ nature: LITIGE | GARANTIE | AMENDE | RESTRUCTURATION | AUTRE, classement?:
EXPLOITATION | FINANCIER | HAO, description, pieceId?, montantEstime, probabilite: QUASI_NULLE | POSSIBLE | PROBABLE |
QUASI_CERTAINE, date, conditions: { obligation, sortieProbable, estimationFiable }, motif? }`. **Vue** : les mêmes
champs, `risqueId`, `version`, `classement` (celui de la table par défaut), `etat: PROVISION | PASSIF_EVENTUEL | CLOS`,
`fin?: { cause: DISPARU | REALISE, date, motif, pieceId }`, `ecritPar`, `ecritLe`.

**Le calcul** (`GET …/exercices/{e}/provisions`) : `{ au, devise, risques: [{ risque, etat, comptes: { provision,
dotation, reprise }, besoin, existant, dotation, reprise }], totaux: { besoin, existant, dotation, reprise },
passifsEventuels, existantNonVentile, revue: { version, au, revuePar, revueLe, decisions, ecritures } | null, aRevoir:
[risqueId], propositionsEnCours: [{ ecritureId, nature, numeroProvisoire }] }`.

**La revue** : `decisions: [{ risqueId, decision: MAINTENUE | AJUSTEE | REPRISE, montantEstime? (AJUSTEE), motif?
(AJUSTEE, REPRISE), cause? et pieceId? (REPRISE) }]`, une par risque ouvert à la date `au`.

**Les écritures** : au brouillard du journal `OPERATIONS_DIVERSES`, `origine` **`PROVISION`** (valeur **ajoutée** à
`OrigineDEcriture` et au filtre `origine` de `GET …/ecritures`), bloc **`provision`** sur la vue : `{ nature: DOTATION |
REPRISE, au, revue, risques: [{ risqueId, version, besoin, existant, montant }] }`.

| Nature | Lignes |
|---|---|
| Dotation | D le compte de dotation du classement de chaque risque (6911, 6971, 854) ; C son compte de provision (19x) — sommés par compte |
| Reprise | D le compte de provision ; C le compte de reprise du classement (7911, 7971, 864) — sommés par compte |

Refus neufs : 422 `REFERENTIEL_SANS_PROVISIONS`, `REVUE_INCOMPLETE` (`details.risques`), `RISQUE_HORS_REVUE`,
`DECISION_INVALIDE` ; 404 `RISQUE_INTROUVABLE` ; 409 `RISQUE_CLOS`, `PROVISION_DEJA_PROPOSEE`,
`PROVISION_NON_CORRIGEABLE` (`PUT …/ecritures/{id}`) ; **clôture de l'exercice (970)** : 409
`REVUE_DES_PROVISIONS_MANQUANTE` (`details.risques`). Repris : `PERIODE_INVALIDE`, `PERIODE_HORS_EXERCICE`,
`PERIODE_CLOSE`, `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT`, `PIECE_JUSTIFICATIVE_INCONNUE`, `DEVISE_A_PRECISER`, refus du
plan du dossier.

**Données** : `provisions-pour-risques@1` (SN version 1, `a-valider-par-expert`) ; collections `risques_et_charges`
(par dossier) et `revues_des_provisions` (par exercice), en ajout seul, au plan d'effacement. Piste de l'exercice :
`PROVISIONS_REVUES` (la revue), `ECRITURE_PROPOSEE` (les écritures). **Aucun droit neuf, aucun fait.** Manifeste
**0.17.0** (les deux `GET` en `routesLectureSeule` ; la mineure suivante si 1173 de D fusionne avant) : recopie au
catalogue et aux sources.

**Demande de D** : `DemandeDeSaisie.origine?` (`SAISIE` par défaut, `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE`), écrite
par `BrouillardService.saisir` dans la transaction de la saisie et dans les données de son entrée de piste ; la route
HTTP de saisie ne l'expose pas (une saisie humaine reste `SAISIE`) ; la correction garde l'origine de l'écriture.

## Ce qui doit être vrai à la fin

| AC | Critère | Où c'est prouvé |
|---|---|---|
| AC-1 | Registre par dossier : nature, description, pièce, montant estimé, probabilité, date | `provision.spec.ts`, `provisions.service.spec.ts`, socle |
| AC-2 | Trois conditions cochées une à une ; provision seulement si les trois ; sinon passif éventuel | `provision.spec.ts`, socle |
| AC-3 | Dotation 6911 / financière / HAO selon le classement, lu de la table ; reprise 7911… ; 6971 « HAO » du livre non repris | `provision.spec.ts` (cas de la maquette : 950 000 / 400 000), socle |
| AC-4 | Chaque clôture d'exercice exige la revue de chaque ligne ouverte (maintenue, ajustée, reprise), à la piste | `provision.spec.ts`, socle `provisions` (clôture refusée puis passée) |

## Décisions retenues par défaut (contestables)

- **D-1151-1 — La table `provisions-pour-risques@1`**, SN seul (le SMT tient la trésorerie ; CIMA et SFD : aucune,
  `REFERENTIEL_SANS_PROVISIONS`) : par nature, le compte de provision et le classement par défaut — litige 191, garantie
  192, amende 1981, restructuration 197, autre 1988, tous `EXPLOITATION` par défaut ; par classement, la dotation et la
  reprise — exploitation 6911 / 7911, financier 6971 / 7971, HAO 854 / 864 ; journal `OPERATIONS_DIVERSES`. Valeurs
  proposées, **à valider par un expert**. Le livre impute en 6971 « HAO » : non repris (6971 est une dotation
  financière ; le HAO est 854).
- **D-1151-2 — Le classement est porté par le risque** (AC-3, « selon la nature ») : celui de la table par défaut ; le
  comptable en choisit un autre (une perte de change en financier, une restructuration en HAO) — aucune règle ne
  l'infère, le choix est écrit au risque.
- **D-1151-3 — Le registre est par dossier, en versions en ajout seul** (comme les procédures de 1150) : chaque
  changement est une version de plus, avec son auteur, sa date et son motif (exigé dès la version 2) ; la pièce, si elle
  est donnée, est vérifiée chez document-service. Montants en francs entiers (l'unité de tenue, D-1150-13), positifs.
- **D-1151-4 — Les trois conditions** (AC-2) sont trois booléens cochés un à un. Le besoin d'un risque à la date
  d'arrêté est son montant estimé s'il est ouvert à cette date (date ≤ `au`, pas de fin ≤ `au`) et que les trois sont
  cochées ; sinon 0 : un risque ouvert sans les trois est un **passif éventuel** (`etat: PASSIF_EVENTUEL`, servi à part
  pour la note annexe). La probabilité est une information du comptable : aucune règle ne la lie aux conditions.
- **D-1151-5 — L'existant par risque** : les écritures de provision validées du dossier datées au plus tard à `au`
  (dotation +, reprise −), moins celles qu'une contre-passation validée annule (comme D-1150-7). Le reste du solde des
  comptes de provision de la table (saisi à la main, à-nouveau d'avant Prospera) est servi en `existantNonVentile`,
  jamais touché.
- **D-1151-6 — La revue est un seul geste** (AC-4 ; FE-161 « Faire la revue et passer les 2 écritures ») : une décision
  par risque ouvert à `au` (`REVUE_INCOMPLETE` nomme ceux qui manquent ; `RISQUE_HORS_REVUE` un risque non ouvert ou
  inconnu, ou cité deux fois) ; `AJUSTEE` écrit une version (montant, motif), `REPRISE` clôt le risque (cause, motif,
  pièce exigés, datée de `au`), `MAINTENUE` ne change rien. Puis, dans UNE transaction : la revue (collection, version +
  1 dans l'exercice, la version revue de chaque risque), l'entrée de piste `PROVISIONS_REVUES` de l'exercice, et zéro à
  deux écritures proposées (dotation, reprise de la seule différence par risque), datées de `au` (fin de l'exercice par
  défaut), `PROPOSE_PAR_LA_MACHINE`, pièce interne `PROVISION-<id>`. Une revue sans écriture est valable (tout
  maintenu, rien à doter).
- **D-1151-7 — La fin d'un risque hors revue** (`POST …/fin`) : cause `DISPARU` ou `REALISE`, date, motif et pièce
  exigés (FE-161). Le besoin tombe à 0 dès la date ; la reprise de l'existant se propose à la revue suivante. Un risque
  réalisé : la charge réelle (le jugement payé, la garantie exécutée) se saisit à part, sur sa pièce ; Prospera ne la
  passe pas.
- **D-1151-8 — La clôture de l'exercice exige la revue** (AC-4) : `POST …/cloture` (970) refuse 409
  `REVUE_DES_PROVISIONS_MANQUANTE`, avec les risques nommés, quand un risque ouvert à la fin de l'exercice n'a pas été
  revu dans une revue de cet exercice à sa dernière version (un risque modifié après la revue se revoit). Refus tôt, hors
  transaction, comme `exigerToutesCloses`. SN seul. STORY-1152 rangera cette étape parmi les travaux d'inventaire.
- **D-1151-9 — Une écriture de provision ne se corrige pas** (409 `PROVISION_NON_CORRIGEABLE`), comme 1149 et 1150 ;
  une proposition encore au brouillard ⇒ 409 `PROVISION_DEJA_PROPOSEE` (l'abandonner, puis refaire la revue).
- **D-1151-10 — Aucun droit neuf** (écart 4 de FE-161) : lire, `comptabilite:dossier:consulter` ; tenir le registre,
  clore un risque, faire la revue, `comptabilite:ecriture:saisir` ; valider, `comptabilite:ecriture:valider`.
- **D-1151-11 — La déductibilité fiscale des provisions n'est pas traitée** : ni le paquet fiscal ni la table ne
  l'écrivent, aucune règle n'est inventée. C'est une donnée réglable, **à valider par un expert**, à poser avec le
  résultat fiscal (STORY-1163) ; le registre la portera alors par risque.
- **D-1151-12 — Factoriser avec 1150 sans la casser** : les briques communes sont déjà partagées (numérotation,
  piste, périodes, plan du dossier, `exigerExerciceOuvertAuJournal`, `bornesDe`, `dateDArrete`) ; le reste suit le
  patron de 1150 dans `src/provisions`. Seule la recherche du journal OD (`journalDesOd`) devient commune (un module
  `src/ecritures/journal-des-od.ts`, que 1150 reprend sans changer son refus). Fusionner les deux calculs en un moteur
  générique alourdirait 1150 pour un gain faible : nommé pour plus tard si une troisième table le justifie.
- **D-1151-13 — L'origine d'une saisie** (demande de D) : `DemandeDeSaisie.origine?` parmi `SAISIE`, `IMPORT`, `REGLE`,
  `RECURRENTE`, `MODELE` ; `SAISIE` (ou rien) n'écrit pas le champ, comme avant (le filtre `origine=SAISIE` lit
  l'absence) ; une autre valeur est écrite dans la transaction et dans les données de la piste. Une valeur hors liste
  est une faute de programmation (erreur, pas un refus). Non exposée par la route HTTP.

## Réponse aux « Écarts » de FE-161 (part de 1151)

- Écart 1 (comptes à confirmer ; 192 absent ; natures HAO et financière non outillées) : 191, 192, 197, 1981, 1988,
  6911/7911, 6971/7971, 854/864 à la table, confirmés au plan 2.4 ; 192 est au plan officiel (la maquette met la garantie
  en 1988) ; le classement financier et HAO est outillé (D-1151-2).
- Écart 4 (droits) : aucun droit neuf (D-1151-10).
- Routes « à confirmer » : `GET/POST …/provisions` sous le dossier (le registre est par dossier), le calcul et `POST
  …/provisions/revue` sous l'exercice.

## Livraison (2026-12-02)

- **comptabilité #39** : `dev` **`e366476`** (avec `a851daf`, `656a57e`), `headRefOid` `269c8d6`, arbres identiques ;
  `dev` n'avait pas bougé depuis `000cea5`. **catalogue #118** : `dev` `67219cb` (`comptabilite` 0.17.0 seul ;
  `financement` 0.11.0 de C non recopié). **stories #1229** : source du manifeste 0.17.0 (`main` `0443c4b`).
- Dossier `src/provisions`, servi par le module des écritures (`app.module.ts` inchangé) : la table
  `provisions-pour-risques@1` et les règles pures (`provision.ts`), les deux collections (`provision.schema.ts`), le
  service (registre, calcul, revue), deux contrôleurs (registre du dossier ; calcul et revue de l'exercice), la garde de
  la clôture (`garde-des-provisions.ts`, servie au module de la clôture). `src/ecritures/journal-des-od.ts` est commun à
  1150 et 1151. La demande de D (`DemandeDeSaisie.origine`) est dans `brouillard.service.ts`.

### Preuves

- Node 24 (image `verification`, depuis `origin/MNV-1151` `269c8d6`) : **107/107 suites, 1 655 tests** (3 ignorés).
- `docker compose up` sain ; socle sur pile `grp-b` neuve : **`provisions` 6/6** (neuve : registre, calcul au 30/06,
  revue du 30/06 et ses refus, dotation 1 600 000, non corrigeable, fin d'un risque, garde de la clôture rouge puis
  verte, revue du 31/12 : dotation 950 000 et reprise 400 000, les chiffres de la maquette FE-161 ; un risque changé
  après la revue se revoit), `cloture` 30/30, `instance` 12/12 (plan d'effacement), `depreciations` 5/5, `ecritures`
  19/19. Au premier passage, `provisions` 5/6 : un `PUT` sans motif passait (voir « Pièges ») ; corrigé, rejoué 6/6.
- Mutation : **38/38** sur la logique neuve (trois conditions, ouverture, besoin, comptes, validité, calcul, revue,
  non revus, écritures, existant, origine de la saisie), un à la fois.
- Catalogue : `manifeste` 98/98 ; garde contre `origin/main` : rouge sur `financement` seul (attendu). Lint, `tsc` 0.
- **Verrou Docker** 04:14 → 04:25 et 04:25 → 04:29, rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- Refus de plus : 422 `RISQUE_INVALIDE` (`details.raison` : montant hors francs entiers positifs, fin avant la date du
  risque) ; 409 `RISQUE_CLOS` aussi quand une version concurrente du même risque est écrite pendant le geste.
- L'état d'un risque dans le registre (`GET …/provisions`) est celui du jour (horloge du service) ; dans le calcul,
  celui de la date d'arrêté.
- `existantNonVentile` lit le solde des comptes de provision de la table (191, 192, 197, 1981, 1988), pas toute la
  racine 19.
- La garde de la clôture lit la dernière revue de l'exercice (pas l'union des revues) ; la revue rend aussi `revueId`.
- Le motif d'un changement est exigé par le corps (`ModifierRisqueDto`, classe sœur de l'inscription).

### Nommé pour plus tard

Déductibilité fiscale des provisions (D-1151-11, avec 1163) ; un moteur commun aux tables de fin d'exercice (D-1151-12) ;
l'étape « provisions » parmi les travaux d'inventaire (1152) ; l'écran (FE-161, A).

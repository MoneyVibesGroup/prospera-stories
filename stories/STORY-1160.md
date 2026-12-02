# STORY-1160 : La justification des comptes, feuille par feuille

Status: done — **livrée le 2026-12-02** : balance **#188** (`dev` `14be042`), catalogue **#124** (`dev`
`f0d2f67`, `balance` 1.4.0) ; fiche, contrat et source du manifeste annoncés avant le code (stories **#1248**). Lot 8 de B, n° 18,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 18 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-274 · **Points :** 8 · **Dépôt :** `balance-service` (module `revision` de 1159, D-1159-1 ; aucun module
Nest neuf, `app.module.ts` intact). **Dépend de :** 1159 (le module, l'empreinte canonique), 1117 (la balance de
référence d'une date). **Lit :** les métadonnées d'une version de pièce de la GED (`document-service`, route de 1119,
jeton du membre — information à D). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1160, AC-1 →
AC-5 ; Q-2 : la revue de justification exige deux personnes) ; `frontend-stories/FE-164.md` (attendu 2 « Les soldes »,
« Routes », « Écarts » 3, 4, 5, 8, 10, question 2) ; code relu sur `origin/dev` de balance **`6028cdd`**.

---

## Pourquoi

Le collaborateur prouve chaque solde du bilan : la banque par son relevé et l'état de rapprochement, les clients par la
liste des factures ouvertes, l'État par les déclarations. Aujourd'hui, ces feuilles vivent dans un tableur, sans lien vers
les pièces, sans trace de qui a préparé et de qui a revu. La feuille de justification est la deuxième pièce du dossier de
révision (FE-164, partie « Les soldes ») ; 1161 la liera au programme de travail.

## Ce qui existait (relu avant d'écrire)

- Le module `revision` (1159) : la revue analytique, l'exercice en année civile (`resoudreExercice`), la balance de
  référence au 31/12 (`BalanceRepository.trouverReference`, la dernière VALIDÉE sinon le dernier BROUILLON), l'empreinte
  SHA-256 d'un contenu canonique (`empreinteDeLaRevue`), les auteurs `{ userId, role }`.
- `document-service` sert `GET /api/v1/ged/cabinet/pieces/{pieceId}/versions/{version}` (1119) au jeton du membre
  (`ged:piece:consulter`, portée du collaborateur) : dossier, nature, empreinte, `etat` — jamais le contenu. La
  comptabilité le lit déjà ainsi (`SourceGedHttp`, 338). `balance-service` connaît déjà `DOCUMENT_SERVICE_URL` (OCR).
- `GET …/tiers/{t}/lignes-a-lettrer` de la comptabilité est **par tiers** ; aucune route ne sert le détail non lettré
  **d'un compte** (voir « Nommé pour plus tard »).
- Aucune feuille de justification : **rien n'était livré**.

## Contrat annoncé avant le code (2026-12-02)

Routes neuves de `balance-service` (gate `balance`, rôles `TENANT_ADMIN` | `TENANT_USER`, portée du dossier ;
`{e}` = année civile ; montants en unités mineures, × 100, **signés débiteur positif** comme les soldes) :

- `GET /api/v1/dossiers/{d}/exercices/{e}/feuilles` — n'écrit rien : `{ dossierId, exercice, balance { id, version,
  etat, checksum, source }, feuilles[], taux }`. Chaque feuille résumée : `{ cycle, libelle, solde, totalElements, ecart,
  statut: A_PREPARER | PREPAREE | REVUE, perimee }`. `taux` : `{ feuilles, aPreparer, preparees, revues,
  montantTotal, montantJustifie, taux }` (taux en %, deux décimales ; `null` si rien à justifier).
- `GET …/feuilles/{cycle}` — la feuille : comptes de la balance (`{ compte, libelle, solde, justifie }`), `elements[]`,
  `explicationEcart`, `ecart`, statut, `preparation`, `revue` (avec `empreinte`), `renvois[]`, `versions` (figées),
  `structureReconduite[]` (les éléments de la feuille N-1 du même cycle, sans montants).
- `PUT …/feuilles/{cycle}/elements` `{ elements[], explicationEcart? }` — remplace la liste (feuille `A_PREPARER`). Un
  élément : `{ type: PIECE_GED | RAPPROCHEMENT | TABLEAU_IMPORTE, libelle, montant, compte?, piece? { pieceId, version },
  reference?, au?, lignes?[] { libelle, montant } }` — `piece` exigée pour `PIECE_GED`, `lignes` pour `TABLEAU_IMPORTE`
  (le montant est leur somme). Chaque pièce citée est vérifiée à la GED avec le jeton de l'appelant ; son empreinte et sa
  nature sont gardées.
- `POST …/feuilles/{cycle}/preparer` — `A_PREPARER` → `PREPAREE` : écart nul ou expliqué.
- `POST …/feuilles/{cycle}/revoir` — `PREPAREE` → `REVUE`, par une autre personne que le préparateur ; la feuille se
  fige (balance, comptes et soldes, éléments, écart, préparation, revue, empreinte SHA-256).
- `POST …/feuilles/{cycle}/renvoyer` `{ motif }` — `PREPAREE` → `A_PREPARER`.
- `GET /api/v1/justification/portefeuille?exercice=` — le taux de justification de chaque dossier commencé de la
  portée de l'appelant (l'associé : tout le cabinet ; le collaborateur : ses dossiers).

Cycles (`{cycle}`) : `TRESORERIE`, `CLIENTS`, `FOURNISSEURS`, `PERSONNEL`, `ETAT`, `IMMOBILISATIONS`, `STOCKS`,
`CAPITAUX_PROPRES`, `PROVISIONS`, `ATTENTE`.

Refus neufs : 400 `CYCLE_INCONNU` ; 404 `BALANCE_INTROUVABLE` ; 409 `BALANCE_NON_VALIDEE`, `FEUILLE_PREPAREE`,
`FEUILLE_REVUE`, `FEUILLE_NON_PREPAREE`, `REVUE_PAR_LE_PREPARATEUR`, `FEUILLE_MODIFIEE` ; 422 `ECART_NON_EXPLIQUE`,
`ELEMENTS_MANQUANTS`, `COMPTE_HORS_FEUILLE`, `PIECE_JUSTIFICATIVE_INCONNUE`, `PIECE_GED_NON_CONSERVEE`,
`PIECE_GED_NON_CONSULTABLE` ; 503 `DOCUMENTS_INDISPONIBLES`.

**Manifeste `balance` 1.4.0** : aucun droit, aucun fait ; `routesLectureSeule` reçoit les lectures du dossier de
révision (D-1160-14) : `GET …/exercices/{e}/revue-analytique` (1159), `GET …/exercices/{e}/feuilles`,
`GET …/exercices/{e}/feuilles/{cycle}`, `GET /api/v1/justification/portefeuille`. Recopie au catalogue (balance seul).

## Ce qui doit être vrai à la fin

- AC-1 : dix feuilles par cycle, chacune avec ses comptes de la balance, son solde, ses éléments et son écart.
- AC-2 : pièce de la GED vérifiée, relevé ou état de rapprochement, tableau importé ; total comparé au solde ; écart nul
  ou expliqué pour préparer. Le détail non lettré lu de la comptabilité : nommé pour plus tard (D-1160-9).
- AC-3 : `A_PREPARER` → `PREPAREE` → `REVUE` ; revue par une autre personne (409 `REVUE_PAR_LE_PREPARATEUR`).
- AC-4 : feuille revue figée avec son empreinte ; la structure de N-1 se reconduit en N, sans les montants.
- AC-5 : le taux de justification du dossier se lit au portefeuille.

## Décisions retenues par défaut (contestables)

- **D-1160-1 — dans le module `revision`** (D-1159-1), deux collections neuves : `feuilles_justification` (une par
  dossier, exercice et cycle) ; au plan d'effacement et d'export (36 objets).
- **D-1160-2 — dix cycles fixes, par préfixe de compte, le plus long l'emporte** : trésorerie `5` ; clients `41`, `491` ;
  fournisseurs `40` ; personnel `42` ; État et organismes sociaux `43`, `44` (la maquette met la CNSS avec l'État) ;
  immobilisations `2` ; stocks `3` ; capitaux propres `10` → `15` ; provisions et dettes financières `16` → `19` (l'épic
  dit « provisions », la maquette « dettes financières » : une seule feuille) ; autres tiers et attente `45` → `49`, et
  tout autre compte des classes 1 à 5. Les classes 6 à 9 n'ont pas de feuille (comptes de gestion). Une feuille pour un
  seul compte, détachée de son cycle : nommée pour plus tard ; un élément peut déjà viser un compte de la feuille.
- **D-1160-3 — la balance justifiée** : la balance de référence au 31/12 de l'exercice, **VALIDÉE exigée** (comme
  D-1159-3). Le travail est attaché à la balance (`id`) : si une autre balance devient la référence, la feuille repasse
  `A_PREPARER` (« périmée »), ses éléments gardés, ses versions figées intactes.
- **D-1160-4 — montants signés comme les soldes** (débiteur positif) ; `ecart = solde − Σ montants` ; par compte,
  `justifie` = somme des éléments qui le visent.
- **D-1160-5 — `PUT …/elements` remplace la liste** (idempotent), seulement en `A_PREPARER` ; 200 éléments, 500 lignes par
  tableau au plus. Concurrence : un compteur `rev` ; une écriture croisée rend 409 `FEUILLE_MODIFIEE`.
- **D-1160-6 — la GED est lue, jamais écrite** : `GET /api/v1/ged/cabinet/pieces/{p}/versions/{v}`, **jeton du membre**
  réémis (aucun jeton de service, aucun accès neuf chez D) ; une pièce doit être du même dossier et `CONSERVEE`. Une pièce
  déjà vérifiée dans la feuille (même `pieceId` et `version`) n'est pas relue. Délai : celui de l'OCR
  (`DOCUMENT_SERVICE_TIMEOUT_MS`). Codes de refus repris de la comptabilité (338).
- **D-1160-7 — préparer** exige un écart nul ou une explication, et au moins un élément si le solde n'est pas nul.
- **D-1160-8 — revoir** : toute autre personne que le préparateur (question 2 de FE-164), associé ou collaborateur ; pas
  de séparation des tâches dans la tenue (D-964-7 intacte). `renvoyer` (motif exigé) rend la feuille au préparateur ; une
  feuille revue ne se rouvre pas (question 3) : seule une nouvelle balance de référence ouvre une nouvelle version.
- **D-1160-9 — le détail non lettré d'un compte n'est pas un élément de cette story** : la comptabilité ne le sert que par
  tiers, et l'exercice de la comptabilité est un identifiant, pas une année. Un `TABLEAU_IMPORTE` le porte en attendant.
- **D-1160-10 — reconduction (AC-4)** : `structureReconduite` = les éléments `{ type, libelle, compte }` de la feuille
  N-1 du même cycle (dernière version figée, sinon la liste en cours), sans montants ni pièces ; calculée à la lecture.
  D'un mois à l'autre : nommé pour plus tard (les feuilles sont par exercice).
- **D-1160-11 — le taux** (AC-5) = Σ |solde| des feuilles `REVUE` (sur la balance courante) / Σ |solde| des dix feuilles,
  en %. Au portefeuille : les dossiers qui ont au moins une feuille écrite pour l'exercice ; un dossier sans feuille n'est
  pas listé (taux nul par construction).
- **D-1160-12 — le `GET` n'écrit rien** (D-1159-14) ; le premier geste crée la feuille.
- **D-1160-13 — aucun droit neuf** (le service n'en lit aucun) ; les deux rôles ont tous les gestes.
- **D-1160-14 — `routesLectureSeule`** : le dossier de révision (revue analytique figée, feuilles revues) est le dossier
  de travail du cabinet, qu'il doit pouvoir montrer après l'abonnement : ses lectures y entrent, celle de 1159 comprise
  (revient sur D-1159-13). Les `GET` passaient déjà en LECTURE_SEULE (la garde lit la méthode) : le manifeste le dit.

## Réponse aux « Écarts » de FE-164 (part de 1160)

- **1** (backend) : 1160 servi.
- **3** (« ranger au dossier de révision ») : la ligne se range par `PUT …/feuilles/TRESORERIE/elements`, élément
  `RAPPROCHEMENT` (`reference`, `au`, `piece` si l'état exporté est versé à la GED) ; aucune route de dépôt de pièce chez
  B.
- **4** (lien feuille ↔ GED) : `piece { pieceId, version }`, vérifiée, empreinte gardée.
- **5** (détail non lettré) : nommé pour plus tard (D-1160-9).
- **8** (droits) : aucun droit ; préparer, revoir, renvoyer ouverts aux deux rôles, revoir à un autre que le préparateur.
- **10** (PDF figé) : sans objet pour 1160 (feuille figée par son empreinte).

## Livraison (2026-12-02)

- **balance #188** (`dev` **`14be042`**, `headRefOid` `b873592`, arbres identiques) : conforme au contrat
  annoncé. Module `revision` : `justification.regles.ts` (cycles, comptes, écart, statut effectif, reconduction, taux),
  `source-ged.ts` (port et adaptateur HTTP de la GED), `justification.service.ts`, deux contrôleurs, collection
  `feuilles_justification` ; `ReadModelsModule` importé pour `PorteeDossiersService`.
- **catalogue #124** (`dev` **`f0d2f67`**) : `balance` 1.4.0 recopié seul (`missions` et `paie` non recopiés).
- **Vérification laissée par 1159** : `portee-cabinet.invariant` rejoué sous **Node 24** (image `verification`) sur
  balance `dev` `6028cdd` : **vert** (5/5) ; aucun correctif.
- **Preuves** : Node 24 (étage `verification`) 311/312 suites, 6 286 tests — le seul rouge, `export-balance.cout` (rapport
  de temps sous charge), rejoué vert ; l'invariant de câblage, rouge à la première passe (`ReadModelsModule` manquant),
  corrigé et vert ; e2e 40 suites, 2 442 tests ; `compose up` sain (délai de démarrage porté à 5 min par un fichier
  de surcharge de la preuve), routes neuves montées (401) ; mutation 51/51 (4 survivants tués par 4 cas) ; catalogue
  `manifeste` 105/105 ; lint, `tsc` 0 ; CI GitHub verte.
- **Verrou Docker** : 09:22 → 09:37, 10:37 → 10:48, 10:49 → 10:51 ; rendu, aucun conteneur `grp-b`.

## Nommé pour plus tard

- Le détail non lettré d'un compte lu de la comptabilité (route par compte côté comptabilité, et le passage de l'année
  à l'exercice de la comptabilité).
- Une feuille par compte détachée de son cycle ; des feuilles par mois.
- Les feuilles liées au programme de travail : 1161.

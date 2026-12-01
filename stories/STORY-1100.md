# STORY-1100 : Les archives du client apprennent la façon de classer du cabinet — et reçoivent les factures comptabilisées

Status: done — **livrée le 2026-11-24** : prospera-comptabilite-service **#20** (`e4a53cc` sur `dev`) et document-service
**#32** (`0716a58` sur `dev`) ; voir « Livraison ». Créée le 2026-11-18 à la demande de l'utilisateur (« côté archive,
c'est important aussi d'avoir cela »), prise le 2026-11-24 par la session du groupe C (lot 6), contrat #822 avant le code.

**Service :** `document-service` (module `ged`) · **Points :** 5
**Dépend de :** STORY-1087 (la GED s'ouvre au cabinet), STORY-1088 (retrouver une pièce), STORY-1097 (factures en
écritures) · **Écran :** FE-151

---

## Contrat annoncé avant le code (2026-11-24)

**Ajouts seuls**, dans deux dépôts tenus par C : `prospera-comptabilite-service` (il publie) et `document-service`
(module `ged`, il consomme et retient). Tout reste sous l'organisation du cabinet.

### 1. La mémoire de classement (points 1, 2, 4, 5 ; AC-1, AC-2, AC-5)

- **Clé** : le cabinet, puis l'**émetteur** : son NIF s'il est indexé (champ facultatif neuf `indexation.nifTiers`),
  sinon le tiers indexé, normalisé (sans accents, casse, ponctuation ni espace). Deux étages : le **fonds** du client,
  puis le **cabinet**.
- **Ce qui est retenu**, au **contrôle humain accepté** d'une pièce du cabinet (`CONTROLEE` : l'indexation est alors
  validée) : la nature, le tiers, la durée de conservation si elle a été changée, la **cote habituelle** (la boîte de
  l'original, si la pièce en a un), avec la pièce, l'auteur et la date. Le dernier choix remplace l'ancien.
- **Suggérer** : `GET /api/v1/ged/cabinet/pieces/{pieceId}/suggestion` (`ged:piece:indexer`) → `{ suggestion: { nature,
  tiers, nifTiers?, conservationAns?, boiteId?, cote?, source: { origine: MEMOIRE_FONDS | MEMOIRE_CABINET, memoireId,
  pieceRef, choisiLe, choisiPar } } | null }`. L'émetteur d'une pièce **pas encore indexée** est reconnu quand le NIF
  ou le nom d'une mémoire du cabinet se lit dans son **texte lu** (jamais pour une nature sensible, dont le texte n'est
  pas lu) ; une pièce déjà indexée prend son tiers. Une nature qui n'est plus au plan servi n'est jamais reproposée.
  Rien n'est appliqué sans geste.
- **Consulter et oublier** : `GET …/fonds/{numero}/memoire-de-classement` (`ged:piece:consulter`) ;
  `GET /api/v1/ged/cabinet/memoire-de-classement` et `DELETE …/memoire-de-classement/{memoireId}` (`ged:fonds:gerer`) ;
  chaque oubli est un acte `MEMOIRE_OUBLIEE` en ajout seul. Refus : 404 `MEMOIRE_INTROUVABLE`.
- **Natures sensibles** : la mémoire ne retient que la nature et le classement, jamais le texte lu (rien d'autre ne
  l'est, de toute façon).

### 2. Les factures comptabilisées rejoignent les archives (point 3 ; AC-3)

- **`prospera-comptabilite-service` publie** `comptabilite.facture.inscrite` (v1, par son outbox, schéma JSON
  `contrat/schemas/comptabilite.facture.inscrite.v1.json`, enregistré au registre de schémas) à chaque facture
  **inscrite au brouillard** (STORY-1097) : `{ eventId, schemaVersion: 1, organisationId, dossierId, exerciceId,
  exercice: { debut, fin }, ecritureId, numeroProvisoire, lotId, pieceId, sens: ACHAT | VENTE, avoir, dateEcriture,
  numeroFacture?, tiers?: { nom, nif? }, montantTTC, devise, inscriteLe, inscritePar }`. Aucun montant d'une ligne
  libre, aucun texte lu. Manifeste `comptabilite` **0.5.0** (`publie` + le topic).
- **`document-service` consomme** ce fait (copie du schéma dans `contrat/consommes/`, empreinte épinglée ; client Kafka
  de Confluent : `createTopics` avant `subscribe`, `metadataMaxAge: 10000`) et range la facture dans le **fonds du
  client** : le fonds du dossier dont la période couvre la date de l'écriture, sinon le plus récent du dossier. La pièce
  de la GED est une **copie** de la pièce déjà déposée (son `pieceId`, son empreinte), chiffrée comme toute pièce du
  cabinet, **pré-indexée** depuis l'écriture (nature facture d'achat, de vente ou avoir ; exercice ; date ; tiers ;
  montant ; référence = numéro de facture), avec `origine: { systeme: "comptabilite", id: ecritureId, empreinte }`. Le
  contrôle humain reste exigé avant le versement. **Sans fonds ouvert**, la facture attend (`ged_factures_a_ranger`) et
  se range à l'ouverture du premier fonds du dossier. Un rejeu ne range jamais deux fois (unique sur l'écriture).
- Manifeste `ged` **1.3.0** (`consomme` + routes de lecture neuves).

### Livraison (2026-11-24)

- **Comptabilité** (#20, `e4a53cc`) : `src/factures/evenement-facture-inscrite.ts`, schéma
  `contrat/schemas/comptabilite.facture.inscrite.v1.json` (au registre : sujet `comptabilite.facture.inscrite-value`
  neuf, compatible BACKWARD) ; l'inscription au lot et son fait s'écrivent dans **une** transaction ; manifeste
  `comptabilite` **0.5.0** (`prospera-stories@a525d76`, #826).
- **GED** (#32, `0716a58`) : `src/modules/ged/cabinet/` (mémoire de classement, suggestion, oubli, consommateur
  `comptabilite.facture.inscrite` du groupe `ged.comptabilite`, factures à ranger) ; collections
  `ged_memoire_de_classement`, `ged_memoire_oublis`, `ged_factures_a_ranger` ; unique partiel
  `une_piece_par_ecriture_comptable` dans `ged_pieces` ; `ajv` en dépendance d'exécution ; manifeste `ged` **1.3.0**
  (`prospera-stories@f703671`, #831). Codée par la sous-session de 1087 ; manifeste, recensement et gate par C.
- **Preuves, comptabilité** : unitaires Node 24 **1013** (3 ignorés) ; socle **334/334** (16 suites, vrai Mongo rs0 +
  Kafka), dont le fait conforme au contrat, envoyé par le relais, et aucun fait sur `DEJA_INSCRITE`.
- **Preuves, GED** : unitaires Node 24 **1157** (un échec de charge de `lecteur.spec`, vert seul) ; e2e **203/203**
  (14 suites) ; mutation **8/8** (cabinet avant fonds, texte sensible lu, nature hors plan reproposée, rejeu en double,
  facture sans fonds qui n'attend pas, apprentissage au rejet, mémoire partagée entre cabinets, oubli sans effet) ; gate
  `grp-c` : `healthy`, topic créé avant l'abonnement, **un vrai fait publié sur Kafka** est mis en attente `SANS_FONDS`,
  un fait hors contrat est écarté et journalisé sans bloquer le groupe (retard 0), son **rejeu** ne crée pas de seconde
  attente, les quatre routes neuves en 401 sans jeton, index uniques créés.
- **Recensement de STORY-695** (`test/dossier-portee-collaborateur.e2e-spec.ts`) : il rougissait depuis 1087 (44 routes
  du cabinet non classées ; seuls les e2e de la GED avaient été joués en 1087 et 1088). Les 44 routes sont inscrites dans
  une liste **fermée** et justifiée (`PORTEE_DU_CABINET` : portée par collaborateur de `DossiersClients`).
- **AC-4** (deux cabinets) : prouvé par les tests à deux organisations du module (unitaires et mémoire), et par la
  mutation « mémoire partagée entre cabinets » ; pas rejoué à deux cabinets sur la pile.

### Écarts au contrat, décidés au code

- **D-1100-5** : le schéma consommé est copié dans `contrat/consommes/` (empreinte épinglée) **et** dans
  `src/modules/ged/cabinet/schemas/` (l'image d'exécution n'embarque pas `contrat/`) ; un test les égale à l'octet.
- **D-1100-6** : `conservationAns` n'est jamais retenue : une pièce n'a pas de durée propre (elle suit sa nature,
  STORY-1087). Le champ existe dans la mémoire et la suggestion, vide.
- **D-1100-7** : une seule clé par étage : le NIF s'il est connu, sinon le nom ; une pièce indexée au seul nom ne
  retrouve pas une mémoire apprise sous le NIF. La reconnaissance dans le texte lu essaie le NIF et le nom retenus ; un
  nom de moins de 4 caractères n'est jamais reconnu dans un texte.
- **D-1100-8** : le texte lu (chiffré au repos, 1087) est déchiffré en mémoire pour la reconnaissance, jamais retenu.
- **D-1100-9** : l'invariant « aucune route DELETE » du module admet la seule `DELETE …/memoire-de-classement/{id}` ;
  elle marque la mémoire `oubliee` (rien n'est effacé), une réapprise la remet en service sous le même identifiant.
- **D-1100-10** : les factures en attente se rangent après `POST …/dossiers/{dossierId}/fonds` (déclenché par le
  contrôleur) ; une attente rangée passe `RANGEE` et reste en base.
- **D-1100-11** : l'exercice de la pièce rangée est l'année de la fin de l'exercice de l'écriture ; à date d'ouverture
  égale, le fonds au plus grand numéro d'archivage est choisi.
- **D-1100-12** : la pièce source est cherchée par `pieceId` parmi les pièces comptables du dossier (port
  `PiecesDeposees.lireParPieceId`). Vérifié : `document-service` garde le `pieceId` du dépôt tel quel, et la comptabilité
  y met le SHA-256 du fichier. Introuvable ⇒ attente `PIECE_INTROUVABLE`.
- **D-1100-13** : un fichier refusé par la GED (format, taille) met la facture en attente avec le code du refus ; une
  panne d'infrastructure lève, et le message est relu.

### Décisions prises au contrat (contestables)

- **D-1100-1** : la mémoire apprend au contrôle humain accepté, pas à la simple indexation : c'est l'indexation validée.
- **D-1100-2** : l'émetteur d'une pièce pas encore indexée se reconnaît dans son texte lu ; la GED ne lit pas de NIF
  structuré (son OCR rend du texte), la comptabilité si (ses factures arrivent avec leur tiers).
- **D-1100-3** : la GED ne connaît que l'inscription d'une facture : un brouillard abandonné ensuite laisse la copie au
  fonds (l'original reste un justificatif), avec son lien vers l'écriture ; un fait de désinscription est nommé pour
  plus tard.
- **D-1100-4** : le fait de la comptabilité vit dans son propre dépôt (`contrat/schemas/`), copié par la GED : le patron
  des deux dépôts aujourd'hui, sans passer par `prospera-plateforme` (tenu par B).

## Correctif FE-151 (D, 01/12) — deux fuites de la mémoire de classement

**Demande** : journal de A, « → B (29/11, FE-151, … STORY-1100) », points 2 et 3 ; transmise à D par B le 01/12
(journal de B, « → D (01/12, ouverture du lot 8 de B) », point (1)) ; détail dans `frontend-stories/FE-151.md`,
écarts 2 et 3. `document-service` est à D au lot 8 (passation de B, `origin/dev` `f6c00d6`). Aucun identifiant neuf :
commits `MNV-FE151(ged): …`, décisions D-FE151-k.

**Les deux fuites constatées sur `f6c00d6`** (l'écran de FE-151 les masque, mais la donnée part au navigateur) :

1. **La boîte d'un autre client** : `apprendre` retient la boîte de l'original (`boiteId`, `cote`) **aux deux
   étages**. L'étage `CABINET` sert de repli à tous les fonds du cabinet : une suggestion `MEMOIRE_CABINET` faite sur
   une pièce du client B rend la boîte et la cote du papier du client A, et la liste du cabinet
   (`GET …/memoire-de-classement`) les rend sur ses lignes `etage: CABINET`.
2. **Le tiers d'une nature sensible** : un bulletin de paie contrôlé fait retenir son tiers (« Employé n° 1 »), qui
   est aussi la clé de la mémoire (`emetteur: nom:employen1`). La liste du fonds (`ged:piece:consulter`) le rend à tout
   membre dans la portée, même sans `ged:sensible:consulter` (la pièce elle-même lui répond 404).

**Décisions** (contestables) :

- **D-FE151-1** : l'étage `CABINET` ne retient plus la boîte : seul l'étage `FONDS` garde `boiteId` et `cote` (c'est la
  boîte de **ce** client). À la sortie, une suggestion `MEMOIRE_CABINET` et toute ligne `etage: CABINET` de la liste du
  cabinet ne portent **jamais** `boiteId` ni `cote`, même pour une mémoire retenue avant le correctif. Les lignes
  `etage: FONDS` de la liste du cabinet gardent la boîte de leur fonds (elles nomment leur `fondsNumero`).
- **D-FE151-2** : une nature **sensible** n'est plus apprise, à aucun étage. La clé de la mémoire est le tiers lui-même
  (le NIF ou le nom de l'employé) : « ne pas retenir le tiers » revient à ne pas retenir la mémoire. Ce qui se perd est
  mince : le texte d'une nature sensible n'est jamais lu (D-1100-2), la mémoire ne servait qu'à une pièce dont le tiers
  est déjà saisi. FE-151 (question 5) n'affiche de toute façon jamais ces classements.
- **D-FE151-3** : les mémoires de nature sensible retenues **avant** le correctif, et celles dont la nature a quitté le
  plan servi (sensibilité inconnue, traitée comme sensible), ne sont rendues qu'à un membre qui a
  `ged:sensible:consulter` : liste du fonds, liste du cabinet et son journal des oublis, suggestion, réponse de l'oubli.
  Sans ce droit, elles n'existent pas (l'oubli répond `404 MEMOIRE_INTROUVABLE`, comme une pièce sensible répond
  `404 PIECE_INCONNUE`). Rien n'est effacé ; le titulaire du droit peut les oublier.
- **D-FE151-4** : sur Mongo, l'apprentissage efface désormais les champs facultatifs **absents** du dernier choix
  (`nifTiers`, `conservationAns`, `boiteId`, `cote`) : « le dernier choix remplace l'ancien » (AC-2) vaut aussi pour
  eux, comme le faisait déjà le double en mémoire. Une mémoire `CABINET` réapprise perd la boîte retenue avant le
  correctif. **Aucune migration** : la donnée ancienne ne sort plus (D-FE151-1, 3) et s'efface à la réapprise.
- **D-FE151-5** : `source.pieceRef` reste dans une suggestion `MEMOIRE_CABINET` : un identifiant opaque, requis par le
  contrat ; le lire passe par la portée du membre (`404 PIECE_INCONNUE` hors portée).

**Contrat** (annoncé avant le code, journal de D, « ⚠ Contrats ») : aucune route, aucun champ ne change de forme ;
`boiteId` et `cote` étaient déjà facultatifs. Ce qui change est la valeur rendue : jamais de boîte à l'étage `CABINET`,
jamais de mémoire de nature sensible sans `ged:sensible:consulter`. Manifeste `ged` inchangé (1.11.0).

**Hors de ce correctif** (même demande, « reçus, à suivre » au journal de D) : (2) `indexation.source` et `memoireId`,
(3) `dossierId`/`fondsNumero` à `POST /lots`, (4) FE-166 → 172, (5) AP-51.

**Livré le 2026-12-01** : prospera-ocr-service **#44**, `dev` **`e6ce40a`** (commit `MNV-FE151(ged)`), conforme à
l'annonce, sans écart. Fichiers : `src/modules/ged/cabinet/memoire.ts` (apprentissage, `$unset` du dépôt Mongo),
`memoire.service.ts` (sortie : `boiteDe`, `lisiblePar`), `memoire.controller.ts` (descriptions OpenAPI),
`cabinet.service.ts` (le plan passé à l'apprentissage), `memoire.service.spec.ts`, `test/ged-cabinet.e2e-spec.ts`.

- **Preuves** (Node 25, aucune n'exige Docker) : `memoire.service.spec` **22/22** — lecture croisée entre deux
  clients du même cabinet (la suggestion `MEMOIRE_CABINET` du client B ne contient ni l'identifiant ni la cote de la
  boîte du client A ; le client A retrouve la sienne ; la liste du cabinet), mémoires retenues avant le correctif (boîte
  à l'étage `CABINET`, bulletin de paie aux deux étages, oubli d'un bulletin) lues par le collaborateur du dossier,
  l'archiviste sans le droit sensible et l'administrateur, nature hors du plan servi, `$unset` du dépôt Mongo ; e2e
  **17/17 suites, 225 tests**, dont un test neuf par HTTP avec la vraie chaîne de gardes ; unitaires 118/121 suites
  (les 3 rouges connues du poste sous Node 25, sans rapport) ; **13 mutations rouges sur leur assertion** (boîte rendue
  à tous les étages, boîte retenue à l'étage `CABINET`, nature sensible apprise, apprentissage sans garde, nature
  inconnue lisible, droit sensible ignoré, suggestion du fonds puis du cabinet non filtrées, listes du fonds et du
  cabinet non filtrées, oublis non filtrés, oubli sans garde, Mongo sans effacement) ; lint des fichiers touchés,
  `tsc` du build.
- **Nommé pour plus tard** : les mémoires de nature sensible retenues avant le correctif restent en base (rien n'est
  effacé) ; le titulaire de `ged:sensible:consulter` peut les oublier. Pas rejoué sur la pile (aucun module, dépendance
  ni Dockerfile touché).

## Suite D (01/12) — l'origine du classement est gardée sur la pièce (FE-151, écart 1)

**Demande** : journal de A, « → B (29/11, FE-151, … STORY-1100) », point 1 (« l'indexation ne garde pas l'origine du
classement : ajouter un `indexation.source` facultatif (`MEMOIRE_FONDS`, `MEMOIRE_CABINET`, `LECTURE`, `SAISIE`) avec
le `memoireId` ») ; `frontend-stories/FE-151.md`, écart 1 et question 1 ; transmise à D par B le 01/12 (journal de B,
« → D (01/12, ouverture du lot 8 de B) », point (2)). Aucun identifiant neuf : commit `MNV-FE151(ged): …`, décisions
D-FE151-6 → 10. Les décisions D-FE151-1 → 5 du correctif ci-dessus restent entières.

**Contrat** (annoncé avant le code, journal de D, « ⚠ Contrats ») — **ajouts seuls, facultatifs** :

- `POST /api/v1/ged/cabinet/pieces/{pieceId}/indexation` accepte deux champs de plus :
  - `source` : `MEMOIRE_FONDS` | `MEMOIRE_CABINET` | `LECTURE` | `SAISIE` (facultatif) ;
  - `memoireId` : l'identifiant de la mémoire reprise (24 caractères hexadécimaux), **exigé** avec `MEMOIRE_FONDS` ou
    `MEMOIRE_CABINET`, **refusé** avec `LECTURE`, `SAISIE` ou sans `source` : `400 SOURCE_D_INDEXATION_INVALIDE`.
- L'indexation rendue (`indexation` de la pièce : réponse de l'indexation, du contrôle, `GET …/pieces/{id}`, pièces du
  fonds `GET …/fonds/{numero}/pieces`) porte `source` et `memoireId` quand ils sont connus ; absents sinon (toutes les
  pièces indexées avant la suite, et celles indexées sans `source`).
- Refus neuf : `422 MEMOIRE_INTROUVABLE` quand `memoireId` ne désigne pas une mémoire de ce cabinet, lisible par
  l'appelant, de l'étage dit (voir D-FE151-7). Aucun autre code ne change ; aucune route neuve ; aucun fait Kafka.

**Décisions** (contestables) :

- **D-FE151-6** : la forme est plate, comme A l'a écrite (`indexation.source` et `indexation.memoireId`), pas l'objet
  `source { origine, … }` de la suggestion : la pièce garde d'où vient son classement, pas un double de la mémoire
  (`choisiLe`, `choisiPar`, `pieceRef` se relisent par `GET …/memoire-de-classement`).
- **D-FE151-7** : `memoireId` est vérifié : la mémoire existe dans **ce** cabinet ; elle est lisible par l'appelant
  (D-FE151-3 : une mémoire de nature sensible n'existe pas sans `ged:sensible:consulter`) ; `MEMOIRE_FONDS` désigne une
  mémoire de l'étage `FONDS` **du fonds de la pièce**, `MEMOIRE_CABINET` une mémoire de l'étage `CABINET`. Sinon `422
  MEMOIRE_INTROUVABLE` (rien n'est écrit). Une mémoire **oubliée** entre la suggestion et l'indexation reste acceptée :
  le classement en vient bel et bien (l'oubli ne réécrit pas le passé).
- **D-FE151-8** : la source décrit **la dernière indexation** : une indexation sans `source` efface la `source` et le
  `memoireId` précédents (le classement a été retouché : on ne sait plus d'où il vient) ; un écran qui ne connaît pas le
  champ (tous ceux d'aujourd'hui) n'écrit donc jamais une marque fausse.
- **D-FE151-9** : au contrôle, une **nature corrigée** (`POST …/controle`, `issue: VALIDEE` avec une autre `nature`)
  fait passer la source à `SAISIE`, sans `memoireId` : l'archiviste a changé le classement repris. Un contrôle qui ne
  corrige rien garde la source.
- **D-FE151-10** : le dépôt (`POST …/pieces`) ne prend pas de `source` : la source se dit à l'indexation, seule route où
  l'écran de FE-151 reprend une suggestion ou une lecture. Une copie rangée par le système (comptabilité, fiscal) n'en a
  pas (son `origine` dit déjà d'où elle vient). La destruction visée garde `source` et `memoireId` (aucune donnée
  personnelle).

**Livré le 2026-12-01** : prospera-ocr-service **#45**, commit `MNV-FE151(ged)` **`23e381f`** (`dev` **`cc5ad5a`** avec
les deux autres points de la demande), conforme à l'annonce, sans écart. Fichiers : `pieces/piece.ts` (`source`,
`memoireId`, `SOURCES_D_INDEXATION`), `pieces/depot-ged.ts` (schéma Mongo), `cabinet/cabinet.service.ts`
(`sourceValide`, indexation, contrôle, vue), `cabinet/cabinet.controller.ts` (DTO, OpenAPI), `cabinet/memoire.ts`
(`parId`), `ged.refus.ts` (`SOURCE_D_INDEXATION_INVALIDE`).
- **Preuves** (communes aux trois points, une PR) : Node 25 — unitaires 118/121 suites (1 471 passés ; les 3 rouges
  connues du poste), e2e **17/17 suites, 228 tests** (+3 par HTTP) ; Node 24 (étage `verification`, archive de
  `93411b9`) — unitaires **121/121 suites, 1 475 passés**, e2e **17/17, 228/228**, `tsc` du build ; **mutations 32/32**
  rouges sur leur assertion ; pile `grp-d` (§1.5 : `ged.module` change) — `document-service` **healthy**, la route des
  lots mappée, MongoDB réel (index `lots_du_fonds` créé ; bordereaux scellés : total 2, mois 2026-11 = 1, 2026-12 = 1). Pour ce point : `memoire.service.spec` +8 (forme, quatre refus 422 dont l'autre cabinet,
  l'autre fonds et le mauvais étage, la mémoire sensible, la mémoire oubliée, la nature corrigée, le schéma Mongo) ;
  e2e par HTTP (400 au bord et au service, 422, la marque relue au rechargement puis effacée) ; 9 mutations tuées.

## Pourquoi

L'archiviste d'un cabinet indexe chaque pièce versée au fonds d'un client : nature, exercice, tiers, date, montant,
référence (STORY-1087, AC-3). Il refait chaque mois le même classement pour les mêmes émetteurs : les factures de la
CEET, les relevés de la banque, les avis d'imposition. Comme pour les écritures (STORY-1098), le cabinet veut que son
**propre** classement lui soit **suggéré et pré-rempli**, modifiable, et **jamais montré à un autre cabinet**.

## Ce qui est attendu

1. **Retenir chaque indexation validée**, pour une clé :
   - la clé : le **cabinet** (toujours), puis l'émetteur de la pièce (NIF lu, sinon nom normalisé), puis le type de
     pièce lu (facture, relevé, avis…) ;
   - ce qui est retenu : la nature du plan de classement (y compris les natures ajoutées par le cabinet), le tiers, la
     durée de conservation si elle a été changée, la boîte ou cote habituelle quand le papier est rangé, avec la date et
     l'auteur.

   Le dernier choix validé remplace l'ancien.
2. **Pré-remplir** l'indexation d'une nouvelle pièce, avec sa **source** (« Repris de votre classement du 12/03,
   pièce … »). On lit la mémoire du **fonds de ce client**, puis celle **du cabinet**, puis rien. L'archiviste garde ou
   change ; **ce qu'il valide devient la mémoire**.
3. **Les factures comptabilisées rejoignent les archives.** Une facture inscrite au brouillard par STORY-1097 apparaît
   dans le fonds d'archives du client, avec sa référence et son empreinte, liée à l'original (patron de STORY-1087,
   AC-5). Elle est **pré-indexée depuis l'écriture** : tiers, date, montant, numéro, exercice, nature « facture d'achat »
   ou « de vente ». Il n'y a donc **pas de seconde saisie**.
4. **Consulter et oublier** une mémoire de classement (journalisé). Une nature retirée du plan de classement n'est
   jamais reproposée.
5. **Natures sensibles** (STORY-1087, AC-7) : la mémoire ne retient **que** la nature et le classement, jamais le texte
   lu.

## ⛔ Cloisonnement par cabinet (exigence de l'utilisateur, 2026-11-18)

- Mémoire, suggestions et natures propres appartiennent à **l'organisation du cabinet**. Aucune mémoire n'est
  partagée entre cabinets, et rien n'est indexé par le seul NIF.
- **Le même client suivi par deux cabinets** : l'archiviste de B ne reçoit **rien** du classement de A, et ne voit
  aucune pièce du fonds de A.

## Critères d'acceptation

- **AC-1** : la deuxième pièce du même émetteur, dans le même fonds, est pré-indexée comme la première, avec sa source.
- **AC-2** : un classement corrigé remplace la mémoire ; la pièce suivante propose le nouveau classement.
- **AC-3** : une facture inscrite au brouillard (STORY-1097) apparaît dans le fonds du client, pré-indexée, sans
  seconde saisie, et reliée à son écriture.
- **AC-4** : deux cabinets suivent le même client (même NIF) ; B ne reçoit aucune suggestion ni aucune pièce de A
  (test à deux cabinets, sur la vraie pile).
- **AC-5** : une mémoire oubliée n'est plus proposée, et l'oubli est journalisé.

## ✅ Ce que les cabinets veulent qu'on leur valide — salle du 2026-11-19 (V9)

Ajouté depuis `salle-cabinets-validations-2026-11-19.md`. Ce sont les critères qu'un cabinet vérifie lui-même avant d'adopter la solution.

- Le cabinet retrouve une pièce, une liasse ou un accusé d'un client en tapant le fournisseur ou le mois, en moins de trois gestes.

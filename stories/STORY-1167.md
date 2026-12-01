# STORY-1167 : La validation du client devient une pièce de la GED — `VALIDATION_CLIENT` publié avec `pieceGed`

Status: done — **livrée le 2026-12-01** : prospera-fiscal-service **#100** (`9ab5245` sur `dev`) ; voir « Livraison ».
Écrite le 2026-12-01 par la sous-session du groupe C juste avant de la coder (lot 8, n° 3 de C,
`PLAN-LOT-8-2026-11-27.md` §3.1) ; contrat annoncé avant le code (#1107, `main` 3e1cb19, « ⚠ Contrats » du journal de C).

**Epic :** EPIC-031 · **Points :** 3 · **FR :** FR-F35 (la validation du client, opposable), FR-F45 (retrouver toute
pièce depuis l'obligation) · **Salle des cabinets :** V9 (« la liasse figée, son accusé et la validation du client sont
dans le même fonds d'archives que les pièces ») · **Architecture :** AD-9 (la version scellée), AD-10 (journal chaîné,
aucun texte libre), AD-27 (aucun champ renommé : le schéma ne bouge pas).
**Service :** `prospera-fiscal-service` (dossier `obligations`, à C ; le fiscal est à C en entier depuis le 01/12,
départ `origin/dev` `31dd81f`). **Lu, jamais écrit :** le registre des dépôts engagés de D (330, `depots`).
**Dépend de :** STORY-324 ✅ (la pièce de validation, `validations_client`, la porte de « Déposée »), STORY-335 ✅ et sa
suite (le fait `fiscal.depot.piece-archivee` v1, l'outbox dans la transaction : fiscal #89 `dae6a10`), STORY-325 ✅ (le
dépôt scelle la version), STORY-1119 ✅ (la nature `VALIDATION_CLIENT` au plan du cabinet, la lecture d'une version de
pièce), STORY-1124 « h » et « j » ✅ (la GED consomme le fait, groupe `ged.fiscal`, et **rattache** déjà une
`VALIDATION_CLIENT` : document-service #42, #43).
**Lève :** D-335-14 (« `VALIDATION_CLIENT` non émis », à placer plus tard → C).

## Histoire

En tant qu'**expert-comptable**, je veux que l'accord du client qui a laissé partir une déclaration rejoigne, dans le
fonds d'archives du client, la déclaration déposée et son accusé, afin de retrouver des années plus tard, depuis
l'obligation, tout ce qui l'a fait partir.

## Ce que le code porte déjà (lu sur `origin/dev` `31dd81f` et `document-service` `origin/dev` `cc5ad5a`)

| Pièce | Ce qu'elle porte |
|---|---|
| La validation du client (324) | `POST /obligations/validations-client` : un document neuf dans `validations_client` (jamais récrit), une référence GED `{ gedPieceId (1 → 64), gedVersion }` **ou** libre, l'empreinte **déclarée** du fichier (`sha256:<hex>`, « tel que la GED le rend », D-324-2), `recueLe` (le jour de l'accord) ; un pointeur `validationClient` sur chaque obligation (la dernière pièce fait foi, D-324-1). Le fiscal n'appelle pas la GED (D-324-3). |
| La porte de « Déposée » (324, 325) | `A_DEPOSER → DEPOSEE` (`CycleObligationsService.transitionner`) : dossier exigeant ⇒ pièce présente et validant le déclaré qui part (`VALIDATION_CLIENT_REQUISE`, `_PERIMEE`) ; la pièce et le déclaré entrent dans la comparaison-échange ; la version courante est **scellée** dans la même transaction (`MongoRegistreObligations.transitionner`). |
| Le fait (suite de 335) | `fiscal.depot.piece-archivee` v1, schéma recopié à l'octet (`src/kafka/events/fiscal.depot.piece-archivee.v1.json`, sha256 LF `51838a86…3493`) : `VALIDATION_CLIENT` exige `pieceGed { pieceId (24 hexa), version (≥ 1), sha256 (64 hexa) }` et interdit `piece` ; **`depotId` (24 hexa) est requis pour toutes les natures**. Le contrat TS porte la nature ; aucun constructeur ne l'émet. |
| Le consommateur (`document-service`, `ged.fiscal`) | `PiecesFiscalesService.rattacher` : la pièce de la GED du même dossier, sa version, **la même empreinte** ⇒ `RATTACHEE` ; sinon l'attente nommée (`PIECE_GED_INTROUVABLE`, `EMPREINTE_DIVERGENTE`), reprise à chaque fait du dossier ; idempotence `(organisation, obligationId, numero, nature)` : rangée, elle ne change plus (`DEJA_RANGEE`) ; en attente, le dernier fait la remplace. |
| Les dépôts engagés (330, D) | `RegistreEngagementsDepot.deLObligation` (lecture, D-336-5) : les dépôts `ENGAGE` et `REMPLACE` d'une obligation, par version ; un seul `ENGAGE` par `(organisation, obligation, numéro)`. Un dépôt s'engage à `A_DEPOSER` ; la transition `DEPOSEE` ne l'exige pas. |

**Diagnostic** : rien ne manque chez la GED ; il manque au fiscal **le moment** et **les champs** du fait. Deux écueils
si l'on publiait à la consignation (ce que la proposition de B, « h », disait) : (1) il n'y a pas encore de dépôt engagé
— or `depotId` est requis ; (2) une seconde pièce pour la même version (le déclaré a changé, D-324-12) serait
`DEJA_RANGEE` à la GED : le fonds garderait l'accord **qui ne fait plus foi**. Publier **au dépôt** règle les deux.

## Critères d'acceptation

1. **(Le fait, au dépôt)** **Étant donné** une obligation `A_DEPOSER` dont la pièce courante de validation **désigne une
   pièce de la GED** et valide le déclaré qui part, et un dépôt engagé (`ENGAGE`) pour sa version courante, **quand** elle
   passe à « Déposée » **alors** un fait `fiscal.depot.piece-archivee` (`nature: VALIDATION_CLIENT`) part **dans la même
   transaction** que l'état, la version scellée et leurs actes — ensemble ou pas du tout.
2. **(Ce qu'il dit)** `pieceGed = { pieceId: gedPieceId, version: gedVersion, sha256: l'empreinte de la pièce sans le
   préfixe }` ; `numero` = la version scellée ; `depotId` = le dépôt engagé de cette version ; `date` = `recueLe` (le jour
   de l'accord) ; `occurredAt` = l'instant du dépôt ; les rattachements de l'obligation (dossier, implantation,
   redevable, taxe, période) ; ni `piece`, ni auteur, ni texte libre. **Valide contre le schéma recopié** (sha256
   inchangé).
3. **(Un fait par obligation validée)** Une pièce qui valide trois obligations donne un fait au dépôt de chacune, avec
   sa propre version ; jamais à la consignation.
4. **(Rien ne part)** sans pièce, sur une pièce **périmée** (dossier qui n'exige pas l'accord : la porte ne l'a pas
   jugée), sur une référence **libre** ou une **mention manuelle**, sur un `gedPieceId` qui n'est pas un identifiant de
   la GED (24 hexadécimaux), et **sans dépôt engagé** pour la version (nommé au journal du service). Dans ces cas le dépôt
   passe comme avant.
5. **(La porte ne change pas)** Les refus, leur ordre et les réponses de `POST /obligations/{id}/transition` restent ceux
   de 324 et 325. Seule précision : quand un fait part, la pièce lue entre dans la comparaison-échange même sur un dossier
   qui n'exige pas l'accord (`TRANSITION_CONCURRENTE` si elle a bougé).
6. **(Le circuit)** Le relais de l'outbox publie le fait (clé `orgId`, en-têtes `eventId`, `schemaVersion: 1`) ; la GED
   le rattache sans changement de son code.

## Contrat annoncé avant le code (2026-12-01)

**Aucun contrat existant ne change** : aucune route, aucun champ, aucun code de refus, aucun schéma (l'octet
`51838a86…3493` reste celui de la GED), aucune collection, aucun index, aucune migration, aucun droit ; le manifeste
`declarations` 1.1.0 porte déjà `fiscal.depot.piece-archivee` en `publie` (566).

- **Fait `fiscal.depot.piece-archivee` v1 — une nature de plus émise : `VALIDATION_CLIENT`.** Par l'outbox du fiscal,
  dans la transaction de `A_DEPOSER → DEPOSEE` (`POST /api/v1/obligations/{id}/transition`, `vers: DEPOSEE`) ; un fait
  par obligation déposée dont la pièce courante désigne une pièce de la GED et valide le déclaré déposé, avec un dépôt
  engagé pour la version. Champs : ceux du schéma, `pieceGed { pieceId, version, sha256 }`, sans `piece` (AC-2). Clé
  `orgId` ; topic sans suffixe.
- **Précision de comportement** de la transition vers `DEPOSEE` : AC-5.
- **Communs et classes partagées (D-L8-1 ; DepotsModule de D)** :
  - `RegistreObligations.transitionner` gagne un champ **facultatif** `faits` (les faits sortants, écrits à l'outbox dans
    la transaction) ; `MongoRegistreObligations` reçoit `OutboxService` (global) en **dernier paramètre facultatif** du
    constructeur. `DepotsModule` n'instancie pas cette classe (il reçoit `RegistreObligations` exporté par
    `ObligationsModule`).
  - `CycleObligationsService` reçoit `RegistreEngagementsDepot` (port de D, **lecture seule**) ; `ObligationsModule`
    fournit l'adaptateur de D `MongoRegistreEngagementsDepot` et le modèle `DepotDeclarationEnBase`, **en lecture**
    (patron de D-336-4, en sens inverse) : **D annonce à C tout changement de leur constructeur**.
  - `RegistreValidationsClient` et `MongoRegistreValidationsClient` (instanciés par `DepotsModule`) : **inchangés**.
  - Aucun fichier du dossier `depots` de D ; `kafka/events/piece-archivee-events.ts` gagne un constructeur pur.
- **→ D (document-service, `ged.fiscal`) : information, rien à étendre.** Le consommateur lit déjà `VALIDATION_CLIENT`
  (`rattacher`). La validation arrive au dépôt, pas à la consignation.

## Décisions (contestables)

- **D-1167-1 — Le fait part au dépôt, pas à la consignation.** La proposition de B (« h ») le plaçait à la consignation.
  Au dépôt : (1) la version est scellée, la pièce est celle que la porte a lue — exactement une par `(obligation,
  numero)`, la clé d'idempotence de la GED ; à la consignation, une seconde pièce pour la même version serait
  `DEJA_RANGEE` et le fonds garderait celle qui ne fait plus foi (D-324-1) ; (2) un dépôt engagé existe d'ordinaire
  (l'engagement se fait à `A_DEPOSER`), et `depotId` est requis par le schéma ; à la consignation il n'y en a presque
  jamais. `date` reste le jour de l'accord (B : « le jour de l'accord »).
- **D-1167-2 — Le schéma ne change pas.** `depotId` est requis pour toutes les natures ; le rendre facultatif pour
  `VALIDATION_CLIENT` demanderait de changer l'octet chez le producteur et chez la GED (garde d'octet, D-1124-29), la GED
  d'abord, et le type de sa route de lecture (`depotId` y est requis). **Sans dépôt engagé pour la version**, aucun fait
  ne part : le service le nomme au journal (`warn`, sans donnée du client), le dépôt passe. Nommé ci-dessous ; aucune
  demande ouverte.
- **D-1167-3 — Le dépôt engagé de la version, lu avant la transaction.** `RegistreEngagementsDepot.deLObligation`, filtré
  sur la version scellée, le dernier `ENGAGE` (à défaut le dernier relayé de la même version : la même déclaration, le
  même numéro). Il n'entre pas dans la comparaison-échange : un relais concurrent est un autre identifiant de la même
  version ; la GED ne range pas par lui.
- **D-1167-4 — Ce qui fait foi, et seulement ça.** Le fait part si le pointeur existe, si sa pièce (relue par
  `deLObligation` de 324, sans méthode neuve au port) porte une référence GED, si `gedPieceId` a la forme d'un identifiant
  de la GED (`^[0-9a-f]{24}$` : la GED n'en a pas d'autre ; 324 acceptait 1 à 64 caractères) et si le déclaré validé est
  celui qui part. Un dossier qui n'exige pas l'accord peut porter une pièce périmée : elle ne part pas (elle ne valide
  pas ce qui a été déposé). Règle **pure**, dans le domaine de C (`domain/obligations/validation-client.ts`).
- **D-1167-5 — L'empreinte : celle que 324 garde, sans son préfixe.** La pièce garde `sha256:<hex>` déclaré « tel que la
  GED le rend » ; le fait porte les 64 hexadécimaux. Le fiscal ne lit pas la GED au dépôt (D-324-3 tient : une
  dépendance HTTP de plus au dépôt, pour un contrôle que la GED fait à la réception) ; une référence fausse attend à la
  GED (`PIECE_GED_INTROUVABLE`, `EMPREINTE_DIVERGENTE`), visible dans `GET …/dossiers/{id}/pieces-fiscales`.
- **D-1167-6 — Dans la transaction du dépôt.** Le cas d'usage construit le fait (patron de D-335-12), le registre des
  obligations l'écrit par `OutboxService.enqueue` sous la session de la transition, après les actes ; un rollback
  l'efface, un rejeu de `withTransaction` garde le même `eventId`. Un registre sans outbox qui reçoit un fait lève (jamais
  un fait perdu en silence).
- **D-1167-7 — La pièce lue entre dans la comparaison-échange quand le fait part** (AC-5) : le fait nomme ce qui a été
  scellé, jamais une pièce consignée entre la lecture et l'écriture.
- **D-1167-8 — Aucune reprise des dépôts passés.** Les obligations déjà déposées avant 1167 n'émettent rien : aucune
  migration, aucun rejeu (l'outbox n'a pas d'historique à reconstituer ; la pièce reste consultable au fiscal et au
  dossier de contrôle, 336).

## Persistance et fichiers

Aucune migration, aucune collection, aucun index. Fichiers de C : `domain/obligations/validation-client.ts` (la règle
pure), `application/obligations/cycle-obligations.service.ts`, `ports/registre-obligations.ts`,
`adapters/mongo/mongo-registre-obligations.ts`, `modules/obligations/obligations.module.ts`,
`kafka/events/piece-archivee-events.ts` ; les tests (unitaires, `test/utils/registre-obligations-memoire.ts`, e2e des
obligations, conformité). Aucun fichier du dossier `depots`.

## Preuves attendues

Unitaires (règle pure : chaque cas d'AC-4 ; le constructeur du fait validé contre le schéma ; le cycle : fait passé ou
non, champs, garde) ; e2e des obligations (le dépôt avec une pièce de la GED émet un fait valide ; libre, mention, sans
engagement : rien) ; `test:conformite` sur MongoDB réel (transition, version, actes et ligne d'outbox tout ou rien ; une
panne de l'outbox n'écrit rien) ; mutations rouges sur une assertion ; Node 24 (unitaires, e2e, conformité) ; §1.5 :
`ObligationsModule` change ⇒ `docker compose -p grp-c` du fiscal (Redis compris) sain ; le fait écrit à l'outbox,
`SENT`, lu sur Kafka.

## Livraison (2026-12-01)

- **Code** : prospera-fiscal-service **#100**, fusionnée en rebase sur `dev` (**`9ab5245`** ; head `16b2f8a`, arbre
  identique ; partie d'`origin/dev` `31dd81f`, à jour à la fusion). Un commit. La branche de travail `MNV-1167` (deux
  commits WIP, poussée tôt) n'a pas pu être réécrite (push forcé refusé par le classifieur) : la livraison est partie de
  `MNV-1167-livraison`, le même arbre en un commit ; les deux branches restent sur GitHub, sans PR.
- **Conforme à l'annonce** : aucune route, aucun champ, aucun code de refus, aucun schéma, aucune migration. Deux
  précisions, sans effet sur le contrat :
  - le fait est écrit à l'outbox **avant** les actes de la transition, sous la même session : une panne du journal
    efface aussi le fait (la conformité le prouve, une mutation « hors session » rougit) ;
  - un registre sans outbox qui reçoit un fait refuse la transition **dans** la transaction (promesse rejetée, rien
    d'écrit) ; il dépose comme avant sans fait ;
  - deux raisons de plus nommées par la règle pure : `PIECE_ILLISIBLE` (la pièce du pointeur n'est pas relue) et
    `EMPREINTE_ILLISIBLE` (l'empreinte gardée n'est pas `sha256:<64 hexa>`) ; un identifiant de la GED écrit en
    majuscules part en minuscules (la forme de la GED).
- **Fichiers** (dossier `obligations` de C, et les communs annoncés) : `domain/obligations/validation-client.ts`
  (`validationArchivableAuDepot`, `depotEngageDeLaVersion`) et son test ; `kafka/events/piece-archivee-events.ts`
  (`construireValidationClientArchivee`) et son test ; `application/obligations/cycle-obligations.service.ts` et son test
  (et `rectificatives-obligations.service.spec.ts`, le constructeur) ; `ports/registre-obligations.ts` (`faits`) ;
  `adapters/mongo/mongo-registre-obligations.ts` (`OutboxService`) ; `modules/obligations/obligations.module.ts` ;
  `test/utils/registre-obligations-memoire.ts` (`faits`) ; `test/obligations.e2e-spec.ts` (un cas) ;
  `test/validation-client-fonds.conformite-spec.ts` (neuf). Aucun fichier du dossier `depots`.
- **Preuves** :
  - Node 24 (image `verification` de l'archive LF de la branche) : unitaires **300/301 suites, 4 629 tests** (1 suite et
    4 tests ignorés : BullMQ sans Redis) ; e2e **18/18 suites, 438 tests** (celles de D comprises : dépôts, dossier de
    contrôle, connecteur) ; **`test:conformite` 37/37 suites, 245 tests** sur un MongoDB `rs-fiscal` jetable (dont la spec
    neuve : l'état, la version, les actes et la ligne d'outbox `PENDING` ensemble ; une panne de l'outbox, puis du
    journal, n'écrit rien ; une comparaison-échange perdue n'émet rien ; un registre sans outbox refuse).
  - Node 25 (local) : obligations, domaine, faits et adaptateurs Mongo **55/55 suites, 912 tests** ; l'e2e des
    obligations (validation du client et 1167) vert.
  - **Mutations 21/21**, rouges sur une assertion : 18 unitaires (la pièce d'un autre pointeur, la périmée admise, une
    référence libre mal nommée, l'identifiant non ancré, gardé en majuscules, l'empreinte avec son préfixe, le dépôt
    d'une autre version, un relayé préféré à l'engagé, le plus ancien retenu ; la nature, la version de la GED ; la pièce
    hors de la garde, le fait non passé au registre, la version 1 en dur, le jour de la consignation, un autre instant,
    le dépôt de la version suivante, l'implantation perdue) et 3 sur MongoDB réel (le fait écrit hors de la session ;
    l'outbox absente admise ; un fait perdu). Huit premières écritures ne compilaient pas (un symbole devenu inutile, un
    `null` que le typage refuse) : réécrites en gardant l'intention, puis rejouées. « Sans dépôt engagé, un fait quand
    même » est **gardée par le typage** (un `depotId` `null` n'entre pas dans le fait) : équivalente, non jouée.
  - lint des fichiers touchés et `tsc` : 0 (les erreurs `no-unsafe-*` de `test/obligations.e2e-spec.ts`, lignes 3036 →
    3405, sont antérieures et hors du cas ajouté).
  - §1.5 — pile `grp-c` (MongoDB `rs-fiscal`, Redis, Kafka, MinIO ; image runtime de l'archive LF) : santé `ok`
    (mongodb, audit, kafka, redis) ; `ObligationsModule` initialisé, **0 `UnknownDependencies`** sur 582 lignes ; la
    transition en `401` sans jeton. Les 27 lignes d'erreur du journal sont les consommateurs qui retentent sur des topics
    absents d'un Kafka neuf (`Unknown topic or partition`), sans lien avec 1167.
  - **Pilote** (un fichier de test monté dans l'image, jamais commité) : deux obligations `A_DEPOSER` validées d'un geste
    par un courriel rangé dans la GED (vrais registres de 324 et 330), un dépôt engagé pour l'une seulement ; le vrai
    `CycleObligationsService` les dépose ⇒ **une** ligne d'outbox (aucune pour l'obligation sans engagement), valide
    contre le schéma ; **`SENT` en 1 s** par le relais BullMQ du service ; **lue sur Kafka** par un consommateur neuf : clé
    `orgId`, en-têtes `eventId` et `schemaVersion: 1`, payload identique à l'outbox.
  - L'aller-retour avec la GED (D) n'est pas joué : sa part (`rattacher`) est prouvée par 1124 « h » et « j » ; la forme
    du fait est la sienne, à l'octet.
  - **Verrou Docker** : quatre prises par des scripts autonomes, chacune rendue par son `trap` : 02:41 → 02:59
    (unitaires, e2e ; la conformité n'a pas démarré : chemin réécrit par Git Bash), 03:00 → 03:00 (arrêt immédiat, script
    corrigé), 03:14 → 03:16 (conformité et mutations MongoDB ; attente de B de 03:11 à 03:14), 03:18 → 03:19 (pile et
    pilote). Aucun conteneur `grp-c` restant.

## Nommé, non fait

- Un dépôt **sans engagement** n'emporte pas la validation au fonds (D-1167-2). Si le cabinet le veut, il faudra un
  `depotId` facultatif pour `VALIDATION_CLIENT` (l'octet du schéma, la GED d'abord, puis le fiscal).
- La vérification de la référence à la consignation (lecture de la version chez la GED, STORY-1119) : non retenue
  (D-1167-5).

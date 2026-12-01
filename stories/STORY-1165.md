# STORY-1165 : L'alerte d'échéance fiscale arrive au cabinet — cloche et e-mail sur `fiscal.obligation.alerte-echeance@1`

Status: done — **livrée le 2026-12-01** : prospera-notification-service **#93** (`7ae59eb`, `2e85382`, `45fb9e9` sur
`dev`) ; voir « Livraison ». Écrite le 2026-12-01 par la sous-session du groupe C juste avant de la coder (lot 8, n° 1 de
C, `PLAN-LOT-8-2026-11-27.md` §3.1) ; contrat annoncé avant le code (#1096, « ⚠ Contrats » du journal de C).

**Epic :** EPIC-030 · **Points :** 3 · **FR :** FR-F19 (être alerté avant l'échéance) · **Architecture :** AD-2 (un
secret ne passe jamais par le bus ; ici aucun), AD-3 (idempotence de l'`Envoi`), AD-12 amendé par STORY-651 (un message
système à un membre part sur l'e-mail par son seul identifiant).
**Service :** `prospera-notification-service`, **prêté par D** pour 1165 et 1166 (plan §1.3), SHA de départ `origin/dev`
`749b3cd`.
**Après :** STORY-318 (le fiscal produit l'alerte et la publie, fiscal #70 `cefbe20`), STORY-319 (le `responsable`).
**Demande servie :** « → D (2026-11-26, STORY-318) : prévenir par e-mail ou dans la cloche à l'approche d'une échéance
fiscale » (journal de C, « Demandes aux autres groupes »), placée au lot 8 de C dans le dépôt prêté par D.

## Histoire

En tant que **collaborateur de cabinet** responsable d'une obligation fiscale — ou, faute de responsable, **associé** du
cabinet —, je veux être prévenu dans l'application **et** par e-mail quand une obligation entre dans l'horizon d'alerte
sans être préparée ou dépasse son échéance sans être déposée, afin de ne pas découvrir le retard une fois la majoration
acquise, même sans ouvrir le calendrier.

## Ce que le code porte déjà

- **Le fait** (fiscal, `src/kafka/events/alerte-echeance-events.ts`, `origin/dev` `31dd81f`) : topic
  **`fiscal.obligation.alerte-echeance`**, clé de partition `orgId`, en-têtes `eventId` et `schemaVersion: 1`, par
  l'outbox dans la transaction de l'alerte ; une alerte par `(obligation, état, échéance applicable[, responsable])`
  (index unique `cle_alerte`, D-319-9). Corps : `{ schemaVersion: 1, eventId, occurredAt, orgId, alerteId, obligationId,
  dossierId, redevableId, taxe, libelle, periode, etat: EN_RETARD_DE_PREPARATION | ECHEANCE_DEPASSEE, echeance
  (AAAA-MM-JJ, l'applicable), echeanceLegale, reportee, horizonJours, datePreparationLimite, joursRestants (négatif une
  fois passée), statut, responsable (identifiant d'utilisateur ou null) }`. Aucune donnée personnelle, aucun nom de client.
- **Notification** : sept consommateurs supervisés (`ConsommateurReadModel` → `SupervisionConsommateur`) ; la **porte
  interne** `EnvoisService.demanderUnMessageInterne` (STORY-651), bornée aux clés de `CLES_ADRESSEES_A_UN_MEMBRE` : le
  destinataire est un **identifiant d'utilisateur**, membre actif de l'organisation (read-model `org_membres`), et sur
  l'e-mail le service résout lui-même l'adresse projetée de l'IdP (`utilisateurs`) ; consentement, suppression et journal
  s'appliquent comme à tout envoi. La cloche est le canal `in-app`. L'`Envoi` est unique par
  `(organisation, cleIdempotence, règle, destinataire, canal, tentative)`.
- Les rôles d'une appartenance publiés par `auth-service` : `TENANT_ADMIN` (les associés), `TENANT_USER`.

## Critères d'acceptation

1. **Étant donné** une alerte `EN_RETARD_DE_PREPARATION` dont le `responsable` est membre actif du cabinet **quand**
   notification la lit **alors** le responsable, et lui seul, reçoit une cloche et un e-mail : l'obligation (libellé), la
   période, l'échéance applicable (`JJ/MM/AAAA`) et les jours qui restent.
2. **Étant donné** une alerte sans `responsable` (ou dont le responsable n'est plus membre actif) **quand** notification
   la lit **alors** chaque associé actif du cabinet (`TENANT_ADMIN`) reçoit la cloche et l'e-mail ; un collaborateur
   (`TENANT_USER`) non désigné ne reçoit rien.
3. **Étant donné** une alerte `ECHEANCE_DEPASSEE` **quand** notification la lit **alors** le message dit l'échéance
   dépassée et le nombre de jours de retard (un autre modèle que l'alerte de préparation).
4. **Étant donné** le même fait relu (rejeu Kafka, même `eventId`) **quand** notification le traite **alors** rien de
   plus ne part : un envoi par destinataire et par canal.
5. **Étant donné** un fait hors du contrat (`schemaVersion` inconnue, champ manquant ou mal formé) ou périmé **quand**
   notification le lit **alors** il est ignoré et journalisé, l'offset avance ; une erreur technique remonte et le fait
   est rejoué ; le refus d'un canal pour un destinataire (adresse inconnue, désabonné, supprimé) n'arrête pas les autres.
6. **Étant donné** les deux modèles **quand** on les lit **alors** ils ne portent ni lien, ni montant, ni identifiant
   interne ; la route d'un utilisateur et la route directe de service refusent de les faire partir.
7. **Étant donné** une pile `grp-c` (notification, Kafka, MongoDB, Redis, mailhog) **quand** le fait v1 est publié **alors**
   l'e-mail est lu dans mailhog et la cloche est en base, pour les bons destinataires seulement, et un rejeu ne fait rien
   partir de plus.

## Contrat annoncé avant le code (2026-12-01)

**Aucun contrat existant ne change.** `fiscal.obligation.alerte-echeance` v1 est lu tel que le fiscal le publie ; aucune
route, aucun topic produit, aucun schéma JSON de `contracts/` ne bouge.

- **Consommateur neuf** dans notification : groupe **`notification-echeances-fiscales`** (variable facultative
  `KAFKA_ECHEANCES_FISCALES_GROUP_ID`), distinct de tous les autres, supervisé comme eux (`/health`).
- **Deux modèles système neufs** (socle, `in-app` et `email`, `fr` et `en`, aucune organisation ne les modifie) :
  - **`echeance-fiscale-a-preparer`** — variables `obligation`, `periode`, `dateEcheance`, `joursRestants` ;
  - **`echeance-fiscale-depassee`** — variables `obligation`, `periode`, `dateEcheance`, `joursDeRetard`.
  Les deux entrent à `CLES_ADRESSEES_A_UN_MEMBRE` : seule la porte interne les fait partir (la route d'un utilisateur
  rend `422 CHEMIN_D_ENTREE_INADAPTE`, aucun appelant de service ne les a dans son périmètre).
- **Ce que voit le cabinet** : les `Envoi` de module appelant `notification-service` (porte interne), clé d'idempotence
  `echeance-fiscale:<eventId>`, dans la cloche (`GET /api/v1/cloche`) et au journal des envois comme les autres.

## Décisions (contestables)

- **D-1165-1 — Le consommateur vit dans notification**, module neuf `echeances-fiscales`, sur le socle des consommateurs
  (`ConsommateurReadModel`, `fromBeginning` hérité). Il ne retient rien : l'idempotence est celle de l'`Envoi` (comme
  `DeclenchementConsumer`, STORY-588), aucun marqueur, aucune collection neuve, rien à effacer avec l'organisation.
- **D-1165-2 — Les destinataires** : le `responsable` du fait s'il est membre **actif** du cabinet, lui seul (D-318-8 :
  le responsable au moment de l'alerte) ; sinon les **associés**, c'est-à-dire les membres actifs `TENANT_ADMIN` (la
  demande de C du 26/11 : « sans responsable : les associés du cabinet » ; même choix que les messages KYC, STORY-1072,
  « les administrateurs du cabinet »). Un responsable parti du cabinet ne fait pas perdre l'alerte : elle va aux associés.
  Aucun associé actif : rien ne part, journalisé `ALERTE_SANS_DESTINATAIRE` (l'alerte reste lisible au calendrier du
  fiscal, `GET /obligations/alertes`).
- **D-1165-3 — Cloche ET e-mail à chaque destinataire**, comme `intervention-money-vibes` (arbitrage PO du 09/11 : la
  cloche pour qui est dans l'application, l'e-mail pour qui n'y est pas). Aucun SMS (le plan dit « cloche et e-mail »).
- **D-1165-4 — Deux modèles, un par état**, et non un modèle à condition : le moteur n'a pas de conditionnelle (AD-8), et
  les deux messages ne disent pas la même chose (agir avant la date ; la date est passée).
- **D-1165-5 — Les variables arrivent mises en forme par le consommateur** : `dateEcheance` en `JJ/MM/AAAA` depuis
  l'applicable `AAAA-MM-JJ` (sans fuseau : c'est une date, pas un instant) ; `joursRestants` (≥ 0) et `joursDeRetard`
  (la valeur absolue de `joursRestants`, ≥ 1) en chiffres ; `obligation` = `libelle` du fait, `periode` telle quelle. Le
  report n'est pas dit : la date est l'applicable, comme au calendrier.
- **D-1165-6 — Idempotence** : la clé `echeance-fiscale:<eventId>` (l'`eventId` du fait, celui que l'outbox du fiscal
  republie à l'identique) ; l'index de l'`Envoi` porte aussi le destinataire et le canal, donc une seule clé sert tous
  les envois d'un fait. Un rejeu ne fait rien partir de plus (AC-4).
- **D-1165-7 — Lecture du fait** : `schemaVersion` doit valoir 1 (« un consommateur écarte un `schemaVersion` qu'il ne
  sait pas lire », contrat de 318) ; `orgId` en identifiant Mongo, `eventId` (en-tête, sinon corps), `etat` des deux
  valeurs, `echeance` en `AAAA-MM-JJ` réelle, `joursRestants` entier cohérent avec l'état (≥ 0 en préparation, < 0
  dépassée), `libelle` et `periode` non vides, `responsable` identifiant d'utilisateur ou `null`. Hors contrat : ignoré,
  journalisé, l'offset avance (socle des read-models).
- **D-1165-8 — Un fait périmé ne part pas** : lu plus de **72 heures** après son `occurredAt`, il est ignoré et
  journalisé (`ALERTE_PERIMEE`). Raison : le groupe naît en `fromBeginning` (socle) et un rejeu complet du topic ferait
  partir des alertes d'obligations déposées depuis ; le balayage du fiscal est quotidien, 72 h couvrent un arrêt de
  notification sur une fin de semaine. L'horloge est celle **du système** (voir « Écarts » : pas celle des périodes).
- **D-1165-9 — Le client n'est pas nommé** : le fait ne porte que des identifiants (`dossierId`, `redevableId`) et
  notification ne tient aucun read-model des dossiers. Le message nomme l'obligation, la période et l'échéance, et renvoie
  au calendrier des obligations. **Nommé pour plus tard** : un libellé du dossier au fait (ajout facultatif au v1, C tient
  le fiscal), si le cabinet le demande.
- **D-1165-10 — Aucun lien** : notification ne connaît pas l'adresse du front et le fait n'en porte pas ; le texte renvoie
  au « calendrier des obligations » de l'espace.
- **D-1165-11 — Langue `fr`** pour tous les envois (comme les signalements de STORY-651) ; les textes `en` existent parce
  que le catalogue exige les mêmes langues pour toutes les clés.
- **D-1165-12 — Refus et erreurs** : un refus métier d'un envoi (membre sans adresse, désabonné, adresse supprimée,
  modèle indisponible) est journalisé et n'arrête ni l'autre canal ni les autres destinataires ; une erreur technique
  remonte et le fait est rejoué (les envois déjà faits ne repartent pas, D-1165-6).
- **D-1165-13 — La preuve de bout en bout** : pile `grp-c` (notification de la branche, Kafka, MongoDB en jeu de
  répliques, Redis, mailhog) ; le fait est publié par le pilote **à la forme exacte du v1** (les champs de
  `construireAlerteEcheance`, en-têtes `eventId` et `schemaVersion`) ; le fiscal n'est pas sur la pile, sa production
  du fait est prouvée par 318 (deux répliques, faits `SENT`). Les membres entrent par des faits `identity.*`, comme le
  ferait l'IdP (patron de STORY-1072).

## Persistance et fichiers

Aucune collection neuve, aucune migration. Fichiers touchés (notification, prêté par D) : le module neuf
`src/modules/echeances-fiscales/`, le contrat lu `src/kafka/evenements-entrants/fiscal-events.ts`, le domaine pur
`src/domain/echeances-fiscales/`, les modèles du socle (`modeles-systeme.ts`, `catalogue-socle.ts`), la porte interne
(`appelants-de-service.ts`, `CLES_ADRESSEES_A_UN_MEMBRE`), la configuration (`configuration.ts`, `env.validation.ts`,
`.env.example`), `app.module.ts`, et les gardes qui inventorient consommateurs, contrats lus et modèles.

## Livraison (2026-12-01)

prospera-notification-service **#93**, fusionnée en « Rebase and merge » : `7ae59eb` (le consommateur, le domaine, les
modèles, la pile de preuve), `2e85382` (la date du calendrier contrôlée par le mois seul), `45fb9e9` (le pilote) sur
`dev` ; arbre identique au head poussé `c298402`. Départ `749b3cd` ; `origin/dev` n'a pas bougé pendant la story.

| AC | Preuve |
|---|---|
| AC-1 | `prevenir-echeance.service.spec.ts` (le responsable seul, cloche puis e-mail, variables exactes, appartenances `ACTIVE` du cabinet du fait) ; pile : un e-mail à Kossi (collaborateur responsable), objet et corps exacts, 6,6 s après la publication ; sa cloche en base ; aucune cloche aux associés |
| AC-2 | service et domaine (`destinatairesDeLAlerte` : associés triés, jamais un `TENANT_USER`, responsable parti ⇒ associés, doublon écarté) ; pile : alerte sans responsable ⇒ Awa et Yao ; responsable inconnu du cabinet ⇒ Awa et Yao |
| AC-3 | `echeance-fiscale.spec.ts` (rendu mot pour mot, cloche fr « dépassée ») ; pile : objet « Échéance fiscale dépassée depuis le … », « il y a 4 jour(s), et rien n'est encore déposé » |
| AC-4 | service (même clé rejouée) ; pile : le même fait republié ⇒ toujours un e-mail, deux envois, une cloche |
| AC-5 | `alerte-echeance.spec.ts` (28 formes écartées, motif nommé ; péremption à la milliseconde) ; consommateur (JSON illisible, corps vide, `schemaVersion` 2, état hors contrat : ignorés, erreur du service propagée) ; service (refus métier compté, les autres partent ; panne technique propagée) ; pile : un fait v2 et un fait périmé ne font rien partir, le témoin publié après eux arrive (l'offset avance), le journal nomme `schemaVersion non lue (2)` et `ALERTE_PERIMEE` |
| AC-6 | `porteur-de-secret-contrat.spec.ts` (les deux clés ferment l'inventaire, adressées à un membre, hors de tout périmètre d'appelant, sans secret ni lien ni montant) ; `echeance-fiscale.spec.ts` (aucun lien, montant ni accolade dans les huit textes) ; `envois.service` refuse déjà toute clé de `CLES_ADRESSEES_A_UN_MEMBRE` sur la route d'un utilisateur |
| AC-7 | pile `grp-c`, **pilote 30/30** (`scripts/recette/1165/pilote-1165.mjs`) : six e-mails en tout, chacun au bon destinataire ; `/health` 200 avec le groupe neuf rejoint |

**Chiffres.** Node 25 (sans Docker) : 92 suites ciblées, 2 003 tests. **Node 24** (image `verification` de la branche) :
unitaires **292/292 suites, 4 355 tests** (1 ignoré, déjà là) ; e2e **16/20 suites, 229/297** — les quatre suites rouges
(`rail-notification`, `envois`, `appel-de-service`, `health` : 68 tests) le sont **à l'identique sur `749b3cd`** (image
`verification` de la base, même commande) : `UtilisateurModel` absent des modules de test depuis STORY-651, et un faux
client Kafka sans `admin.listTopics` dans `health` ; défaut de D, hors de cette story (ticket
`TICKET-BACKEND-notification-e2e-rouges.md`). **Mutations 18/18 tuées** sur la logique neuve (domaine et service :
responsable non vérifié, filtre des associés, bornes de la péremption, cohérence état/jours, signe du retard,
`schemaVersion`, priorité de l'en-tête, date lisible, mois du calendrier, forme du responsable, refus métier relancé,
erreur technique avalée, filtre `ACTIVE`, péremption ignorée, garde « sans destinataire », clé tronquée, rognage,
`occurredAt` illisible) ; une treizième forme (le contrôle du jour du calendrier) était **équivalente** au contrôle du
mois : retirée du code (`2e85382`). Lint des fichiers touchés, `tsc` verts. **Pile `grp-c`** saine (notification,
Kafka, MongoDB en jeu de répliques, Redis, mailhog ; images construites depuis `git archive` de la branche) ; verrou
pris deux fois (00:49 → 00:59, 00:59 → 01:05), rendu ; pile descendue avec ses volumes.

### Écarts au contrat, décidés au code

- **Le module appelant des envois est `notification-service`** (la constante `MODULE_APPELANT_INTERNE` de la porte
  interne, STORY-651), et non `notification` comme l'annonce l'écrivait.
- **L'horloge de la péremption est celle du système** (`HORLOGE_DES_ALERTES`, `() => new Date()`), pas
  `HorlogeDesPeriodes` : celle-ci se décale en recette (`RECETTE_HORLOGE_AVANCE_JOURS`) et ferait périmer toutes les
  alertes, alors que `occurredAt` est un instant réel du fiscal.
- **La date du calendrier se contrôle par l'année et le mois** : un jour hors du mois déborde toujours sur un autre mois
  (`Date.UTC`), le contrôle du jour était une mutation équivalente.

### Nommé, non fait

- Le **nom du client** dans le message (D-1165-9) : un libellé du dossier au fait v1 (ajout facultatif au fiscal, C).
- Un **lien** vers le calendrier (D-1165-10), le jour où notification connaîtra l'adresse du front.


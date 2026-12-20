# STORY-1307 : la visite — « Y aller », clôture à moins de 200 m ou avec un motif, une seule visite comptée

Status: code (poste 2) — fiche écrite le 2026-12-19 **avant le code** (docs #1646) ; code rendu le 2026-12-20 :
prospera-terrain-service #6 (`MNV-1307`, tête `5a24859`, base `MNV-1306`), non fusionnée, à intégrer par le poste 1 après #5.

**Épic :** EPIC-233 (le terrain). **Exigences :** FR-101 (« Y aller » démarre la visite, pour de vrai), FR-102 (clôturer avec contrôle de
présence) ; de FR-103 (commande depuis la visite) **seulement ce qui est de la visite** : le résultat « commande » se déclare à la clôture, la
commande elle-même (lien, plafond, `CREDIT_BLOQUE`, identifiant d'appareil) est la **STORY-1308**. **Dépôt :** `prospera-terrain-service`, module
`terrain`. **Dépend de :** STORY-1306 (PR terrain #5, branche `MNV-1306`, **non fusionnée** : cette story s'empile dessus ; `terrain_visites`,
`retoucherPlan`, `prendreUnRang`, port `DepotDesPlans`). **Deuxième de la chaîne terrain 1306 → 1309** (poste 2) : 1308 commande, espèces, remise
et écart ; 1309 vue du superviseur. **Pas d'écran.**

**Sources :** PRD distributeur FR-101, FR-102, FR-103, modèle « Visite » / « Position » (lignes 1985-2000) et ses règles du noyau (« une seule
visite `EN_COURS` par agent », « le serveur est seul juge »), D-14 et action A-2 (position GPS des agents : information à l'embauche, 90 jours
glissants puis purge, avis juridique à obtenir avant la mise en service) ; spine AD-13 (l'appareil propose, le serveur juge ; l'heure de
l'appareil n'est qu'une trace ; une visite clôturée deux fois, une seule retenue), AD-4 (idempotence), AD-23 (portée, droits) ; manifeste
`terrain` (publie `terrain.visite.changed@1`, déjà déclaré) ; fiche 1306.

## Pourquoi

Après 1306, une visite n'existe qu'**à l'état planifié** : rien ne la fait vivre. Cette story pose le cycle de vie **vu du terrain** :
l'agent démarre sa visite (« Y aller »), le serveur n'en laisse qu'**une** en cours par agent ; il la clôture avec un résultat, **le serveur
recalcule la distance au point de vente** (il ne croit pas l'appareil) et exige un motif hors rayon ; clôturée deux fois (deux appareils, un
renvoi), elle n'est comptée **qu'une fois**. Chaque transition qui compte est **publiée** (`terrain.visite.changed@1`) pour `credit`, l'IA et la
vue du superviseur (1309).

## Décisions retenues par défaut (contestables)

- **D-1307-1 — Deux routes d'agent, pas une route générique.** `POST /api/v1/terrain/visites/{visiteId}/demarrer` et
  `POST /api/v1/terrain/visites/{visiteId}/cloturer`, droit existant `terrain:visite:realiser` (aucun droit neuf). Seul l'**agent propriétaire**
  de la visite (reconnu comme en 1306, `userId` ou `commercialId`) démarre ou clôture : le superviseur ne « va » pas chez le client ; il voit,
  déplace, reporte, annule (1306). Un autre agent ou un superviseur : `403 HORS_PORTEE`. L'identifiant de la visite (créé par le serveur au
  plan) est la **clé naturelle** d'idempotence (AD-4) : aucune clé à fabriquer, le rejeu d'un envoi hors connexion retrouve la même visite.
- **D-1307-2 — « Y aller ».** `PLANIFIEE` → `EN_COURS`. Le serveur pose `demarreeLe` (heure du serveur à la réception) ; l'appareil peut joindre
  `heureAppareil` (ISO 8601, **trace seulement**, `demarreeLeAppareil`, jamais un contrôle d'ordre ni de délai) et sa `position` (facultative).
  Refus (le serveur est seul juge) : `409 VISITE_DEJA_EN_COURS` (`details.visiteId` : celle qui l'est déjà ; **l'index unique partiel
  `(organisationId, commercialId)` sur `statut: EN_COURS` est l'arbitre** : deux « Y aller » simultanés, un seul passe) ; `409 VISITE_PAS_ENCORE`
  (visite d'un jour futur : on ne démarre pas demain aujourd'hui ; une visite d'un jour **passé** se démarre, la synchronisation d'un appareil
  hors connexion arrive en retard : AD-13) ; `409 STATUT_NON_MODIFIABLE` (déjà `REALISEE`, `REPORTEE`, `ANNULEE`). Démarrer une visite déjà
  `EN_COURS` (même agent, renvoi) : `200`, la ligne existante, `dejaDemarree: true`, rien écrit, aucun fait republié.
- **D-1307-3 — Une visite en cours se reporte ou s'annule** (FR-101 : « tant que la première n'est pas clôturée, reportée ou annulée »). La
  retouche de statut de 1306 (`PATCH …/visites/{id}`) accepte **`PLANIFIEE` ou `EN_COURS`** pour passer `REPORTEE` / `ANNULEE` (motif
  obligatoire, comme avant) ; l'ordre et l'heure ne bougent que sur une `PLANIFIEE`. C'est ce qui libère l'agent d'une visite qu'il ne peut
  finir. Ce changement de statut est lui aussi publié (D-1307-8).
- **D-1307-4 — La clôture.** `EN_COURS` → `REALISEE`, corps `{ resultat, commentaire?, position?, horsRayonMotif?, heureAppareil?,
  modeDemonstration? }`.
  - **Résultats** : `COMMANDE`, `ENCAISSEMENT`, `PROMESSE`, `SANS_SUITE`, `CLIENT_ABSENT` (une **donnée** de la clé `visite` des paramètres,
    avec `commentaireObligatoire` par résultat : vrai pour `SANS_SUITE` et `CLIENT_ABSENT`). Commentaire absent là où il est exigé :
    `400 COMMENTAIRE_OBLIGATOIRE` (5 à 300 caractères).
  - **Présence, jugée par le serveur** : il recalcule la distance (haversine) entre la `position` reçue et celle du point de vente et pose
    `distanceAuTiersM` (entier, mètres) et `surPlace` (vrai si ≤ `rayonPresenceM`, **200 par défaut**, paramétrable). **Tout booléen `surPlace` ou
    toute distance envoyés par l'appareil sont refusés** (`400`, le corps est fermé) : le serveur ne croit pas l'appareil.
  - **Hors rayon** : la clôture reste possible **avec `horsRayonMotif`** (5 à 300 caractères) ; sans motif, `400 MOTIF_HORS_RAYON_REQUIS` et rien
    n'est écrit. La visite porte le signalement `HORS_RAYON`.
  - **Position absente** (GPS refusé ou indisponible) : la clôture passe, signalement `POSITION_NON_RELEVEE`, `surPlace` et distance **nuls**
    (jamais « sur place » par défaut). **Point de vente sans position connue** : signalement `POINT_DE_VENTE_SANS_POSITION`, même traitement.
  - Clôturer une visite **non démarrée** (`PLANIFIEE`) : `409 VISITE_NON_DEMARREE` (la file d'envoi de l'appareil envoie « Y aller » avant la
    clôture, AD-13) ; `REPORTEE` / `ANNULEE` : `409 STATUT_NON_MODIFIABLE`.
  - **Mode démonstration** (FR-22) : n'est admis que dans un **espace d'essai** (`INSTANCE_ESPACE=ESSAI`) ; dans l'espace réel, `400
    DEMONSTRATION_INTERDITE`. En essai, la visite est marquée `demonstration: true`, la position simulée **n'est ni conservée ni jugée** : pas
    de signalement hors rayon à tort, pas de motif exigé.
  - Les résultats `COMMANDE` et `ENCAISSEMENT` « exigent les objets liés » (FR-102) : ces objets sont ceux de **1308** (commande, encaissement) ;
    ici le résultat se **déclare**, et **1308 pose la vérification du lien** (`COMMANDE_LIEE_REQUISE`…). `PROMESSE` crée une Promesse sur la
    Créance (FR-118) : la promesse est à `recouvrement` (1303) ; le fait de la visite porte le résultat, l'écoute est un consommateur. Le
    **relevé d'exécution en magasin** (FR-174) est à 1309.
- **D-1307-5 — Une seule visite comptée.** La clôture est une mise à jour **conditionnelle** (`statut: EN_COURS` → `REALISEE`), atomique : de
  deux envois (deux appareils, un renvoi), **un** gagne, écrit la clôture, publie le fait ; le **second reçoit la visite telle qu'elle est
  clôturée** (`200`, `dejaCloturee: true`), sans rien changer ni republier, et l'envoi ignoré est **tracé** dans la piste d'audit
  (`visite.cloture-ignoree`, auteur et heure). Ce qui est retenu est le **premier** envoi reçu par le serveur, pas le premier fait par
  l'appareil (l'heure de l'appareil n'est qu'une trace).
- **D-1307-6 — Les positions (A-2) : 90 jours, puis purgées, et jamais dans la visite.** Les coordonnées de l'agent (« Y aller », clôture) vont
  dans une collection à part, `terrain_positions` (`visiteId`, `commercialId`, `type` `DEMARRAGE` | `CLOTURE`, `latitude`, `longitude`,
  `precisionM?`, `relevee` (serveur), `expireLe`), à **index TTL sur `expireLe`** (`expireAfterSeconds: 0`) : `expireLe` = réception +
  `conservationPositionsJours` (**90**, paramétrable) ; MongoDB purge seul (sa tâche tourne chaque minute). **La visite, elle, ne garde que
  `distanceAuTiersM`, `surPlace`, le motif et les signalements** : une visite vieille de plus de 90 jours ne porte plus aucune coordonnée de
  l'agent. Aucune route ne lit les positions dans cette story (la carte d'équipe est à 1308/1309). L'avis juridique A-2 reste à obtenir avant la
  mise en service chez le client (non codé, non bloquant ici).
- **D-1307-7 — Les signalements ne sont pas l'alerte.** FR-102 : « une Alerte (FR-14) arrive chez le superviseur ». La visite porte
  `signalements` (`HORS_RAYON`, `POSITION_NON_RELEVEE`, `POINT_DE_VENTE_SANS_POSITION`) et `signaleLe` ; elle les publie dans le fait. **L'envoi de
  l'alerte** (cloche, WhatsApp, par `notification`) est un consommateur du fait, avec l'alerte de tournée de FR-174 (**1309**). Défaut : cela.
- **D-1307-8 — Le fait `terrain.visite.changed@1`** (déclaré au manifeste, publié ici pour la première fois) : **état complet** de la visite à
  chaque transition de statut qui compte : `EN_COURS`, `REALISEE`, et `REPORTEE` / `ANNULEE` (d'une visite planifiée ou en cours). Charge :
  `visiteId`, `planId`, `commercialId`, `visitePar` (le compte de l'agent qui l'a démarrée), `pointDeVenteId`, `noeudId`, `date`, `motif`, `statut`,
  `resultat`, `commentaire`, `demarreeLe`, `termineeLe`, `distanceAuTiersM`, `surPlace`, `signalements`, `horsRayonMotif`, `demonstration`,
  `versionDuFait` (entier qui monte à chaque transition : le consommateur garde la plus haute, état absolu), plus l'enveloppe (`eventId`,
  `schemaVersion: 1`, `occurredAt`, `organisationId`). **Sans coordonnées** (D-1306/A-2). Une visite `PLANIFIEE` n'est pas publiée (le plan se lit
  par route). **Outbox transactionnelle** : le fait s'écrit dans la **même transaction** que la transition (collection `terrain_evenements_sortants`,
  `EN_ATTENTE`) ; sans transition (rejeu), pas de fait. `terrain.visite.cloturee@1` (aussi déclaré au manifeste) **n'est pas publié ici** : le fait
  d'état complet porte résultat et commentaire ; à reprendre si un consommateur le demande.
- **D-1307-9 — Le relais Kafka n'est pas dans cette story.** Le service n'a pas encore de relais d'outbox (celui de `prospera-ventes-service`,
  STORY-1056, est le patron : verrou, producteur, reprise). Ce poste n'a ni broker ni binding natif : l'écriture dans l'outbox est prouvée, **le
  relais est à porter par le poste 1** (avec les consommateurs de 1306). Défaut : cela.
- **D-1307-10 — Les paramètres** : clé `visite` de `terrain_parametres` (versionnée, figée à l'acte, AD-12), comme `plan` en 1306 :
  `rayonPresenceM` (200, entier 10 à 5000), `conservationPositionsJours` (90, 1 à 365), `resultats` (liste de `{ code, libelle,
  commentaireObligatoire }`, 1 à 20, codes distincts, les cinq par défaut). Une version écrite avant 1307 (sans `visite`) se lit **complétée par les
  défauts** ; un `PUT` qui omet `visite` garde la valeur courante ; validation fermée, chaque défaut nommé. La visite clôturée **garde la version**
  des paramètres qui l'a jugée (`parametresVersion`).
- **D-1307-11 — Droits et portée.** Aucun droit neuf, aucune route de lecture neuve : `GET /terrain/visites/{id}` et `…/historique` (1306) montrent
  la visite avec ses champs de clôture, sous la même portée. Le fait est publié sans manifeste modifié (`terrain.visite.changed@1` y est déjà).
- **D-1307-12 — Le jour d'une visite sans plan.** Une visite posée par un Dossier de recouvrement (FR-121, `planId` nul) se démarre et se clôture
  comme les autres : les routes se jugent sur **la visite et son agent**, jamais sur son plan.

## Contrats (annoncés avant le code)

`prospera-terrain-service`, `/api/v1/terrain/…` (garde `TERRAIN_NOT_ENTITLED` comme les autres routes du module) :

- `POST /visites/{visiteId}/demarrer` `{ heureAppareil?, position?: { latitude, longitude, precisionM? } }` → `200` `{ visite: VisiteDto,
  dejaDemarree }` (`201` à la première) ; refus `403 HORS_PORTEE | DROIT_INSUFFISANT`, `404 VISITE_INTROUVABLE`, `409 VISITE_DEJA_EN_COURS |
  VISITE_PAS_ENCORE | STATUT_NON_MODIFIABLE`.
- `POST /visites/{visiteId}/cloturer` `{ resultat, commentaire?, position?, horsRayonMotif?, heureAppareil?, modeDemonstration? }` → `201` à la
  première, `200` `dejaCloturee: true` ensuite : `{ visite: VisiteDto, dejaCloturee }` ; refus `400 COMMENTAIRE_OBLIGATOIRE |
  MOTIF_HORS_RAYON_REQUIS | RESULTAT_INVALIDE | DEMONSTRATION_INTERDITE | DEMANDE_INVALIDE`, `409 VISITE_NON_DEMARREE | STATUT_NON_MODIFIABLE`.
- `VisiteDto` (1306) **s'enrichit** de : `demarreeLe`, `termineeLe`, `resultat`, `commentaire`, `distanceAuTiersM`, `surPlace`, `signalements`,
  `horsRayonMotif`, `demonstration`. Jamais de coordonnées.
- `PATCH /plans/{planId}/visites/{visiteId}` (1306) : `statut: REPORTEE | ANNULEE` accepté aussi sur une visite `EN_COURS`.
- Fait publié (outbox, relais à porter) : `terrain.visite.changed@1`, clé de partition `(organisationId, visiteId)` (D-1307-8).
- Données : `terrain_visites` (champs de démarrage, clôture, `versionDuFait` ; **index unique partiel `(organisationId, commercialId)` où
  `statut = EN_COURS`**), `terrain_positions` (TTL, neuve), `terrain_evenements_sortants` (outbox, neuve), toutes **au plan d'effacement C13** ;
  paramètres : clé `visite`.
- → **1308** : base `MNV-1307` ; rattacher commande et encaissement à une visite `EN_COURS` (`visiteId`) ; poser la vérification des objets liés à
  la clôture `COMMANDE` / `ENCAISSEMENT`. → **poste 1** : relais d'outbox (patron `ventes`), index et TTL sur vrai MongoDB, consommateur de l'alerte.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1307-1** — Une visite d'un jour **futur** ne se démarre pas (`VISITE_PAS_ENCORE`) ; celle d'un jour passé se démarre (synchronisation en
  retard). Défaut : cela.
- **Q-PO-1307-2** — Hors rayon, la clôture passe **avec motif** ; sans position (GPS refusé), elle passe **signalée** « position non relevée »
  (jamais refusée, jamais « sur place » par défaut). Défaut : cela (FR-102).
- **Q-PO-1307-3** — Deux envois de clôture : le **premier reçu par le serveur** est retenu (pas le premier fait sur l'appareil). Défaut : cela.
- **Q-PO-1307-4** — Les coordonnées de l'agent vivent 90 jours dans `terrain_positions` seulement, la visite n'en garde aucune ; l'avis juridique A-2
  reste à obtenir avant la mise en service. Défaut : cela.
- **Q-PO-1307-5** — L'**alerte** au superviseur sur clôture hors rayon est un consommateur du fait (avec FR-174, story 1309), pas un envoi d'ici.
  Défaut : cela.
- **Q-PO-1307-6** — Le fait `terrain.visite.cloturee@1` du manifeste n'est pas publié (`changed@1` suffit). Défaut : cela.

## Critères d'acceptation

- **AC-1 (Y aller)** : une visite `PLANIFIEE` de l'agent passe `EN_COURS`, `demarreeLe` = heure du serveur, `heureAppareil` gardée comme trace ; une
  seconde visite du même agent refusée `VISITE_DEJA_EN_COURS` (avec l'identifiant de la première) ; un renvoi de « Y aller » sur la même visite
  rend l'existante sans rien écrire ; une visite future refusée ; reportée ou annulée refusée ; l'autre agent ou le superviseur : `403`.
- **AC-2 (une seule en cours)** : deux « Y aller » simultanés sur deux visites du même agent : une seule passe (preuve par l'index unique partiel
  sur un vrai moteur MongoDB quand il est disponible, et par le contrat du dépôt en mémoire) ; deux agents différents n'interfèrent pas.
- **AC-3 (clôture)** : résultat valide, commentaire exigé pour `SANS_SUITE` et `CLIENT_ABSENT` ; position à ≤ 200 m : `surPlace` vrai, distance
  calculée par le serveur, pas de signalement ; à 201 m ou plus sans motif : `MOTIF_HORS_RAYON_REQUIS`, rien d'écrit ; avec motif : clôturée,
  `HORS_RAYON` ; sans position : clôturée, `POSITION_NON_RELEVEE`, `surPlace` nul ; un `surPlace: true` envoyé par l'appareil est refusé.
- **AC-4 (une seule visite comptée)** : deux clôtures de la même visite (renvoi, deux appareils) : une écriture, un fait, le second reçoit la
  visite clôturée (`dejaCloturee`), l'envoi ignoré tracé ; l'historique ne la compte qu'une fois ; clôturer une visite non démarrée refusé.
- **AC-5 (positions)** : les coordonnées vont dans `terrain_positions` avec `expireLe` = réception + 90 jours (paramètre) et un index TTL ; la visite
  ne porte aucune coordonnée ; en démonstration (essai seul) rien n'est conservé ni signalé ; en espace réel, `DEMONSTRATION_INTERDITE`.
- **AC-6 (le fait)** : chaque transition publie un état complet avec `versionDuFait` croissant, sans coordonnées, dans la même opération que la
  transition ; un rejeu ne publie rien ; une transition refusée ne publie rien.
- **AC-7 (reporter une visite en cours)** : l'agent reporte ou annule sa visite `EN_COURS` avec motif ; elle libère son « Y aller » suivant ; le fait
  `REPORTEE` / `ANNULEE` est publié.
- **AC-8 (paramètres)** : une version sans `visite` se lit complétée ; un `PUT` sans `visite` garde la courante ; rayon, conservation, résultats
  invalides refusés (chaque défaut nommé) ; le rayon paramétré (ex. 100 m) change le verdict.
- **AC-9 (effacement)** : `terrain_positions` et `terrain_evenements_sortants` sont au plan d'effacement C13 (l'invariant du plan reste vert).
- **AC-10 (preuves)** : `tsc`, lint des fichiers touchés, build, unitaires, e2e sans pile, **mutations rouges** sur chaque règle neuve ; MongoDB en
  mémoire pour l'index unique partiel et la course de clôture si un moteur est disponible sur le poste.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, unitaires (règles pures, service sur dépôt en mémoire), e2e des routes (vraie chaîne de gardes), mutations ; un vrai moteur
MongoDB local sans Docker pour l'index unique partiel et la course si disponible. **À prouver sur le poste 1** : `docker compose up` (câblage
Nest), `npm run test:int` sur vrai MongoDB en jeu de répliques (transaction visite + outbox, index TTL), relais Kafka de l'outbox, e2e et invariants
avec le vrai binding Kafka.

## Livraison (poste 2)

PR de code : **prospera-terrain-service #6** (`MNV-1307`, tête `5a24859`, base `MNV-1306`), non fusionnée, « à rebaser sur `dev` après la fusion
de #5 ». 1308 s'empile sur `MNV-1307`.

- **Écarts à la fiche** : un superviseur **sans** le droit agent reçoit `403 DROIT_INSUFFISANT` (la garde des droits parle avant le service) ; `403
  HORS_PORTEE` est celui d'un agent qui n'est pas l'agent de la visite. Un champ inconnu du corps (`surPlace`, `distanceAuTiersM` envoyés par
  l'appareil) est refusé `400` par le tuyau de validation (corps fermé) : le serveur ne lit aucun verdict de l'appareil, prouvé en e2e.
  `terrain.visite.changed@1` est aussi publié pour `REPORTEE` / `ANNULEE` d'une visite planifiée (le statut qui change = un fait). Le fait suit
  la clé de partition `<organisation>:<visiteId>`.
- **Correctif de 1306** : rejouée sur un **vrai MongoDB**, la suite `plans.int-spec.ts` de 1306 (jamais exécutée jusque-là) a trouvé un défaut :
  `poserEtatDuTiers` rendait `IGNORE` sur un doublon d'upsert, même quand la ligne venait d'être créée par une course avec une révision plus basse
  (la révision la plus haute était perdue). Corrigé à la source (`depot.ts`, rejeu du doublon), la suite repasse.
- **Fichiers communs touchés** : `terrain.module.ts` (`VisitesDeTerrain`), `parametres/` (clé `visite`, `visite.ts`), `plan/schemas.ts` (champs de visite,
  index unique partiel, `terrain_positions` TTL, `terrain_evenements_sortants`), `plan/depot.ts` (`transiterVisite`), `plans.service.ts` (report d'une
  visite en cours, vue enrichie), `instance/part-terrain.ts` (plan d'effacement : deux collections de plus), `test/utils/depot-en-memoire.ts`.
- **Prouvé sans pile (Node 24)** : `tsc`, eslint, prettier, build ; unitaires **446** (35 neufs : visites 31, règles de présence, paramètres, retouche) ;
  e2e **41** (6 neufs, vraie chaîne de gardes) ; invariants de câblage rejoués avec une doublure locale du binding Kafka (hors dépôt) ; **intégration
  38/38 sur un vrai MongoDB 7 en jeu de répliques** (mongod local téléchargé hors dépôt, sans Docker : `visites.int-spec.ts` neuf, index partiel, transaction
  visite + position + fait, deux « Y aller » et deux clôtures simultanés, TTL qui purge une position échue ; et les suites 1306 `plans`, `parametres`,
  `instance-c13`) ; **mutations 30/32 rouges** (rayon `<` / `<=`, arrondi, unité, position absente, motif hors rayon, commentaire, démonstration x3, clôture
  sans « Y aller », jour futur et du jour, renvoi, second envoi non tracé, propriétaire, droit agent, conservation, départs de transition, retouche d'une
  visite en cours x4, paramètres x3, index partiel, TTL, condition et outbox du dépôt Mongo). Deux survivantes **équivalentes** : le pré-contrôle du service
  et la condition de départ du dépôt disent la même chose (double défense).
- **Reste au poste 1** : `docker compose up` ; **relais Kafka de l'outbox** `terrain_evenements_sortants` (patron `prospera-ventes-service`, STORY-1056 : verrou,
  producteur, reprise ; topic `terrain.visite.changed`, `schemaVersion 1`) ; e2e et invariants avec le vrai binding Kafka ; consommateurs de 1306
  (`reseau.commercial.changed@1`, `paiement.creance.changed@1`) ; consommateur de l'alerte hors rayon (FR-174, 1309) ; avis juridique A-2 sur la position.
- **Pour 1308** : base `MNV-1307` ; une visite `EN_COURS` est ce à quoi se rattachent commande et encaissement (`visiteId`) ; la clôture accepte déjà les
  résultats `COMMANDE` / `ENCAISSEMENT` **sans vérifier l'objet lié** : 1308 pose cette vérification dans `VisitesDeTerrain.cloturer` (après le contrôle du
  résultat, avant `transiterVisite`). `DepotDesPlans.transiterVisite` (conditionnelle, atomique, outbox) est le point d'extension pour tout nouveau fait de
  visite ; `chargeDeLaVisite` (`plan/fait-visite.ts`) construit la charge.

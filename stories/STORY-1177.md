# STORY-1177 : les relances de la demande de pièces, et les notifications du client

Status: done — livré le 2026-12-01 (prospera-ocr-service #49, `dev` `844450c` ; prospera-notification-service #98, `dev` `6ed0c01` ; prospera-auth-service #58, `dev` `776b295`) ; fiche et contrat annoncés avant le code (prospera-stories #1170, `main` `bb69d4d`) — lot 8 de D, n° 6

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 6. « Fini quand » : relance planifiée avant et après
l'échéance (paramètre du cabinet) ; cloche et e-mail, SMS par l'adaptateur existant ; arrêt dès que la demande est
satisfaite ou close. Aussi (STORY-1176, D-1176-9) : le client est prévenu à la création d'une demande.
**Épic :** EPIC-278 · **Points :** 3 · **Maquettes :** FE-167 (point 4 « Les relances » : règle du cabinet 3 jours
avant, 2 jours après, puis chaque semaine, 3 au plus, réglée par un associé ; « Relancer maintenant » ; écart 6 : la
tâche planifiée quotidienne), FE-168 (point 4 « Rappels » côté dirigeant ; écart 6 : e-mail ou SMS).
**Dépôts :** `document-service` (`prospera-ocr-service`, titulaire D, `_wt-d-document`, `origin/dev` `95a9466`) ;
`prospera-notification-service` (titulaire D, `_wt-d-notif`, `origin/dev` `db5f1f5`) ; `auth-service` (prêté par B à
D, `_wt-d-auth`, `origin/dev` `3e80e3b`). Aucun changement dans `prospera-plateforme` (D-1177-2).

**Rituel (01/12)** : aucune demande neuve à D chez A, B, C qui touche ces trois dépôts ; les demandes de A sur
`notification` (FE-143, FE-144, FE-145, ouvertes, non bloquantes) ne sont pas celle-ci.

## Ce qui existait déjà

- **`document-service`** : les demandes de pièces (STORY-1176, collection `demandes_de_pieces`, `OUVERTE → PARTIELLE →
  SATISFAITE` ou `CLOSE`, écriture sous condition de version) ; aucun fait, aucune notification (D-1176-9). Le module
  `ged` publie déjà des faits par l'outbox dans la transaction de ce qui les cause (STORY-1123 : `ged.*`, schémas
  sources dans `contrat/schemas/`, `eventId` déterministe, destinataires nommés par identifiant) et tient des tâches
  planifiées sur BullMQ (planificateur à identifiant fixe : une seule tâche, même avec plusieurs instances).
- **`notification`** : la porte interne (`demanderUnMessageInterne`, STORY-651) envoie la cloche et l'e-mail à un
  membre actif par son identifiant (l'adresse est projetée de l'IdP ; le téléphone ne l'est pas, AD-12) ; les
  consommateurs des faits `fiscal.*` (1165) et `ged.*` (1166) en sont le patron ; l'adaptateur SMS (`sms-http`) existe.
  Le client du cabinet (1174) y est un membre de l'organisation du cabinet (`identity.membership.changed`, rôle
  `TENANT_USER`) avec son e-mail : `notification` ne sait pas de quel dossier il est le client.
- **`auth-service`** : la seule source qui relie un dossier à ses comptes client (`acces_client` : dossier, compte,
  rôle `CLIENT_DIRIGEANT` ou `CLIENT_MEMBRE`, canal de l'invitation, téléphone d'une invitation par SMS, statut).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Le client est prévenu de la demande** : à la création, chaque compte client activé du dossier reçoit une
  cloche et un e-mail, et un SMS s'il a été invité par SMS. Aucun motif, libellé, nom de fichier ni identifiant interne
  dans le message ; aucun secret.
- **AC-2 — La relance planifiée** suit la règle du cabinet (défaut : 3 jours avant l'échéance, 2 jours après, puis tous
  les 7 jours, 3 relances au plus), mêmes canaux. **Jamais deux relances pour une même échéance**, même après une
  reprise du planificateur ou deux instances ; au plus une relance par demande et par jour.
- **AC-3 — L'arrêt** : une demande satisfaite ou close n'est plus jamais relancée (ni par le planificateur, ni à la
  main).
- **AC-4 — La règle du cabinet** se lit par tout membre du cabinet et ne se règle que par un associé ; bornes
  vérifiées ; défauts écrits.
- **AC-5 — « Relancer maintenant »** (FE-167) : un geste du cabinet, refusé sur une demande fermée ou déjà relancée le
  jour même.
- **AC-6 — Lecture croisée** : seuls les comptes client de CE dossier, dans CETTE organisation, sont prévenus ; le
  client d'un autre dossier, un client retiré ou d'un autre cabinet ne reçoit rien.
- **AC-7 — Idempotence** : un fait rejoué ne fait partir aucun message de plus.

## Décisions retenues par défaut (contestables)

- **D-1177-1 — La voie (a) : des faits publiés par `document-service`, consommés par `notification`.** Le circuit
  existe (outbox de 1123, consommateurs de 1165 et 1166) ; le fait part dans la transaction de ce qui le cause.
  La voie (b) (lecture planifiée de `notification` sous jeton de service) dupliquerait l'état de la demande hors de son
  service.
- **D-1177-2 — Schémas sources dans `document-service`** (`contrat/schemas/<topic>.json`, `ORIGINE-DES-SCHEMAS.json`),
  comme les faits `ged.*` (D-1123) : rien dans `prospera-plateforme`, aucune demande à B pour le schéma. Topics sans
  suffixe de version (D-991-3), l'enveloppe est dans la charge.
- **D-1177-3 — Le planificateur vit chez l'émetteur** (`document-service`), qui connaît l'échéance et l'état : la
  relance est décidée **dans la même écriture conditionnelle** que la vérification de l'état (`etat ∈ {OUVERTE,
  PARTIELLE}`, rang non encore fait, pas déjà relancée ce jour), avec son fait dans la même transaction. L'arrêt sur
  satisfaite ou close est donc structurel : aucun fait `satisfaite` ou `close` n'est nécessaire à `notification`, et
  aucun n'est publié (nommé pour plus tard si un besoin se montre). File BullMQ `demandes-relances`, planificateur à
  identifiant fixe `demandes-relances-passage`, toutes les `DEMANDES_RELANCES_SECONDES` (défaut 3600 ; `0` le coupe) ;
  le jour est le jour UTC de l'horloge du service, comme `enRetard` (D-1176-3).
- **D-1177-4 — Le calendrier d'une demande** (fonction pure) : les dates de relance sont, si `avantJours` n'est pas
  nul, `échéance − avantJours`, puis `échéance + apresJours`, `+ intervalleJours`, … jusqu'à `relancesMax` dates.
  Une date n'est due que si elle est **après le jour de création** (la notification de création la couvre). Au
  passage du jour J, le rang dû est le plus haut rang de date ≤ J et supérieur aux rangs faits ; les rangs manqués
  (service arrêté plusieurs jours) ne partent pas en rafale : un seul message, le plus récent. Le rang fait est écrit
  sur la demande (`relancesAuto`), avec le jour (`derniereRelance`).
- **D-1177-5 — Idempotence de bout en bout.** Côté émetteur : l'écriture conditionnelle ne passe qu'une fois par rang
  (deux passages simultanés, deux instances, une reprise : une seule écriture, donc un seul fait). `eventId`
  déterministe : `eventIdDe(topic, organisationId|demandeId|AUTO|rang)`, `…|MANUELLE|jour`, `…|CREEE` (le même
  `eventIdDe` que `ged`). Côté `notification` : clé `demande-de-pieces:<eventId>` de l'`Envoi` (index unique avec le
  destinataire et le canal, AD-3) : un fait rejoué ne fait partir rien de plus.
- **D-1177-6 — La règle du cabinet vit dans `document-service`** (le planificateur la lit), collection
  `regles_de_relance` (une par organisation, absente = défauts). Routes :
  `GET /api/v1/demandes-de-pieces/regle-de-relance` (associé et collaborateur) et
  `PUT /api/v1/demandes-de-pieces/regle-de-relance` (`TENANT_ADMIN` seul ; FE-167 question 5) ;
  corps `{ avantJours: 0–30 | null, apresJours: 0–30, intervalleJours: 1–30, relancesMax: 0–10 }` (`null` : pas de
  relance avant ; `relancesMax: 0` : aucune relance automatique), refus `400` nommés. Défauts FE-167 : `3`, `2`, `7`,
  `3`. FE-167 nommait `PUT /organizations/me/relances` « contrat à confirmer » : le BFF (1179) fait le lien.
- **D-1177-7 — « Relancer maintenant »** : `POST /api/v1/dossiers/{d}/demandes-de-pieces/{id}/relance` (associé et
  collaborateur dans sa portée, comme les autres gestes de 1176) → `200`, la demande. Refus : `404
  DEMANDE_INTROUVABLE`, `409 DEMANDE_FERMEE` (satisfaite ou close), `409 RELANCE_DEJA_FAITE` (une relance, automatique
  ou manuelle, est déjà partie ce jour). Elle ne compte pas dans `relancesMax`. Le planificateur ne relance pas un jour
  où une relance est déjà partie (il reprend le lendemain).
- **D-1177-8 — La vue de la demande** (cabinet) gagne, en ajout seul : `relances: { faites, derniere?, prochaine? }`
  (`prochaine` : la prochaine date de la règle en vigueur, absente si la demande est fermée ou la règle épuisée) — « 2
  pièces reçues sur 4, relance prévue le 05/12 » (FE-167, AC-2). La vue du client ne change pas.
- **D-1177-9 — Les faits** (v1, `schemaVersion: 1`, `additionalProperties: false`), clé de partition l'organisation :
  - `document.demande-de-pieces.creee` : `eventId, schemaVersion, occurredAt, emisLe, organisationId, dossierId,
    demandeId, echeance (AAAA-MM-JJ), attendues (1–30)` ;
  - `document.demande-de-pieces.relancee` : les mêmes, plus `recues (0–30)`, `mode (AUTO | MANUELLE)`, `rang (≥ 1 ;
    AUTO seulement)`, `jour (AAAA-MM-JJ)`, `joursAvantEcheance` (entier ; négatif : jours de retard).
  ⛔ Ni motif, ni libellé, ni nom de fichier, ni nom de personne, ni coordonnée (D-1176-10, D-1123-5).
- **D-1177-10 — Les destinataires sont lus à `auth-service` au moment du fait** (la seule source qui relie un dossier à
  ses comptes client ; aucune copie, donc aucun retrait oublié). Route interne neuve
  `GET /api/v1/interne/acces-client/destinataires?organisationId=&dossierId=` → `{ destinataires: [{ userId, role,
  telephone? }] }` : accès non retirés (`INVITE`) de CE dossier dans CETTE organisation, compte **activé** (`ACTIVE`) ;
  `telephone` seulement pour une invitation par SMS. Garde dédiée : `@Public()` puis le secret
  `ACCES_CLIENT_JETON_NOTIFICATION` (32 caractères au moins, comparé par empreinte en temps constant ; absent : la
  route refuse tout, `401`) — ce n'est **pas** une identité de `IDENTITES_DE_SERVICE` (elle n'obtient aucun jeton).
  `notification` : `AUTH_BASE_URL`, `AUTH_JETON_ACCES_CLIENT`, `AUTH_DELAI_MS` (5000) ; sans configuration, le
  consommateur journalise `DESTINATAIRES_NON_CONFIGURES` et l'offset avance (rien ne part, rien ne bloque) ; une panne
  d'`auth-service` (5xx, délai) remonte et le fait est rejoué. Le téléphone ne passe jamais par le bus ; il n'est
  gardé que dans l'`Envoi` (comme tout SMS) et masqué au journal.
- **D-1177-11 — Les canaux** : cloche et e-mail par la porte interne (identifiant, appartenance active à
  l'organisation du fait, adresse projetée) ; SMS par l'adaptateur existant au téléphone donné par `auth-service`,
  **après la même vérification d'appartenance active** (un client retiré est suspendu par `identity.membership.changed`
  : double garde). Une porte interne neuve, bornée aux seules clés des demandes de pièces sur le canal `sms`.
  Un refus métier (consentement, suppression, adresse absente) concerne ce destinataire sur ce canal : journalisé,
  les autres partent ; une erreur technique remonte.
- **D-1177-12 — Trois modèles système neufs** (fr, en ; canaux `in-app`, `email`, `sms` ; dans
  `CLES_ADRESSEES_A_UN_MEMBRE`, aucun appelant de service ne les a) : `demande-de-pieces-a-deposer` (création ;
  variables `attendues`, `echeance`), `demande-de-pieces-relance` (relance avant ou le jour de l'échéance ; `manquantes`,
  `attendues`, `echeance`, `joursRestants`), `demande-de-pieces-en-retard` (après ; `manquantes`, `attendues`,
  `echeance`, `joursDeRetard`). Dates en JJ/MM/AAAA ; « votre cabinet » (la marque de l'organisation signe le
  message) ; aucun lien (l'adresse de l'espace client est l'affaire de 1179 et de A). Langue : `fr`.
- **D-1177-13 — Péremption** : un fait de relance lu plus de 48 h après `occurredAt` (horloge du système) ne part pas
  (une relance d'hier n'a plus de sens ; la suivante viendra) ; la création, elle, part toujours.
- **D-1177-14 — La cloche du client sous son jeton (`aud = espace-client`) : nommée pour STORY-1179.** `notification`
  refuse aujourd'hui cette audience (D-1174-3) ; l'ouvrir aux trois routes de la cloche (`GET /cloche`,
  `GET /cloche/compteur`, `POST /cloche/{id}/lu`), avec la garde qui ferme tout le reste (patron de `dossier-service`,
  `espace-client.ts`), est la porte que le BFF de l'espace client appellera (FE-168 : `GET /espace-client/notifications`).
  Les messages sont déposés dès 1177 dans la cloche du compte client.
- **D-1177-15 — Journaux** : identifiants et compteurs ; jamais un téléphone, une adresse, un motif, un libellé ni un
  secret (balayage dans la preuve de la pile).
- **D-1177-16 — Docker (§1.5)** : modules Nest neufs dans `document-service` et `notification`, variables
  d'environnement neuves dans les trois services : pile `grp-d` (auth, document, notification, Kafka et son registre,
  MongoDB, Redis) levée pour la preuve de bout en bout.

## Questions au PO

- **Q-D-44** — Un client invité qui n'a pas encore activé son compte reçoit-il la demande et ses relances ? Choix
  retenu par défaut : **non** (seuls les comptes activés ; l'invitation et ses renvois, 1174, sont son chemin
  d'entrée ; il voit les demandes ouvertes à son arrivée).
- **Q-D-45** — Un client invité par SMS reçoit-il le SMS **en plus** de l'e-mail et de la cloche ? Choix retenu par
  défaut : **oui** (le cabinet a choisi le SMS pour le joindre).

## Contrat annoncé avant le code

- Faits `document.demande-de-pieces.creee` et `document.demande-de-pieces.relancee` v1 (D-1177-9), publiés par
  `document-service`, consommés par `notification` (groupe `notification-demandes-de-pieces`).
- Routes `document-service` : `GET|PUT /api/v1/demandes-de-pieces/regle-de-relance`,
  `POST /api/v1/dossiers/{d}/demandes-de-pieces/{id}/relance` ; vue de la demande : `relances` (ajout).
- Route `auth-service` : `GET /api/v1/interne/acces-client/destinataires` (D-1177-10).
- Modèles système `demande-de-pieces-a-deposer`, `demande-de-pieces-relance`, `demande-de-pieces-en-retard`.
- Variables d'environnement : `DEMANDES_RELANCES_SECONDES` (document) ; `ACCES_CLIENT_JETON_NOTIFICATION` (auth) ;
  `AUTH_BASE_URL`, `AUTH_JETON_ACCES_CLIENT`, `AUTH_DELAI_MS`, `KAFKA_DEMANDES_DE_PIECES_GROUP_ID` (notification).
- Manifeste `notification` 1.2.0 (`prospera-stories`, `manifestes/`) : `consomme` gagne les deux faits ; → B : recopie
  au catalogue.

## Livré

- **`document-service`** (#49, `dev` `844450c`) : `relances.ts` (règle, calendrier, rang dû, prochaine, faits),
  `relances.planificateur.ts` (file `demandes-relances`, planificateur `demandes-relances-passage`, passage par lots de
  200 dans l'ordre des identifiants, 50 lots au plus), `regles-de-relance.ts` (collection `regles_de_relance`,
  publication par l'outbox dans la transaction), `marquerRelance` et `ouvertesARelancer` au dépôt, routes
  `GET|PUT /demandes-de-pieces/regle-de-relance` et `POST …/{id}/relance`, vue `relances`, deux schémas sources dans
  `contrat/schemas/`. Conforme à l'annonce.
- **`notification`** (#98, `dev` `6ed0c01`) : module `demandes-de-pieces` (consommateur, `ClientsDuDossierHttp`,
  `PrevenirClientService`), domaine `demandes-de-pieces` (lecture stricte, péremption, comptes rendus par auth), porte
  `demanderUnSmsInterneAuClient` dans `EnvoisService`, trois modèles système et leurs textes (SMS en ASCII, 160 signes au
  plus). Conforme à l'annonce.
- **`auth-service`** (#58, `dev` `776b295`, dépôt prêté) : `interne/destinataires.controller.ts` et
  `interne/jeton-notification.guard.ts` (module `acces-client`), `ACCES_CLIENT_JETON_NOTIFICATION`. Conforme à
  l'annonce.
- **Manifeste `notification` 1.2.0** (`prospera-stories`, `manifestes/`) : `consomme` + les deux faits ; → B : recopie.

## Preuves

Node 24 (étage `verification`, archives des branches) : `document-service` unitaires 134/134 suites (1 728 tests), e2e 20/20 (291), `tsc` du build ; `notification` unitaires 303/303 suites (4 867), e2e 20/20 (297) — les quatre suites jadis rouges sont vertes —, `tsc` du build. `auth-service` : unitaires Node 25 107/111 suites (les quatre restantes chargent le client Kafka natif, sans rapport, et l'image runtime s'est construite et levée saine sur la pile) ; acces-client 20/20. **Mutations 66/66** rouges (document 29, notification 27, auth 10 ; celles qui cassaient la compilation, `noUnusedLocals` et `noUnusedParameters`, réécrites ; trois survivantes tuées par trois tests de plus : `043a2c7`, `4f42574`, `64eed89`). Lint des fichiers touchés. **Pile `grp-d`** (auth `64eed89`, document `043a2c7`, notification `4f42574`, images runtime ; auth, document et notification healthy, §1.5) : preuve **42/44** sur MongoDB, Kafka et mailhog réels — vrais jetons (associée, collaborateur, associé de B, clients activés dont une dirigeante à double authentification), route interne d'auth (Komlan et Afi, pas Kofi invité non activé ni Ama d'un autre dossier ; téléphone d'Afi seule ; organisation B : rien ; 401 sans jeton, au jeton de l'associée, au jeton du client, à un autre secret), **création → fait → cinq envois** (cloche et e-mail à Komlan et Afi, SMS au téléphone d'Afi, appelant `notification-service`), **lecture croisée** (ni Kofi, ni Ama, ni Ablavi de B, ni l'équipe du cabinet ; une demande à D2 : Ama seule), cloche « Votre cabinet vous demande 2 pièce(s) », e-mails sans identifiant, motif, libellé ni lien, témoin D-1177-14 (la cloche refuse le jeton client : 401), relance manuelle (200, puis 409 `RELANCE_DEJA_FAITE`, 404 autre cabinet, 403 client), règle (403 collaborateur, 400 `REGLE_INVALIDE`, 200 associée, défauts pour B), **relance automatique** du rang 1 par le passage planifié, **trois passages de plus : un seul fait**, reprise un autre jour : le rang 1 ne repart pas, rang 2 après l'échéance (modèle `en-retard`), **arrêt** (close : aucune relance, 409 `DEMANDE_FERMEE` ; satisfaite par le dépôt du client : aucune relance), **fait de création rejoué sur Kafka : aucun envoi de plus**. Deux KO sont du script de preuve, pas du produit : il décodait les sujets d'e-mail encodés (RFC 2047) sans joindre deux mots encodés adjacents (§6.2), d'où « le  08/12/2026 » et « 20 26 » ; les sujets émis sont ceux des modèles. **0 secret sur 51** dans les journaux des trois conteneurs ; ni le téléphone, ni le secret de service, ni un motif ou un libellé. Verrou Docker : 14:20 → 14:40 (Node 24) et 18:49 → 18:55 (pile, poste suspendu entre-temps), rendus par `trap`, B et C prévenus ; aucun conteneur `grp-d`. Arbres de `dev` identiques aux branches éprouvées.

## Nommé pour plus tard

- **STORY-1179** : ouvrir l'audience `espace-client` aux trois routes de la cloche de `notification` (D-1177-14 ; la pile
  le montre : `401` aujourd'hui) ; la règle, la relance manuelle et la vue `relances` se relaient telles quelles ; le
  lien de l'espace client dans les messages (A et 1179).
- Des faits `satisfaite` et `close` si un besoin se montre (D-1177-3) ; un manifeste du module `demandes-de-pieces` de
  `document-service` au catalogue, s'il y entre un jour (les faits n'ont aujourd'hui que le manifeste de leur
  consommateur).
- Le SMS part réellement quand l'organisation a une passerelle SMS (adaptateur existant) ; la pile prouve l'`Envoi`
  routé, pas la remise.

## Suivante

STORY-1212 (Money Vibes est prévenu du quota d'archives dépassé ; `prospera-notification-service`).

# STORY-1289 : La jumelle de 1288 dans `dossier-service` : le dossier créé par l'assistant envoie la validation des lectures

Status: code (poste 2, 2026-12-30) — `prospera-dossier-service` #90, à intégrer par le poste 1. Jumelle de STORY-1288 (D) côté C.

**Demande :** STORY-1288 (D, 17/12), section « Consommateurs » : « **C — `dossier-service`** : à la création du dossier
(assistant « nouveau dossier », `ocr-profil`, `lecture-statuts`) et le panneau `dossier-lecture-statuts` : un envoi par
pièce lue (`STATUTS`, `CARTE_CFE`) après l'enregistrement du dossier, champs repris seulement. » A porte la jumelle de
`balance-service` ; **cette fiche est celle de `dossier-service`**.
**Épic :** EPIC-281 (CH-P3, automatisation de la saisie) comme 1288 · **Points :** 3 · **Lot :** 10 · **Groupe :** C.
**Dépôt :** `dossier-service` (branche `MNV-1289` depuis `origin/dev`, worktree `_wt-c-dossier-service-1289`).
**Dépend de :** STORY-1288 (le contrat `document.lecture.validee@1`, `contrat/champs-lus.json`, `lectureId` dans les
extractions de `document-service`) ; l'outbox de `dossier-service` existe déjà (`src/kafka/outbox/outbox.service.ts`).
**Débloque :** la mesure de qualité par moteur sur des profils de société réels (1288, `GET /lectures/qualite`).

## Le contrat (ne rien inventer : tout vient de 1288)

- **Événement** `document.lecture.validee@1`, schéma publié par `document-service` (`contrat/consommes`) ; **clé Kafka
  `lectureId`** ; corps `{ lectureId, champs: [{ champ, valeurRetenue }], valideePar, valideeLe }` et, pour une lecture
  `CARTE_CFE`, rien d'autre ; pour une lecture `STATUTS`, la valeur retenue de `formeJuridique` tient lieu de
  `formeJuridiqueTiers`. **Jamais** de valeur lue, de statut ni d'écart (400, schéma fermé, AC-2 de 1288) : l'écart est
  calculé par `document-service`.
- **Noms des champs** = ceux de `contrat/champs-lus.json` (version 1) : `STATUTS` → `raisonSociale`, `sigle`,
  `formeJuridique`, `capitalSocial`, `objetSocial`, `dateCreation`, `dirigeant` ; `CARTE_CFE` → `nif`, `rccm`,
  `raisonSociale`, `adresse`, `codeNaema`, `dateCreation`. La **correspondance** entre ces noms et les champs du dossier
  (`denomination`, `formeJuridique`, `rccm`, `nif`, …) est une table unique du service
  (`src/modules/dossiers/lecture-champs.map.ts`), testée contre une copie du fichier de contrat.
- **Qui envoie, quand** : `dossier-service`, **côté serveur seulement**, jamais sur un clic du front. Le dossier est
  enregistré d'abord (validation métier faite) ; **dans la même transaction**, une ligne d'outbox par `lectureId`
  (un envoi par pièce lue : `STATUTS` et `CARTE_CFE` donnent deux événements). Les champs envoyés sont ceux que le
  comptable a **repris** dans le dossier ; un champ lu et non repris est absent (`document-service` le range en
  `NON_RETENU`, il n'est pas une erreur). Une pièce lue puis entièrement écartée n'envoie rien.
- **Où le `lectureId` arrive** : la création du dossier par l'assistant (`POST /api/v1/dossiers`, charge de
  l'assistant) porte, en champ facultatif et compatible, `lectures: [{ lectureId, typeDocument }]` (les `lectureId`
  rendus par `ocr-profil` / `lecture-statuts`, 1288 §1). Le panneau `dossier-lecture-statuts` (dossier existant) passe
  par la route de mise à jour du profil, mêmes `lectures`. Les valeurs retenues se lisent **dans le dossier enregistré
  côté serveur**, pas dans un champ posté à part : la valeur lue ne transite jamais par l'écran.

## L'idempotence (AC-3 de 1288, côté émetteur)

- **Sur `lectureId`** : une seule ligne d'outbox par `lectureId` (index unique `(organisationId, lectureId)` sur la
  table d'outbox ou clé de dédoublonnage de l'outbox existante). Rejouer la création (même `Idempotency-Key`) ou la
  mise à jour avec les mêmes champs ne crée pas un second événement ; le rejeu de l'outbox jusqu'au succès est le
  mécanisme normal, `document-service` accuse en 200 un même contenu (empreinte du corps canonique, champs triés).
- **Contenu différent pour le même `lectureId`** (le comptable corrige le profil après coup) : `dossier-service` **ne
  renvoie pas** un second événement (il serait rangé au journal des rejets : 409 `LECTURE_DEJA_VALIDEE` côté 1288, sans
  rien écraser). La première validation fait foi ; la correction ultérieure n'est pas une nouvelle donnée
  d'apprentissage (D-1289-2).
- **Jamais bloquant** (AC-5 de 1288) : la création ou la mise à jour du dossier ne dépend ni de la publication ni de
  `document-service` ; test où Kafka est coupé : le dossier est créé, la ligne d'outbox attend, le rejeu passe ensuite.
  Un refus définitif (`LECTURE_INCONNUE`, `CHAMP_INCONNU`) se voit au journal des rejets de `document-service` et ne
  revient jamais sur le dossier.

## Ce qui doit être vrai à la fin

- **AC-1** : après création par l'assistant avec deux lectures (`STATUTS`, `CARTE_CFE`), deux lignes d'outbox, clé =
  `lectureId`, `champs` = seulement les champs repris, `valideePar` = l'identifiant de l'utilisateur, rien d'autre.
- **AC-2** : écrite dans la même transaction que le dossier ; un dossier refusé (validation) n'écrit aucune ligne.
- **AC-3** : rejeu de la création et de la mise à jour : aucune ligne en plus ; corps différent pour un même
  `lectureId` : aucun second événement.
- **AC-4** : un `lectureId` posté sans `typeDocument` connu, ou dont le type n'est pas `STATUTS` / `CARTE_CFE` : 400,
  rien écrit. Un `lectureId` d'un autre cabinet n'est pas jugé ici (404 uniforme chez `document-service`, aucune fuite).
- **AC-5** : Kafka coupé : le dossier est créé (201), l'événement part au rétablissement.
- **AC-6** : contrat : le schéma émis est validé contre `document.lecture.validee@1` publié par D ; la table de
  correspondance couvre chaque champ de `contrat/champs-lus.json` pour `STATUTS` et `CARTE_CFE` (un champ ajouté en
  version 2 fait échouer le test, au lieu d'être oublié).

## Décisions retenues par défaut (contestables)

- **D-1289-1 — L'événement, pas la route HTTP** : `dossier-service` a une outbox (D-1288-2) ; `PUT
  /lectures/{lectureId}/validation` n'est pas utilisée ici.
- **D-1289-2 — Première validation fait foi** : pas de second envoi pour un même `lectureId` (voir ci-dessus).
- **D-1289-3 — Les `lectures` sont facultatives** : un dossier créé sans assistant OCR (saisie à la main) n'envoie rien ;
  aucune lecture inventée.
- **D-1289-4 — Pas de relevé, pas de KYC** : hors champ (comme 1288, section « Consommateurs »).

## Hors champ

- Le front du wizard : il doit seulement garder les `lectureId` rendus par les extractions et les poster ; si l'écran
  actuel ne les garde pas, c'est une ligne « → A » (écran) à ouvrir à la mise en œuvre, pas ici.
- La mesure, la sortie, l'export et l'effacement : tout est dans 1288 et 1275.

## Preuves attendues

- Tests unitaires de la table de correspondance et du schéma émis ; test d'intégration (Testcontainers MongoDB et Kafka,
  **sous verrou Docker**) : création avec deux lectures, rejeu, mise à jour au corps différent, Kafka coupé.
- Contrat : annonce « ⚠ Contrats » au journal de C avant la fusion (consommateur d'un évènement de D, aucun contrat
  publié par C).

## Liens

- Jumelle de **STORY-1288** (D, `document-service`) ; sœur côté A : la jumelle de `balance-service` (profil de société,
  pièces OCR des cahiers).

## Livraison (poste 2, 2026-12-30)

**PR** : `prospera-dossier-service` #90 (`MNV-1289`, base `dev`), non fusionnée.

**Contrat (ajout facultatif)** : `POST /dossiers` et `PATCH /dossiers/{id}` acceptent
`lectures: [{ lectureId, typeDocument: STATUTS | CARTE_CFE }]`, 10 au plus, sans doublon. Aucune valeur à poster : le service lit celles du
dossier enregistré.

### Choix faits en codant (contestables)

- **Seuls les champs posés dans la demande comptent comme retenus.** Une ancienne valeur que personne n'a reprise n'est pas une réponse.
- **La forme `AUTRE` ne part pas** : le dossier ne sait pas dire SNC ou GIE, et l'envoyer ferait passer une lecture juste pour une erreur.
- **Une mise à jour sans changement** envoie quand même la réponse : reprendre une valeur identique confirme la lecture.
- **`lectures` seul dans un `PATCH`** reste un 400 `IDENTITE_VIDE`.
- **`eventId` = `lecture-validee:<organisation>:<lectureId>`** : l'index unique de l'outbox suffit, sans second index.
- **Effacement d'une organisation** : le message dit `organisationId`, alors que le filtre ne visait que `payload.orgId`. Il vise les deux.

### Prouvé ici

Types, lint, build, cliché OpenAPI, unitaires et e2e ; 10 fautes volontaires détectées. Sur un vrai MongoDB (replica set) : le dossier et ses
messages partent ensemble ou pas du tout, une lecture rejouée ne repart pas, deux créations simultanées avec la même lecture aboutissent
avec un seul message, l'effacement emporte ces messages et laisse ceux des voisins.

### Reste à prouver au poste 1

- `docker compose up` : ici, le câblage est vérifié avec un faux client Kafka (pas de liaison native sous Windows).
- Le topic `document.lecture.validee` existe, et `document-service` consomme le message.
- `MONGO_URI=… npx jest --rootDir . --testRegex 'test/mongo/.*\.mongo-spec\.ts$'`.

### Rouge connu, hors story

`registre-pays.coherence.spec.ts` : `bilan-service` (`dev`) embarque `smt-togo@1.2`, absent du miroir de `dossier-service`.

### Demandes

- **→ A (écran)** : l'assistant « nouveau dossier » doit garder le `lectureId` de chaque lecture et le poster dans `lectures`. Sans cela, rien
  ne part. Le panneau des statuts d'un dossier existant écrit dans `balance-service` : il relève de la jumelle de A.
- **→ D (`document-service`)** : comparer les formes juridiques par équivalence. Lu `SARLU`, retenu `SUARL` compte aujourd'hui comme une
  correction.

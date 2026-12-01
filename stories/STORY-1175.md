# STORY-1175 : la PME téléverse ses factures elle-même

Status: done — livré le 2026-12-01 (prospera-ocr-service #46, `dev` `6c25e1a`) ; fiche et contrat annoncés avant le
code (prospera-stories #1145, `main` `226a622`) — lot 8 de D, n° 4

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 4 (« Fini quand : photo ou PDF, sous le jeton du
membre client, versés au circuit existant (`dossier-pieces` → extraction → écriture proposée au brouillard) ; taille,
type et doublon (empreinte) contrôlés ; la pièce porte « déposée par le client » »). **Épic :** EPIC-278 (CH-P2) ·
**Points :** 5 · **Plage :** groupe D, 1175 (réservée, `STORY-1171 → STORY-1189`). **Dépend de :** STORY-1174 (jeton du
client : audience `espace-client`, claim `dossiersClient`, rôles `CLIENT_DIRIGEANT` et `CLIENT_MEMBRE`).
**Dépôt :** `document-service` (`prospera-ocr-service`, titulaire D depuis le 01/12), worktree `_wt-d-document`,
`origin/dev` au départ **`cc5ad5a`**. Aucun autre dépôt : le BFF est l'affaire de 1179, `auth-service` émet déjà le
jeton qu'il faut (1174).
**Sources :** maquette validée de A **`frontend-stories/FE-168.md`** (« Ce qui est attendu » 2 et 3 : photo ou PDF,
« Choisir un fichier », contrôles dits en phrases — type refusé, plus de 10 Mo, pièce déjà envoyée par **empreinte
SHA-256 du fichier** —, la pièce porte « déposée par le client » et entre dans le circuit dépôt → lecture → écriture
proposée au brouillard, jamais validée sans un humain du cabinet ; AC-3 ; « Routes » : `POST /espace-client/pieces`,
refus 413, 415, 409 ; écarts 3 et 4 : HEIC des iPhone, empreinte du contenu jugée par dossier) ; journal de D,
« Réponses », **point (4) de la demande de A** transmise par B (« empreinte SHA-256 du contenu, HEIC des iPhone, lien
pièce ↔ ligne de demande ») ; fiche `stories/STORY-1174.md` (D-1174-3, D-1174-9 : le patron de la garde du client dans
`dossier-service`, et la faille trouvée : une recherche qui remplaçait le filtre de portée) ; fiches `STORY-1097.md`
(le lot de factures de la comptabilité : `pieceId` = SHA-256 du fichier) et `STORY-962` (la pièce justificative citée à
la saisie) ; code relu sur `origin/dev` (`piece-extraction`, `dossier-pieces`, `read-models/dossier.gate.ts`, la chaîne
de gardes).
**Rituel (01/12) :** aucune demande neuve à D chez A, B, C qui tombe dans cette story (la « → D (01/12, STORY-1104) »
de C sur `document-service` est connue, non bloquante, hors plan, à trancher par l'utilisateur) ; `document-service` :
aucune PR ouverte, checkout du poste propre sur `dev` à `cc5ad5a`.

## Ce qui existait déjà

- **Le dépôt d'une pièce comptable** (`POST /api/v1/piece-extractions`, STORY-084, 358, 695) : membre du cabinet,
  multipart `file`, `type` (`FACTURE` | `CAPTURE_TRANSACTION`), `correlationId`, `pieceId`, `dossierId` facultatif ;
  10 Mo et type par octets d'en-tête (PDF, JPEG, PNG ; refus 422) ; garde du dossier (`DossierGate`, read-model local
  des faits `dossier.*` : 404 hors organisation ou hors portefeuille, 409 `DOSSIER_ARCHIVE`) ; objet dans le bucket des
  pièces, `piece_extractions` `EN_COURS` (unique sur organisation, lot, pièce), lecture OCR en file BullMQ, fait
  `document.piece.extrait`. Appelé par `balance-service` (cahiers) et par la comptabilité (lot de factures, 1097 :
  `pieceId` = SHA-256 du fichier, `correlationId` = le lot).
- **Les pièces d'un dossier** (`GET /api/v1/dossiers/{d}/pieces`, 358, 392, 395) : pièces du profil et pièces
  comptables, URL de consultation signée, champs lus ; filtres `pieceId`, `correlationId` (la comptabilité y vérifie la
  pièce justificative d'une saisie, 962, et y lit son lot, 1097).
- **Aucune empreinte du contenu** gardée pour une pièce comptable ; **aucune origine** (cabinet ou client) ;
  `document-service` n'accepte que son audience : le jeton d'un client (audience `espace-client`) y reçoit **401**.

## Ce qui doit être vrai à la fin

- **AC-1** — Un membre client (`CLIENT_DIRIGEANT` ou `CLIENT_MEMBRE`) dépose une photo (JPEG, PNG, HEIC) ou un PDF dans
  le dossier de son entreprise, sous son propre jeton ; la pièce entre dans `piece_extractions` (dossier, type
  `FACTURE` par défaut), sa lecture est mise en file comme toute pièce, elle paraît dans `GET /dossiers/{d}/pieces` du
  cabinet avec `origine: CLIENT`.
- **AC-2** — Taille (10 Mo, 413), type réel (415) et doublon (empreinte SHA-256 du contenu, jugée par dossier, 409)
  contrôlés côté serveur, refus nommés ; deux envois simultanés du même fichier : un seul passe.
- **AC-3** — Lecture croisée : un client du dossier A ne dépose ni ne lit rien dans le dossier B du même cabinet, ni dans
  le dossier du cabinet, ni dans un autre cabinet (404, rien d'écrit) ; un client n'atteint **aucune** route du cabinet
  de `document-service` (403 `ESPACE_CLIENT_HORS_PORTEE`, rien d'écrit) ; un membre du cabinet n'atteint pas les routes
  du client.
- **AC-4** — Rien ne change pour un membre du cabinet (ses routes, ses refus, le fait `document.piece.extrait`), sinon
  des champs ajoutés à la liste des pièces d'un dossier.

## Décisions retenues par défaut (contestables)

- **D-1175-1 — Deux routes du client**, sous `/api/v1/espace-client/pieces`, **réservées au jeton d'un client** (un
  membre du cabinet : `403 ESPACE_CLIENT_RESERVE`) :
  - `POST` (multipart : `fichier` exigé ; `dossierId` facultatif ; `type` facultatif, `FACTURE` par défaut, ou
    `CAPTURE_TRANSACTION`) → **202** `{ id, pieceId, dossierId, type, origine: "CLIENT", nomOrigine?, format, taille,
    empreinteSha256, statut, deposeeLe }` ;
  - `GET ?dossierId=` → les pièces **déposées par le client** de son dossier, les plus récentes d'abord (500 au plus) :
    `{ id, pieceId, dossierId, type, nomOrigine?, format?, taille?, empreinteSha256?, statut, deposeeLe, deposeeParMoi
    }` — un `CLIENT_DIRIGEANT` voit celles de toute son entreprise, un `CLIENT_MEMBRE` les siennes seules ; jamais
    une pièce déposée par le cabinet, jamais une URL ni un champ lu (l'écran du client en a la photo ; le reste est au
    cabinet).
  Le chemin public `/espace-client/pieces` de FE-168 est celui du BFF (1179), qui relaie ici.
- **D-1175-2 — L'audience `espace-client` ouverte, et gardée** (patron D-1174-9) : la stratégie JWT l'accepte ; un jeton
  client (cette audience **ou** un rôle métier `CLIENT_*`) doit porter ses dossiers lisibles (24 hexadécimaux), sinon
  `401 JETON_CLIENT_INVALIDE`. **La garde globale du jeton** (`JwtAuthGuard`) refuse au client toute route qui n'est pas
  marquée `@OuvertAuClient()` — `403 ESPACE_CLIENT_HORS_PORTEE`, avant les rôles, la garde des modules et tout handler :
  les routes du cabinet (`piece-extractions`, `dossiers/{d}/pieces`, profil, KYC, toute la GED) lui sont fermées par
  construction, y compris celles qui sont ouvertes à tout membre. Un invariant liste les routes ouvertes au client :
  les deux ci-dessus, aucune autre.
- **D-1175-3 — La portée du client** : le dossier visé doit être **dans `dossiersClient`**, dans l'organisation du jeton,
  **jamais le dossier du cabinet** (`estLeCabinet`), et connu du read-model local ; sinon `404 DOSSIER_INTROUVABLE`
  (le corps du cabinet : inexistant et interdit indiscernables) ; archivé : `409 DOSSIER_ARCHIVE` (le dépôt ; la liste
  reste lisible). Sans `dossierId` : le dossier unique du jeton ; plusieurs : `400 DOSSIER_A_PRECISER`. La règle vit
  aussi dans `filtrePorteeDossier` (`read-models`), en tête, avant `TENANT_ADMIN` : un client qui atteindrait une autre
  lecture par la garde des dossiers n'y verrait que ses dossiers. La liste du client filtre toujours en base sur
  l'organisation, le dossier résolu et `origine: CLIENT` (et l'auteur pour un `CLIENT_MEMBRE`), sous `$and` : aucun
  critère ajouté plus tard ne peut remplacer la portée (la faille de 1174).
- **D-1175-4 — Les contrôles, dans les codes de FE-168** (la route du cabinet garde ses 422, inchangés) : fichier absent
  ou vide `400 FICHIER_MANQUANT` ; plus de 10 Mo `413 PIECE_TROP_VOLUMINEUSE` ; type réel (octets d'en-tête, jamais le
  `Content-Type` ni l'extension) hors PDF, JPEG, PNG, HEIC/HEIF `415 FORMAT_NON_PRIS_EN_CHARGE` ; **doublon** : une
  pièce du même dossier (déposée par le client ou par le cabinet) a la même empreinte SHA-256 du contenu — ou, pièce
  d'un lot de factures d'avant cette story, le même `pieceId` (1097 : le SHA-256 du fichier) — `409 PIECE_DEJA_ENVOYEE`
  (`details.empreinteSha256`). Le même fichier dans un autre dossier n'est pas un doublon.
- **D-1175-5 — Le circuit existant** : la pièce du client est une pièce comptable comme une autre —
  `correlationId = espace-client-<dossierId>` (le « lot » des dépôts du client, dans l'alphabet des identifiants
  opaques), **`pieceId` = l'empreinte SHA-256** (la clé que la comptabilité cite à la saisie d'une écriture, 962, et
  qu'elle donne déjà aux factures de ses lots, 1097), `dossierId`, `type`, `deposePar` = le client, **`origine:
  CLIENT`** ; objet dans le bucket des pièces sous `dossiers/<org>/<dossier>/` ; lecture OCR mise en file (même file,
  même processeur, fait `document.piece.extrait` **inchangé**). Le cabinet la voit dans `GET /dossiers/{d}/pieces`
  (lecture comprise) et la cite comme pièce justificative d'une écriture qu'il saisit au brouillard (962) : rien n'est
  validé sans un humain du cabinet. **Ce qui manque au bout du circuit** : la proposition automatique d'écriture vit
  dans le lot de factures de la comptabilité (1097), qui ne lit que les fichiers téléversés dans son propre lot ;
  y faire entrer une pièce déjà au dossier est un changement du lot (B) — « → B », ouverte, non bloquante (journal de D,
  « Demandes ») ; le geste « Ranger cette pièce » de FE-167 vient avec 1176.
- **D-1175-6 — Un doublon n'entre jamais deux fois, même en concurrence** (révisée au code) : l'objet d'abord, la ligne
  ensuite (`piece_extractions`, unique sur organisation, `correlationId`, `pieceId` = empreinte), puis la lecture en
  file — comme au dépôt du cabinet : une ligne ne désigne jamais un objet absent, et **une pièce ne se supprime jamais**
  (garde de conservation : la première idée, réserver la ligne puis la retirer si l'objet échoue, y faisait rougir
  `piece-conservation.spec`). Deux envois simultanés du même fichier : l'un 202, l'autre 409, **une seule ligne** ; le
  perdant laisse un objet orphelin qu'aucune ligne ne cite (rare : nommé). Index neuf
  `(orgId, dossierId, empreinteSha256)` partiel pour la recherche du doublon ; aucune migration de données.
- **D-1175-7 — HEIC des iPhone : accepté et gardé tel quel, jamais converti** (`format` `image/heic` ou `image/heif`,
  reconnu par sa boîte `ftyp`). Convertir exige une bibliothèque native lourde (libheif et un décodeur HEVC ; les
  binaires précompilés de `sharp` ne décodent pas le HEVC) : nommé pour plus tard. **La lecture automatique n'est pas
  tentée** : la pièce naît `ECHEC` (le cabinet la lit à l'œil, comme une photo floue) sans passer par la file, et la
  liste dit `format`. À noter pour A et 1179 : un navigateur d'iPhone convertit d'ordinaire une photo en JPEG à
  l'envoi d'un `<input type="file">` ; le HEIC arrive surtout d'un ordinateur ou d'une application native.
- **D-1175-8 — L'empreinte SHA-256 du contenu sur toute pièce comptable neuve** (point (4) de A) : la route du cabinet
  la calcule et la garde aussi (`empreinteSha256`), avec `format` (le type détecté) et `taille` ; **aucun refus neuf**
  pour le cabinet (la comptabilité écarte elle-même un fichier présent deux fois dans un lot). Les pièces d'avant cette
  story n'ont pas d'empreinte (pas de reprise : nommée).
- **D-1175-9 — Ajouts à `GET /dossiers/{d}/pieces`** (additifs) : `origine` (`CABINET` | `CLIENT`, toujours présent ;
  absent en base = `CABINET`), `empreinteSha256?`, `format?`, `taille?` sur les pièces comptables ; les pièces du profil
  disent `origine: CABINET`. Aucune forme existante ne change ; aucun fait, aucun manifeste (`piece-extractions` et
  `dossier-pieces` sont hors du module `ged`).
- **D-1175-10 — Journaux** : identifiants, dossier, empreinte et taille seulement ; jamais un jeton, un nom de fichier
  ni un octet.
- **D-1175-11 — Docker (§1.5)** : un module Nest neuf (`EspaceClientModule`, `app.module.ts`) ; aucune dépendance,
  aucun Dockerfile, aucune variable d'environnement. Pile `grp-d` levée pour la preuve de bout en bout : `auth-service`
  (le vrai jeton du client : invitation, activation) et `document-service`.

## Contrat annoncé avant le code

Voir « ⚠ Contrats » du journal de D (2026-12-01, STORY-1175) : audience `espace-client` acceptée et gardée, deux routes
du client, refus, champs ajoutés à la liste des pièces d'un dossier. Fichiers communs : « ⚠ Communs » (D-L8-1).

## Livré

- **`document-service`** (#46, `dev` `6c25e1a`) : `JwtStrategy` (audience `espace-client`, client reconnu, `401
  JETON_CLIENT_INVALIDE`) ; `JwtAuthGuard` borne le client aux routes `@OuvertAuClient()` (`403
  ESPACE_CLIENT_HORS_PORTEE`) ; module neuf `EspaceClientModule` (`POST` et `GET /api/v1/espace-client/pieces`,
  `403 ESPACE_CLIENT_RESERVE` pour un membre du cabinet) ; `filtrePorteeDossier` borne le client d'abord ; schéma
  `piece_extractions` (`origine`, `empreinteSha256`, `format`, `taille`, index `doublon_par_dossier`) ; dépôt du cabinet
  avec empreinte ; `GET /dossiers/{d}/pieces` : `origine`, `empreinteSha256`, `format`, `taille`. Invariant des routes
  ouvertes au client (deux) ; recensement de la portée par collaborateur : les deux routes classées hors portée.

## Preuves

- Node 24 (étage `verification`, archive `d47fa8a`) : unitaires 124/125 suites (1 529 tests), e2e 17/18 (248) — les deux rouges étaient des régressions de 1175, corrigées dans `3ac09ba` (une suppression dans le dépôt des pièces, refusée par la garde de conservation ; deux routes neuves à classer au recensement de la portée par collaborateur) et revérifiées ; `tsc` du build. Node 25 : unitaires espace-client 48, specs touchées 239, e2e espace-client et portée 81/81 ; mutations 18/18 rouges (4 réécrites pour compiler) ; lint. Pile `grp-d` (auth `3e80e3b`, document `3ac09ba`) : auth et document healthy (§1.5), Kafka healthy après une surcouche plus patiente ; preuve HTTP **26/26** sur MongoDB réel — jetons réels du dirigeant (double authentification), d'une salariée et d'un second dirigeant, dépôt au circuit existant (ligne, objet, lecture tournée), vue du cabinet (origine CLIENT, `?pieceId=` = empreinte), doublon, doublon d'un lot du cabinet, 413, 415, HEIC, **deux envois simultanés : une seule ligne**, **lecture croisée** (D2, dossier du cabinet, autre cabinet, dossier archivé hors jeton : 404, rien d'écrit), listes du dirigeant et de la salariée, routes du cabinet et de la GED fermées au client (403), routes du client fermées à l'associé, index ; **0 secret sur 33** dans les journaux des deux conteneurs.
- Verrou Docker : Node 24 tenu 08:57 → 09:14 (attendu, C) ; premier essai de pile 09:14 → 09:21 (Kafka `unhealthy` sous
  la charge du poste : healthcheck plus patient dans la surcouche) ; seconde pile ensuite ; rendu à chaque fois, B et C
  prévenus ; aucun conteneur `grp-d`.

## Ce qui reste (nommé)

- **→ B** : la proposition automatique d'écriture pour une pièce déjà au dossier (le lot de factures de 1097 ne lit que
  ses propres fichiers) — ouverte, non bloquante.
- **1176** : le lien pièce ↔ ligne de la demande (`PUT /espace-client/pieces/{id}/ligne`), « Ranger cette pièce »
  (FE-167), la pièce que personne n'a demandée.
- **La conversion du HEIC** (bibliothèque native) et sa lecture automatique ; **la reprise des empreintes** des pièces
  d'avant 1175 (lire chaque objet, calculer, écrire) ; un doublon entre un dépôt du cabinet et un dépôt du client
  **simultanés** (la route du cabinet ne refuse pas de doublon) ; l'objet orphelin du perdant d'un envoi simultané ;
  l'URL de consultation d'une pièce pour le client.

## Questions au PO

- **Q-D-42** — Une photo que le cabinet a déjà (même contenu, même dossier) renvoyée par le client : refusée (`409`,
  « déjà envoyée ») plutôt qu'ajoutée en double. Choix retenu par défaut : oui (FE-168, AC-3).

## Suivante

STORY-1176 (le cabinet demande des pièces au client, et suit la demande ; `document-service`), puis STORY-1213 (placée
par l'utilisateur le 01/12, #1146 : le rangement des documents du dossier de financement).

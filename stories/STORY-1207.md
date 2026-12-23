# STORY-1207 : La lecture d'une pièce par le modèle quand l'OCR échoue — `document-service` appelle l'IA commune sous le jeton de l'utilisateur, les champs restent proposés

Status: code (2026-12-19) — **poste 2** (règle §1.11) ; PR de code **`prospera-ocr-service` #58** (base `dev`, tête `b7384f1`, NON fusionnée) ; lot 10 de D, n° 15 (`coordination/PLAN-LOT-9-2026-12-08.md` §4, ligne 15),
prise par le poste 2 (décision de l'utilisateur du 19/12), codée juste après STORY-1271.

**Épic :** EPIC-278 · CH-P3 (la lecture d'une pièce par le modèle quand l'OCR échoue) · FR-99 (la lecture extrait, classe et
pré-remplit, sans jamais valider ni rejeter). **Dépôt :** `prospera-ocr-service` (= `document-service`), worktree
`_wt-p2-doc-1207`, branche `MNV-1207` depuis `origin/dev`. **Points :** 5.
**Dépend de :** STORY-1271 (`prospera-ia-service` #24, non fusionnée : la capacité `piece/lecture@1`). **Attendue par :** FE-172,
partie « assistant » (« Faire lire par l'assistant », une confiance par champ) : l'écran n'est pas dans cette story.
**Sources :** `stories/STORY-1271.md` (« Ce que 1207 doit savoir »), `frontend-stories/FE-172.md` (point 6, AC-3),
`PLAN-LOT-9` lignes 451-452 ; `document-service` relu sur `origin/dev` (`piece-extraction`, `PdfPageRenderer`, `OcrProvider`).

> **Reprise par le groupe D (23/12) : `prospera-ocr-service` #60 remplace #58** (branche `MNV-1207-integ`, empilée sur `MNV-1716`). La lecture se
> fait **hors de la requête** (D-1207-10) : la section « Reprise par le groupe D » **prime** sur « Le contrat », D-1207-1, 6, 7 et 8 ci-dessous.

## Pourquoi

Tesseract ne lit pas une photo de travers, un ticket froissé ni un manuscrit : la pièce passe `ECHEC` et reste à saisir à la
main. 1271 sait lire une pièce avec un modèle de vision, sous le contrat commun de l'IA (une proposition, des champs d'une
liste fermée, une confiance et une citation par champ, rien de validé). Cette story est le **côté appelant** : quand l'OCR a
échoué, `document-service` demande la lecture à l'IA, range ce qu'elle rend **comme champs proposés** sur la pièce, et ne
plante jamais à cause de l'IA.

## Le contrat

### La route (jeton de l'utilisateur)

`POST /api/v1/piece-extractions/{id}/lecture-assistant`, corps facultatif `{ relancer?: boolean }`, réservé aux membres d'un
cabinet (`TENANT_ADMIN`, `TENANT_USER`) ; `orgId` du jeton, jamais de la requête ; portée du dossier gardée comme le rattachement.
Le service relaie **le jeton de l'utilisateur** à `POST /api/v1/ia/{organisationId}/propositions` (aucun jeton de service).

Réponse `200` (jamais bloquante) : `{ etat, tentative, motif?, phrase, propositionId?, confiance?, champs[], aConfirmer: true }`.
`etat` : `PROPOSEE` (champs rendus), `RIEN_A_PROPOSER` (`motif: PIECE_ILLISIBLE` : la pièce est mise de côté), `INDISPONIBLE`
(IA absente, refus, délai, réponse illisible : la pièce reste à saisir), `NON_INSTALLE`, `CAPACITE_BIENTOT`.
Chaque champ : `code`, `libelle`, `statut` (`SUR` | `A_RELIRE` | `NON_LU`), `valeur` (`null` si `NON_LU`), `confiance` (0..1), `citation?`,
`motif?`, `phrase`. **Aucune phrase ne porte un code** : `phrase` est celle de l'écran ; `motif` est le code pour la machine.
Refus de la route : `404` pièce introuvable (autre organisation ou hors portefeuille : même corps), `409 LECTURE_PAR_OCR_REUSSIE`
(l'OCR a lu la pièce : jamais d'appel en plus d'une lecture réussie), `409 LECTURE_OCR_EN_COURS` (pas encore lue), `400` organisation absente.

### Ce qui est écrit

Un sous-document facultatif `lectureAssistant` sur la pièce (`piece_extractions`) : `tentative`, `etat`, `motif?`, `propositionId?`,
`confiance?`, `champs[]` (statut propre : `PROPOSE`, jamais `VALIDE`), `lueLe`, `par` (l'identifiant de l'utilisateur du jeton ; le « Prénom Nom » est résolu à l'écran, règle « par Prénom Nom »), `cleIdempotence`. `champs`, `statut`, `confianceGlobale` et l'événement `document.piece.extrait` ne changent pas.

## Décisions

- **D-1207-1** — Le déclenchement est **le geste** (la route), pas le worker : le worker BullMQ n'a pas de jeton d'utilisateur et on
  ne stocke jamais un jeton. Le processeur d'OCR ne change pas. (Q-1207-3 : un appel automatique à l'échec attendrait un jeton de service.)
- **D-1207-2** — Les champs rendus vont dans `lectureAssistant.champs`, **jamais** dans `champs` : `balance-service` consomme `champs`
  par l'événement v1 (figé), et une lecture de l'assistant n'est pas une lecture de l'OCR. Aucun champ n'est validé seul ; `NON_LU` ne garde pas sa valeur.
- **D-1207-3** — Éligible : `ECHEC` seulement (confiance sous 0,3 incluse). `PRETE` ⇒ `409 LECTURE_PAR_OCR_REUSSIE` ; `EN_COURS` ⇒ `409 LECTURE_OCR_EN_COURS`.
- **D-1207-4** — Clé d'idempotence `lecture-piece:{extractionId}:{tentative}` (une par pièce et tentative). La tentative ne monte que par
  `relancer: true` **après** un résultat final (`PROPOSEE` ou `PIECE_ILLISIBLE`) ; un second clic rend le résultat gardé sans nouvel appel ;
  après un état d'indisponibilité, la même clé est rejouée (l'IA est idempotente sur la clé).
- **D-1207-5** — Images : un PDF est rendu par `document-service` (les 3 premières pages, `PdfPageRenderer`), une image JPEG/PNG est reprise ;
  chaque page est un **JPEG ≤ 500 000 octets** (qualité puis taille dégradées jusqu'à tenir), en base64 `{ mime, base64 }`. Le texte de l'OCR n'est
  pas envoyé (Q-1207-2). `typePiece` = le type déposé de la pièce.
- **D-1207-6** — Tout ce qui vient de l'IA est un `200` avec `etat` : IA non configurée (`PASSERELLE_INACTIVE`), délai, réseau, `5xx`, `403 IA_NOT_ENTITLED`
  (`NON_AUTORISEE` à l'écran), `422 ENTREE_NON_DECLAREE`, corps illisible ⇒ `INDISPONIBLE` avec le motif gardé ; la pièce reste à saisir. Le service ne lève pas à cause de l'IA.
- **D-1207-7** — Configuration `IA_SERVICE_URL` (vide : lecture inactive, dit « pas encore disponible ») et `IA_DELAI_MS` (45 000 par défaut). Aucun secret.
- **D-1207-8** — Poison-pill : aucune file ni consommateur n'est ajouté ; un échec d'une pièce ne touche que sa requête, le lot (côté appelant) continue.
- **D-1207-9** — Sur `MODELE_DE_VISION_ABSENT` et `PASSERELLE_INACTIVE` : « La lecture par l'assistant n'est pas encore disponible » (état `INDISPONIBLE`).

## Questions au PO (défaut retenu)

- **Q-1207-1** — Consommer `ia.proposition.decidee@1` pour noter la décision sur la pièce ? **Défaut : non en v1** ; le front lit la décision chez l'IA.
- **Q-1207-2** — Envoyer aussi le texte que l'OCR a lu ? **Défaut : non** (non conservé ; à ajouter avec la conservation du texte de 1288).
- **Q-1207-3** — Lecture automatique à l'échec, sans geste ? **Défaut : non** (pas de jeton d'utilisateur dans le worker ; un jeton de service d'instance serait une décision de sécurité).

## Ce qui doit être vrai à la fin

1. L'IA n'est appelée que pour une pièce `ECHEC` ; jamais pour `PRETE` ni `EN_COURS`.
2. Même pièce, même tentative ⇒ même clé ; un résultat final gardé ne rappelle pas l'IA.
3. Les champs sont écrits `PROPOSE` dans `lectureAssistant`, `champs` et l'événement sont intacts ; `NON_LU` ⇒ `valeur: null`.
4. IA absente, refus, délai, corps illisible ⇒ `200 INDISPONIBLE`, motif gardé, pas d'exception.
5. Un PDF devient au plus 3 JPEG de 500 000 octets au plus.
6. Une pièce d'une autre organisation, ou hors portefeuille, est `404` ; le jeton relayé est celui de l'appelant.
7. OpenAPI typée, cliché `openapi.json` à jour ; configuration validée.

## Hors périmètre

Aucun écran (FE-172) ; aucun fait émis ; aucune consommation de `ia.proposition.decidee@1` ; aucun jeton de service ; aucune écriture comptable ;
aucune lecture du texte OCR. Preuve avec un vrai `ia-service` (#24) et de vrais PDF : poste 1.

## Livraison (poste 2)

**PR de code** : `prospera-ocr-service` **#58** (`MNV-1207`, tête `b7384f1`, base `dev`, **NON fusionnée**). Aucun Docker, aucun vrai `ia-service` (client HTTP simulé).

**Livré** : module `src/modules/lecture-assistant/` (route, service, port `IaPropositions` HTTP, `PreparateurDImages`), sous-document `lectureAssistant`
(schéma et dépôt : `trouverPourLecture`, `noterLectureAssistant`), configuration `IA_SERVICE_URL` / `IA_DELAI_MS`, cliché `openapi.json` (ajouts seuls).

**Preuves** (Node 25) : tsc 0, `nest build` 0, eslint 0 (fichiers touchés) ; jest lecture-assistant 5 suites, **45 verts** ; suite complète 147/148 suites, 1908 verts,
1 rouge préexistant (`sources-des-manifestes`, empreinte du manifeste ged en CRLF sous Windows, rouge aussi sans ces changements) ; mutations **10/10** tuées ;
rendu PDF et JPEG réels (`@napi-rs/canvas`) : cinq pages ⇒ trois JPEG de 500 000 octets au plus.

**Reste au poste 1** : vrai `ia-service` avec ia #24, pile, vrais PDF et photos, test Mongo de `lectureAssistant`, `IA_SERVICE_URL` au compose, jeton réel de bout en bout, `sources-des-manifestes` sous Linux. FE-172 (partie « assistant ») appelle la route.

## Reprise par le groupe D (2026-12-23, poste 1)

### Ce qui se passait vraiment avec #58
1. **Aujourd'hui, partout** : `CAPACITE_BIENTOT` en une fraction de seconde. La ligne `piece/lecture@1` est `BIENTOT` au pack 2026.10 (arbitrage du PO du
   22/12, point 1) tant qu'aucune vraie lecture n'a tourné sur un vrai modèle. Aucun cabinet ne peut faire lire une pièce, quel que soit le code de 1207.
2. **La ligne ouverte, réglages par défaut, modèle sur processeur** : le délai du modèle doit rester sous la borne du port (10 s), un modèle de vision met
   plus de 100 s : `DELAI_DEPASSE` **à chaque fois**. #58 disait alors « n'est pas disponible pour le moment », sans parler de délai.
3. **Bornes relevées chez l'IA** : #58 coupait à 45 s, l'écran figé jusque-là ; l'IA finissait seule et un second clic, plus tard, retrouvait la proposition.
La route synchrone ne pouvait donc servir qu'un modèle sur carte graphique.

### Le contrat (remplace celui de #58 ; ajouts, et un seul changement : `POST` ne rend plus le résultat d'une lecture qu'il vient de lancer)
- `POST /api/v1/piece-extractions/{id}/lecture-assistant` `{ relancer? }` → `200` **tout de suite** : `EN_COURS`, ou un résultat déjà gardé, ou un refus connu d'avance.
- **`GET /api/v1/piece-extractions/{id}/lecture-assistant`** (neuve, mêmes rôles, n'appelle jamais l'IA) → le même corps ; l'écran la relit toutes les 5 s tant que `EN_COURS`.
- `etat` gagne **`EN_COURS`** et **`NON_DEMANDEE`**. Le corps gagne `demandeeLe?`, `lueLe?`, `par?` (userId, le nom se résout à l'écran), `pagesNonLues?`.
- `motif` neufs : `DOSSIER_REQUIS`, `ASSISTANT_OCCUPE`, `LECTURE_INTERROMPUE`, `HORS_PORTEE`, `NON_AUTHENTIFIE`, `PROPOSITION_INEXPLOITABLE` ; chacun a sa `phrase`.
  **`PROPOSEE` avec un `motif`** : la dernière relance n'a pas abouti, les champs sont ceux de la lecture précédente.
- `409` de plus : `PIECE_DEJA_INSCRITE` (une ligne de cahier en est née), `DOSSIER_ARCHIVE`. `champs`, `statut` et `document.piece.extrait@1` restent inchangés.
- `champs[]` porte toujours **tous** les champs du type, dans l'ordre (sept pour une facture, cinq pour une capture) ; `NON_LU` ⇒ `valeur: null`.

### Décisions
- **D-1207-10 — La lecture se fait en fond, dans le processus, jamais dans BullMQ.** Elle part sous le jeton de l'utilisateur ; un job l'écrirait en clair dans Redis. Le jeton ne vit que
  dans la mémoire du processus, le temps de la lecture. La pièce porte une réservation (`lectureAssistantEnCours` : propriétaire, tentative, auteur, échéance). Prix accepté : un
  redémarrage perd les lectures en route ; l'échéance passée, la pièce dit `LECTURE_INTERROMPUE` et se redemande d'un clic, sous la même clé d'idempotence.
- **D-1207-11 — Une réservation atomique par pièce** : deux clics ou deux relances simultanés font un seul appel ; un résultat tardif n'écrase pas la lecture qui a pris la suite.
- **D-1207-12 — Une lecture à la fois par processus** (`IA_LECTURES_SIMULTANEES`, 1 par défaut), dix en attente au plus, puis `ASSISTANT_OCCUPE`. Le jeton dure 15 minutes : une lecture qui
  attend plus longtemps est refusée par l'IA (`NON_AUTHENTIFIE`, « votre session a expiré avant la lecture »), jamais faite sous une autre identité.
- **D-1207-13 — Aucune identité « système »** (ia #42, `8e6ca41`) : l'IA revérifie la portée du demandeur et rend `404` hors du dossier ou sans le droit ; la pièce dit `HORS_PORTEE` et reste à
  saisir. Un geste = un appel, jamais de relance automatique. `document-service` envoie le `dossierId` de la pièce, qui ne change plus une fois posé. L'entrée interne du port n'est pas nécessaire.
- **D-1207-14 — Sans dossier, rien n'est demandé** : `DOSSIER_REQUIS` (« Rattachez d'abord cette pièce à un dossier »).
- **D-1207-15 — Ce que l'IA rend est revérifié** : liste fermée par type ; `NON_LU` sans citation, sous 0,5, au mauvais format, en double, date impossible, d'avant 2000 ou d'après-demain, montant nul (sauf
  la taxe) ou de plus de douze chiffres. Une valeur trop longue n'est plus tronquée. Aucun champ lu ⇒ `PIECE_ILLISIBLE`, jamais une proposition vide.
- **D-1207-16 — Une relance sans résultat garde la lecture précédente**, et le dit.
- **D-1207-17 — Un même `404`** pour une pièce absente, d'une autre organisation ou hors du portefeuille (#58 rendait celui du dossier, qui trahissait l'existence de la pièce).
- **D-1207-18 — Journaux** : la nature d'une erreur seulement, jamais son message ; jeton et image ne suivent pas une redirection.
- **D-1207-19 — Au-delà de trois pages, l'écran le dit** (`pagesNonLues`) : un total est souvent en dernière page.

### Exploitation
`IA_DELAI_MS` (2 000 à 290 000, au-delà `fetch` coupe) doit **dépasser** `IA_REPONSE_DELAI_MAX_MS` d'ia-service, lui-même au-dessus du `delaiMs` du modèle. Sur processeur : 290 000 / 280 000 / 270 000.
Sous ces réglages, une lecture de plus de 270 s n'aboutit pas : c'est la limite de cette solution.

### Preuves
**Au 23/12, rien n'est joué** : le poste était saturé, les passes sont suspendues, la PR est un brouillon. Joué seulement : `git range-diff` avec #58 (deux commits identiques).
À jouer avant tout tour Docker : tests rouges sur le code de #58, tsc, eslint, build, jest complet (suites d'empreintes sur une extraction LF), e2e `test/lecture-assistant.e2e-spec.ts`, mutations,
et `openapi.json` à régénérer (`npm run openapi:snapshot`).

### Reste
Tour Docker non joué (`.reprise-groupe-D/travail-1207.sh`, pile `grp-d-1207`, **après la fusion d'ia #42**) : CI sur Node 24, réservation sur un vrai MongoDB, vrai `ia-service`.
**Vrai modèle de vision** : 1271 a essayé `moondream` (1,7 Go, Ollama 0.5.7, processeur) : HTTP 500 après 105 s ; la mémoire demandée n'a pas été relevée. Rien de probant n'est attendu sur ce
poste avec la pile montée ; la preuve est au lot 11 (arbitrage du PO, point 1). Statut `code` jusqu'à la fusion.

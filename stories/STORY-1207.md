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

## Côté comptabilité : ce que l'écran déclare, le lot rendu, la mémoire (relais de A pour D, 25/12)

Trois corrections demandées après la relecture de FE-172 « assistant ». Dépôt `prospera-comptabilite-service`, branche
`MNV-1207-factures-provenance`, PR **#89** (brouillon, NON fusionnée), posée sur #88. **Ordre de fusion** : #82 → #83 → #84 → #88 → #89.
Vérifié avant d'écrire : `inscrire` ne gardait aucune origine de valeur ; `pieces-du-dossier` créait un lot à chaque appel ; pour une
pièce `ECHEC`, `document-service` ne rend aucun `champsLus`, donc la mémoire des choix n'avait pas de clé.

**1. L'origine des valeurs est une DÉCLARATION de l'écran** (`POST …/factures/lots/{lot}/inscrire`, champ facultatif `declaration`) :

```json
"declaration": { "propositionId": "…", "champs": { "dateEcriture": "LU_PAR_L_ASSISTANT", "montantTTC": "SAISI" } }
```

Rendue telle quelle par la lecture du lot (`pieces[].inscription.declaration`) ; absente = rien n'a été déclaré.
Corps mal formé : `400`. Déclaration qui se contredit : la pièce est `REFUSEE`, `DECLARATION_INCOHERENTE`
(`details.raison` : `AUCUN_CHAMP`, `CHAMP_SANS_VALEUR`, `PROPOSITION_ABSENTE`), rien n'est écrit.

- **D-1207-20** — La comptabilité ne lit pas la proposition de l'assistant : elle ne peut pas dire si la valeur envoyée est celle qui a
  été lue. Le code, l'API et l'écran parlent donc d'une déclaration, jamais d'une vérification. Elle ne change ni l'écriture, ni la
  décision `ACCEPTEE` / `MODIFIEE`, ni la mémoire, ni la piste d'audit, ni le fait `comptabilite.facture.inscrite`.
- **D-1207-21** — Liste fermée : `dateEcriture`, `numeroFacture`, `montantHT`, `montantTVA`, `montantTTC`. Le tiers, le compte et le journal
  n'en sont pas : l'assistant lit un nom, la personne choisit la fiche.
- **D-1207-22** — La déclaration vit avec l'inscription de la pièce dans son lot, et part avec elle si le brouillard est abandonné.
  L'écriture lue seule ne la porte pas : l'écran passe par le lot.

**2. `POST …/factures/lots/pieces-du-dossier` rend le lot encore ouvert** au lieu d'en créer un à chaque appel, même pour deux
demandes simultanées (index unique partiel `un_lot_ouvert_par_demande`).

- **D-1207-23** — Ouvert = aucune pièce inscrite. Un lot n'a pas d'état « fermé » ni « annulé ». Le même lot = le même ensemble de
  pièces, le même sens, le même avoir, la même devise, dans l'exercice. Un lot déposé avec ces seuls fichiers répond aussi, sauf si un
  dépôt a échoué. L'abandon du brouillard rouvre le lot.

**3. La mémoire des choix d'une pièce illisible, à l'achat.** Les règles d'affectation répondaient déjà dès que le tiers est choisi
(prouvé par un essai). La mémoire prend maintenant la clé du tiers retenu, pour suggérer et pour apprendre.

- **D-1207-24** — Rien de lu : le NIF de la fiche, puis son nom, sous les mêmes types de clé que la lecture, avant le libellé corrigé.
  L'inscription apprend sous la première clé ; la suggestion les essaie toutes, le dossier avant le cabinet. Jamais à la vente (D-1098-1).
- **Limites connues** : le choix ne passe pas d'une pièce à l'autre si la facture porte un NIF que la fiche du tiers n'a pas, ni
  d'une pièce illisible apprise par NIF vers une facture où seul le nom est lu. Compléter la fiche du tiers suffit dans le premier cas.

**Preuves au 25/12** : avec l'outil léger (sans vérification des types), 71 essais verts sur les quatre fichiers touchés et des cassures
volontaires toutes vues ; cliché OpenAPI régénéré. En file (lot `1798160765-1097106-D`) : types, eslint, suite complète, build. **Non
joué** : `test/socle/factures` et `test/socle/memoire` sur un vrai MongoDB (Docker arrêté), dont dix demandes simultanées
contre l'index unique. Contrat exact pour l'écran : le corps ci-dessus et l'OpenAPI du service (`DeclarationDesChampsDto`).

## Livraison (poste 2)

**PR de code** : `prospera-ocr-service` **#58** (`MNV-1207`, tête `b7384f1`, base `dev`, **NON fusionnée**). Aucun Docker, aucun vrai `ia-service` (client HTTP simulé).

**Livré** : module `src/modules/lecture-assistant/` (route, service, port `IaPropositions` HTTP, `PreparateurDImages`), sous-document `lectureAssistant`
(schéma et dépôt : `trouverPourLecture`, `noterLectureAssistant`), configuration `IA_SERVICE_URL` / `IA_DELAI_MS`, cliché `openapi.json` (ajouts seuls).

**Preuves** (Node 25) : tsc 0, `nest build` 0, eslint 0 (fichiers touchés) ; jest lecture-assistant 5 suites, **45 verts** ; suite complète 147/148 suites, 1908 verts,
1 rouge préexistant (`sources-des-manifestes`, empreinte du manifeste ged en CRLF sous Windows, rouge aussi sans ces changements) ; mutations **10/10** tuées ;
rendu PDF et JPEG réels (`@napi-rs/canvas`) : cinq pages ⇒ trois JPEG de 500 000 octets au plus.

**Reste au poste 1** : vrai `ia-service` avec ia #24, pile, vrais PDF et photos, test Mongo de `lectureAssistant`, `IA_SERVICE_URL` au compose, jeton réel de bout en bout, `sources-des-manifestes` sous Linux. FE-172 (partie « assistant ») appelle la route.

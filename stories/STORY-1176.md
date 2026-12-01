# STORY-1176 : le cabinet demande des pièces au client, et suit la demande

Status: done — livré le 2026-12-01 (prospera-ocr-service #47, `dev` `613cda0`) ; fiche et contrat annoncés avant
le code (prospera-stories #1152, `main` `e940b6e`) — lot 8 de D, n° 5

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 5 (« Fini quand : demande : liste de pièces
attendues, motif, échéance ; états `OUVERTE` → `PARTIELLE` → `SATISFAITE` ou `CLOSE` (motif) ; une pièce téléversée par
le client se rattache à une ligne de la demande ; vue par dossier et par portefeuille »). **Épic :** EPIC-278 (CH-P2) ·
**Points :** 8 · **Plage :** groupe D, 1176 (réservée, `STORY-1171 → STORY-1189`). **Dépend de :** STORY-1174 (jeton du
client), STORY-1175 (pièces du client, `EspaceClientModule`, `@OuvertAuClient`, portée du client).
**Dépôt :** `document-service` (`prospera-ocr-service`, titulaire D), worktree `_wt-d-document`, branche
`story/1176-demandes-de-pieces`, `origin/dev` au départ **`6c25e1a`**. Aucun autre dépôt.
**Sources :** maquettes validées de A **`frontend-stories/FE-167.md`** (« Ce qui est attendu » 1 et 2 : « Demander les
pièces qui manquent », motif, échéance, un clic envoie ; ouverte → partielle → satisfaite, ou close avec motif ; une
phrase d'état « 2 pièces reçues sur 4 » ; « une pièce téléversée se rattache à une ligne ; ce qui est déjà demandé ne
se redemande pas » ; « Ranger cette pièce » ; « Routes » : `POST /dossiers/{d}/demandes-de-pieces`,
`…/{id}/lignes/{l}/piece`, `…/{id}/cloture` ; écart 4) et **`FE-168.md`** (accueil « Le cabinet vous demande 2 pièces »,
« Avant le 08/12 », lignes ✓ envoyée / ○ attendue ; « La photo se range seule … Ce n'est pas la bonne ligne ? … Une
autre pièce : le cabinet la rangera » ; AC-2 « corrigeable tant que le cabinet n'a pas rangé » ; « Routes » : `GET
/espace-client/demandes`, `POST /espace-client/pieces` (ligne facultative), `PUT /espace-client/pieces/{id}/ligne` ;
écart 5) ; journal de D, « Réponses », **point (4) de la demande de A** (le lien pièce ↔ ligne de demande, reste de
1175) ; fiche `stories/STORY-1175.md` (D-1175-1 → 11, pièges).
**Rituel (01/12) :** aucune demande neuve à D chez A, B, C qui tombe dans cette story (celle de C, STORY-1104, est
STORY-1213, placée juste après) ; `document-service` : aucune PR ouverte, `origin/dev` `6c25e1a` (fin de 1175).

## Ce qui existait déjà

- **Les pièces du client** (1175) : `POST` et `GET /api/v1/espace-client/pieces` (audience `espace-client`, `403
  ESPACE_CLIENT_HORS_PORTEE` hors des routes `@OuvertAuClient()`, portée du client en tête de `filtrePorteeDossier`) ;
  la pièce est une ligne de `piece_extractions` (`origine: CLIENT`, `pieceId` = empreinte SHA-256, `deposePar`).
- **La porte des dossiers** (`DossierGate`, read-model `dossiers_dossier`) : 404 hors organisation ou hors portefeuille
  du collaborateur, 409 `DOSSIER_ARCHIVE` au dépôt.
- **Aucune demande de pièces**, aucun lien entre une pièce et ce que le cabinet attend ; aucune vue « ce que j'attends
  de mes clients » ; aucun modèle de notification d'une demande (`prospera-notification-service`, `dev` `db5f1f5`).

## Ce qui doit être vrai à la fin

- **AC-1** — Un membre du cabinet (associé, ou collaborateur dans son portefeuille) crée une demande sur le dossier d'un
  client : motif, échéance, liste de pièces attendues (une ligne par pièce, dans ses mots) ; elle naît `OUVERTE`. Ce qui
  est encore attendu dans une demande ouverte du même dossier ne se redemande pas (409 nommé).
- **AC-2** — L'état suit les lignes servies, seul : aucune → `OUVERTE`, une partie → `PARTIELLE`, toutes →
  `SATISFAITE` ; le cabinet clôt une demande ouverte ou partielle avec un motif (`CLOSE`). Satisfaite ou close, elle ne
  bouge plus.
- **AC-3** — Une pièce téléversée par le client se rattache à une ligne : à l'envoi (ligne facultative) ou après ; le
  client la change de ligne ou la retire tant que le cabinet ne l'a pas rangée ; le cabinet range (confirme, place,
  retire) toute pièce du dossier ; une pièce n'est jamais sur deux lignes, même en concurrence.
- **AC-4** — Vue par dossier (demandes, phrase d'état en chiffres, pièces du client à ranger) et vue par portefeuille
  (les demandes des dossiers du collaborateur, toute l'organisation pour l'associé ; filtre par état, en retard).
- **AC-5** — Lecture croisée : un client ne voit ni ne touche que les demandes de son dossier (pas un autre dossier du
  cabinet, pas un autre cabinet) ; un collaborateur hors portefeuille reçoit le 404 d'un dossier inexistant ; un client
  n'atteint aucune route du cabinet (403) ; un membre du cabinet n'atteint pas les routes du client (403).

## Décisions retenues par défaut (contestables)

- **D-1176-1 — Un module neuf `DemandesDePiecesModule`** (`src/modules/demandes-de-pieces/`, hors du module `ged` ;
  collection neuve `demandes_de_pieces`), le domaine en fonctions pures (`demande.ts` : états, rattachements, refus).
  Les routes du client restent dans `EspaceClientModule` (la porte d'entrée du client), qui importe le module neuf.
- **D-1176-2 — Routes du cabinet** (`@Roles(TENANT_ADMIN, TENANT_USER)`, la porte des dossiers pour la portée) :
  - `POST /api/v1/dossiers/{d}/demandes-de-pieces` `{ motif, echeance: "AAAA-MM-JJ", lignes: [{ libelle }] }` → **201**
    la demande ;
  - `GET /api/v1/dossiers/{d}/demandes-de-pieces?etat=` → `{ demandes, aRanger }` (`aRanger` : les pièces du client du
    dossier qui ne sont sur aucune ligne, ou que le cabinet n'a pas encore rangées) ;
  - `GET /api/v1/dossiers/{d}/demandes-de-pieces/{id}` → la demande ;
  - `PUT /api/v1/dossiers/{d}/demandes-de-pieces/{id}/lignes/{l}/piece` `{ pieceId }` (l'`id` de la pièce, celui
    qu'elle a dans `GET /dossiers/{d}/pieces`) → range : place la pièce sur la ligne, ou confirme celle qu'y a mise le
    client ; `DELETE` du même chemin → retire la pièce de la ligne (la pièce reste au dossier) ;
  - `POST /api/v1/dossiers/{d}/demandes-de-pieces/{id}/cloture` `{ motif }` → `CLOSE` ;
  - `GET /api/v1/demandes-de-pieces?etat=OUVERTE,PARTIELLE&enRetard=` → **le portefeuille** (défaut : les demandes
    ouvertes et partielles), avec la raison sociale du dossier, les plus proches de l'échéance d'abord (500 au plus).
  La relance (`…/{id}/relance` de FE-167) est à STORY-1177.
- **D-1176-3 — Une demande** : `{ id, dossierId, motif, echeance, etat, enRetard, lignes: [{ ligneId, libelle, recue,
  piece? }], recues, attendues, creeeLe, creeePar, satisfaiteLe?, closeeLe?, closeePar?, motifCloture? }`. Lignes
  `L1 … Ln` fixées à la création (1 à 30 ; libellé 1 à 200 caractères ; motif 1 à 500) ; `piece` = `{ id, pieceId,
  origine, rattacheePar: CLIENT | CABINET, rattacheeLe, rangee }`. `enRetard` : ouverte ou partielle et échéance passée
  (jour UTC, l'horloge du service). Échéance passée à la création : `422 ECHEANCE_PASSEE`.
- **D-1176-4 — Refus nommés** : `404 DEMANDE_INTROUVABLE` (autre dossier, autre organisation : indiscernables),
  `404 LIGNE_INTROUVABLE`, `404 PIECE_INTROUVABLE` (pièce hors du dossier, ou — client — pas la sienne), `409
  DEMANDE_FERMEE` (satisfaite ou close), `409 LIGNE_DEJA_SERVIE` (une autre pièce y est), `409 PIECE_DEJA_RATTACHEE`
  (`details` : la demande et la ligne où elle est), `409 PIECE_RANGEE_PAR_LE_CABINET` (le client ne déplace plus une
  pièce que le cabinet a rangée), `409 PIECE_DEJA_DEMANDEE` (`details` : la demande et la ligne ouvertes au même
  libellé, comparé sans casse, accents ni espaces en trop), `400 LIGNES_EN_DOUBLE`, `422 DOSSIER_DU_CABINET` (on ne
  demande rien au dossier du cabinet), `409 DOSSIER_ARCHIVE` (créer, ranger ; clore et lire restent permis).
- **D-1176-5 — Les états se calculent, jamais ne se posent** (sauf `CLOSE`) : après chaque rattachement ou retrait,
  l'état suit les lignes servies ; `SATISFAITE` et `CLOSE` sont terminales (`satisfaiteLe`, `closeeLe`) : une pièce mal
  rangée sur une demande satisfaite se corrige par une demande neuve. Le retrait du cabinet ramène `PARTIELLE` →
  `OUVERTE` s'il ne reste rien. **Révisée au code** : le cabinet **confirme** encore une pièce déjà posée sur une
  demande satisfaite (l'état ne change pas) — sans cela, la pièce posée par le client sur la dernière ligne resterait
  « à ranger » pour toujours.
- **D-1176-6 — Une pièce n'est jamais sur deux lignes, même en concurrence** : chaque écriture d'une demande est
  conditionnée par sa `version` (concurrence optimiste, trois essais puis `409 DEMANDE_MODIFIEE`) ; entre deux
  demandes, un **index unique** sur le tableau `piecesRattachees` (index partiel : seules les demandes qui en ont ;
  jamais de tableau vide gardé) tranche : le second reçoit `409 PIECE_DEJA_RATTACHEE`. Déplacer une pièce d'une
  demande à une autre : retrait dans la première, puis rattachement dans la seconde, la première rétablie si la seconde
  refuse. Aucune pièce n'est jamais supprimée ni modifiée (garde de conservation) : le lien vit dans la demande.
- **D-1176-7 — Le client** (`@OuvertAuClient()`, portée de son jeton ; dirigeant et salarié) :
  - `GET /api/v1/espace-client/demandes?dossierId=` → les demandes **ouvertes, partielles et satisfaites** de son
    dossier (jamais une demande close : elle est retirée), ouvertes d'abord puis par échéance : `{ id, dossierId, motif,
    echeance, etat, enRetard, lignes: [{ ligneId, libelle, recue, piece?: { id, deposeeParMoi, rangee } }], recues,
    attendues, creeeLe }` — `piece` n'est rendu que pour une pièce du client que l'appelant voit (dirigeant : toutes
    celles du client ; salarié : les siennes) ; jamais le créateur, le motif de clôture ni une pièce du cabinet ;
  - `POST /api/v1/espace-client/pieces` reçoit **`demandeId` et `ligneId` facultatifs** (les deux ou aucun : `400
    LIGNE_A_PRECISER`) ; la demande et la ligne sont vérifiées **avant** d'écrire quoi que ce soit (404, 409) ; la
    réponse dit `ligne: { demandeId, ligneId }`. Si la ligne est prise entre-temps (course), la pièce reste reçue, sans
    ligne (« le cabinet la rangera ») : rien n'est perdu, la réponse le dit (pas de `ligne`).
  - `PUT /api/v1/espace-client/pieces/{id}/ligne` `{ demandeId, ligneId }` → place ou déplace sa pièce ; `DELETE` du
    même chemin → la retire de sa ligne (« Une autre pièce : le cabinet la rangera ») ; tant que la demande est
    ouverte ou partielle et que le cabinet n'a pas rangé la pièce.
  - `GET /api/v1/espace-client/pieces` dit, pour chaque pièce, `ligne?: { demandeId, ligneId, rangee }`.
  Sans ligne, rien n'est deviné par le serveur : l'application propose la ligne (FE-168, écart 5 : la première ligne
  ouverte, ou ce que propose la lecture) et l'envoie.
- **D-1176-8 — Le portefeuille** : une fonction de portée neuve, `filtrePortefeuille` (`read-models`, à côté de
  `filtrePorteeDossier`, même règle : associé = toute l'organisation ; collaborateur = ses dossiers, jamais celui du
  cabinet ; client = les dossiers de son jeton ; `sub` illisible = rien), lue par `DossierGate.dossiersDuPortefeuille`.
  Les demandes sont filtrées en base par l'organisation et la liste des dossiers du portefeuille, sous `$and`.
- **D-1176-9 — Notifications : aucune ici, nommées pour STORY-1177.** `prospera-notification-service` n'a ni modèle ni
  consommateur d'une demande de pièces ; 1177 en a besoin (création, relance, arrêt dès satisfaite ou close). Ce
  qu'il lui faudra, nommé : les faits `document.demande-de-pieces.*` (schéma au contrat de la plateforme, `→ B` pour
  `prospera-plateforme`, puis recopie) **ou** une lecture planifiée par jeton de service ; à trancher par 1177. Les
  champs `etat`, `echeance`, `satisfaiteLe`, `closeeLe` et `version` de la demande sont ce qu'un fait portera.
- **D-1176-10 — Journaux** : identifiants (organisation, dossier, demande, ligne, pièce) et états seulement ; jamais un
  motif, un libellé, un nom de fichier ni un jeton.
- **D-1176-11 — Docker (§1.5)** : un module Nest neuf (`app.module.ts`) ; aucune dépendance, aucun Dockerfile, aucune
  variable d'environnement. Pile `grp-d` levée pour la preuve de bout en bout (`auth-service` : le vrai jeton du client ;
  `document-service`).
- **D-1176-12 — STORY-1213** (juste après, même dépôt) : rien de ce module ne la contraint (collection, routes et module
  à part, aucun fichier du stockage changé).

## Contrat annoncé avant le code

Voir « ⚠ Contrats » du journal de D (2026-12-01, STORY-1176) : routes du cabinet, routes du client, refus, champs
ajoutés aux pièces du client. Fichiers communs : « ⚠ Communs » (D-L8-1).

## Livré

- **`document-service`** (#47, `dev` `613cda0`) : module neuf `DemandesDePiecesModule` (`demande.ts` domaine pur, dépôt à
  version conditionnelle, index unique partiel `piece_sur_une_seule_demande`, collection `demandes_de_pieces`) ; six
  routes du cabinet par dossier et le portefeuille `GET /demandes-de-pieces` ; `filtrePortefeuille` et
  `DossierGate.dossiersDuPortefeuille` ; côté client `GET /espace-client/demandes`, `PUT` et `DELETE
  /espace-client/pieces/{id}/ligne`, `demandeId` et `ligneId` au dépôt (vérifiés avant toute écriture), `ligne` dans la
  liste des pièces du client ; invariant des routes ouvertes au client (cinq) ; recensement de la portée (six routes
  du cabinet classées, prouvées par `test/demandes-de-pieces.e2e-spec.ts`). Aucun fait, aucun manifeste.

## Preuves

Node 24 (étage `verification`, archive `900974d`) : unitaires 128/128 suites (1 598 tests), e2e 19/19 (265), `tsc` du build. Node 25 : unitaires demandes 62, e2e demandes, portée et espace-client 98/98 ; lint. **Mutations 31/31** rouges (une seconde passe de 27 sur une base verte : la première avait été faussée par une édition pendant le run, « Pièges »). Pile `grp-d` (auth `3e80e3b`, document `900974d`) : auth et document healthy (§1.5) ; preuve HTTP **38/38** sur MongoDB réel — vrais jetons (associée, collaborateur, associé d'un autre cabinet, dirigeant à double authentification, salariée, dirigeante d'un autre dossier), **lecture croisée** (hors portefeuille, dossier du cabinet, autre cabinet : 404 au corps identique, rien d'écrit ; client d'un autre dossier : 404), dépôt avec ligne vérifiée avant d'écrire, **deux pièces simultanées sur une ligne : 200 et 409**, **la même pièce sur deux demandes simultanées : jamais sur deux** (index unique réel), confirmation sur demande satisfaite, refus au client d'une pièce rangée, portefeuille par portée, clôture, 403 croisés ; **0 secret sur 36** dans les journaux des deux conteneurs, aucun motif journalisé. Verrou Docker : 11:18 → 11:33 (deux prises par le script, rendues par `trap`), B et C prévenus ; aucun conteneur `grp-d`. Arbre de `dev` identique à l'arbre éprouvé (`dev` n'avait pas bougé).

## Ce qui reste (nommé)

- **STORY-1177** : la relance (`…/{id}/relance` de FE-167) et les notifications du client (création, relance, arrêt dès
  satisfaite ou close) ; il lui faut les faits `document.demande-de-pieces.*` (schéma au contrat de la plateforme, → B)
  ou une lecture planifiée par jeton de service (D-1176-9).
- La ligne proposée par la lecture de la pièce (FE-168, écart 5) ; la liste « ce qui manque au dossier » qui
  pré-remplit une demande (FE-167, écart 3, → C et B) ; le BFF (1179).

## Questions au PO

- **Q-D-43** — Une demande satisfaite est-elle définitive (une pièce mal rangée se corrige par une demande neuve), et
  une demande close disparaît-elle de l'espace du client ? Choix retenu par défaut : oui et oui (D-1176-5, D-1176-7).

## Suivante

STORY-1213 (le rangement des documents du dossier de financement, `document-service`, hors `ged`), puis STORY-1177.

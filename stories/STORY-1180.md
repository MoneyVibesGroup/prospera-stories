# STORY-1180 : la recette de l'espace client de bout en bout

Status: in-progress — fiche et communs annoncés avant le code — lot 8 de D, n° 9

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 9. « Fini quand » : sur pile neuve, le cabinet invite,
le dirigeant active son compte et sa double authentification, le cabinet demande deux pièces, le dirigeant en téléverse
une par l'API mobile, l'écriture est proposée, un commentaire s'échange, la relance part, la seconde pièce satisfait la
demande.
**Épic :** EPIC-278 · **Points :** 5 · **Dépend de :** STORY-1174 → 1179 ✅ (et 1212, 1213) ; la reprise d'une pièce du
dossier dans un lot de factures (B, STORY-1097 « Suite du lot 8 », comptabilité `a59e0ba`).
**Dépôt :** `prospera-recette` (worktree `_wt-d-recette`, branche `MNV-1180`), parcours de D `espace-client` (plan §1.2 :
B tient tout le reste du dépôt). Aucun service ne change, sauf si la recette trouve une faute du produit.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Une seule recette, sur pile neuve** (`npm run recette -- espace-client`) : volumes vidés, images des services à
  leur `origin/dev`, rien écrit en base (garde `recettes-sans-base.spec.ts`), un bilan contrôle par contrôle.
- **AC-2 — Les huit étapes, dans l'ordre du plan**, chacune par les vraies routes :
  1. le cabinet (inscrit, KYC approuvé) invite le dirigeant d'un dossier client (`POST /organizations/me/acces-client`) ;
  2. le dirigeant active son compte par le lien reçu et s'enrôle à la double authentification (exigée du dirigeant),
     puis se reconnecte avec un code de l'application ; son jeton : audience `espace-client`, son seul dossier ;
  3. le cabinet demande deux pièces (`POST /dossiers/{d}/demandes-de-pieces`) ; le dirigeant en est prévenu (cloche,
     e-mail, SMS) ;
  4. le dirigeant téléverse la première **par l'API mobile** (`POST /api/v1/espace-client/pieces` du BFF), sur la ligne 1 ;
     le cabinet la voit (`origine: CLIENT`) ;
  5. la comptabilité reprend la pièce du dossier dans un lot de factures et **propose l'écriture** (lue par l'OCR) ;
  6. un commentaire s'échange sur la pièce (le dirigeant par le BFF, le cabinet par `document-service`, mention) ;
  7. la relance part ; le dirigeant en est prévenu ;
  8. la seconde pièce, sur la ligne 2, **satisfait** la demande ; une relance n'y est plus possible.
- **AC-3 — Lecture croisée** : un second client (autre dossier du même cabinet) ne lit ni la demande, ni les pièces, ni
  le fil du premier, et ne reçoit aucun de ses messages.
- **AC-4 — Les messages** : e-mails reçus par Mailhog, objets décodés (RFC 2047) ; SMS jusqu'à l'envoi (faux agrégateur de
  la recette, passerelle du cabinet) ; aucun motif, libellé, nom de fichier ni secret dans un message.

## Décisions retenues par défaut (contestables)

- **D-1180-1 — Une recette jest du paquet** (`recette/espace-client.recette.ts`, aides pures dans `src/espace-client.ts`
  et leur spec), au patron des recettes de B (`archives`, `comptabilite`) : la pile de recette et son amorçage, puis
  `dossier-service`, `document-service`, `admin-panel`, `balance-service` et `comptabilite-service` levés à la demande.
- **D-1180-2 — Les images à leur `origin/dev`** par une surcouche hors du dépôt (`RECETTE_SURCOUCHES`, contextes de
  construction sur des archives `git archive origin/dev`), projet Compose `grp-d` ; les checkouts partagés ne sont pas
  touchés. Le BFF se construit depuis une archive du dépôt (aucun worktree de plus).
- **D-1180-3 — La relance** : document-service n'a **aucune horloge de recette** (`HorlogeSysteme` seule ; une date de
  relance n'est due qu'après le jour de création, D-1177-4) ; la recette n'en ajoute pas (aucune porte dérobée). La
  relance qui part est « Relancer maintenant » (D-1177-7, le geste du cabinet) ; la règle du cabinet est réglée par
  l'associée (`PUT …/regle-de-relance`) et la vue de la demande annonce la prochaine relance planifiée. Le passage du
  planificateur d'un jour à l'autre reste prouvé par 1177 (specs, mutations), nommé ici.
- **D-1180-4 — Le SMS jusqu'à l'envoi** : le cabinet arme **sa** passerelle SMS vers le faux agrégateur de la recette
  (`src/agregateur-sms.ts`, STORY-649) ; le dirigeant est invité par SMS : le lien d'activation, l'avis de la demande et
  la relance arrivent à l'agrégateur. Aucune vraie passerelle : la remise à un opérateur n'est pas prouvée.
- **D-1180-5 — L'écriture proposée** : le vrai `comptabilite-service` (B, `origin/dev`, construit sans rien y écrire) ;
  la pièce du dirigeant est un PDF de facture généré par la recette, lu par l'OCR de `document-service` ; le lot
  `POST …/factures/lots/pieces-du-dossier` la reprend par son empreinte ; la vue du lot rend la proposition (montants,
  lignes équilibrées). Rien n'est inscrit au brouillard (hors du « Fini quand »).
- **D-1180-6 — Les réglages ajoutés au profil de recette** (communs de B, ci-dessous) : le secret partagé auth ↔
  notification des destinataires (D-1177-10), tiré par le paquet dans `.recette/` et interpolé (jamais dans le dépôt,
  D-1126-2) ; l'adresse d'auth de `notification` ; `TRUSTED_PROXIES` de `dossier-service`, `document-service` et
  `notification` (« À faire au déploiement » de D-1179-12 : sans lui, un seul client fait tomber la limite par IP).
- **D-1180-7 — Le bucket `kyc-documents`** : sur un MinIO neuf, le script de la pile le crée à la main avant la recette
  (`kyc-service` le crée aussi à son démarrage) ; nommé : sa création au démarrage de `document-service`.

## Communs annoncés avant le code (D-L8-1 ; fichiers de B dans `prospera-recette`)

`docker-compose.recette.yml` (réglages seulement : `ACCES_CLIENT_JETON_NOTIFICATION` sur `auth-service`,
`AUTH_BASE_URL` et `AUTH_JETON_ACCES_CLIENT` sur `notification-service`, `TRUSTED_PROXIES` sur `dossier-service`,
`document-service`, `notification-service`) ; `src/compose.ts` (le secret tiré avec les autres clés de la pile) ;
`src/profil-de-recette.spec.ts` (la garde reconnaît ces réglages) ; `README.md` (section STORY-1180). Aucun service,
aucun contrat, aucun manifeste.

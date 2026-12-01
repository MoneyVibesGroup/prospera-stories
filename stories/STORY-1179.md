# STORY-1179 : l'API mobile de la PME

Status: in-progress — fiche et contrat annoncés avant le code (lot 8 de D, n° 8)

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 8. « Fini quand » : toutes les actions de 1174 → 1178
sous un seul préfixe (`/espace-client/…`) : mes dossiers, mes demandes, téléverser, commenter, mes notifications ; jeton
du membre client ; limite de débit ; contrat OpenAPI publié pour l'application mobile (D-L8-7 : l'API mobile n'est pas
une API publique ; aucune clé, aucune intégration tierce, aucun quota par client payant).
**Épic :** EPIC-278 · **Points :** 8 · **Dépend de :** STORY-1174 → 1178 ✅ (et 1212, 1213).
**Maquettes :** FE-168 (« Routes (contrat à confirmer, API mobile `/espace-client`) », AC-3, AC-4, AC-7 : types générés
depuis l'OpenAPI vivant) ; FE-167 (ce que le cabinet voit de ce que le client fait).
**Dépôts :** BFF `admin-panel` (`prospera-admin-panel-service`, dossier de D `src/espace-client/`, worktree
`_wt-d-bff`, `origin/dev` `6ef27c6`) ; `prospera-notification-service` (titulaire D, `_wt-d-notif`, `origin/dev`
`78f9bef`) : la cloche ouverte au client (D-1177-14). Aucun changement dans `auth-service`, `dossier-service`,
`document-service` (sauf si la vérification de sa suite sous Node 24 rougit) ni `prospera-plateforme`.

**Rituel (01/12)** : aucune demande neuve à D chez A, B, C sur ces dépôts ; aucune PR ouverte dans `admin-panel` ni
`notification`. Sert le dernier reste du point (2) de la demande de A (30/11, bloc FE-166 → 172) : les routes
`/espace-client/…`.

## Ce qui existait déjà

- **`dossier-service`** (1174, D-1174-9) : `GET /dossiers` et `GET /dossiers/{id}` ouverts au client, bornés aux dossiers
  de son jeton (les autres : 404). Ce sont des routes du cabinet : elles rendent aussi le responsable, les
  contributeurs, la version, l'archivage, les états de la balance et de la liasse.
- **`document-service`** : `GET|POST /espace-client/pieces`, `PUT|DELETE /espace-client/pieces/{id}/ligne` (1175,
  1176 ; 10 Mo, PDF, JPEG, PNG, HEIC gardé tel quel, doublon par empreinte), `GET /espace-client/demandes` (1176),
  `GET /espace-client/fils`, `GET /espace-client/fils/{f}`, `POST /espace-client/commentaires`,
  `POST /espace-client/fils/{f}/lecture` (1178). Chaque route borne le client par son jeton (`@OuvertAuClient`).
- **`notification`** : la cloche (`GET /cloche`, `GET /cloche/compteur`, `POST /cloche/{id}/lu`), lue par
  (organisation, destinataire) du jeton ; les messages du client y sont déposés depuis 1177 et 1178. Elle **refuse** le
  jeton du client (401, D-1174-3, témoin de 1177).
- **BFF** : relying party RS256/JWKS d'audience `admin-panel` ; il relaie le bearer de l'appelant et n'ouvre aucune
  session (« Passations » de B, 1171) ; limite de débit globale par IP et par route (`IpThrottlerGuard`, 100 / 60 s).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Un seul préfixe** : `/api/v1/espace-client/…` dans le BFF porte mes dossiers, mes demandes, mes pièces
  (lister, téléverser, placer sur une ligne, retirer d'une ligne), les fils (lister, lire, commenter, marquer lu) et mes
  notifications (lister, compter, marquer lue) : quatorze opérations (D-1179-1).
- **AC-2 — Le jeton du membre client** est la seule clé de ces routes ; le jeton d'un membre du cabinet ou de la
  plateforme y est refusé (401) ; le jeton du client n'ouvre aucune autre route du BFF (401) ; le BFF relaie le jeton du
  client tel quel et ne garde rien (D-1179-2).
- **AC-3 — Lecture croisée** : à travers le BFF, un client n'atteint rien d'un autre dossier, d'un autre client ni d'un
  autre cabinet (dossier, demande, pièce, fil, message : 404 au corps identique à l'inexistant ; rien d'écrit).
- **AC-4 — Rien d'interne au cabinet** : « mes dossiers » ne rend ni responsable, ni contributeurs, ni version, ni
  archivage, ni état d'amont (D-1179-4).
- **AC-5 — Téléversement en flux** : le fichier traverse le BFF sans être tenu en mémoire ; 20 Mio de corps au plus au
  transport (annoncé ou par morceaux : 413 nommé, envoi amont coupé) ; les contrôles métier restent ceux de 1175 (10 Mo,
  type réel, HEIC gardé, doublon 409) et leurs refus traversent avec leur code (D-1179-6).
- **AC-6 — Limite de débit** par membre et par IP, valeurs écrites (D-1179-7) ; au-delà, `429 TROP_DE_REQUETES` avec
  `Retry-After` ; un membre limité ne gêne pas un autre membre.
- **AC-7 — Mes notifications** : la cloche de `notification` s'ouvre à l'audience `espace-client` sur ses trois routes
  seulement, bornée au destinataire du jeton ; toute autre route de `notification` refuse le client (403) (D-1179-10).
- **AC-8 — Contrat OpenAPI** dédié, publié par le BFF pour l'application (D-1179-8), qui décrit les quatorze opérations,
  leurs corps, leurs réponses et leurs refus ; une garde le ferme.

## Décisions retenues par défaut (contestables)

- **D-1179-1 — Les routes** (base `/api/v1/espace-client`) :
  `GET /dossiers`, `GET /dossiers/{dossierId}` (→ `dossier-service`) ; `GET /demandes?dossierId=` ;
  `GET /pieces?dossierId=`, `POST /pieces` (multipart : `fichier`, `dossierId?`, `type?`, `demandeId?`, `ligneId?`),
  `PUT /pieces/{id}/ligne` (`{ demandeId, ligneId }`), `DELETE /pieces/{id}/ligne` ; `GET /fils?dossierId=&objetType=&objetId=`,
  `GET /fils/{filId}?dossierId=`, `POST /commentaires` (`{ dossierId?, objet, texte, mentions? }`),
  `POST /fils/{filId}/lecture?dossierId=` (→ `document-service`, routes `/espace-client/…` de mêmes noms) ;
  `GET /notifications?nonLusSeulement=&depuis=&limite=`, `GET /notifications/compteur`, `POST /notifications/{id}/lu`
  (→ `notification`, `/cloche…`). FE-168 nommait `POST …/notifications/lecture` : le marquage reste message par message,
  comme la cloche (un message lu fait avancer son envoi, AD-3).
- **D-1179-2 — Le jeton** : une stratégie propre au dossier `espace-client` du BFF n'accepte que l'audience
  `espace-client` (RS256, JWKS d'`auth-service`) et exige un client lisible (`roleMetier` `CLIENT_DIRIGEANT` ou
  `CLIENT_MEMBRE`, `dossiersClient` d'identifiants lisibles ; sinon `401 JETON_CLIENT_INVALIDE`) et un e-mail vérifié
  (`403 EMAIL_NOT_VERIFIED`). La stratégie du reste du BFF ne change pas (audience `admin-panel`) : chaque jeton n'ouvre
  que ses routes, sans qu'une garde commune ait à trancher. Le BFF relaie le bearer du client tel quel ; ni session, ni
  jeton de service, ni cache.
- **D-1179-3 — Le BFF ne borne rien lui-même** : chaque service borne le client par son jeton (1174 → 1178). Le BFF
  vérifie la forme (identifiants de 24 hexadécimaux, paramètres connus) et ne relaie que les paramètres de la route et les
  en-têtes `Authorization`, `Content-Type`, `Content-Length`, `Accept`, `X-Request-Id`.
- **D-1179-4 — « Mes dossiers » sont projetés** : les routes de `dossier-service` sont celles du cabinet, ouvertes au
  client. Le BFF ne rend que `id`, `raisonSociale`, `sigle`, `nifSociete`, `rccm`, `pays`, `statut` (liste, `{ dossiers }`)
  et, pour un dossier, `formeJuridique`, `devise`, `adresse`, `email`, `telephone` de plus.
- **D-1179-5 — Les réponses de `document-service` et de `notification` traversent telles quelles** (ils rendent déjà des
  formes du client) : statut et corps JSON des 2xx et des 4xx, codes compris. Un 5xx, une coupure ou un délai dépassé
  d'un service deviennent `503 SERVICE_INDISPONIBLE`, sans le corps de l'amont. Délai d'un appel JSON : 10 s
  (`ESPACE_CLIENT_DELAI_MS`).
- **D-1179-6 — Téléversement en flux** : le corps multipart est passé à `document-service` au fil de sa lecture, jamais
  mis en mémoire. Plafond de transport : **20 Mio** de corps (`20 × 1 024 × 1 024`), au-dessus de la limite métier de
  1175 (10 Mo, qui reste celle de `document-service` et son `413 PIECE_TROP_VOLUMINEUSE`) pour laisser l'enveloppe
  multipart et la marge d'un réglage futur. Un corps annoncé plus grand : `413 PIECE_TROP_VOLUMINEUSE` sans rien lire ni
  appeler ; un corps par morceaux qui dépasse : envoi amont coupé, 413, connexion fermée. Un corps qui n'est pas
  `multipart/form-data` : `400 FICHIER_MANQUANT`. Délai : 30 s d'inactivité (un envoi lent depuis un téléphone passe).
  Le BFF ne lit pas le fichier : le type, la taille métier, le HEIC et le doublon sont jugés par `document-service`.
- **D-1179-7 — Limite de débit** (en mémoire du processus, comme celle du BFF) :
  **par membre** (le `sub` du jeton vérifié), toutes routes de l'espace client : **120 requêtes / 60 s** ;
  **par membre, téléversements** : **20 / 60 s** ; **par IP**, toutes routes de l'espace client : **600 / 60 s** (les
  opérateurs mobiles font partager une IP à beaucoup d'abonnés : l'IP n'arrête qu'un déluge, le membre est la vraie
  borne). L'IP est vérifiée avant le jeton ; le membre après. La limite globale du BFF par IP et par route ne s'applique
  pas à ces routes (elle les remplacerait par 100 / 60 s par route, trop bas derrière une IP partagée). Au-delà :
  `429 TROP_DE_REQUETES`, `Retry-After` en secondes, `details.limite` = `MEMBRE`, `TELEVERSEMENT` ou `IP`. Valeurs
  réglables (`ESPACE_CLIENT_LIMITE_MEMBRE`, `…_LIMITE_TELEVERSEMENTS`, `…_LIMITE_IP`, `…_FENETRE_MS`) ; une valeur
  illisible fait échouer le démarrage.
- **D-1179-8 — Le contrat OpenAPI** : un document à part, « PROSPERA — API de l'espace client », bâti du seul module
  `espace-client`, servi par le BFF à `/api/docs/espace-client` (et `/api/docs/espace-client-json`, que l'application
  lit pour générer ses types). Il suit la règle de D-L8-7 : servi comme le document de la console, sous la même instance,
  jamais publié sur un portail ; aucune clé d'API, aucun quota par client payant. Le document de la console ne change pas.
- **D-1179-9 — La session reste à `auth-service`** : activation, connexion, double authentification, rafraîchissement et
  déconnexion du client sont les routes de 1171, 1172 et 1174 (« le BFF n'ouvre aucune session ») ; les routes
  `/espace-client/invitation` et `/espace-client/activation` de FE-168 ne sont pas relayées (→ A, information).
- **D-1179-10 — La cloche du client** (`notification`, D-1177-14) : la stratégie accepte aussi l'audience
  `espace-client` et reconnaît le client (même règle que `document-service`, D-1175-2 ; `401 JETON_CLIENT_INVALIDE`) ; la
  garde d'authentification refuse au client toute route qui n'est pas marquée `@OuvertAuClient()`
  (`403 ESPACE_CLIENT_HORS_PORTEE`) ; seules les trois routes de la cloche le sont, et un invariant les liste. La
  lecture reste celle de la cloche : (organisation du jeton, destinataire = `sub`) ; le message d'un autre : `404`. La
  porte du module (droit d'usage du cabinet, KYC) s'applique telle quelle. Manifeste `notification` inchangé (1.3.0).
- **D-1179-11 — Journaux** : méthode, chemin et paramètres (des identifiants), statut, durée ; jamais le jeton, le nom
  ni le contenu d'un fichier, le texte d'un commentaire, l'objet ni le corps d'un message.

## Questions au PO

- **Q-D-48 — Les valeurs de la limite de débit** (D-1179-7 : 120 / min par membre, 20 téléversements / min, 600 / min
  par IP) : défaut retenu ; à revoir sur les mesures de la recette (1180) et du pilote.

## Contrat annoncé avant le code

Voir « ⚠ Contrats » et « ⚠ Communs » du journal de D (2026-12-01, STORY-1179). Fichiers communs (D-L8-1) :
BFF `app.module.ts` (module `EspaceClientModule`), `main.ts` (le document OpenAPI dédié) ; aucune dépendance neuve.
`notification` : contrat OpenAPI de la cloche (ouverte au client), stratégie et garde d'authentification ; aucune
migration, aucun fait, manifeste inchangé.

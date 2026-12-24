# STORY-1174 : l'entreprise cliente a ses comptes — le cabinet invite le dirigeant et ses salariés

Status: done — livré le 2026-12-01 (prospera-auth-service #57, `dev` `3e80e3b` ; prospera-dossier-service #66, `dev`
`bd23670` ; prospera-notification-service #97, `dev` `db5f1f5`) ; fiche et contrat annoncés avant le code
(prospera-stories #1136, `main` `0e52b2b`) — lot 8 de D, n° 3

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 3 (« Fini quand : invitation par e-mail ou SMS
(patron de l'invitation de STORY-569 : jeton par empreinte, expiration, rappels, révocation) ; rôles `CLIENT_DIRIGEANT`
et `CLIENT_MEMBRE`, bornés aux dossiers de **son** entreprise ; un membre client ne voit jamais un autre dossier du
cabinet (test de lecture croisée) ; double authentification disponible ») ; §4.2 D-L8-6 (un SMS reste possible pour une
invitation, qui n'est pas une connexion), D-L8-7. **Épic :** EPIC-278 (CH-P2) · **Points :** 8 · **Plage :** groupe D,
1174 (réservée, `STORY-1171 → STORY-1189`).
**Dépôts :** `auth-service` (`prospera-auth-service`) et `dossier-service` (module `acces`), **prêtés par B** (plan
§1.3), worktrees `_wt-d-auth` et `_wt-d-dossier`, jamais les checkouts de B ; `origin/dev` au départ : auth **`fc2d8df`**
(fin de 1172), dossier **`ba10363`** (fin de la demande 1168 de C). Et le modèle de l'invitation dans
`prospera-notification-service` (titulaire D), `origin/dev` **`2d5bd6a`**.
**Sources :** maquettes validées de A (30/11, « choix par défaut de toutes les questions retenus ») —
**`frontend-stories/FE-167.md`** (« Ce qui est attendu » 3 : dirigeant et salariés invités par e-mail ou SMS, lien à
usage unique, empreinte SHA-256 seule gardée, 7 jours, renvoi, retrait par un associé ; double authentification du
dirigeant exigée par défaut, extensible aux salariés ; AC-3 ; « Routes » ; écarts 1, 2, 5 ; questions 3 et 5) et
**`FE-168.md`** (« Ce qui est attendu » 5 : lien → mot de passe → double authentification si exigée → accueil ; états
« lien expiré », « accès retiré » ; écarts 1 et 7) ; journal de A, « → D (30/11, bloc FE-166 → FE-172) », point (2)
(« nom du rôle salarié, `CLIENT_SALARIE` supposé ; SMS ») et « → B (30/11, bloc FE-166 → FE-172) » (« rôles
`CLIENT_DIRIGEANT` / salarié limités à leur dossier » : `auth-service` est prêté à D, D le sert ici) ; fiche
`stories/STORY-569.md` (l'invitation par empreinte, un rappel avec un lien neuf, la révocation) ; fiches
`STORY-1171.md` et `STORY-1172.md` (D-1172-2, D-1172-4 : la conduite à l'enrôlement à l'acceptation d'une invitation) ;
code relu sur `origin/dev` des trois dépôts.
**Rituel (01/12) :** aucune demande neuve à D chez A, B, C qui tombe dans `auth-service` ou `dossier-service` (les
demandes 1142 de B et 1168 de C sur le miroir des paquets sont servies, #64 et #65) ; prêts toujours en cours
(« Passations ») ; `gh pr list --state open` : aucune PR dans les trois dépôts. Première story de D dans
`dossier-service` après les deux demandes du miroir : la passation y est déjà constatée.

## Ce qui existait déjà

- **`auth-service`** : un utilisateur a **une** appartenance active (`findActiveByUser`), de rôle socle `TENANT_ADMIN` ou
  `TENANT_USER`, et un **rôle métier** facultatif (`tenantRole`, une ligne du socle `TENANT_SYSTEM_ROLES` ou un rôle
  personnalisé de l'organisation). L'invitation d'un membre (`POST /users`, `InvitationService`) écrit l'utilisateur
  `INVITED` avec l'**empreinte SHA-256** d'un jeton aléatoire et son échéance (`INVITATION_TTL`, 72 h), l'appartenance,
  les faits `identity.*` (outbox), puis met l'e-mail en file (modèle `invitation` de notification, canal e-mail seul) ;
  `POST /auth/accept-invitation` consomme le jeton, pose le mot de passe, active le compte, et depuis 1172 conduit à
  l'enrôlement du second facteur quand la règle du cabinet vise le membre. Le jeton d'accès porte `org`, `roles` (le
  rôle socle, lu « par une vingtaine de services contre des tables fermées »), `perms`, `roleMetier` ; son audience est
  la liste `AUTH_AUDIENCE` de tous les services, chacun n'acceptant que son nom.
- **Aucun rôle `CLIENT_*`**, aucune invitation d'un client du cabinet, aucun lien entre un compte et un dossier.
- **`dossier-service`** : la portée d'un appelant vient du jeton seul (`porteeDeLAppelant`) : l'administrateur voit les
  dossiers de son organisation, un autre membre ceux dont il est responsable ou contributeur, jamais le dossier du
  cabinet. Le module `acces` porte la garde `DossierAccessGuard` (6ᵉ maillon, e-mail vérifié puis KYC de
  l'organisation). Plusieurs routes sont ouvertes à tout membre sans rôle ni droit (lire, modifier l'identité d'un
  dossier, les exercices, les participations, le journal).
- **`notification-service`** : l'adaptateur SMS existe (`sms-http`) ; le modèle système `invitation-declarant` de 569
  part par e-mail et par SMS.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve |
|---|---|---|
| AC-1 | Un associé invite, pour un dossier de **son** organisation, le **dirigeant** (`CLIENT_DIRIGEANT`) ou un **salarié** (`CLIENT_MEMBRE`) de l'entreprise cliente : prénom, nom, adresse e-mail (l'identifiant de connexion), et, s'il choisit le SMS, un téléphone ; le compte naît `INVITED`, rattaché au cabinet par le rôle métier client et au dossier par un **accès** ; un lien à usage unique part par **e-mail ou SMS** ; seule l'**empreinte** du jeton est gardée ; le lien expire à **7 jours** | specs ; e2e ; pile `grp-d` (base relue : aucun jeton en clair) |
| AC-2 | **Renvoi** (rappel) : un lien neuf, l'ancien ne vaut plus, 7 jours de plus ; trois renvois au plus ; jamais sur un accès actif ou retiré. **Retrait** (révocation) par un associé : l'accès est retiré, le compte suspendu de l'organisation, ses sessions fermées, son lien d'invitation mort ; un second retrait est refusé. La liste des accès d'un dossier rend l'état lu (`EN_ATTENTE`, `EXPIREE`, `ACTIF`, `RETIRE`) sans jamais un jeton ni une empreinte | specs ; e2e ; pile `grp-d` |
| AC-3 | Le client active son compte par le lien (route existante `POST /auth/accept-invitation`) ; la **double authentification** est **exigée du dirigeant** quelle que soit la règle du cabinet, et d'un salarié quand la règle est « obligatoire pour tous » (conduite à l'enrôlement de 1172) ; elle reste **disponible** à tout client (routes `/users/me/second-facteur` de 1171) | specs ; e2e ; pile `grp-d` |
| AC-4 | **Le jeton d'un membre client** a une audience à part (`espace-client`) et porte la liste de **ses** dossiers (`dossiersClient`) : tout service qui n'a pas ouvert de route au client le refuse (401) ; `auth-service` l'accepte pour ses routes « moi » | specs ; pile `grp-d` (un service témoin refuse le jeton client) |
| AC-5 | Dans `dossier-service`, un membre client **ne lit que le dossier de son entreprise** (`GET /dossiers`, `GET /dossiers/{id}`) et **aucune autre route** (403 `ESPACE_CLIENT_HORS_PORTEE`) ; **test de lecture croisée** : deux dossiers du même cabinet et un dossier d'un autre cabinet — le client du premier ne voit jamais les deux autres, même en forgeant l'identifiant | specs ; e2e ; pile `grp-d` ; mutations rouges |
| AC-6 | Les rôles `CLIENT_*` ne s'attribuent **que** par l'invitation : l'attribution d'un rôle métier, la surcharge de l'organisation, l'invitation au réel et le changement de rôle socle d'un compte client les refusent (`422 ROLE_CLIENT_PAR_INVITATION`) ; ils ne portent **aucun droit** | specs ; e2e |

## Décisions retenues par défaut (contestables)

- **D-1174-1 — Deux rôles métier du socle, sur le rôle socle `TENANT_USER`** : `CLIENT_DIRIGEANT` et `CLIENT_MEMBRE`
  (le nom du plan ; A supposait `CLIENT_SALARIE` — écart 2 de FE-167 et 7 de FE-168 : réglé ici, le salarié est
  `CLIENT_MEMBRE`). Lignes de `TENANT_SYSTEM_ROLES` (vertical cabinet, **aucun droit**, couverture partielle : leurs
  routes viennent avec 1175 → 1179). **Pas un rôle socle neuf** : le claim `roles` et le fait `identity.membership.changed`
  sont lus par une vingtaine de services contre des tables fermées ; un rôle socle inconnu y casserait des projections.
  Leur nom est réservé (aucun rôle personnalisé ne peut le prendre).
- **D-1174-2 — Attribués par l'invitation seule** (AC-6) : `PUT` du rôle métier d'un membre, surcharge d'un rôle du
  socle, invitation au réel, et `PATCH /users/{id}` du rôle socle d'un compte client → `422 ROLE_CLIENT_PAR_INVITATION`.
  Un cabinet ne peut donc ni donner un droit à un client, ni faire d'un collaborateur un client, ni d'un client un
  associé.
- **D-1174-3 — Le jeton du client a son audience** (AC-4) : `aud = ['espace-client']` au lieu de la liste du programme.
  Les services qui n'acceptent que leur nom le refusent (401) **sans être touchés** : la fermeture vaut dans tous les
  services, y compris ceux qui ont des routes ouvertes à tout membre. `auth-service` l'accepte (ses routes ouvertes à
  tout membre sont « moi » : profil, mot de passe, adresse, sessions, second facteur, `GET /organizations/me`,
  `GET /moi/droits`, `logout`) ; `dossier-service` l'accepte derrière sa garde (D-1174-9). Les suivants l'ouvriront à
  leur story, route par route : `document-service` (1175, 1176, 1178), `notification-service` (1177), BFF (1179).
- **D-1174-4 — Le claim `dossiersClient`** (additif, jeton client seulement) : les dossiers de ses accès non retirés
  (un aujourd'hui, D-1174-5). Recalculé à chaque émission (connexion, rafraîchissement, acceptation) ; un retrait ferme
  les sessions, le jeton d'accès en cours meurt dans son TTL (15 min, K4 assumé comme pour un changement de rôle).
- **D-1174-5 — Un compte client = un dossier** (l'entreprise cliente) : collection neuve `acces_client` dans
  `auth-service` (organisation, dossier, utilisateur, rôle, canal, téléphone si SMS, statut `INVITE` | `RETIRE`, auteur
  et date de l'invitation, échéance, nombre de renvois, auteur, date et motif du retrait). Une adresse déjà connue →
  `409` générique (le message de l'invitation d'un membre, anti-énumération) ; un deuxième dossier pour la même personne
  est nommé pour plus tard. **Un seul dirigeant** non retiré par dossier (index unique partiel) → `409
  DIRIGEANT_DEJA_INVITE`.
- **D-1174-6 — L'état lu** : `EN_ATTENTE` (invité, lien valide), `EXPIREE` (invité, lien échu), `ACTIF` (compte activé),
  `RETIRE`. Calculé à la lecture depuis l'utilisateur : l'acceptation d'invitation (1172) ne change pas.
- **D-1174-7 — Les routes, associé seul** (FE-167, question 5, « seul un associé retire un accès » ; étendu à
  l'invitation et au renvoi, qui créent un compte dans le cabinet) : rôle socle `TENANT_ADMIN`, organisation du jeton —
  `POST /organizations/me/acces-client`, `GET /organizations/me/acces-client?dossierId=`,
  `POST /organizations/me/acces-client/{id}/renvoi`, `DELETE /organizations/me/acces-client/{id}` (motif facultatif).
  Un accès d'une autre organisation répond comme un inconnu (`404 ACCES_CLIENT_INTROUVABLE`, lecture croisée).
  `auth-service` ne connaît pas les dossiers : il garde l'identifiant tel quel (24 hexadécimaux) ; c'est
  `dossier-service` qui borne à l'organisation du jeton (un identifiant d'un autre cabinet ne donne rien : AC-5).
  ⚡ **Amendée le 24/12 (demande « av » de A, auth #81, dev `5c152c6`)** : la lecture, l'invitation et le renvoi sont ouverts
  au collaborateur du cabinet, sur les dossiers de sa portée (lue chez `dossier-service` avec son jeton) ; le retrait reste
  à l'associé seul.
- **D-1174-8 — Expiration 7 jours, renvoi, retrait** (patron 569 et FE-167 AC-3) : 7 jours fixes pour un client
  (`INVITATION_TTL` reste celui des membres) ; un renvoi = un lien neuf, l'empreinte remplacée, l'échéance repoussée,
  trois au plus (`409 RENVOIS_EPUISES`), refusé sur un accès actif ou retiré (`409 ACCES_NON_EN_ATTENTE`) ; le retrait
  est conditionnel (`INVITE` → `RETIRE`, un seul passe en cas de concurrence, le second `409 ACCES_DEJA_RETIRE`),
  suspend l'appartenance (fait `identity.membership.changed` `SUSPENDED`), efface le jeton d'invitation et ferme toutes
  les sessions. Le rappel automatique d'une invitation non ouverte n'est pas fait (569 : un rappel, d'un geste) : nommé.
- **D-1174-9 — La garde du client dans `dossier-service`** (module `acces`) : le `JwtStrategy` accepte aussi l'audience
  `espace-client` ; un jeton client (cette audience **ou** un rôle métier `CLIENT_*`) porte `client: { role, dossiers }`
  et doit avoir ses dossiers lisibles (sinon `401 JETON_CLIENT_INVALIDE`) ; la garde `DossierAccessGuard` refuse au client
  toute route qui n'est pas marquée `@OuvertAuClient()` (`403 ESPACE_CLIENT_HORS_PORTEE`), avant même son opt-in ;
  ouvertes : `GET /dossiers` et `GET /dossiers/{id}`. La portée du client : l'organisation du jeton, jamais le dossier du
  cabinet, et `_id ∈ dossiersClient` (sous `$and`, qu'un `_id` étalé après ne peut pas remplacer). Un invariant liste les
  routes ouvertes au client.
- **D-1174-10 — La double authentification** (FE-167, question 3, défaut « oui, extensible aux salariés ») : la règle
  du cabinet (`regleVise`, 1172) vise **toujours** un `CLIENT_DIRIGEANT`, et un `CLIENT_MEMBRE` sous la règle `TOUS`.
  Activation, enrôlement, codes de secours, réinitialisation par un associé : les routes de 1171 et 1172, sans changement.
- **D-1174-11 — E-mail ou SMS** (D-L8-6) : modèle système neuf `invitation-espace-client` dans `notification-service`
  (e-mail et SMS, fr et en ; variables `nom`, `cabinetNom`, `lien`, `dateLimite` ; porteur de secret ; appelant
  `auth-service` seul), envoyé par la file existante d'`auth-service`, au canal choisi (`EMAIL` par défaut ; `SMS` exige
  un téléphone E.164). L'adresse e-mail reste exigée (identifiant de connexion) ; elle est tenue pour vérifiée à
  l'activation comme pour toute invitation (le cabinet la donne et en répond) — Q-D-41.
- **D-1174-12 — Les listes des membres** (`GET /users`, la vue du second facteur de 1172) gardent les clients, rôle
  métier lisible : l'associé peut ainsi réinitialiser le second facteur d'un client (route de 1172). Les séparer à
  l'écran est l'affaire de A (FE-166, FE-167).
- **D-1174-13 — Docker (§1.5)** : un module neuf dans `auth-service` (`app.module.ts`), aucun module neuf dans
  `dossier-service` ni `notification-service`, aucune dépendance, aucun Dockerfile ; pile `grp-d` levée pour la preuve
  de bout en bout (auth, dossier, lecture croisée).

## Contrat annoncé avant le code

Voir « ⚠ Contrats » du journal de D (2026-12-01, STORY-1174) : rôles, routes `acces-client`, audience `espace-client`
et claim `dossiersClient`, garde du client dans `dossier-service`, refus `ROLE_CLIENT_PAR_INVITATION`, modèle
`invitation-espace-client`. Fichiers communs : « ⚠ Communs » (dépôts prêtés, D-L8-1).

## Complément du 24/12 : une invitation qui ne part pas se voit (demande de D)

Contrat : « ⚠ Contrats » du journal de B (2026-12-24). Code : `auth-service`, branche `MNV-invitation-sms-b`.

- **D-1174-14 — le canal est lu avant le geste**, pour l'e-mail comme pour le SMS. Pas prêt : `422 CANAL_PAS_PRET`, rien
  n'est écrit. Pas de réponse lisible : on laisse passer, l'échec sera marqué après.
- **D-1174-15 — la dernière remise vit sur l'accès**, écrite par l'exécutant de la file. Chaque envoi a une référence :
  seul l'envoi en cours peut changer l'état.
- **D-1174-16 — trois renvois partis au plus** (précise D-1174-8) : un envoi échoué rend sa place.
- **D-1174-17 — un renvoi peut passer du SMS à l'e-mail**, seule issue d'un cabinet sans passerelle.
- **D-1174-18 — la même règle pour toute invitation** (membre, opérateur, administrateur d'une organisation) : un seul
  mécanisme, la remise vit sur le compte invité et se tait dès qu'il est activé. Un opérateur gagne son renvoi, qui
  n'existait pas. La mise en service par le moteur n'est jamais refusée pour un canal ; elle laisse la trace.

## Livré

- **`notification-service`** (#97, `dev` `db5f1f5`) : modèle système `invitation-espace-client` — e-mail et SMS, fr et
  en ; `nom`, `cabinetNom`, `lien`, `dateLimite` ; porteur de secret ; appelant `auth-service` seul (le neuvième message
  de compte).
- **`auth-service`** (#57, `dev` `3e80e3b`) : module neuf `acces-client` (collection `acces_client`, index unique partiel
  `un_dirigeant_par_dossier`) et ses quatre routes `/organizations/me/acces-client` (associé) ; deux rôles métier du
  socle `CLIENT_DIRIGEANT`, `CLIENT_MEMBRE` (aucun droit, « en attente de module ») et leurs quatre refus
  `ROLE_CLIENT_PAR_INVITATION` ; jeton du client (audience `espace-client`, claim `dossiersClient`, relus à chaque
  émission) ; `auth-service` accepte l'audience ; règle de double authentification étendue (dirigeant toujours visé) ;
  file de notification : travail `send-invitation-espace-client`, canal porté par le message.
- **`dossier-service`** (#66, `dev` `bd23670`) : `JwtStrategy` (audience acceptée, client reconnu, `401
  JETON_CLIENT_INVALIDE`) ; garde du client dans `DossierAccessGuard` (`403 ESPACE_CLIENT_HORS_PORTEE`, code de garde
  publié) ; décorateur `@OuvertAuClient()` sur `GET /dossiers` et `GET /dossiers/{id}` ; portée du client
  (`$and` : `_id ∈ dossiersClient`, organisation du jeton, jamais le dossier du cabinet). **Trouvé en route** : la
  recherche du portefeuille (`filtreSelection`) **remplaçait** le `$and` de la portée ; elle s'y ajoute désormais (sans
  ce correctif, un client qui cherchait aurait lu tout le portefeuille de son cabinet — la mutation le prouve).

## Preuves

- **Node 24** (étage `verification`, archives `42d889f` et `fe8bcf2`) — `auth-service` : unitaires **110/110 suites,
  1 659 tests** ; e2e **19/21, 286/288** (les deux rouges connues sur `dev` : `health.e2e` exige une vraie pile,
  `auth-register.e2e`) ; `tsc` du build. `dossier-service` : unitaires **121/121, 1 973** (le binding Kafka et la garde
  du registre des pays verts dans l'image) ; e2e **12/12, 425** ; `tsc` du build.
- **Node 25** : `auth-service` `src/modules` 68/68 suites, 1 225 tests (specs neuves `acces-client.service.spec` — 22,
  dont deux invitations simultanées et la lecture croisée par organisation —, `acces-client.controller.spec`,
  `roles-client.spec` ; `auth.service.spec` +3, `token.service.spec` +1, `messages-de-compte.spec`,
  `notification.client.spec`) ; `dossier-service` : spec `espace-client` 18 tests, e2e `espace-client` **17 tests**
  (lecture croisée : deux dossiers du cabinet, le dossier du cabinet, un dossier d'un autre cabinet ; recherche ;
  identifiant forgé dans le jeton ; routes fermées ; jetons illisibles), e2e 12/12 suites 425 ; `notification-service`
  `src/modules/modeles` + `src/domain` 94/94 suites, 2 317 tests ; lint des fichiers touchés, `tsc`.
- **Mutations 30/30** rouges sur leur assertion (auth 21, dossier 7, notification 2 ; cinq réécrites pour compiler :
  « Pièges »), dont la lecture croisée (organisation de l'accès, portée du client, recherche qui écrasait la portée,
  garde, audience).
- **Pile `grp-d`** (§1.5 : module Nest neuf) : `auth-service` et `dossier-service` **healthy** (images runtime des archives) ; preuve HTTP sur MongoDB réel **44/44** — invitation du dirigeant (201, 7 jours, empreinte seule en base, aucun jeton dans l'accès), refus (collaborateur 403, second dirigeant 409, adresse connue 409 générique, SMS sans téléphone 400), **deux invitations simultanées : une seule passe**, activation avec enrôlement exigé puis jetons, **jeton : audience `espace-client` seule, `dossiersClient` [D1], aucun droit**, témoin (une vérification d'audience `document-service` refuse le jeton, celle de `dossier-service` l'accepte), routes « moi » ouvertes et routes de l'associé 403, **lecture croisée dans `dossier-service`** (`GET /dossiers` : D1 seul ; recherche sans fuite ; D2, le dossier du cabinet et l'autre cabinet en 404 ; `PATCH` et `completude` 403 `ESPACE_CLIENT_HORS_PORTEE`, rien d'écrit), salarié par SMS (jetons sans enrôlement, D1 seul, second facteur disponible), renvois 1-2-3 puis 409 et ancien lien mort, **lecture croisée côté auth** (B ne lit ni ne touche les accès de A : 404), trois refus `ROLE_CLIENT_PAR_INVITATION`, retrait (sessions fermées, appartenance suspendue, rafraîchissement et connexion refusés, place de dirigeant libérée), index ; **0 secret sur 14** dans les journaux des deux conteneurs.
- Verrou Docker : Node 24 tenu 06:32 → 06:43 (attendu depuis 06:10, C), pile tenue 06:58 → 07:02 (attendu, B) ; rendu les deux fois, B et C prévenus ; aucun conteneur `grp-d`.

## Ce qui reste (nommé)

- **Le rappel automatique** d'une invitation non ouverte (569 : un rappel d'un geste ; ici le renvoi, trois au plus) :
  avec les relances de 1177 si le PO le veut.
- **Un deuxième dossier pour la même personne** (dirigeant de deux entreprises clientes du même cabinet) et
  **réinviter un client retiré** (son compte supprimé garde son adresse : `409` générique) — plus tard.
- **Le lien de l'invitation** pointe vers `…/auth/accept-invitation` (`APP_PUBLIC_URL`), comme celui d'un membre ;
  l'adresse de l'application de la PME est l'affaire de 1179 (BFF) et de A.
- **Les listes des membres** (`GET /users`, vue du second facteur, `org-members` de `dossier-service` qui propose les
  responsables) contiennent les clients, rôle métier lisible : à séparer à l'écran (A) ; un refus serveur de nommer un
  client responsable d'un dossier viendra si le besoin se montre.
- **Les destinataires « tous les membres »** des notifications d'une organisation : à vérifier à 1177 (un client n'a
  aucun droit, les messages ciblés par droit ne l'atteignent pas).
- **Ouvrir l'audience** `espace-client`, route par route, à `document-service` (1175, 1176, 1178), à
  `notification-service` (1177), au BFF (1179) — patron de `dossier-service` (`espace-client.ts`, garde, invariant).

## Questions au PO

- **Q-D-41** — Une invitation par SMS : l'adresse e-mail donnée par le cabinet est tenue pour vérifiée à l'activation
  (le lien prouve le téléphone, pas l'adresse). Choix retenu par défaut : oui (le cabinet connaît son client et en
  répond) ; sinon, un e-mail de vérification partirait à l'activation d'un compte invité par SMS.

## Suivante

STORY-1175 (la PME téléverse ses factures elle-même ; `document-service` : ouvrir l'audience `espace-client` à la route
de dépôt).

# STORY-917 : Les recettes croisées sur le point de décision unique ; la console installe par le moteur

Status: done

**Complexité :** moyenne (cinq recettes réordonnées ou réécrites, six routes relayées)

**Épic :** EPIC-144, part de A (D-L2-2) — fusion conjointe avec B-945 (catalogue #55, fusionnée le 2026-11-16)
**Dépôts :** `prospera-recette`, `prospera-admin-panel-service`
**Plage :** groupe A, n° 13 du lot 2 (`coordination/PLAN-4-SESSIONS-LOT-2-2026-11-16.md` §2).
Fiche écrite pendant le codage (écart à la règle : la demande de B rendait les recettes rouges sur `dev`).

---

## Pourquoi

STORY-945 retire les quatre chemins d'octroi hors du moteur : l'échéance soldée n'ouvre plus rien (le module est
« acquis, à installer » à l'offre), le vertical et la propagation des packages n'ouvrent plus rien, et le `PUT` de la
console passe par un plan `CONSOLE_PUT` joué par le point de décision unique. Les recettes croisées sont rouges sur
`dev` depuis sa fusion (demande de B, journal de B ; `stories/STORY-945.md`, § Fusion).

## Ce que la story livre

1. **Recettes** (`prospera-recette`) :
   - `balance` avant `bilan` (dépendance dure, C1) : `atelier-balance`, `zone-franche`, `referentiel-par-dossier` ;
     `reseau` avant `microfinance` ;
   - `abonnement` (631, 280, 728) : après le paiement, chaque module du contrat est **acquis** à l'offre
     (`GET /api/v1/offres/{org}` : source `abonnement:<id>`, échéance couverte, palier), **aucun droit** n'existe ; le
     moteur l'installe (le `PUT` de la console, dépendances d'abord) et le droit naît `moteur:<plan>` avec le terme,
     l'échéance, le palier et les référentiels payés ;
   - 727 : un package modifié et le vertical d'une organisation **n'ouvrent plus rien** (FR-4) — prouvé par l'absence.
2. **BFF de la console** : l'offre et les plans d'installation relayés —
   `GET/PUT /admin/orgs/{orgId}/offre`, `POST/GET /admin/orgs/{orgId}/installations`,
   `GET …/installations/{planId}`, `POST …/installations/{planId}/reprendre`. Les refus du point de décision traversent
   **projetés** : liste fermée de codes, refus module par module, modules cités, `planId` — jamais le corps amont brut.
   `PUT /admin/orgs/{orgId}/entitlements/{moduleCode}` est **déprécié**.

## Décisions

- **D-917-1 — Le BFF expose le chemin du moteur, il ne réimplémente pas le `PUT`.** Le `PUT` du catalogue passe déjà
  par un plan (STORY-945) ; refaire dans le BFF « offre, plan, attente, relecture du droit » doublerait l'orchestration
  et perdrait la configuration (palier). L'ancienne route reste un relais, dépréciée, tant que la console n'a pas migré
  (D-L2-2) ; la migration des écrans est le lot de D (EPIC-144, écrans `AP-`).
- **D-917-2 — Un plan se lit par son organisation.** `GET …/installations/{planId}` et « reprendre » vérifient que le
  plan appartient à l'organisation de l'URL : sinon `404`, et rien n'est repris.
- **D-917-3 — Les recettes installent par le `PUT` de la console** (chemin servi par le moteur), avec les référentiels
  de l'acquis : c'est le geste de l'opérateur aujourd'hui.

## Critères d'acceptation

- **AC-1** : recettes `pile`, `zone-franche`, `atelier-balance`, `referentiel-par-dossier`, `abonnement` (631, 632,
  649, 650/651, 727, 728) **vertes depuis `dev`**, sur des images reconstruites.
- **AC-2** : un refus `MODULE_DEPENDANCE_MANQUANTE` traverse le BFF avec son code et ses `refus` ; un code hors liste
  ne traverse pas ; un plan d'une autre organisation rend `404`.

## Definition of Done

- [x] BFF : unitaires, lint, `tsc` verts (Node 24, étage `verification`).
- [x] Recettes vertes depuis `dev` (catalogue de 945).
- [x] PR code et docs fusionnées ; demande de B close dans son journal.

## Livraison (2026-11-16)

🏁 **DONE** — prospera-recette #22 (dev `97cf8d7`), admin-panel #35 (dev `f27d10a`). Recettes réordonnées sur les
dépendances du catalogue (balance → bilan → declarations ; reseau → microfinance) ; `abonnement` installe par le moteur
(acquis à l'offre, puis installation). BFF : 527 unitaires sous Node 24 ; six routes d'installation relayées, codes du
moteur en liste blanche. Recettes depuis `dev` vertes (87/87, `abonnement` 15/15 rejouée seule après une pile
recréée). La demande de B (945) est close.

## Correctif du 2026-11-25 — le CORS du BFF annonce `Idempotency-Key` (groupe B, lot 7, ordre « c′ »)

**Demande :** A, AP-55 (journal de A, « → B (25/11, AP-55) : autoriser `Idempotency-Key` dans le CORS du BFF
`admin-panel` », et « Pièges », AP-55 (1)) ; placée par la session de groupe en ordre « c′ » du lot 7 de B, avant c
(D-L7B-7). **Aucun identifiant neuf.** **Dépôt :** `prospera-admin-panel-service` (le BFF), branche `MNV-917-cors`,
commits `MNV-917(admin-panel): …` · **Exécutée par :** groupe B.

**Pourquoi :** cette story a ouvert le relais de `Idempotency-Key` (`POST /admin/orgs/{orgId}/installations`,
`@Headers('idempotency-key')`, relayé au catalogue) sans l'ajouter aux en-têtes annoncés par le CORS du BFF
(`allowedHeaders: Authorization, Content-Type, If-Match`). La console appelle le BFF en cross-origin (`:3110` ⇒
`:3010`) : le préflight d'un `fetch` qui porte l'en-tête est refusé, et le navigateur rend « échec réseau », sans code
et sans une ligne au journal du BFF. Un `curl` ne le voit pas (il n'y a pas de préflight hors d'un navigateur) ; le gate
réel d'AP-55 l'a trouvé, et la console a dû retirer l'en-tête (`installation-client.ts`). C'est le piège d'AP-26
(`If-Match`), une deuxième fois dans ce BFF.

### Où en est-on

- [x] Rituel : plan du lot 7, journaux de A, B, C, D (la demande de A du 25/11 à B, placée en « c′ ») ; le BFF était en
  HEAD détachée sur `origin/dev` (**`911c450`**), propre, sans worktree vivant ; branche `MNV-917-cors` partie
  d'`origin/dev`. Verrou Docker tenu par C (STORY-1020) : non pris.
- [x] Code relu avant d'écrire : `git log -S"idempotency-key"` ne désigne que `f27d10a` (MNV-917) ; inventaire des
  en-têtes lus et émis par le BFF (D-917-6).
- [x] Code, preuves sous Node 25 (unitaires, e2e, lint, `tsc`, build, mutations, BFF construit démarré).
- [x] « ⚠ Contrats » du journal de B annoncé avant la fusion du code (cette PR de docs ; PR de code #44).
- [x] PR de code fusionnée en rebase : `prospera-admin-panel-service` **#44** (`dev` **`0dfcf43`**) ; arbre fusionné
  identique au commit testé (`42db444`). Annonce : stories #901 (`main` `000dddf`).
- [x] PR de docs finale (fiche, tracker, journal de B). Verrou Docker non pris.

### Décisions retenues par défaut (contestables)

- **D-917-4 — Le correctif se rattache à STORY-917, pas à STORY-1080.** C'est 917 qui a ouvert le relais de l'en-tête
  (`f27d10a` : `@Headers('idempotency-key')` au contrôleur, `lancerInstallation(…, cleIdempotence)` au client du
  catalogue) ; STORY-1080 n'a ajouté qu'une lecture sans en-tête neuf (`GET …/etat-publie`). Même geste qu'AP-26 pour
  `If-Match` : l'en-tête se corrige chez la story qui l'a fait lire.
- **D-917-5 — La configuration CORS vit dans `configurerCors` (`src/common/utils/cors.util.ts`), que `main.ts` et les e2e
  appellent tous les deux, et un garde lit les sources.** L'e2e de STORY-173 recopiait la configuration de `main.ts`
  (« volontairement non factorisé », patron STORY-109 commun aux autres services) : une recopie peut s'écarter de ce qui
  tourne sans que le test rougisse. Le patron de `configurerProxysDeConfiance` (STORY-133) est le bon : une fonction,
  un appel dans `main.ts`, le même dans le test. Le garde (`cors.util.spec.ts`) relève tout `@Headers(nom)` d'un
  contrôleur et tout `headers[nom]` d'un middleware : il rougit dès qu'un en-tête lu n'est pas annoncé. C'est ce qui
  aurait arrêté 917. Les autres services gardent leur patron : rien n'y change.
- **D-917-6 — Inventaire : deux en-têtes de requête et un en-tête de réponse de plus, rien d'autre.** Lus par le BFF
  au 25/11 : `authorization` (56 lectures `@Headers`), `if-match` (3, KYC), `idempotency-key` (1, installation), `x-request-id`
  (`ClsModule` et `nestjs-pino`, la corrélation des journaux). **`X-Request-Id` entre dans la liste** : le BFF le lit et
  le garde dans ses journaux, la console peut vouloir nommer ses appels, et l'annoncer ne donne rien de plus qu'à un
  appel serveur. Il n'est pas relayé aux amont, et rien ne change à ce sujet. Émis : les relais ne recopient **aucun**
  en-tête d'un amont (`res.status` seulement, jamais `res.set`) ; le garde de débit du BFF (`@nestjs/throttler` 6.5,
  `setHeaders` vrai par défaut) pose `X-RateLimit-Limit`, `-Remaining` et `-Reset` sur chaque réponse, et `Retry-After`
  sur son `429`. **`Retry-After` est exposé** : c'est le seul moyen pour la console de dire « réessayez dans N s » au
  lieu de deviner. **Les `X-RateLimit-*` ne le sont pas** : aucun lecteur, et un compteur par adresse IP, derrière des
  proxys, n'a pas de sens pour l'opérateur. `ETag` est servi dans le corps (`etag`, STORY-182), pas en en-tête : rien à
  exposer.
- **D-917-7 — Sans Docker.** Aucun module Nest, aucune dépendance, aucun Dockerfile ne change. `main.ts` change, et le
  test e2e ne le voit pas : la preuve est le BFF construit (`dist/main.js`), démarré localement contre un JWKS et un
  faux catalogue, avec un préflight puis un `POST` d'installation qui porte l'en-tête, et une contre-épreuve sur
  `origin/dev`. Verrou non pris (tenu par C).
- **D-917-8 — Ce qui reste à A.** La console décide si elle remet `Idempotency-Key` sur le lancement d'une installation
  (le catalogue déduplique la demande sans lui, journal de A) ; une clé par geste de l'opérateur, rejouée telle quelle
  en cas de doute réseau, rend le même plan (`200`). Le `PUT` d'octroi unitaire reste côté console jusqu'au n° 11 de B
  (journal de A) : ce correctif n'y touche pas.

### Ce qui a été livré (correctif)

- **`prospera-admin-panel-service`** (#44, `dev` `0dfcf43`) :
  - `src/common/utils/cors.util.ts` (neuf) : `configurerCors(app, origines)` ; `EN_TETES_DE_REQUETE_AUTORISES`
    (`Authorization`, `Content-Type`, `If-Match`, **`Idempotency-Key`**, **`X-Request-Id`**),
    `EN_TETES_DE_REPONSE_EXPOSES` (**`Retry-After`**), `METHODES_AUTORISEES` (inchangées) ; liste d'origines vide ⇒
    `enableCors` n'est pas appelé (inchangé) ;
  - `src/main.ts` : l'appel `enableCors` en ligne devient `configurerCors(app, corsConfig.allowedOrigins)` ;
  - `src/common/utils/cors.util.spec.ts` (neuf) : le garde des sources (D-917-5) et les deux listes écrites en clair ;
  - `test/cors.e2e-spec.ts` : monte `configurerCors` (plus de recopie) ; préflight `OPTIONS
    /api/v1/admin/orgs/org-1/installations` avec `Access-Control-Request-Headers:
    authorization,content-type,idempotency-key` ⇒ `204`, origine exacte, les trois en-têtes annoncés ; préflight
    `x-request-id` ; vrai `429` du garde de débit réel (`IpThrottlerGuard`, limite 1) ⇒ `Retry-After` en chiffres et
    `Access-Control-Expose-Headers: Retry-After` ; la liste attendue de STORY-173 gagne les deux en-têtes.

### Preuves (correctif)

| Où | Quoi | Résultat |
|---|---|---|
| BFF, Node 25, par chemin | `cors.util.spec.ts`, `cors.e2e-spec.ts` | **4/4** et **11/11** |
| BFF, Node 25 | suite unitaire complète | **50/50 suites, 722/722** |
| BFF, Node 25 | e2e complets | **17/17 suites, 298/298** |
| BFF | lint des fichiers touchés (`endOfLine: auto`) ; `tsc --noEmit` ; `nest build` | 0 ; 0 ; OK |
| BFF, mutations | sans `Idempotency-Key` ; sans `X-Request-Id` ; sans `exposedHeaders` ; lecteur `@Headers` aveugle | **4/4 tuées** sur l'assertion (2+2, 2+2, 0+1, 1+0 tests rouges, unitaires + e2e) |
| BFF construit (`dist/main.js`), sans Docker | démarré avec `CORS_ALLOWED_ORIGINS=http://localhost:3110`, un JWKS et un faux catalogue locaux : préflight du lancement d'une installation, puis `POST /api/v1/admin/orgs/org-1/installations` avec `Origin`, bearer `PLATFORM_ADMIN`, `Idempotency-Key: cle-ap55-1` | **7/7** : préflight `204`, origine exacte, `Authorization,Content-Type,If-Match,Idempotency-Key,X-Request-Id` ; `POST` relayé `201`, origine sur la réponse ; le catalogue reçoit `idempotency-key: cle-ap55-1` et `organisationId: org-1` |
| BFF construit, garde de débit | `THROTTLE_LIMIT=2`, trois `GET /health` avec `Origin` | `200`, puis `429` avec `Retry-After: 60` et `Access-Control-Expose-Headers: Retry-After` |
| Contre-épreuve sur `origin/dev` (`911c450`) | code mis de côté (`git stash -u`), rebuild, même préflight | `Access-Control-Allow-Headers: Authorization,Content-Type,If-Match`, aucun `Expose-Headers` : le navigateur refuse l'appel |

Sans Docker (D-917-7) : aucun module Nest, aucune dépendance, aucun Dockerfile ne change. **Non prouvé ici** : le
geste depuis la console elle-même. C'est le gate réel d'AP-55, à rejouer par A avec l'en-tête remis (D-917-8).

## Suite du lot 8 (2026-12-01) — la double authentification de 1171 dans la pile de recette ; aucun BFF de B ne l'ouvre (groupe B, ordre « e »)

**Demandes :** A (journal de A, « → B (30/11, bloc FE-166 → FE-172) » : « BFF : reporter le `User-Agent` sur les routes
du second code et de l'activation » ; FE-166, écart 3) ; D (journal de D, « → B (2026-12-01, STORY-1171) : la double
authentification aux BFF et à la recette »). Triées par la session de groupe en D-L8B-3 point 6, lettrées « e ».
**Aucun identifiant neuf** (D-L8B-1). **Dépôt :** `prospera-recette` (branche `MNV-917-second-facteur`, commits
`MNV-917(recette): …`). **Exécutée par :** groupe B. Ce que D a livré : `auth-service` #55 (`dev` `bcd9a68`).

### Où en est-on

- [x] Rituel : aucune PR ni branche de D dans `prospera-recette` ni dans le BFF ; checkouts propres en HEAD détachée
  (`prospera-recette` `7999caf`, BFF `6ef27c6`). Demande neuve à B : seulement « → B (01/12, STORY-1168) » de C
  (`zone-franche-togo@1.1` au catalogue), notée en ordre « d » par la session de groupe.
- [x] Code relu avant d'écrire (D-917-9) ; fiche et annonce avant la fusion du code (cette PR de docs).
- [x] Code, preuves sous Node 25 ; annonce avant la fusion : stories **#1122** (`main` `148e946`).
- [x] PR de code fusionnée en rebase : `prospera-recette` **#39** (`dev` **`3dd6b39`**, `headRefOid` `ff739e7`, arbres
  identiques). Appel réel sur pile `grp-b` neuve, verrou rendu.
- [x] PR de docs finale (fiche, tracker, journal de B) ; D prévenu à la fusion.

### Décisions retenues par défaut (contestables)

- **D-917-9 — Le BFF de B n'a rien à relayer : aucune route qui ouvre une session ne passe par lui.** Relevé le 01/12
  sur `origin/dev` : `prospera-admin-panel-service` (`6ef27c6`) n'a **aucune** route `/auth/*` ni `/users/me/*`, et ne
  pose ni ne lit de cookie de session ; il vérifie seulement le jeton (`JwtStrategy`). Les deux connexions passent par
  les **Route Handlers Next** des fronts de A, qui appellent l'IdP en direct : la console,
  `frontend-admin-panel/src/app/api/auth/login/route.ts` (`25dc9cb`, il n'envoie **pas** le `User-Agent`) ; le cabinet,
  `prospera-frontend-expert-comptable/src/app/api/auth/login/route.ts` et `src/lib/auth/bff.ts` (`bbf30f8`,
  `idpHeaders` reporte le `User-Agent` depuis FE-021). C'est le « BFF de l'app cabinet » que FE-166 cite lui-même. Les
  routes du profil (`/users/me/second-facteur/*`) s'appellent avec le jeton du membre, comme `/users/me/sessions`.
  Ajouter au BFF de B un relais du login que personne n'appelle ouvrirait une porte publique de plus sans lecteur :
  **non fait**. Le porteur de l'écart 3 de FE-166 est donc **A** (« → A », journal de B). Le dossier
  `src/espace-client/` du BFF (l'API mobile, 1179) est à D : s'il ouvre une session, il fait le report lui-même.
- **D-917-10 — Ce que les deux BFF Next doivent faire (écrit à A).** Au login, lire `secondFacteurRequis` (1171) et
  `enrolementRequis` (1172, D-1172-4) **avant** de chercher les jetons : dans ces cas le corps n'a **aucun** jeton,
  rien ne se pose en cookie, le défi part au navigateur. Aujourd'hui, les deux routes lisent `refreshToken` sans
  regarder : un membre qui active son second facteur ne peut plus se connecter (cookie posé à vide, `accessToken`
  absent). Trois routes neuves ouvrent une session et reportent le `User-Agent` comme `login` : `POST
  /auth/login/second-facteur` (1171), `POST /auth/login/enrolement/confirmation` (1172) ; `POST
  /auth/login/enrolement` (1172) la prépare et le reporte aussi. L'adresse n'est reportée par aucun des deux BFF (FE-072).
- **D-917-11 — La clé du second facteur est tirée hors du dépôt, pas écrite dans le profil** (D-1126-2 : « ⛔ jamais une
  clé dans le dépôt », comme la clé de la GED et la clé de signature commune). Le paquet de recette tire
  `SECOND_FACTEUR_CLE` **une fois** dans `.recette/` (non versionné), la relit d'une pile à l'autre (la valeur est donc
  fixe sur le poste) et la passe à chaque `docker compose` ; vide (compose lancé à la main), le second facteur rend
  `503` : il ferme, il n'ouvre pas. Une clé mal formée est refusée par le paquet avant le compose (auth refuserait de
  démarrer, D-1171-3).
- **D-917-12 — Une clé par espace.** `auth-service` (réel) et `auth-essai` reçoivent chacun la leur
  (`RECETTE_SECOND_FACTEUR_CLE`, `…_ESSAI`) : une graine enrôlée dans un espace ne se déchiffre pas dans l'autre, comme
  le jeton du moteur a sa valeur d'essai.

### Ce qui a été livré (suite du lot 8)

- **`prospera-recette`** (#39, `dev` `3dd6b39`) :
  - `docker-compose.recette.yml` : `SECOND_FACTEUR_CLE: ${RECETTE_SECOND_FACTEUR_CLE:-}` sur `auth-service`,
    `${RECETTE_SECOND_FACTEUR_CLE_ESSAI:-}` sur `auth-essai` ;
  - `paquets/recette-croisee/src/second-facteur.ts` (neuf) : `clesDuSecondFacteur` (l'environnement prime ; sinon le
    fichier de `.recette/`, tiré et écrit la première fois ; forme refusée avant le compose), `estUneCleDuSecondFacteur`
    (la règle de `lireCleMaitresse` d'auth) ; `compose.ts` : `environnementDeLaPile` les ajoute à chaque `docker compose` ;
  - gardes : `profil-de-recette.spec.ts` (deux déclarations, interpolées, aucune clé de 32 octets écrite, liste des
    variables d'auth), `second-facteur.spec.ts` (neuf, 9 tests), `archives.spec.ts` (l'environnement de la pile).
- **BFF `admin-panel`** : rien (D-917-9). **→ A** : D-917-10 (journal de B, « Demandes »).

### Preuves (suite du lot 8)

| Où | Quoi | Résultat |
|---|---|---|
| Paquet de recette, Node 25 | suite complète (`npx jest`) | **20/20 suites, 205/205** |
| Paquet de recette | `npm run verifier` (`tsc --noEmit`, prettier) | vert |
| Mutations | clé retirée d'`auth-essai` ; clé écrite dans le profil ; forme toujours bonne ; l'essai lit la variable du réel ; la pile sans les clés ; l'environnement ignoré | **6/6 tuées** sur assertion (1, 1, 3, 4, 1, 3 tests rouges) |
| Compose racine + profil (`docker compose … config`) | les clés tirées par le paquet de la branche | `auth-service` et `auth-essai` reçoivent chacun la sienne (32 octets, distinctes) |
| Pile `grp-b` neuve : `auth-service` de l'archive d'`origin/dev` `bcd9a68` (checkout de D non touché), clé du paquet ; un second IdP sans clé | inscription, login sans second facteur (jetons, rien de neuf), enrôlement 201, confirmation (10 codes), login ⇒ `{ secondFacteurRequis, defi, expireDans: 300, methodes: [TOTP, CODE_DE_SECOURS] }` **sans jeton**, code faux 401 `CODE_INVALIDE` (`essaisRestants: 4`), code de secours 200 (`codesDeSecoursRestants: 9`), TOTP 200, défi rejoué 401 `DEFI_INVALIDE` ; **la session porte l'agent utilisateur de la seconde étape** (le login du défi n'en ouvre aucune) ; sans clé : enrôlement 503 `SECOND_FACTEUR_NON_CONFIGURE` | **15/15** ; journal : 3 erreurs attendues (MinIO absent de la pile ×2, le 503 voulu) |

Verrou Docker pris de 04:15 à 04:18, rendu ; aucun conteneur `grp-b` ; C et D prévenus. **Non prouvé ici** : les
relais des fronts de A (D-917-10), à leur gate réel.

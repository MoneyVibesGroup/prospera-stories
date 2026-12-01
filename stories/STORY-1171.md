# STORY-1171 : la double authentification — s'inscrire, se connecter, codes de secours

Status: done — livré le 2026-12-01 (prospera-auth-service #55, `dev` `bcd9a68`) ; fiche et contrat annoncés avant le
code (prospera-stories #1108, `main` `dfcbcaa`) — lot 8 de D, n° 1

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 1 (« Fini quand : une application d'authentification
(TOTP, RFC 6238) s'enrôle par QR code ; dix codes de secours à usage unique, stockés par empreinte ; la connexion exige
le second facteur quand il est actif ; essais limités puis blocage temporaire ; aucun secret dans les logs ni les
faits ») et §4.2, **D-L8-6** (TOTP et codes de secours ; pas de SMS pour se connecter). **Épic :** EPIC-277 (CH-P6) ·
**Points :** 8 · **Plage :** groupe D, 1171 (réservée au tracker, `STORY-1171 → STORY-1189`).
**Dépôt :** `auth-service` (`prospera-auth-service`), **prêté par B** depuis le 01/12 à `origin/dev` **`c6b8e2b`**
(plan §1.3) ; D y travaille dans le worktree `_wt-d-auth`, jamais dans le checkout de B. `origin/dev` au départ de la
story : **`3d382dd`** (la demande 1147 de B, servie juste avant, #54).
**Sources :** plan de février §8 (CH-P6 : « la double authentification (rien dans `auth-service`) ») ; maquette validée
de A **`frontend-stories/FE-166.md`** (validée le 30/11, bloc FE-166 → 172) : « Ce qui est attendu » 1 et 2, AC-2, AC-3,
« Routes (contrat à confirmer) », écarts 2, 4, 5, 7 ; `FE-168.md` (le dirigeant de la PME réutilise ce parcours : 1174) ;
journal de A, « → D (30/11, bloc FE-166 → FE-172) », point (1) ; code relu sur `origin/dev` d'`auth-service` `3d382dd`.
**Rituel (01/12) :** demande de B (STORY-1147) servie en tête (#54, `dev` `3d382dd`, B prévenu) ; aucune autre demande
neuve à D chez A, B, C ; prêt constaté (journal de B, « Passations » : `c6b8e2b`, aucune PR ouverte, checkout propre).

## Ce qui existait déjà

`POST /auth/login` (public, 5 essais par minute et par IP) rend **directement** le couple de jetons et ouvre la session
(STORY-126 : l'origine est captée côté serveur, `extractClientOrigin`). Aucun état intermédiaire, aucun module de second
facteur, aucune bibliothèque TOTP dans `auth-service`. Les jetons de service (`IdentitesDeServiceModule`, route
interne) et la connexion « en tant que » d'un compte du jeu d'essai (`ComptesDuJeuModule`) n'empruntent pas
`/auth/login`.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve |
|---|---|---|
| AC-1 | Un membre connecté s'enrôle : `POST /users/me/second-facteur/enrolement` rend la clé (base32) et l'URI `otpauth://totp/…` (SHA-1, 6 chiffres, 30 s) que l'écran montre en QR code ; `…/enrolement/confirmation` `{ code }` l'active sur un code juste de l'application et rend **dix codes de secours, une seule fois** ; un code faux n'active rien | specs ; e2e ; pile `grp-d` |
| AC-2 | Le TOTP est celui de la **RFC 6238** (vecteurs de l'annexe B rejoués) ; tolérance **d'un pas** de part et d'autre ; un code **déjà utilisé** (même pas ou pas antérieur au dernier accepté) est refusé (rejeu), y compris sous deux requêtes simultanées | specs ; pile `grp-d` |
| AC-3 | Dix codes de secours distincts `XXXX-XXXX`, **rangés par empreinte** (jamais en clair), à **usage unique** (le second emploi est refusé, même en concurrence) ; refaits avec le code courant (les anciens meurent) | specs ; pile `grp-d` |
| AC-4 | Quand le second facteur est actif, `POST /auth/login` (mot de passe juste) ne rend **aucun jeton** mais un **défi** (usage unique, 5 min) ; `POST /auth/login/second-facteur` `{ defi, code }` ou `{ defi, codeSecours }` rend le couple de jetons et **ouvre la session** (origine captée comme au login) ; sans second facteur actif, le login ne change pas | specs ; e2e ; pile `grp-d` |
| AC-5 | **Cinq** codes faux pour un compte le **bloquent quinze minutes** (`429 SECOND_FACTEUR_BLOQUE`, `debloqueLe`), au login comme aux routes du profil ; un code juste remet le compteur à zéro | specs ; pile `grp-d` |
| AC-6 | **Aucun secret** (graine, code, code de secours, défi) dans les logs, la piste ni une réponse hors de l'enrôlement (la clé) et de sa confirmation (les codes) ; la graine est **chiffrée au repos** (AES-256-GCM) | specs (logs capturés, documents relus) ; pile `grp-d` (base relue) |
| AC-7 | Les **jetons de service** ne sont pas concernés : la route interne les émet comme avant | specs ; e2e |

## Décisions retenues par défaut (contestables)

- **D-1171-1 — TOTP écrit dans le service, sans bibliothèque** : HOTP (RFC 4226) et TOTP (RFC 6238) sur `node:crypto`
  (HMAC-SHA-1, pas de 30 s, 6 chiffres), base32 de la RFC 4648 sans remplissage ; graine de 20 octets (160 bits,
  RFC 4226 §4). Aucune dépendance neuve, `package.json` inchangé. Les vecteurs de l'annexe B de la RFC 6238 (SHA-1) sont
  rejoués par les tests. Le QR code est dessiné par l'écran depuis l'URI : le service ne rend aucune image.
- **D-1171-2 — Tolérance d'un pas, rejeu refusé** : un code vaut pour le pas courant, le précédent et le suivant ; le
  dernier pas accepté est gardé (`dernierPas`) et seul un pas **strictement postérieur** est accepté, par une mise à jour
  conditionnelle de MongoDB (deux requêtes simultanées avec le même code : une seule passe). Un code qui tombe dans les dix
  pas précédant la fenêtre (5 min) est refusé `CODE_EXPIRE` (la maquette distingue « ce code a expiré ») ; tout autre,
  `CODE_INVALIDE` ; un pas déjà employé, `CODE_DEJA_UTILISE`. Les trois comptent comme un essai raté.
- **D-1171-3 — La graine chiffrée au repos** : AES-256-GCM, IV de 12 octets par chiffrement, donnée associée liée au
  membre (une graine copiée sur un autre compte ne se déchiffre pas). La clé vient de **`SECOND_FACTEUR_CLE`** (32 octets
  en base64), dont on dérive par HKDF-SHA-256 une clé de chiffrement et une clé d'empreinte (D-1171-4). Variable absente :
  le service démarre, toute route du second facteur rend `503 SECOND_FACTEUR_NON_CONFIGURE` (et un compte dont le second
  facteur est actif ne passe pas la seconde étape : on ferme, on n'ouvre pas) ; variable mal formée : le service refuse
  de démarrer (patron du coffre de STORY-560).
- **D-1171-4 — Les codes de secours** : dix codes de huit caractères tirés uniformément de l'alphabet de Crockford
  (`0-9A-Z` sans `I L O U`, 40 bits chacun), montrés `XXXX-XXXX` ; la saisie ignore la casse, les espaces et les tirets
  (et lit `O` pour `0`, `I`/`L` pour `1`). **Empreinte HMAC-SHA-256** sous la clé dérivée, liée au membre : un SHA-256 nu
  de 40 bits se retrouverait en quelques heures depuis une copie de la base. Le premier emploi marque le code
  (`utiliseLe`) par une mise à jour conditionnelle (usage unique sous la concurrence). « Refaire mes codes » exige un
  code de l'application et remplace les dix.
- **D-1171-5 — La connexion en deux étapes** : `POST /auth/login` garde son statut (200) et son corps pour qui n'a pas de
  second facteur actif ; pour les autres, après un mot de passe juste et les contrôles de suspension, il rend
  `{ secondFacteurRequis: true, defi, expireDans: 300, methodes: ['TOTP', 'CODE_DE_SECOURS'] }` et **aucune session ne
  s'ouvre**. Le défi est un jeton aléatoire de 32 octets, gardé par empreinte SHA-256 (`defis_second_facteur`, effacé par
  index TTL), à usage unique (consommé au succès seulement), cinq minutes. `POST /auth/login/second-facteur` (public, 10
  par minute et par IP) revérifie la suspension, puis ouvre la session par la même émission que le login
  (`issueSession`, origine captée côté serveur) ; un code de secours accepté rend aussi `codesDeSecoursRestants`. Un
  défi inconnu, expiré ou déjà employé : `401 DEFI_INVALIDE` (« reconnectez-vous »).
- **D-1171-6 — La limite d'essais est par compte** (écart 5 de FE-166 : « le blocage est par compte, pas par appareil ») :
  **cinq** codes faux, comptés ensemble au login et aux routes du profil, **bloquent quinze minutes** (valeurs de la
  maquette, retenues). Le cinquième rend déjà `429 SECOND_FACTEUR_BLOQUE` (`debloqueLe`) ; pendant le blocage, le login
  au mot de passe juste rend ce même 429, et aucun code n'est vérifié (le blocage ne se prolonge pas). Un code juste remet
  le compteur à zéro. Le refus porte `essaisRestants`. La limite par IP de la route s'ajoute.
- **D-1171-7 — Les refus, nommés** : à la seconde étape du login, `401` avec `code` (`DEFI_INVALIDE`, `CODE_INVALIDE`,
  `CODE_EXPIRE`, `CODE_DEJA_UTILISE`, `CODE_DE_SECOURS_INVALIDE`, `CODE_DE_SECOURS_DEJA_UTILISE`) ; aux routes du profil
  (membre déjà connecté), les mêmes codes en **`422`** — un 401 y ferait croire à l'écran que sa session est perdue.
  `400 UN_SEUL_CODE` si ni ou les deux de `code` / `codeSecours`. Le filtre d'erreurs relaie deux détails de plus,
  `essaisRestants` et `debloqueLe` (liste blanche `DETAILS_RELAYES`). Les messages ne citent jamais un code.
- **D-1171-8 — Les routes du profil** (membre connecté, e-mail vérifié, 10 par minute) : `GET /users/me/second-facteur`
  (`etat` `INACTIF` | `EN_ATTENTE` | `ACTIF`, `activeLe`, `codesDeSecoursRestants`, `bloqueJusquA` ; aucun secret) ;
  `POST …/enrolement` (201 : `cle`, `uriOtpauth`, `expireLe` à 15 min ; refaire un enrôlement en attente le remplace ;
  `409 SECOND_FACTEUR_DEJA_ACTIF`) ; `POST …/enrolement/confirmation` `{ code }` (200 : `etat`, `activeLe`,
  `codesDeSecours` ; `409 ENROLEMENT_INTROUVABLE` sans enrôlement en cours ou après son expiration) ;
  `POST …/codes-de-secours` `{ code }` (200 : `codesDeSecours` ; `409 SECOND_FACTEUR_INACTIF`) ;
  **`POST …/retrait`** `{ code }` ou `{ codeSecours }` (200 : `etat: INACTIF`, graine et codes effacés). Le retrait est un
  `POST` et non le `DELETE` que proposait FE-166 : la preuve voyage dans le corps, qu'un `DELETE` ne transporte pas
  partout. Retirer exige un code (une session volée ne retire pas le second facteur). La règle du cabinet qui interdit de
  le retirer est de STORY-1172.
- **D-1171-9 — La piste, sans secret** : collection `piste_second_facteur` (membre, organisation de son appartenance
  active, acte, date) : `ACTIVE`, `CODES_REFAITS`, `RETIRE`, `CODE_DE_SECOURS_UTILISE` (avec le nombre restant),
  `BLOQUE`. Écrite ici, lue par STORY-1172 (la piste du cabinet, la réinitialisation par un associé). **Aucun fait Kafka**
  : aucun consommateur n'en attend ; aucun topic, aucun schéma de registre ne change.
- **D-1171-10 — Hors du second facteur** : l'acceptation d'une invitation (un compte qui n'a encore rien activé), le
  rafraîchissement (la session a déjà passé le second facteur), les jetons de service (AC-7) et la connexion « en tant
  que » d'un compte du jeu d'essai (comptes de démonstration, espace d'essai seul). La réinitialisation du mot de passe
  **ne retire pas** le second facteur. L'imposer par organisation et conduire à l'enrôlement : STORY-1172.
- **D-1171-11 — Les logs** : `redact` de pino retire aussi `req.body.code`, `req.body.codeSecours` et `req.body.defi`
  (défense en profondeur : les corps ne sont pas journalisés aujourd'hui) ; le service ne journalise que l'identifiant
  du membre et l'acte (blocage). Un test capture les lignes de log des parcours (enrôlement, codes faux, blocage, code de
  secours, connexion) et n'y trouve ni la graine, ni un code, ni le défi.
- **D-1171-12 — Docker (§1.5)** : un module Nest neuf (`SecondFacteurModule`, importé par `AuthModule` ; `AppModule`
  inchangé) : `docker compose up` du service sain sur la pile `grp-d`, avec un MongoDB réel (index, TTL, mises à jour
  conditionnelles éprouvées par HTTP). `SECOND_FACTEUR_CLE` s'ajoute à `.env.example` ; la pile de recette (B) la recevra
  avant 1180 (demande à écrire alors).

## Contrat annoncé avant le code

« ⚠ Contrats » du journal de D (entrée STORY-1171) : la réponse du login à deux étapes (ajout d'une forme, sans
changement pour qui n'a pas de second facteur), une route publique neuve, cinq routes du profil, les codes de refus et
deux détails relayés ; aucun fait, aucun droit, aucun manifeste. **→ B** (BFF de la console) et **→ A** (écrans de
FE-166, FE-168) : information ; le BFF reporte le `User-Agent` sur la route du second code (écart 3 de FE-166, porteur B).

## Livré

**prospera-auth-service #55**, fusionnée en rebase le 2026-12-01 : `head` `b4a3e3f`, rejoué sur `dev` en **`bcd9a68`**
(arbre de `dev` identique au `head` éprouvé ; `dev` n'avait pas bougé depuis `3d382dd`). Conforme à l'annonce, sans écart.

- Module `src/modules/second-facteur/` : `totp.ts` (HOTP, TOTP, base32, URI), `codes-de-secours.ts`,
  `chiffrement-second-facteur.service.ts`, `second-facteur.service.ts`, `second-facteur.controller.ts`, trois schémas
  (`seconds_facteurs`, `defis_second_facteur` avec TTL, `piste_second_facteur`), DTO, refus nommés.
- `AuthService.login` (défi), `AuthService.loginSecondFacteur` et `POST /auth/login/second-facteur` ; `AuthModule`
  importe `SecondFacteurModule` ; filtre d'erreurs (`essaisRestants`, `debloqueLe`) ; `redact` de pino (`code`,
  `codeSecours`, `defi`) ; `SECOND_FACTEUR_CLE` (validation, `.env.example`).

## Preuves

- **Node 24** (étage `verification`, image construite depuis l'archive de `b4a3e3f`) : unitaires **106/106 suites,
  1 576 tests** ; e2e **18/20 suites, 278/280** — les deux rouges sont connues sur `dev` (`health.e2e` exige une vraie
  pile, `auth-register.e2e` rend 500 sur `dev` aussi : journal de B) ; `tsc` du build ; lint des fichiers touchés.
- **Node 25** : unitaires 102/106 (les 4 rouges connues du binding de Confluent) ; specs neuves `totp.spec` (vecteurs
  des RFC 4226, 6238 et 4648), `codes-de-secours.spec`, `chiffrement-second-facteur.service.spec`,
  `second-facteur.service.spec` (32 cas, sur un modèle en mémoire qui simule les filtres conditionnels) ;
  `auth.service.spec` (+6) ; e2e `second-facteur.e2e` (chaîne de production des erreurs et de pino : aucun secret
  écrit), `auth.e2e` (+5 : défi, seconde étape avec jeton RS256 vérifié et origine, code de secours, défi rejoué, corps),
  `openapi-contract.e2e` (`oneOf` du login, six routes déclarées).
- **Mutations 23/23** rouges sur leur assertion (quatre réécrites parce que leur première forme ne compilait pas).
- **Pile `grp-d`** (`auth-service` image `runtime` de l'archive, MongoDB `rs0`, Redis, Kafka, MinIO) : **healthy**,
  sept routes du second facteur mappées ; preuve HTTP sur MongoDB réel **29/31** : enrôlement, graine chiffrée en base,
  dix empreintes, défi sans jeton, rejeu refusé, tolérance d'un pas, session ouverte avec l'origine, défi rejoué
  refusé, **même code de secours et même code TOTP présentés en même temps : une seule session**, blocage 429 (même un
  code juste, et le login au mot de passe juste), déblocage, feuille refaite, retrait, index (`userId` unique, défi
  unique, TTL `expireLe`), **jeton de service émis comme avant** (AC-7). Les deux « KO » sont des attentes du script :
  le perdant de la course TOTP avait déjà compté un essai (un rejeu compte, D-1171-2), d'où `[3, 2, 1, 429]` au lieu de
  `[4, 3, 2, 1]` ; deux actes de la piste au même instant (le code de secours qui sert au retrait, puis le retrait) se
  trient à égalité. **Aucun des 27 secrets** (clé, codes de secours, défis) dans les journaux du conteneur ; une ligne
  de blocage écrite, sans secret.
- Le refus de démarrer sur une clé mal formée est prouvé par la spec ; le témoin sur la pile n'a pas joué (il manquait
  au conteneur de témoin les variables d'URL de réinitialisation, refusées avant la clé).
- Verrou Docker : attendu de 02:57 à 03:20 (C, puis B), tenu de 03:20 à 03:32, rendu ; B et C prévenus ; aucun conteneur
  `grp-d`.

## Ce qui reste (nommé)

- **STORY-1172** : la règle par organisation, la conduite à l'enrôlement, la réinitialisation par un associé (motif,
  piste lue par `GET /organizations/me/second-facteur/piste`, triée par date puis par `_id` : deux actes du même
  instant), l'e-mail au membre réinitialisé.
- **→ B** : le BFF de la console et celui du cabinet lisent `secondFacteurRequis` et reportent le `User-Agent` sur la
  route du second code (écart 3 de FE-166) ; `SECOND_FACTEUR_CLE` dans la pile de recette avant 1180.
- La rotation de `SECOND_FACTEUR_CLE` n'est pas prévue : la changer invalide graines et codes (écrit dans `.env.example`).

## Questions au PO

- **Q-D-39 — Faut-il prévenir le membre par e-mail quand sa double authentification est activée, retirée ou bloquée ?**
  **Choix par défaut :** pas au lot 8 de 1171 ; la piste le trace (D-1171-9). L'e-mail de la réinitialisation par un
  associé (FE-166, question 5) est de STORY-1172.

## Suivante

STORY-1172 (le cabinet impose la double authentification, l'associé la réinitialise, la piste la trace).

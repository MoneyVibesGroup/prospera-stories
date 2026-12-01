# STORY-1172 : le cabinet impose la double authentification, l'associé la réinitialise, la piste la trace

Status: done — livré le 2026-12-01 (prospera-auth-service #56, `dev` `fc2d8df` ; prospera-notification-service
#96, `dev` `2d5bd6a`) ; fiche et contrat annoncés avant le code (prospera-stories #1120, `main` `5fd645d`) — lot 8 de D,
n° 2

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 2 (« Fini quand : réglage par organisation
(« obligatoire pour tous », « pour les associés ») ; un membre sans second facteur est conduit à l'enrôlement ;
réinitialisation par un associé, motivée et tracée ; jetons de service non concernés ») et §4.2, **D-L8-6**. **Épic :**
EPIC-277 (CH-P6) · **Points :** 5 · **Plage :** groupe D, 1172 (réservée au tracker, `STORY-1171 → STORY-1189`).
**Dépôts :** `auth-service` (`prospera-auth-service`), **prêté par B** (plan §1.3), worktree `_wt-d-auth`, jamais le
checkout de B ; `origin/dev` au départ : **`bcd9a68`** (fin de STORY-1171, #55). Et, pour l'e-mail au membre
réinitialisé, un modèle système de plus dans `prospera-notification-service` (titulaire D).
**Sources :** maquette validée de A **`frontend-stories/FE-166.md`** (validée le 30/11, bloc FE-166 → 172, « choix par
défaut de toutes les questions retenus ») : « Ce qui est attendu » 1 (« La retirer » grisé si le cabinet l'impose), 2
(« conduit à l'activation avant d'entrer, pas de Plus tard »), 3 (Facultative · Obligatoire pour les associés ·
Obligatoire pour tous ; une ligne par membre ; « Réinitialiser » avec un motif ; la piste ; un associé ne se
réinitialise pas lui-même ici), AC-4, « Routes (contrat à confirmer) », écarts 3, 6, 7, 8 et questions 1, 2, 4, 5 ;
journal de A, « → D (30/11, bloc FE-166 → FE-172) », point (1) (« e-mail au membre réinitialisé ») ; fiche
`stories/STORY-1171.md` (D-1171-8 : « la règle du cabinet qui interdit de le retirer est de STORY-1172 » ; D-1171-9 : la
piste posée pour 1172 ; D-1171-10 ; Q-D-39) ; code relu sur `origin/dev` d'`auth-service` `bcd9a68`.
**Rituel (01/12) :** aucune demande neuve à D chez A, B, C qui tombe dans `auth-service` (la demande 1147 de B est
servie, #54) ; prêt toujours en cours (« Passations » du journal de D : après #55, `_wt-d-auth` en HEAD détachée sur
`bcd9a68`, aucune PR de D ouverte) ; `gh pr list --state open` : aucune PR.

## Ce qui existait déjà

STORY-1171 : le module `second-facteur` (TOTP, codes de secours, défi de connexion à usage unique, blocage par compte,
piste `piste_second_facteur` sans secret, actes `ACTIVE`, `CODES_REFAITS`, `RETIRE`, `CODE_DE_SECOURS_UTILISE`,
`BLOQUE`, rangés avec l'organisation de l'appartenance active). Rien ne dit qu'une organisation l'exige : un membre peut
ne jamais l'activer, ou la retirer. La gestion des membres d'`auth-service` (inviter, changer le rôle ou le statut,
supprimer, renvoyer l'invitation) est gardée par le rôle socle **`TENANT_ADMIN`** et bornée à l'organisation du jeton
(`users.controller.ts`) ; dans un cabinet, `TENANT_ADMIN` reçoit par défaut le rôle métier `CAB_ASSOCIE` (STORY-902).
Les jetons de service (`identites-de-service`) et la connexion « en tant que » d'un compte du jeu (`comptes-du-jeu`,
sans mot de passe, espace d'essai seul) ne passent pas par `/auth/login`. Le rafraîchissement glisse : chaque rotation
repousse l'expiration de sept jours (`JWT_REFRESH_TTL`).

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve |
|---|---|---|
| AC-1 | Un associé (administrateur) règle la double authentification de **son** organisation : **Facultative** (défaut) · **Obligatoire pour les associés** · **Obligatoire pour tous** ; la lecture rend la règle et **une ligne par membre** (état du second facteur, « à activer », invitation en attente, suspendu) ; un collaborateur reçoit 403 ; imposer une règle qui le vise exige que l'associé ait lui-même activé la sienne | specs ; e2e ; pile `grp-d` |
| AC-2 | Un membre visé par la règle et **sans second facteur actif** : `POST /auth/login` (mot de passe juste) ne rend **aucun jeton** ni session, mais un **défi d'enrôlement** ; il s'enrôle par ce défi (clé, URI `otpauth://`) et la confirmation par un code juste rend ses dix codes de secours **et** ouvre la session (origine captée) ; l'acceptation d'une invitation fait de même ; un code faux ne rend rien et compte dans la limite d'essais | specs ; e2e ; pile `grp-d` |
| AC-3 | Une session déjà ouverte d'un membre visé sans second facteur ne se prolonge pas : le **rafraîchissement** est refusé (`401 SECOND_FACTEUR_A_ACTIVER`) et la session fermée ; le membre visé ne peut pas **retirer** son second facteur (`409 SECOND_FACTEUR_IMPOSE`) | specs ; e2e ; pile `grp-d` |
| AC-4 | Un associé **réinitialise** le second facteur d'un membre de **son** organisation avec un **motif** (téléphone perdu, changé, départ, autre + quelques mots) : graine, codes et blocage effacés, défis annulés, **toutes ses sessions fermées**, le membre **prévenu par e-mail** ; jamais sur lui-même (Mon profil, avec un code), jamais sur qui n'a rien activé, **jamais sur le membre d'une autre organisation** (même réponse qu'un inconnu : test de lecture croisée) | specs ; e2e ; pile `grp-d` |
| AC-5 | **La piste** de l'organisation (qui, quoi, quand, motif, auteur) se lit par l'associé : les actes de 1171, le changement de règle et la réinitialisation, du plus récent au plus ancien ; **seulement** ceux de son organisation ; **aucun secret** (graine, code, code de secours, défi) dans la piste, les réponses ni les logs | specs ; e2e ; pile `grp-d` (base et journaux relus) |
| AC-6 | **Non concernés** : les jetons de service (émis comme avant sous une règle « tous »), la connexion « en tant que » d'un compte du jeu et son rafraîchissement, l'opérateur de plateforme sans organisation, un membre d'une organisation « facultative » (login inchangé) | specs ; e2e ; pile `grp-d` |

## Décisions retenues par défaut (contestables)

- **D-1172-1 — La règle vit dans le module `second-facteur`** : collection neuve `regles_second_facteur` (une ligne par
  organisation, `organisationId` unique, `regle`, `modifieeLe`, `modifieePar`), lue en l'absence de ligne comme
  `FACULTATIVE`. Le document d'organisation, ses événements `identity.*` et le contrat de `GET /organizations/me` ne
  changent pas. Valeurs : `FACULTATIVE` | `ASSOCIES` | `TOUS` (les trois choix de la maquette ; elle proposait
  `aucune`, `associes`, `tous` en minuscules : les énumérations du service sont en capitales).
- **D-1172-2 — « Associé » = administrateur de l'organisation, sans droit neuf** (écart 6 de FE-166) : les routes de la
  règle, de la piste et de la réinitialisation sont gardées par **`@Roles(TENANT_ADMIN)`** et bornées à l'organisation du
  jeton, comme toutes les routes de gestion des membres d'`auth-service`. FE-166 proposait deux droits neufs au
  catalogue ; les gestes d'annuaire de ce service n'en ont aucun, et un droit de plus changerait le catalogue, `moi-droits`
  et les tables d'accès pour une garde que le rôle socle tient déjà. **Aucun droit, aucun manifeste, aucun catalogue ne
  change.** Pour la **cible** de la règle « pour les associés », un membre est associé si son rôle socle est
  `TENANT_ADMIN` **ou** si son rôle métier attribué est `CAB_ASSOCIE` (l'union : un collaborateur à qui l'on a donné les
  pouvoirs d'un associé est protégé comme lui).
- **D-1172-3 — Imposer exige de l'avoir** : `PUT /organizations/me/second-facteur` vers une règle qui vise l'associé
  lui-même, alors que son second facteur n'est pas actif, rend `409 SECOND_FACTEUR_DE_L_ASSOCIE_REQUIS` (sinon il se
  couperait lui-même à son prochain rafraîchissement). Imposer (`ASSOCIES`, `TOUS`) sans `SECOND_FACTEUR_CLE` rend `503
  SECOND_FACTEUR_NON_CONFIGURE`. Un changement réel est tracé (`REGLE_CHANGEE`, avec la règle d'avant) ; la même règle
  reposée ne trace rien.
- **D-1172-4 — La conduite à l'enrôlement, sans session** (FE-166, question 2 : pas de « Plus tard ») : après un mot de
  passe juste et les contrôles de suspension, un membre visé sans second facteur actif reçoit
  `{ enrolementRequis: true, defi, expireDans: 900 }` (troisième forme du `oneOf` du login). Le défi est celui de 1171
  (32 octets, gardé par empreinte, TTL, usage unique) avec une **nature** `ENROLEMENT` (un défi d'enrôlement ne résout
  pas la seconde étape, et inversement), valable 15 minutes (la durée d'un enrôlement). Deux routes publiques (10 par
  minute et par IP) : `POST /auth/login/enrolement` `{ defi }` (201 : `cle`, `uriOtpauth`, `expireLe`) et
  `POST /auth/login/enrolement/confirmation` `{ defi, code }` (200 : le couple de jetons, `etat`, `activeLe` et les dix
  `codesDeSecours`, une seule fois ; **la session s'ouvre**, origine captée côté serveur, suspension revérifiée, défi
  consommé). Refus comme à la seconde étape (`401` `DEFI_INVALIDE`, `CODE_INVALIDE`, `CODE_EXPIRE`,
  `CODE_DEJA_UTILISE` avec `essaisRestants` ; `409 ENROLEMENT_INTROUVABLE`, `SECOND_FACTEUR_DEJA_ACTIF` ; `429` ; `503`).
  **L'acceptation d'une invitation** rend la même forme quand l'invité est visé (son mot de passe est posé, son compte
  activé, mais aucune session ne s'ouvre avant le code). Limite connue, nommée : celui qui détient le mot de passe d'un
  membre qui n'a jamais activé sa double authentification peut l'enrôler à sa place ; c'est le prix de toute activation
  imposée à la connexion, et la piste la montre (`ACTIVE`).
- **D-1172-5 — Au rafraîchissement, la règle rattrape les sessions ouvertes** (Q-D-40) : sinon le rafraîchissement
  glissant de sept jours laisserait un membre visé connecté indéfiniment sans jamais s'enrôler. `POST /auth/refresh`
  d'un membre visé sans second facteur actif rend `401 SECOND_FACTEUR_A_ACTIVER` (« Votre cabinet exige la double
  authentification : reconnectez-vous pour l'activer. ») et ferme la session (motif neuf `SECOND_FACTEUR_A_ACTIVER`) :
  la règle s'applique au plus tard au rafraîchissement suivant (15 minutes, `JWT_ACCESS_TTL`). Un compte **sans mot de
  passe** (compte du jeu de l'essai) n'est jamais rattrapé : il ne passe pas par le login (AC-6).
- **D-1172-6 — Imposée, elle ne se retire pas** : `POST /users/me/second-facteur/retrait` d'un membre visé rend `409
  SECOND_FACTEUR_IMPOSE` (« … un associé peut la réinitialiser si vous avez perdu votre téléphone ») ;
  `GET /users/me/second-facteur` dit `imposeParLeCabinet` (l'écran grise « La retirer »). Refaire ses codes reste permis.
- **D-1172-7 — La réinitialisation par un associé** : `POST /users/{id}/second-facteur/reinitialisation`
  `{ motif, precision? }`, `motif` ∈ `TELEPHONE_PERDU` | `TELEPHONE_CHANGE` | `DEPART_DU_COLLABORATEUR` | `AUTRE`,
  `precision` (1 à 200 caractères) **obligatoire avec `AUTRE`** (`400`). Refus : `404 MEMBRE_INTROUVABLE` pour un
  identifiant mal formé, inconnu, supprimé ou **d'une autre organisation** (même réponse : rien n'apprend qu'il existe
  ailleurs) ; `422 REINITIALISATION_DE_SOI` sur soi-même (Mon profil, où retirer exige un code : « jamais sur soi-même
  sans contrôle ») ; `409 SECOND_FACTEUR_INACTIF` si le membre n'a rien activé (FE-166). Effet : le document du second
  facteur est **supprimé par une suppression conditionnelle** (graine, codes, compteur et blocage compris ; deux
  associés en même temps : un seul réussit, l'autre reçoit 409), ses défis ouverts sont effacés, **toutes ses sessions
  sont fermées** (motif neuf `SECOND_FACTEUR_REINITIALISE` : le téléphone perdu peut porter une session ouverte), la piste
  reçoit `REINITIALISE` (auteur, motif, précision), l'e-mail part. Réponse 200 : `{ etat: 'INACTIF', sessionsFermees,
  aActiverALaProchaineConnexion }`. Un compte bloqué quinze minutes se débloque ainsi (« Un associé du cabinet peut vous
  aider », phrase de 1171).
- **D-1172-8 — La piste de l'organisation** : `GET /organizations/me/second-facteur/piste?limite=` (50 par défaut, 200 au
  plus) rend les actes dont l'organisation est **celle du jeton**, triés par date puis par `_id` décroissants (deux actes
  du même instant gardent leur ordre d'écriture, piège de 1171) : `{ id, userId, acte, le, auteurId, motif, precision,
  regle, regleAvant, codesDeSecoursRestants }`. Deux actes neufs, `REINITIALISE` et `REGLE_CHANGEE`. Jamais un secret ; la
  précision est le mot de l'associé, bornée à 200 caractères, jamais journalisée.
- **D-1172-9 — L'e-mail au membre réinitialisé** (FE-166, question 5, défaut « oui » validé ; écart 8 ; Q-D-39 pour cet
  acte) : travail neuf `send-second-facteur-reinitialise` de la file de notification d'`auth-service`, traduit en
  message `second-facteur-reinitialise` (variables `nom`, `auteur`, `motif` ; aucune adresse, aucun lien, aucun code),
  envoyé sous l'identité de l'organisation, au mieux (rejoué par la file). Le modèle système naît dans
  `notification-service` (e-mail, fr et en ; permis au seul appelant `auth-service`), dans une PR à part, fusionnée
  avant celle d'`auth-service`. Les e-mails d'activation, de retrait et de blocage (reste de Q-D-39) : toujours pas.
- **D-1172-10 — Hors de la règle** (écart 7 de FE-166) : les jetons de service (une identité de service n'est pas un
  membre ; route interne inchangée), la connexion « en tant que » d'un compte du jeu et son rafraîchissement (D-1172-5),
  l'opérateur de plateforme sans organisation, la seconde étape d'un membre qui a déjà un second facteur actif (1171
  inchangé).
- **D-1172-11 — La lecture des membres** : `GET /organizations/me/second-facteur` rend `{ regle, modifieeLe, membres }`,
  une ligne par membre non supprimé (500 au plus, un cabinet en a quelques dizaines) : `userId`, `prenom`, `nom`,
  `email`, `associe`, `statut` (`ACTIF` | `INVITATION_EN_ATTENTE` | `SUSPENDU`), `secondFacteur` (`INACTIF` |
  `EN_ATTENTE` | `ACTIF`), `activeLe`, `bloqueJusquA`, `concerne`, `aActiver`. Aucun secret.
- **D-1172-12 — Docker (§1.5)** : le module `second-facteur` gagne un contrôleur, une collection et deux imports
  (`SessionsModule` pour fermer les sessions, `MailModule` pour la file) : `docker compose up` d'`auth-service` sain sur
  la pile `grp-d`, preuve HTTP sur MongoDB réel (règle, conduite à l'enrôlement, refus du rafraîchissement,
  réinitialisation concurrente, lecture croisée entre deux organisations, jeton de service, journaux relus).

## Contrat annoncé avant le code

« ⚠ Contrats » du journal de D (entrée STORY-1172) : la troisième forme du login et de l'acceptation d'invitation, deux
routes publiques, trois routes de l'associé, le refus du rafraîchissement, le retrait refusé, `imposeParLeCabinet`, le
modèle système `second-facteur-reinitialise` de notification ; aucun fait, aucun droit, aucun manifeste. **→ B** (BFF de
la console et du cabinet) et **→ A** (FE-166, FE-168) : information ; les deux routes d'enrôlement ouvrent ou préparent
une session : le BFF y reporte le `User-Agent` (écart 3 de FE-166, porteur B).

## Livré

**prospera-auth-service #56**, fusionnée en rebase le 2026-12-01 : `head` `590e2cf`, rejoué sur `dev` en **`fc2d8df`** (arbre
de `dev` identique au `head` éprouvé ; `dev` n'avait pas bougé depuis `bcd9a68`). **prospera-notification-service #96**,
fusionnée avant elle : `dev` **`2d5bd6a`** (arbre identique). Conforme à l'annonce, sans écart.

- `auth-service`, module `second-facteur` : `regle-du-cabinet.ts` (règle, associé, motifs), `regle-second-facteur.service.ts`
  (collection `regles_second_facteur`), `cabinet-second-facteur.service.ts` et `cabinet-second-facteur.controller.ts`
  (vue, règle, piste, réinitialisation), défi à deux natures, retrait imposé, `imposeParLeCabinet`, refus nommés ;
  `AuthService` (login, acceptation d'invitation, rafraîchissement, deux routes d'enrôlement) ; deux motifs de fermeture de
  session ; le travail `send-second-facteur-reinitialise` de la file de notification.
- `notification-service` : le modèle système `second-facteur-reinitialise` (huitième message de compte ; e-mail, fr et en ;
  `nom`, `auteur`, `motif` ; appelant `auth-service` seul).

## Preuves

- **Node 24** (étage `verification`, image de l'archive `590e2cf`) : unitaires **107/107 suites, 1 614 tests** (au premier
  passage, `password.service.spec` — bcrypt coût 12, délai de Jest sur un poste chargé, fichier non touché — a rougi ; vert
  seul, 3/3, puis la suite complète en `-w 1`) ; e2e **19/21 suites, 286/288** — les deux rouges sont connues sur `dev`
  (`health.e2e` exige une vraie pile ; `auth-register.e2e`) ; `tsc` du build ; lint des fichiers touchés.
- **Node 25** : unitaires 103/107 (les 4 rouges connues du binding de Confluent) ; spec neuve
  `cabinet-second-facteur.service.spec` (règle, une ligne par membre, imposer sans la sienne, sans clé, ASSOCIES avec le
  rôle métier, réinitialisation, **lecture croisée**, soi-même, inactif, **deux associés en même temps**, file
  injoignable, journaux sans la précision, piste triée et bornée) ; `second-facteur.service.spec` (+7) ;
  `auth.service.spec` (+11) ; `messages-de-compte.spec` (huit messages) ; e2e neuf `cabinet-second-facteur.e2e` (chaîne
  de production, vrai `RolesGuard` : 403 du collaborateur ; lecture croisée par HTTP ; pino sans la précision) ;
  `auth.e2e` (+5) ; `openapi-contract.e2e` (troisième forme du login, `oneOf` de l'invitation, six routes).
- **Mutations 28/28** rouges sur leur assertion (une réécrite pour compiler), dont les deux de la lecture croisée.
- **Pile `grp-d`** (§1.5) : `auth-service` **healthy** ; preuve HTTP sur MongoDB réel **37/37** : facultative inchangée,
  403 du collaborateur, imposer sans la sienne 409, TOUS, rafraîchissement refusé et session fermée, défi d'enrôlement sans
  jeton ni session, natures séparées, code faux 401, confirmation (jetons, dix codes, origine captée), défi rejoué,
  retrait imposé 409, **lecture croisée dans les deux sens** (404 identique à un inconnu ; piste de B vide des actes de
  A), soi-même 422, **deux réinitialisations simultanées : une seule passe**, sessions fermées, piste triée, index
  unique, **jeton de service émis sous une règle « tous »**, reconduite à l'enrôlement ; **0 secret sur 24** (clés, codes,
  défis, précision) dans les journaux du conteneur ; le travail d'e-mail mis en file (rejoué : notification absente).
- `notification-service`, Node 25 : 289/297 suites, 4 631/4 632 (les 8 suites rouges sont celles du client Kafka natif,
  rouges de même sur `dev`) ; spec neuve `second-facteur-reinitialise.spec` ; lint, `tsc`.
- Verrou Docker : attendu 04:21 → 04:51 (C), tenu 04:51 → 05:04 puis 05:04 → 05:07 (reprise des unitaires), rendu ; B et
  C prévenus ; aucun conteneur `grp-d`.

## Ce qui reste (nommé)

- **→ A** (FE-166, FE-168) : les Route Handlers Next reportent le `User-Agent` sur `POST /auth/login/enrolement/confirmation`
  (elle ouvre la session) comme sur la seconde étape (journal de B, D-917-9 → 12).
- Les jetons d'accès déjà émis vivent jusqu'à leur fin (15 min) après une réinitialisation ou une règle imposée : seules
  les sessions (rafraîchissement) sont fermées.
- Les e-mails d'activation, de retrait et de blocage (reste de Q-D-39) : toujours pas.

## Questions au PO

- **Q-D-40 — La règle imposée doit-elle couper une session déjà ouverte ?** **Choix par défaut :** oui, au
  rafraîchissement suivant (15 minutes au plus) : le membre se reconnecte et s'enrôle. Autre choix : attendre sa
  prochaine connexion au mot de passe (jusqu'à sept jours, et jamais si le rafraîchissement glisse).

## Suivante

STORY-1174 (l'entreprise cliente a ses comptes : le cabinet invite le dirigeant et ses salariés ; `auth-service` et
`dossier-service`, prêtés par B).

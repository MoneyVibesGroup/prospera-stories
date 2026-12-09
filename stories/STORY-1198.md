# STORY-1198 : Le support à distance à la demande (FR-23)

Status: done — livrée le 2026-12-09 (plateforme #54 (dev de06d16, contrats-agent-v1.9), agent #13 (dev c6f8fff, agent-0.11.0), centrale #14 (dev 883ae42)) ; fiche écrite juste avant de coder (lot 8, n° 32 de B ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2,
ligne 32 ; identifiant réservé par le plan).

**Épic :** EPIC-154 (support à distance à la demande) · FR-23 · NFR-2 · AD-20 (le tunnel ouvert par l'agent, borné,
journalisé ; les comptes Money Vibes à part), AD-37 (la commande revérifiée par l'agent), AD-36 (processus sans privilège),
AD-29 (l'identité mTLS de l'instance), AD-9 (sortant 443 vers les noms déclarés), AD-1 (aucun port entrant), FR-35 (en gel,
la commande de support passe)
**Dépôts :** `prospera-plateforme` (part « moteur » : `contrats/agent/`, `gabarits/instance/agent.compose.json`, étiquette
neuve `contrats-agent-v1.9`, ajouts seuls), `agent-instance` (0.11.0, dossier `src/support/`), `centrale-service` (le bout
Money Vibes du tunnel)
**Points :** 8 · **Dépend de :** STORY-1190 (montage, identité mTLS, gabarit de l'agent ; livrée), STORY-1134 (horloge
scellée, état de confiance ; livrée)
**Sources :** plan du lot 8 §2.2 (n° 32) ; `epics-moteur-installation-2026-11-11.md` (EPIC-154 ; EPIC-148 « Commandes ») ;
PRD moteur FR-23, FR-35, FR-36 ; spine du moteur AD-20, AD-37, AD-36, AD-9 et « questions ouvertes » (l'outil du tunnel se
choisit à la première story du support). Code relu sur `origin/dev` : agent `359fb4a` (`src/executeur/main.ts`, `http.ts`,
`magasin.ts`, `confiance.ts`, `src/contact/transport.ts`, `main.ts`), plateforme `df47cdf` (`scripts/contrats-agent.ts`,
`scripts/gabarits-instance.ts`, `gabarits/instance/agent.compose.json`), centrale `4428b25` (`src/http.ts`,
`src/enrolement.ts`), auth `2a026ab` (lu seulement : `tenant-permission.enum.ts`, `token.service.ts`).

---

## Pourquoi

Money Vibes doit pouvoir aider un client sur site sans y avoir un accès permanent (FR-23) : le client ouvre lui-même un
tunnel, pour une durée qu'il voit, et sait après coup qui est entré, quand, combien de temps. Les comptes Money Vibes de la
console qui tourne sur l'instance restent fermés tant que le client ne les ouvre pas.

## Ce qui existait déjà (relu avant la fiche)

- **Le droit `instance:support:ouvrir` existe** dans `auth-service` (`TenantPermission.INSTANCE_SUPPORT_OUVRIR`, STORY-938) et
  **voyage dans le jeton** (`perms[]`, `DROITS_DU_JETON`) : aucune demande à D pour le droit.
- La matrice de confiance (`etats-de-confiance.json`) a déjà l'opération `COMMANDE_SUPPORT`, ouverte dans les quatre états
  (en gel, la commande de support passe : FR-35).
- Le jeton d'accès : RS256, `kid`, `sub`, `org`, `perms`, `exp` (`token.service.ts`).
- L'agent : un exécuteur (magasin, journal chaîné, horloge scellée, routes `GET` internes) et un contact (seul à sortir, en
  mTLS, identité `cle.pem` / `certificat.pem` rangée par le montage). Aucune commande d'AD-37 n'existe encore : ni la route
  `POST /api/instance/v1/commandes` de la partie A, ni le fait `instance.commande.deposee` (nommés pour plus tard depuis
  1133, 1135, 1194).
- La centrale sert en HTTPS et juge le certificat client (`jugerPair`, `jugerInstance`) ; ses routes d'opérateur sont de
  simulation (`operateurSimule`).
- Rien du support : ni dossier `src/support/`, ni service au gabarit, ni contrat.

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

**Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de module, aucun droit neuf, rien au catalogue, aucun fichier
commun.

- **prospera-plateforme**, étiquette **`contrats-agent-v1.9`**, ajouts seuls :
  - `contrats/agent/commande-support.schema.json` (neuf, `commande-support@1`) : `{ format, id, type, jeton, dureeMinutes?,
    deposeeLe }`, `type` ∈ `SUPPORT_OUVRIR`, `SUPPORT_PROLONGER`, `SUPPORT_FERMER`, `COMPTES_MONEY_VIBES_OUVRIR`,
    `COMPTES_MONEY_VIBES_PROLONGER`, `COMPTES_MONEY_VIBES_FERMER` ; `dureeMinutes` de 15 à 480 (défaut 120).
  - `contrats/agent/support.json` (neuf) : le droit, les durées, les refus, les événements du journal, le protocole du
    tunnel `prospera-support/1` (trames), et les cas que l'agent rejoue.
  - `contrats/agent/contact.openapi.json` **1.7.0** : `GET /api/centrale/v1/support/tunnel` (mTLS, `Upgrade:
    prospera-support/1`, `101`) ; routes d'opérateur de simulation `POST /api/centrale/v1/instances/{instanceId}/support/acces`
    et `GET /api/centrale/v1/support`.
  - `contrats/agent/agent-executeur.openapi.json` **1.7.0** : `GET /support` (les deux ouvertures, le journal du support).
  - `gabarits/instance/agent.compose.json` : service **`agent-support`** (même image, `node src/support/main.ts`), réseaux
    `sortie` et `entree` seulement, identité en lecture, `echange`, **aucun port**, lecture seule, `cap_drop: ALL`.
- **agent-instance 0.11.0** : copie `v1.9` ; `src/support/` ; `GET /support` ; journal `SUPPORT_*`, `COMPTES_MONEY_VIBES_*`.
- **centrale-service** : copie `v1.9` ; le bout Money Vibes du tunnel ; journal `support-*`.
- **A** : rien à générer maintenant (les écrans de la coque et de la console d'EPIC-154 liront `GET /support` et
  `GET /api/centrale/v1/support`). **C** : rien. **D** : une demande non bloquante (comptes Money Vibes, D-1198-5).

## Ce qui doit être vrai à la fin

1. Un tunnel ne s'ouvre que sur une commande dont le **jeton est revérifié par l'agent** (signature RS256 de l'`auth-service`
   de l'instance, `exp`, `perms` ∋ `instance:support:ouvrir`) ; sans clé de vérification, **rien ne s'ouvre** (inerte).
2. Le tunnel est **ouvert par l'agent, sortant en 443** (mTLS, identité de l'instance) vers la centrale ; l'agent
   **n'écoute aucun port** pour lui ; il ne joint qu'**une cible fixe** (le Traefik de l'instance).
3. **2 heures par défaut**, prolongeable (borne de 8 heures devant soi), **fermé à l'échéance** (horloge scellée) ou au clic.
4. Les **comptes Money Vibes** : une ouverture distincte, mêmes bornes, **fermée par défaut**, publiée et journalisée.
5. **Chaque ouverture, prolongation, fermeture, refus et session** (qui, quand, combien de temps) va au journal chaîné ; le
   client le lit (`GET /support`).
6. En gel, la commande de support passe.
7. Prouvé par les tests des trois dépôts, la mutation de la logique neuve, et **un tunnel réel** (vraie poignée mTLS contre le
   vrai serveur de la centrale, vraie cible TCP) : octets aller et retour, opérateur au journal, fermeture à l'échéance.

## Décisions retenues par défaut (contestables)

- **D-1198-1 — Où** : agent `src/support/` : `support.ts` (pur : les deux ouvertures, les durées, la commande jugée, le
  journal), `jeton.ts` (la revérification), `trames.ts` (le protocole), `tunnel.ts` et `main.ts` (le processus
  `agent-support`) ; l'exécuteur traite les commandes dans son tour du dépôt et sert `GET /support`. Centrale `src/support.ts`.
- **D-1198-2 — La commande (AD-37)** : le corps `commande-support@1` est celui que la partie A déposera (AD-37 : elle porte
  le jeton) ; tant que la route `POST /api/instance/v1/commandes` et le fait `instance.commande.deposee` n'existent pas, la
  commande entre par l'échange (`<echange>/commandes/support-<id>.json`). **La garde est l'agent** : quiconque écrit là sans
  jeton valide n'ouvre rien. Idempotente par `id` (une commande vue n'est jamais rejouée : `DEJA_TRAITEE`, journalisée une
  fois). Le chemin d'AD-37 (route de la partie A, fait Kafka, `instance.commande.executee`) : nommé pour plus tard.
- **D-1198-3 — Revérifier le jeton** : RS256 seulement ; `kid` dans le JWKS de l'`auth-service` du réel
  (`AGENT_AUTH_JWKS` : chemin d'un fichier ou URL `http(s)`) ; `exp` contre l'horloge scellée (tolérance 60 s) ; `sub` non
  vide ; `perms` ∋ `instance:support:ouvrir`. Refus : `JETON_INVALIDE`, `JETON_EXPIRE`, `DROIT_ABSENT`,
  `DROIT_INVERIFIABLE` (aucune source de clés : l'agent reste inerte), `COMMANDE_INVALIDE`. Le jeton n'entre jamais au
  journal (seulement `sub`).
- **D-1198-4 — Les durées** : 120 minutes par défaut ; une demande de 15 à 480 ; ouvrir ce qui est ouvert, c'est prolonger
  (« le même clic », AD-20) ; prolonger ajoute la durée à l'échéance, **bornée à maintenant + 480 minutes** ; prolonger ce
  qui est fermé : `RIEN_A_PROLONGER` ; fermer ce qui est fermé : `DEJA_FERME` (journalisé, sans effet). L'échéance se juge sur
  l'horloge scellée à chaque tour du dépôt (2 s) : `SUPPORT_FERME` motif `ECHEANCE`.
- **D-1198-5 — Les comptes Money Vibes** : une ouverture distincte (`COMPTES_MONEY_VIBES_*`), mêmes durées, fermée par
  défaut ; l'agent la tient, la publie (`GET /support`, `comptesMoneyVibes`) et la journalise. **Refuser la connexion** d'un
  compte de plateforme sur une instance sur site hors de cette fenêtre revient à `auth-service` (prêté à D) : demande non
  bloquante « → D ».
- **D-1198-6 — Le tunnel (l'outil, question ouverte du spine)** : un **upgrade HTTP sur la liaison mTLS** de la centrale,
  sans dépendance neuve : `GET /api/centrale/v1/support/tunnel`, `Upgrade: prospera-support/1`, en-tête
  `x-support-jusqua` ; puis des trames `[type u8][canal u32][longueur u32][données]` : `OUVRIR` (centrale → agent, données =
  l'opérateur), `DONNEES`, `FERMER` ; 64 Kio par trame, 16 canaux au plus. Retenu contre SSH inverse (un démon et des clés
  de plus) et WireGuard (un module noyau, une capacité ajoutée : interdits par AD-36). Le processus **`agent-support`** suit
  l'ordre que l'exécuteur écrit (`<echange>/support/ordre.json`), se relie tant que l'ordre est ouvert (reprise 5 s), coupe
  tout à l'échéance ; il ne joint que `SUPPORT_CIBLE` (Traefik de l'instance) : la centrale ne choisit jamais la cible.
- **D-1198-7 — Les sessions** : une session = un canal ; à sa fin, `agent-support` écrit
  `<echange>/support/sessions/<id>.json` (opérateur, début, fin, durée, octets dans les deux sens) ; l'exécuteur la
  journalise (`SUPPORT_SESSION`) et la retire.
- **D-1198-8 — La centrale** : l'upgrade sur son serveur mTLS, certificat jugé comme au contact (`jugerPair` puis
  `jugerInstance`) ; un tunnel par instance (le neuf remplace l'ancien) ; route d'opérateur de simulation `POST
  …/instances/{id}/support/acces` (`{ operateur }`) qui rend une écoute **côté Money Vibes** (`127.0.0.1`, port libre,
  fermée avec le tunnel) ; `GET /api/centrale/v1/support` : tunnels ouverts et sessions.
- **D-1198-9 — En gel** : la commande passe (`COMMANDE_SUPPORT`, matrice inchangée) ; en `RECUL_LOCAL` aussi.
- **D-1198-10 — La preuve** : un tunnel réel en processus (vrais sockets, vraie poignée mTLS) ; pas de pile Docker : aucun
  Dockerfile ni dépendance ne change, et le gabarit est jugé par son test (aucun port publié hors Traefik).

## Nommé pour plus tard

- Le chemin d'AD-37 : `POST /api/instance/v1/commandes` (partie A, droit vérifié), `instance.commande.deposee` qui porte le
  jeton, son consommateur dans l'agent, `instance.commande.executee` ; le chemin réseau vers le JWKS de l'`auth-service` du
  réel (le gabarit laisse `AGENT_AUTH_JWKS` vide : inerte).
- La garde des comptes Money Vibes dans `auth-service` (demande à D).
- Les écrans : coque, dossier `instance` (ouvrir, prolonger, fermer ; journal) ; console `AP-` (sessions ouvertes).

## Livraison (2026-12-09)

- **plateforme #54** (`dev` **`de06d16`**, `headRefOid` `ed1cb46`, arbres identiques, étiquette **`contrats-agent-v1.9`**) :
  `commande-support@1`, `support.json` (droit, durées, refus, événements, protocole, 10 cas), contact 1.7.0 (tunnel en
  upgrade, accès et vue d'opérateur), exécuteur 1.7.0 (`GET /support`), service `agent-support` au gabarit, `AGENT_AUTH_JWKS`
  vide par défaut.
- **agent #13** (`dev` **`c6f8fff`**, `headRefOid` `6052eb5`, **`agent-0.11.0`**) : copie `v1.9` ; `src/support/`
  (`support.ts`, `jeton.ts`, `trames.ts`, `tunnel.ts`, `pilote.ts`, `main.ts`) ; `GET /support` ; tour du support dans le
  tour du dépôt de l'exécuteur.
- **centrale #14** (`dev` **`883ae42`**, `headRefOid` `81f72fb`) : copie `v1.9` ; `src/support.ts` (bout
  Money Vibes du tunnel), routes d'opérateur `…/support/acces`, `GET /api/centrale/v1/support`.

### Preuves

- Node 25 : plateforme **880/880**, agent **270/270**, centrale **197/197** ; `typecheck` verts (trois dépôts).
- **Mutation** : mutations 27/27 (agent) et 11/11 (centrale), une à une (une à une, sur les fichiers de tests du support).
- **Tunnel réel, sans Docker** (D-1198-10) : vrai serveur HTTPS de la centrale en mTLS, instance enrôlée par la vraie AC de
  test, vrai exécuteur (`Support`) et vrai processus `agent-support` (`Pilote`, `Tunnel`), cible TCP : sans le droit
  `DROIT_ABSENT`, aucun tunnel ; avec, tunnel relié jusqu'à +2 h ; l'opérateur `rachid` passe par l'écoute locale de la
  centrale, 25 octets vers la cible, 33 en retour ; `SUPPORT_SESSION` au journal chaîné de l'instance ; comptes Money Vibes
  `FERME` ; à +2 h sur l'horloge scellée, `SUPPORT_FERME:ECHEANCE`, tunnel coupé des deux côtés ; chaîne intacte, aucun
  jeton au journal.
- Fusion sur preuves locales (commentaires sur les trois PR). **Verrou Docker : jamais pris.**

### Écarts à la fiche

- Aucun sur le fond. D-1198-6 : le processus `agent-support` relit l'identité à chaque liaison (le certificat se renouvelle
  sans redémarrage). D-1198-8 : la centrale coupe elle aussi le tunnel une minute après l'échéance annoncée ; une rupture
  ou une trame invalide ferme le tunnel et ses écoutes.

### Nommé pour plus tard (ajouts)

- Une pile `grp-b` avec `agent-support` monté (balayage des ports de la pile) : avec la story du chemin d'AD-37, quand le
  JWKS sera joignable depuis l'exécuteur.
- La contre-pression côté centrale (un opérateur lent) : un `pause` par canal si le besoin se montre.

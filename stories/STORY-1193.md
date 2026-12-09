# STORY-1193 : L'artefact de correctif, sans migration (FR-19)

Status: done — **livrée le 2026-12-09** : prospera-plateforme **#50** (`f7957f0`, étiquette `contrats-agent-v1.5`),
centrale-service **#9** (`a7c01ef`) ; voir « Livraison ». Fiche écrite le 2026-12-09 par une sous-session du groupe B juste avant de coder (lot 8, n° 27 de B ;
`coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 27 ; identifiant réservé par le plan).

**Épic :** EPIC-152 (correctifs de sécurité et fin de maintenance) · FR-19 · AD-31 (le chemin rapide hors vagues), AD-30
(durée de maintenance au manifeste), AD-7 (manifeste signé par la CI), AD-33 (migrations déclarées) · addendum §A-1
(« client prévenu : l'e-mail est parti et le ticket d'appel est ouvert »)
**Dépôts :** `prospera-plateforme` (part « moteur » de B : `scripts/contrats-agent.ts`, `scripts/publication*.ts`, étiquette
neuve `contrats-agent-v1.5`, ajouts seuls ; aucun fichier commun), `centrale-service` · **lus, inchangés** :
`agent-instance` (reste à `contrats-agent-v1.4.1`, D-1193-6), `prospera-notification-service` (D : demande ci-dessous)
**Points :** 5 · **Dépend de :** STORY-1135 (n° 17 du lot 7 de B : `manifeste-version@1`, versions publiées, `manifestes`
dans la réponse ; livrée), STORY-1191 (envois par la route directe de notification-service, `dsi` au contrat ; livrée)
**Suite :** STORY-1194 (l'horloge de 72 heures part de `prevenuLe` ; l'agent 0.7.0 lit les correctifs), STORY-1195
(version figée : critiques seulement)
**Sources :** plan du lot 8 §2.2 (n° 27) et §6 (l. 434 : « B : 1193 → D (notification) : l'e-mail du correctif au DSI ») ;
`epics-moteur-installation-2026-11-11.md` (EPIC-152) ; PRD du moteur FR-19 ; spine du moteur AD-30, AD-31 ; fiche 1135
(« Nommé pour plus tard » : la CI de publication, les correctifs). Code relu sur `origin/dev` : plateforme `7b6fd11`
(`scripts/contrats-agent.ts`, `contrats/agent/manifeste-version.schema.json`, `contrats/etat-voulu.schema.json`,
`paquets/signature`), centrale `7bd01fc` (`src/{http,registre,versions,supervision,notification,emetteur,main}.ts`), agent
`73b9e5a` (`src/executeur/relais.ts`, `appliquer.ts` : la réponse et l'état voulu jugés par des schémas FERMÉS).

---

## Pourquoi

Une faille de sécurité ne doit pas attendre sa vague : Money Vibes publie un **correctif** pour chaque majeure encore
maintenue, sans migration (son retour arrière est donc toujours sans perte), l'annonce à chaque instance concernée et
prévient son DSI. Aujourd'hui un « correctif » n'est qu'un `niveauCorrectif` plus haut dans un manifeste quelconque : rien
ne dit qu'il est de sécurité, rien ne refuse qu'il porte une migration, la centrale n'annonce rien et ne prévient personne.

## Ce qui existait déjà (relu avant la fiche)

| Déjà là | Où |
|---|---|
| `manifeste-version@1` (fermé, ajouts facultatifs) : `version`, `niveauCorrectif`, `retourArriere`, `finMaintenance`, `services[]` (`migrer` booléen), `interrupteurs` ; signé par une clé `ci`, diffusé | plateforme `scripts/contrats-agent.ts` (1135) |
| « Un correctif = même `version`, `niveauCorrectif` supérieur » ; il échappe à « pas deux promotions en 7 jours » | agent `promotion.ts` (D-1135-8) |
| Publication d'un manifeste vérifié par la chaîne (`POST /api/centrale/v1/versions`), versions gardées, cible d'une instance, `manifestes` rendus au contact (agent ≥ 0.4.0) | centrale `versions.ts`, `http.ts` (1135) |
| Envoi d'un e-mail par la route directe de notification-service (`instance-silence`), DSI au contrat d'une instance, tour de supervision, envois rejoués | centrale `notification.ts`, `supervision.ts` (1191) |
| La CI de publication : **rien** (aucun workflow dans `prospera-plateforme` ; les manifestes des preuves sont signés par un script de l'agent avec la clé `ci` de TEST) | — |

**Constat qui commande le découpage** : l'agent 0.6.0 juge la réponse du contact (`contact-reponse@1`) et le manifeste par
ses copies **fermées** de `contrats-agent-v1.4.1` : un champ neuf qu'il ne connaît pas lui fait refuser la réponse
entière. Les correctifs ne lui sont donc rendus qu'à partir de la version de l'agent qui les lit (1194).

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

Interne au moteur (B), plus **une demande à D** (un modèle d'e-mail). Aucun fait Kafka, aucun manifeste de module, aucun
droit, rien au catalogue.

1. **`prospera-plateforme`, étiquette `contrats-agent-v1.5`** (ajouts facultatifs seulement, une source) :
   - **`manifeste-version@1`** gagne `nature` (`VERSION` | `CORRECTIF` ; absent = `VERSION`), `correctif` (`avis` : code de
     l'avis de sécurité de Money Vibes, `cvss` 0 → 10, `exploitee`, `critique`, `references` : CVE ou GHSA) et, par service,
     `migrations` (les identifiants des migrations que l'image porte). **Règles du schéma** : un `CORRECTIF` porte
     `correctif`, un `niveauCorrectif` ≥ 1, `retourArriere: SANS_PERTE`, `migrer: false` et `migrations` à chaque service ;
     `critique` vaut vrai **si et seulement si** `cvss ≥ 9` ou `exploitee` ; une `VERSION` ne porte pas `correctif`.
   - **`contact-reponse@1`** gagne `correctifs` (≤ 4 JWS) : les manifestes `CORRECTIF` annoncés à l'instance (la « réponse
     quotidienne », AD-31). `contact.openapi.json` 1.5.0.
   - **La CI de publication** (`scripts/publication.ts`, `scripts/publier-version.ts`) : construit le manifeste d'une version
     ou des correctifs d'un avis, le juge, puis le signe par la clé `ci` donnée. Un correctif est **refusé avant toute
     signature** s'il porte une migration (`CORRECTIF_AVEC_MIGRATION` : un `migrer: true`, ou une migration absente de sa
     base), une perte, une autre version, un niveau qui ne monte pas, un service ou un interrupteur de plus ou de moins, une
     base sans liste de migrations, une majeure hors maintenance, ou deux correctifs pour une même majeure.
2. **`centrale-service`** : la publication d'un `CORRECTIF` exige sa base publiée (`422 BASE_NON_PUBLIEE`), une majeure en
   maintenance à l'heure de Money Vibes (`422 MAJEURE_HORS_MAINTENANCE`) et les migrations de sa base
   (`422 CORRECTIF_AVEC_MIGRATION`) ; elle **annonce** le correctif à chaque instance de la même `version` à un niveau
   inférieur (table `annonces_de_correctif`, une par instance et par correctif ; une instance qui y arrive plus tard est
   annoncée au tour suivant), ouvre le **ticket d'appel** de Money Vibes, envoie l'**e-mail au DSI** (et à Money Vibes) par
   notification-service (modèle `correctif-securite`), date **`prevenuLe`** quand l'e-mail du DSI est parti (§A-1) ; la
   réponse du contact porte `correctifs` pour un agent ≥ 0.7.0. Routes d'opérateur de simulation :
   `GET /api/centrale/v1/correctifs` (par avis : correctifs, majeures maintenues, **majeures sans correctif**, annonces et
   leurs envois) et `POST /api/centrale/v1/correctifs/tours` (`{ instant? }`).
3. **→ D (`notification-service`)** : le modèle système **`correctif-securite`** (e-mail, `fr`, et `en` comme
   `instance-silence`), au périmètre de `centrale-service` (`['instance-silence', 'correctif-securite']`). Contrat de la
   demande d'envoi (route directe `POST /api/v1/service/envois`, jeton de service de la centrale, `canal: 'email'`) :
   `cle: 'correctif-securite'`, `cleIdempotence: 'correctif-securite-<instanceId>-<version>-<niveauCorrectif>-<DSI|MONEY_VIBES>'`,
   variables (toutes des chaînes) `instanceId`, `version` (x.y.z), `niveauCorrectif`, `avis`, `critique` (`OUI` | `NON`),
   `cvss` (ex. `9.8`), `exploitee` (`OUI` | `NON`), `annonceLe` (ISO 8601 UTC) ; ni lien, ni secret, ni `organisationId`.
   Sans lui, l'envoi reste `REFUSE` (visible à `GET …/correctifs`) et `prevenuLe` reste vide : l'horloge de 72 heures (1194)
   ne part pas.
4. **Inchangés** : `etat-voulu@1`, `contact-requete@1`, l'exécuteur, les vecteurs, l'agent (0.6.0), le catalogue.

## Ce qui doit être vrai à la fin

| AC | Énoncé | Preuve |
|---|---|---|
| AC-1 | **Un correctif qui porte une migration est refusé par la CI** — avant toute signature, par code ; aussi un `migrer: true`, une perte, une autre version, un niveau qui ne monte pas, des services ou interrupteurs changés, une base sans migrations ; et par le schéma, chez tout lecteur | unitaires plateforme ; mutation |
| AC-2 | **Critique si CVSS ≥ 9 ou faille exploitée** : la CI le calcule, le schéma refuse un manifeste qui dit autre chose (8,9 non exploitée : non ; 9,0 : oui ; 2,0 exploitée : oui) | unitaires ; mutation |
| AC-3 | **Un `CORRECTIF` par majeure maintenue** : la CI refuse une majeure hors maintenance et deux correctifs d'une même majeure ; la centrale refuse une majeure hors maintenance et montre, par avis, les majeures maintenues sans correctif | unitaires plateforme et centrale |
| AC-4 | **Annonce dans la réponse quotidienne** : chaque instance de la version corrigée, à un niveau inférieur, reçoit le manifeste du correctif dans `correctifs` (agent ≥ 0.7.0 ; un agent 0.6.0 reçoit la réponse de 1192 à l'octet) ; une instance déjà au niveau n'en reçoit pas | unitaires centrale ; contrat du contact |
| AC-5 | **E-mail au DSI** (et à Money Vibes), ticket d'appel ouvert, `prevenuLe` daté quand l'e-mail du DSI est parti ; panne rejouée au tour, refus final gardé, sans adresse nommé | unitaires centrale (notifieur simulé) ; mutation |

## Décisions retenues par défaut (contestables)

- **D-1193-1 — Le correctif est un manifeste de version** (`nature: CORRECTIF`), pas un artefact d'un autre type : il passe
  par le même chemin (signature `ci`, publication, contact, dépôt, plan d'AD-11) et l'agent le reconnaît déjà comme un
  correctif (même `version`, niveau supérieur, D-1135-8). Un type JWS neuf aurait doublé la vérification chez trois lecteurs.
- **D-1193-2 — « Sans migration » se prouve contre la base** : `migrer: false` ne suffit pas (une image peut porter une
  migration sans la déclarer). Chaque service porte désormais `migrations` (les identifiants que la construction lit dans
  l'image) ; un correctif doit avoir, service par service, **exactement** les migrations de sa base, et sa base doit les
  porter (`BASE_SANS_MIGRATIONS` sinon : une version publiée avant 1193 ne peut pas recevoir de correctif sans être
  republiée avec ses listes). La CI juge, la centrale rejuge à la publication.
- **D-1193-3 — Critique** : `critique` est écrit par la CI et **lié par le schéma** à `cvss ≥ 9 ∨ exploitee` : aucun lecteur
  n'a à le recalculer, aucun ne peut lire une criticité qui contredit ses causes. `cvss` est un nombre de 0 à 10 (sans
  `multipleOf` : 9,3 n'est pas un multiple exact de 0,1 en flottant).
- **D-1193-4 — La CI de publication de cet incrément est l'étape de jugement et de signature** (des fonctions et un script
  appelés par le futur pipeline), pas un workflow GitHub : la clé `ci` de production n'est dans aucun dépôt (D-1135-16), et
  la construction des images, leur liste de composants, l'analyse de vulnérabilités et `cosign` restent nommées plus bas
  (1135). Les tests signent par la clé `ci` de TEST.
- **D-1193-5 — Qui reçoit l'annonce** : une instance dont la version (la version en service de son dernier rapport, sinon sa
  cible) est la `version` du correctif à un niveau inférieur. Une instance sur une autre `x.y.z` de la même majeure ne reçoit
  pas ce correctif (ce serait une montée de version) : la vue par avis la montre (`instancesNonCouvertes`). La version
  figée (critiques seulement) est de 1195 ; le gel (par fichier seulement) et les 72 heures sont de 1194.
- **D-1193-6 — Les correctifs ne sont rendus qu'à un agent ≥ 0.7.0** (`versionAgent`, AD-3) : l'agent 0.6.0 refuse une
  réponse qui porte un champ inconnu (copie fermée de `contrats-agent-v1.4.1`). 1194 livre l'agent 0.7.0 qui les lit
  (copie de `v1.5`) ; la centrale lui rend alors `correctifs`. D'ici là, une annonce n'est livrée à aucun agent
  (`livreeLe` vide), ce que la vue montre.
- **D-1193-7 — Client prévenu** (addendum §A-1) : le ticket d'appel de Money Vibes est ouvert par la centrale avec
  l'annonce (comme l'alerte de 1191 est le ticket) ; l'e-mail part au DSI et à Money Vibes (qui appelle) ; **`prevenuLe`** =
  l'instant où notification-service a accepté l'e-mail du DSI. Sans adresse de DSI, `SANS_ADRESSE` : le ticket reste, rien
  n'est daté (Money Vibes doit appeler et obtenir l'adresse). Une panne est rejouée au tour suivant ; un refus (4xx) est final.
- **D-1193-8 — Ce que la centrale rejuge** : base publiée, majeure en maintenance à la date de Money Vibes, migrations
  identiques à la base. Elle ne refuse pas un niveau inférieur à un niveau déjà publié (rien ne l'annonce : l'annonce prend
  le plus haut niveau par version).
- **D-1193-9 — Versions** : `contrats-agent-v1.5`, `contact.openapi.json` 1.5.0 ; `@prospera/signature` inchangée (0.1.0,
  écart de 1135) ; centrale recopiée à l'étiquette avant sa fusion ; l'agent n'est pas recopié (1194).

## Nommé pour plus tard

- **1194** : l'horloge de 72 heures depuis `prevenuLe`, le report unique de 7 jours au plus, l'application seule (essai,
  promotion, retour automatique), hors vagues, jamais retiré par un retour arrière, par fichier en gel ; l'agent 0.7.0
  (copie de `v1.5`) qui reçoit `correctifs` ; le bandeau « correctif annoncé » de la coque (A) lu dans l'état publié.
- **1195** : la version figée (`VERSION_FIGEE` : critiques seulement) et l'alerte au DG 90 jours avant la fin de maintenance.
- La **construction** des images, leur liste de composants, l'analyse de vulnérabilités (une critique bloque la signature),
  `cosign`, le workflow et la clé de production (1135, « Nommé pour plus tard ») ; la console (« publier un correctif »,
  A) sur des routes authentifiées de la centrale.
- Le marquage « appel passé » du ticket d'appel par un opérateur (la console).

## Livraison (2026-12-09)

Contrat annoncé avant le code (prospera-stories **#1380**, `main` `259ae0f`), livré avec les écarts ci-dessous.

| PR | Poussé → sur `dev` | Ce qu'elle porte |
|---|---|---|
| prospera-plateforme **#50** | `74eb945` → **`f7957f0`** (étiquette **`contrats-agent-v1.5`**) | `manifeste-version@1` (`nature`, `correctif`, `services[].migrations`, règles conditionnelles), `contact-reponse@1` + `correctifs`, `contact.openapi.json` 1.5.0, cas du contact ; `scripts/publication.ts`, `scripts/publier-version.ts` ; tests `publication.test.ts`, `contrats-agent.test.ts` ; README |
| centrale-service **#9** | `26ef7d1` → **`a7c01ef`** | copie à `contrats-agent-v1.5` ; `src/correctifs.ts` ; tables `annonces_de_correctif`, `envois_de_correctif` ; publication rejugée ; `correctifs` dans la réponse ; routes d'opérateur ; le tour de supervision annonce aussi ; `test/correctifs.test.ts` ; README |

Chaque PR : à jour sur `origin/dev` avant la fusion, `mergedAt` non nul, `headRefOid` = SHA poussé, diff vide entre la branche
et `dev` après le rejeu. L'étiquette est posée sur `f7957f0` ; la centrale est recopiée à elle avant sa fusion. Aucun des deux
dépôts n'a de workflow CI : fusion sur preuves locales (pratique de 1135 → 1191, confirmée par la session de groupe le 09/12).

### Preuves

- **Plateforme** (Node 25) : `npm test` **831/831**, `typecheck` vert ; mutations **18/18** (17 au premier tour ; le survivant —
  la migration neuve acceptée, rattrapée par la comparaison des listes sous un autre libellé — tué par un test du libellé du
  refus) : critique au-dessus de 9 seulement, exploitée ignorée, `migrer: true` accepté, migrations retirées ou réordonnées,
  non dites, niveau égal, perte, dernier jour de maintenance, services changés, base sans migrations, deux correctifs d'une
  majeure, version sans migrations, signature malgré un refus de schéma ; et sur la source du schéma, régénérée puis jugée
  (un cas nommé doit rougir) : criticité non liée, correctif qui migre, version qui porte un avis, correctif avec perte.
- **Centrale** (Node 25) : **139/139** (131 avant), `tsc` vert ; mutations **19/19** (16 au premier tour ; trois survivants —
  annoncer une instance déjà au niveau, réécrire `prevenuLe`, réécrire `livreeLe` — tués par un test et une assertion ajoutés).
- **Sans Docker** : ni module Nest, ni dépendance, ni Dockerfile ne changent ; la centrale tourne sous `node:sqlite`. Verrou
  Docker non pris.

### Écarts à la fiche

- **Les interrupteurs d'un correctif sont recopiés de sa base** (comme `version` et `finMaintenance`), jamais décrits : « un
  interrupteur de plus ou de moins » ne peut donc pas arriver, et n'a pas de code de refus.
- La centrale a un code de plus que l'annonce : **`422 BASE_SANS_MIGRATIONS`** (une base publiée avant 1193, sans listes de
  migrations, ne peut pas recevoir de correctif ; la CI le refuse aussi).
- Une instance dont la version n'a pas de correctif publié pour un avis, dans une majeure maintenue, est listée
  (`instancesNonCouvertes`), sans rien lui annoncer.
- **notification-service** : le modèle `correctif-securite` est pris par D le 09/12 (demande « → D ») ; d'ici sa fusion,
  l'envoi au DSI reste `REFUSE` et `prevenuLe` vide sur une vraie pile.

# STORY-1195 : Fin de maintenance et version figée (AD-30, FR-32)

Status: done — **livrée le 2026-12-09** : prospera-plateforme **#51** (`c6e3217`, `contrats-agent-v1.6`), agent-instance **#10**
(`166d73d`, `agent-0.8.0`), centrale-service **#11** (`e19cd76`) ; voir « Livraison ». Fiche écrite le 2026-12-09 par une sous-session du groupe B juste avant de coder (lot 8, n° 29 de B ;
`coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 29 ; identifiant réservé par le plan).

**Épic :** EPIC-152 (correctifs de sécurité et fin de maintenance) · FR-19, FR-21, FR-32 · AD-30 (maintenance, version
figée), AD-31 (correctifs critiques), AD-19 (la plateforme n'est jamais figée), AD-6 (horloge scellée)
**Dépôts :** `prospera-plateforme` (part « moteur » : étiquette neuve `contrats-agent-v1.6`, ajouts seuls),
`agent-instance` (0.8.0 : la version figée lue contre l'horloge scellée), `centrale-service` (la durée de 3 ans jugée à la
publication, la version figée dans ses décisions, l'alerte au DG à 90 jours) · **demande à D** : le modèle
`fin-de-maintenance` de `prospera-notification-service`
**Points :** 5 · **Dépend de :** STORY-1193 (correctifs, `critique`, `MAJEURE_HORS_MAINTENANCE` ; livrée), STORY-1194 (le
plan des correctifs, le gel par fichier, `HORS_PERIMETRE` rejoué ; livrée), STORY-1191 (les alertes et leurs envois ;
livrée), STORY-1135 (`finMaintenance` au manifeste, la cible ; livrée)
**Sources :** plan du lot 8 §2.2 (n° 29) et §6 (l. 434 : « B : 1193, 1195 → D (notification) ») ;
`epics-moteur-installation-2026-11-11.md` (EPIC-152) ; spine du moteur AD-30 ; fiche 1194 (« Nommé pour plus tard »). Code
relu sur `origin/dev` : centrale `5477d5f` (`correctifs.ts`, `supervision.ts`, `registre.ts`, `http.ts`, `main.ts`), agent
`6139280` (`promotion.ts`, `confiance.ts`, `versions.ts`, `appliquer.ts`, `http.ts`, `main.ts`), plateforme `f7957f0`
(`scripts/contrats-agent.ts`, `scripts/publication.ts`, `contrats/licence.schema.json`), notification-service `087ac2a` (ni
`correctif-securite` ni `fin-de-maintenance`).

---

## Pourquoi

AD-30 : chaque majeure a **3 ans de maintenance**, inscrits au manifeste. Une instance dont la licence ne couvre plus les
mises à jour (`miseAJour` passée) est **figée** : elle garde sa version et ne reçoit plus que les **correctifs critiques**,
tant que sa majeure est maintenue ; elle ne monte pas de version. Le DG d'une instance figée est **prévenu 90 jours avant**
la fin de maintenance de sa majeure : après, plus aucun correctif ne lui viendra.

## Ce qui existait déjà (relu avant la fiche)

| Déjà là | Où |
|---|---|
| `finMaintenance` (date) obligatoire au manifeste ; un correctif recopie celle de sa base | plateforme `manifeste-version@1`, `publication.ts` (1135, 1193) |
| Un correctif d'une majeure hors maintenance refusé à la publication (`MAJEURE_HORS_MAINTENANCE`), par la CI et par la centrale | `publication.ts`, centrale `correctifs.ts` (1193) |
| `miseAJour` (date) dans la licence signée et dans le contrat de l'instance à la centrale ; avancée par les faits de paiement | `licence.schema.json` ; centrale `faits-de-paiement.ts`, `emetteur.ts` |
| `versionFigee` dans l'état publié (FR-34), **toujours `false`** ; l'alerte `VERSION_FIGEE` aux administrateurs et au DG dans la matrice | plateforme `etat-publie` ; catalogue `lecture-etat-publie.service.ts` |
| Les alertes de la centrale (une par épisode, envois au DSI et à Money Vibes, rejoués sur panne) | centrale `supervision.ts`, `registre.ts` (1191) |
| `critique` porté par chaque annonce de correctif ; un `403 APPELANT_HORS_PERIMETRE` rejoué (`HORS_PERIMETRE`) | centrale `correctifs.ts` (1193, 1194) |

**Rien ne lit `miseAJour` contre une horloge** : ni l'agent (qui ne garde même pas la date de la licence acceptée), ni la
centrale. Aucune règle ne dit que `finMaintenance` vaut 3 ans, ni qu'elle est la même pour toutes les versions d'une majeure.

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

Interne au moteur (B), plus une demande à **D**. Aucun fait Kafka, aucun manifeste de module, aucun droit, rien au catalogue,
aucun fichier commun.

1. **`prospera-plateforme`** (étiquette neuve **`contrats-agent-v1.6`**, ajouts seuls) : `agent-executeur.openapi.json`
   **1.4.0** — l'attente de promotion gagne le code **`VERSION_FIGEE`** ; `GET /confiance` gagne `versionFigee`
   (facultatif : `{ figee, miseAJour, jour }`). Aucun autre contrat ne change (`contact-requete@1`, `contact-reponse@1`,
   `manifeste-version@1`, la licence : inchangés).
2. **`agent-instance` 0.8.0** (`versionAgent: agent-0.8.0`) : copie de `contrats-agent-v1.6` ; la version figée lue
   contre l'horloge scellée ; journal `VERSION_FIGEE` à chaque changement.
3. **`centrale-service`** :
   - publication d'une version (`POST /api/centrale/v1/versions`) : **`422 MAINTENANCE_NON_CONFORME`** (la première version
     d'une majeure ne promet pas 3 ans) et **`422 MAINTENANCE_DIVERGENTE`** (une autre version ou un correctif de la majeure
     ne porte pas sa date) ;
   - `PUT /api/centrale/v1/instances/{id}/version-cible` : **`409 VERSION_FIGEE`** pour une montée de version d'une
     instance figée ;
   - correctifs : une instance figée n'est ni annoncée, ni livrée, ni imposée pour un correctif **non critique** ; la vue
     `GET …/correctifs` gagne l'état d'horloge `VERSION_FIGEE` ;
   - l'alerte **`FIN_DE_MAINTENANCE`** (table des alertes de 1191 ; destinataires **`DG`** et `MONEY_VIBES`), visible au
     parc (`GET …/parc`, `alertesOuvertes`) ; le contrat d'une instance gagne `dg` (`{ email, langue? }`, facultatif,
     comme `dsi`) ; routes d'opérateur de simulation `GET /api/centrale/v1/maintenance` et `POST
     /api/centrale/v1/maintenance/tours` (`{ instant? }`).
4. **D** : la demande `fin-de-maintenance` (« Demandes », journal de B). **A** : rien à générer (routes d'opérateur et route
   interne de l'agent ; la console et le bandeau viendront sur des routes authentifiées). **C** : rien.

## Ce qui doit être vrai à la fin

| AC | Énoncé | Preuve |
|---|---|---|
| AC-1 | **3 ans par majeure, au manifeste** : la première version publiée d'une majeure promet 3 ans (à 31 jours près en deçà) ; toute autre version ou correctif de la majeure porte la même date ; sinon refus nommé, rien de publié | unitaires centrale ; mutation |
| AC-2 | **`VERSION_FIGEE` contre l'horloge scellée** : l'agent dit figée une instance dont le jour scellé dépasse `miseAJour` de la licence acceptée ; jamais l'agent de la plateforme ; la transition est journalisée une fois ; `/confiance` la rend | unitaires agent ; contrat ; mutation |
| AC-3 | **Correctifs critiques seulement** : figée, l'agent ne promeut qu'un correctif critique de la version du réel dont la majeure est maintenue ; toute autre montée attend `VERSION_FIGEE` ; le retour n'est jamais bloqué ; en gel, par fichier, les critiques seuls | unitaires agent ; mutation |
| AC-4 | **La centrale ne pousse rien d'autre** à une instance figée : ni correctif non critique (annonce, livraison, imposition), ni cible plus haute (`409 VERSION_FIGEE`) | unitaires centrale ; mutation |
| AC-5 | **Le DG prévenu 90 jours avant** la fin de maintenance de la majeure d'une instance figée : une alerte, un e-mail au DG et à Money Vibes ; pas avant 90 jours, pas pour une instance maintenue ni pour la plateforme ; levée si la licence est renouvelée ou la majeure change | unitaires centrale ; mutation |
| AC-6 | **Rejouable sans le modèle de D** : `403 APPELANT_HORS_PERIMETRE` ⇒ `HORS_PERIMETRE`, rejoué à chaque tour ; une panne est rejouée ; un autre 4xx est final | unitaires centrale |

## Décisions retenues par défaut (contestables)

- **D-1195-1 — Les 3 ans se jugent à la centrale, à la publication** (elle seule sait quelle version ouvre une majeure) :
  la **première version publiée** d'une majeure fixe sa fin de maintenance, entre la date de publication + 3 ans − 31 jours
  et la date de publication + 3 ans (la CI écrit la date à la construction ; la publication suit) ; sinon `422
  MAINTENANCE_NON_CONFORME`. Toute version ou correctif suivant de la majeure porte **la même date** (`422
  MAINTENANCE_DIVERGENTE`). La CI (`publication.ts`) n'est pas changée ici (nommé pour plus tard, avec le workflow de
  production, D-1193-4).
- **D-1195-2 — Figée, à l'agent** (AD-30 : « l'agent compare `miseAJour` de la licence à l'horloge scellée ») : figée quand le
  jour UTC de l'horloge scellée est **postérieur** à `miseAJour` (la date couverte compte) ; lue dans la licence acceptée
  (JWS déjà vérifié, gardé au magasin) ; sans licence, non figée ; l'agent de la plateforme ne l'est jamais (AD-19).
- **D-1195-3 — Ce qu'une instance figée laisse passer (agent)** : seul un **correctif critique** (`nature: CORRECTIF`,
  `critique: true`) de la version du réel, dont `finMaintenance` n'est pas passée au jour scellé, ouvre ou fait avancer un
  plan ; toute autre montée (version, correctif non critique) attend **`VERSION_FIGEE`** (attente nommée, journalisée une
  fois) ; un plan déjà ouvert qui n'est pas un correctif critique s'arrête avant sa prochaine étape en avant (il reprend si
  la licence est renouvelée) ; **le retour n'est jamais bloqué** ; la première installation n'est pas une montée : non
  touchée. En gel, le chemin par fichier de 1194 ne prend que les critiques.
- **D-1195-4 — La transition** : `VERSION_FIGEE` au journal de l'agent (`{ figee, miseAJour }`) quand elle change, au
  démarrage et à chaque tour, comme l'état de confiance ; `GET /confiance` rend `versionFigee`. Le fait
  `instance.etat.modifie` du spine n'existe pour aucun état d'instance (le gel non plus) : nommé pour plus tard, avec
  l'état publié de la partie A (le catalogue rend `versionFigee: false` en dur).
- **D-1195-5 — Figée, à la centrale** (sur l'heure de Money Vibes, pour ses propres décisions ; la même `miseAJour`, celle du
  contrat qui signe la licence) : une instance **`SITE`** dont le jour dépasse `contrat.miseAJour`. Ni annonce, ni
  livraison (`correctifs`), ni imposition d'un correctif **non critique** (état d'horloge `VERSION_FIGEE` dans la vue) ; une
  annonce critique suit 1194. `PUT …/version-cible` : `409 VERSION_FIGEE` pour toute cible plus haute que la version de
  l'instance qui n'est pas un correctif critique de cette version.
- **D-1195-6 — L'alerte au DG** (centrale, AD-30) : à chaque tour, pour une instance `SITE` figée dont la majeure de la
  version (en service au dernier rapport, sinon la cible) a une fin de maintenance connue (le manifeste publié de cette
  version) et qu'on est entre **fin − 90 jours et fin** : une alerte `FIN_DE_MAINTENANCE` (table des alertes de 1191,
  `depuis` = la date de fin, une par instance et par date), avec deux envois : **`DG`** (`contrat.dg.email` ;
  `SANS_ADRESSE` sinon) et `MONEY_VIBES` (`CENTRALE_ALERTES_EMAIL`). Levée quand l'instance n'est plus figée
  (`LICENCE_RENOUVELEE`) ou a changé de majeure (`MAJEURE_CHANGEE`). Après la fin, rien de neuf (la fenêtre N/N-1
  d'EPIC-156 prendra le relais).
- **D-1195-7 — Le modèle `fin-de-maintenance` de D, rejouable** (patron de D-1194-11) : demande à D ; d'ici là un `403
  APPELANT_HORS_PERIMETRE` met l'envoi en `HORS_PERIMETRE`, rejoué à chaque tour ; une panne (`EN_ECHEC`) aussi ; un autre
  4xx est final (`REFUSE`). Le tour de silence de 1191 n'envoie que ses alertes (`AGENT_MUET`), celui de la maintenance que
  les siennes. Variables (chaînes) : `instanceId`, `version`, `majeure`, `finMaintenance` (AAAA-MM-JJ), `joursRestants`,
  `miseAJour` (AAAA-MM-JJ) ; clé d'idempotence `fin-de-maintenance-<instanceId>-<finMaintenance>-<DG|MONEY_VIBES>`.
- **D-1195-8 — Le DG au contrat** : `dg` (`{ email, langue? }`) facultatif, comme `dsi` (1191) : semis ; la console l'écrira.
- **D-1195-9 — Routes d'opérateur de simulation** (patron de 1191, 1193) : `GET /api/centrale/v1/maintenance` (par instance
  `SITE` : `figee`, `miseAJour`, `version`, `majeure`, `finMaintenance`, `alerteDesLe`) et `POST
  /api/centrale/v1/maintenance/tours` ; le tour périodique de `main.ts` joue aussi la maintenance.
- **D-1195-10 — Versions** : `contrats-agent-v1.6` ; `agent-0.8.0` ; la centrale garde sa copie `v1.5` (elle ne lit pas
  `agent-executeur.openapi.json`). Ni module Nest, ni dépendance, ni Dockerfile : preuves sans Docker.

## Nommé pour plus tard

- « **Ni module ajouté** » d'une instance figée (FR-32) : l'installation sur site d'un module (EPIC-144) et le bouton
  « Installer » de la coque liront `versionFigee` dans l'état publié ; le fait `instance.etat.modifie` (D-1195-4).
- La règle des 3 ans dans la CI de publication (D-1195-1) ; la console : versions figées, alertes au DG (**A**) ; le bandeau
  de version figée de la coque (dossier `moteur`).
- La fenêtre N/N-1 et l'alerte « hors fenêtre » (EPIC-156).

## Livraison (2026-12-09)

Contrat annoncé avant le code (prospera-stories **#1392**, `main` `9c4764d`), livré conforme à l'annonce.

| PR | Poussé → sur `dev` | Ce qu'elle porte |
|---|---|---|
| prospera-plateforme **#51** | `35f0add` → **`c6e3217`** (étiquette **`contrats-agent-v1.6`**) | `scripts/contrats-agent.ts` (attente `VERSION_FIGEE`, `versionFigee` de `/confiance`, exécuteur 1.4.0) ; `contrats/agent/agent-executeur.openapi.json` régénéré ; un test ; README |
| agent-instance **#10** | `aecac07` → **`166d73d`** | copie `contrats-agent-v1.6` ; `agent-0.8.0` ; `src/executeur/version-figee.ts` (neuf) ; `promotion.ts` (figée : critiques seuls, `VERSION_FIGEE`) ; `http.ts` (`versionFigee`) ; `main.ts` (journal) ; `test/version-figee.test.ts` ; README |
| centrale-service **#11** | `db56105` → **`e19cd76`** | `src/maintenance.ts` (neuf : 3 ans, figée, alerte au DG, vue) ; `correctifs.ts` (figée : critiques seuls) ; `registre.ts` (`dg`, `FIN_DE_MAINTENANCE`, `DG`, envois par nature, `HORS_PERIMETRE` rejoué) ; `supervision.ts` ; `http.ts` (422, 409, routes) ; `main.ts` ; `test/maintenance.test.ts` ; README |

Chaque PR : à jour sur `origin/dev` avant la fusion, `mergedAt` non nul, `headRefOid` = SHA poussé, arbres identiques entre la
branche et `dev` après le rejeu. Aucun des trois dépôts n'a de workflow CI : fusion sur preuves locales, commentées sur chaque
PR (« Preuves locales (sans CI GitHub) »).

### Preuves

- **Plateforme** (Node 25) : `typecheck` vert ; `npm test` **833/833** ; contrats de l'agent 96/96, régénération sans écart ;
  mutation de la source **3/3**.
- **Agent** (Node 25) : `typecheck` vert ; `npm test` **190/190** (177 avant) ; mutations **16/16** (14 au premier tour ;
  survivants — une licence sans `miseAJour` lisible, la garde des étapes en avant — tués par deux cas ajoutés).
- **Centrale** (Node 25) : `typecheck` vert ; `npm test` **162/162** (150 avant) ; mutations **24/24**, plus deux survivants
  équivalents (gardes redondantes) retirés du code.
- **Sans Docker** : ni module Nest, ni dépendance, ni Dockerfile ne changent. Verrou Docker non pris.

### Écarts à la fiche

- Aucun écart de contrat.
- **D-1195-3** : un plan dont la cible change pendant l'attente de sa date est **abandonné même figé** (l'abandon ramène
  l'essai au réel : un retour) ; l'attente `VERSION_FIGEE` vient après.
- **D-1195-8** : `dg` n'est **pas** semé dans `semis/simulation.json` (le jeu croisé lit ce fichier) ; facultatif, écrit par
  la console plus tard ; sans lui, l'envoi au DG est `SANS_ADRESSE` et le ticket reste.
- Les manifestes de test de 1193/1194 portaient une fin de maintenance hors de la règle des 3 ans : dates ramenées au
  2029-12-01 (publication de test le 2026-12-09).
- **D n'a pas encore livré** `correctif-securite` ni `fin-de-maintenance` (notification-service `dev` `087ac2a` au 09/12,
  14:30) : sur une vraie pile, l'envoi au DG reste `HORS_PERIMETRE`, rejoué à chaque tour (D-1195-7).

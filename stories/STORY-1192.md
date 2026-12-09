# STORY-1192 : Désinstaller et réinstaller un module (FR-39)

Status: done (2026-12-09) — fiche écrite le 2026-12-08 par une sous-session du groupe B juste avant de coder (lot 8, n° 26 de B ;
`coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 26 ; identifiant réservé par le plan).

**Épic :** EPIC-144 (installer une offre en une action, par un seul point de décision) · FR-39, FR-3 · contrat de module C9
(« désinstaller ne supprime rien ; seul le chemin 1 rouvre un `REVOKED` ») · AD-23
**Dépôts :** `platform-catalog-service` (le moteur, partie A) ; `admin-panel` (le BFF : la route relayée pour la console) ;
`prospera-recette` (la recette `comptabilite`, rejouée sur la pile) · **lus, inchangés :** `prospera-comptabilite-service`
(sa garde de l'état publié), `prospera-plateforme` (matrice et `garde-etat-publie`)
**Points :** 5 · **Dépend de :** rien (plan) · **Suite :** écrans « désinstaller et réinstaller » de la console (A, S9)
**Sources :** plan du lot 8 §2.2 (n° 26 : « `MODULE_REQUIS_PAR` nomme le module qui en dépend ; la désinstallation garde
les données ; réinstaller les retrouve ; la garde refuse le module désinstallé ») ; `epics-moteur-installation-2026-11-11.md`
(EPIC-144 : « FR-39, désinstaller et réinstaller : `MODULE_REQUIS_PAR` ; réinstaller retrouve les données » ; décision 2 du
PO du 11/11 : écrans en S9, backend dans EPIC-144) ; PRD moteur FR-39, FR-3 (« la même règle vaut pour désinstaller : refus
`MODULE_REQUIS_PAR` (409) avec la liste des modules dépendants »), §3.1 (axe 2 `DESINSTALLE` ; état publié `DESINSTALLE` :
menu caché, garde 403 sauf l'export), FR-43 (export ouvert en `DESINSTALLE`), C9. Code relu sur `origin/dev` : catalogue
`fbb7fc3` (`src/installation/*`, `src/modules/entitlements/*`, `src/etat-publie/calcul.ts`, `resolution-des-dependances.ts`,
`octroi-par-abonnement.ts`, `effacement-d-essai.service.ts`), BFF `84f9d99` (`src/admin/installation/*`,
`src/admin/orgs/org-actions.*`), comptabilité (garde `COMPTABILITE_NOT_ENTITLED`), recette `5c66f19`.

---

## Pourquoi

Un client doit pouvoir retirer un module sans rien perdre, et le retrouver tel qu'il l'a laissé. Aujourd'hui, le seul
geste est le `DELETE /catalog/entitlements/{org}/{module}` d'avant le moteur : il passe le droit `REVOKED` sans regarder
qui dépend du module, laisse l'axe 2 à `INSTALLE` — et la réinstallation se heurte alors à `MODULE_DEJA_INSTALLE` —, et
le `PUT` de la console peut rouvrir ce `REVOKED` sans plan, contre C9.

## Ce qui existait déjà (relu avant la fiche)

- `verifierDesinstallation` (pure, `MODULE_REQUIS_PAR` + `requisPar` triés) dans `resolution-des-dependances.ts`
  (STORY-934) : **jamais appelée** par une route.
- L'axe 2 connaît `DESINSTALLE` (schéma `installations`) ; le calcul de l'état publié le rend `DESINSTALLE` ; la matrice
  figée (plateforme) et `garde-etat-publie` (copiée dans chaque service, dont la comptabilité et le paiement) refusent
  `DESINSTALLE` : 403 `<MODULE>_NOT_ENTITLED`, sauf l'export. **La garde est donc déjà prête** : il manquait le geste.
- `POST /api/v1/installations` accepte un module `DESINSTALLE` (seuls `INSTALLE` et `EN_INSTALLATION` sont refusés) ; mais
  sa clef d'idempotence dérivée de la demande rendait, pour la même demande, **l'ancien plan** — rien n'était rejoué.
- L'étape `OUVRIR` réécrit le droit à l'état absolu : sans configuration ni référentiels dans le plan ou le contrat, la
  calibration et les référentiels du droit désinstallé étaient **effacés** (`config: {}`, `$unset referentiels`).
- Une échéance soldée ne rouvre pas un `REVOKED` (`decisionDOctroi` : `INCHANGE`, `REVOQUE`) ; l'effacement d'un essai pose
  `DESINSTALLE` sans passer par le droit.

## Contrat annoncé avant la fusion (2026-12-08, « ⚠ Contrats » du journal de B)

- **Catalogue, `POST /api/v1/desinstallations`** (public `/api/instance/v1/desinstallations`), droit `entitlement:revoke`,
  corps `{ organisationId, module }` : `201` désinstallé, `200` déjà désinstallé (rejeu sans effet) ; corps rendu
  `{ organisationId, espace, module, etat: 'DESINSTALLE', desinstallationId, depuisLe, droit: { status, versionCode,
  referentiels? } }`. Refus `409`, rien d'écrit : `MODULE_REQUIS_PAR` (`modules` : les modules installés ou en installation
  qui en dépendent), `MODULE_NON_INSTALLE`, `INSTALLATION_EN_COURS` (`modules` : `{ module, planId }`),
  `MODULE_NON_DESINSTALLABLE` (`instance`).
- **Catalogue, `DELETE /api/v1/catalog/entitlements/{org}/{module}`** : même chemin, même réponse (le droit) ; un module
  installé est désinstallé par le moteur et gagne les refus `409 MODULE_REQUIS_PAR`, `MODULE_NON_DESINSTALLABLE`.
  `operationId` : `ConsoleEntitlementsController_revoke_v1` (comme le `PUT` depuis 945).
- **Catalogue, `PUT …/entitlements/{org}/{module}`** : `409 MODULE_DESINSTALLE` pour un statut autre qu'`ACTIVE` sur un
  module désinstallé.
- **BFF, `POST /api/v1/admin/orgs/{orgId}/desinstallations`** (`entitlement:revoke`), corps `{ module }` : relaie la route
  du catalogue ; codes du moteur relayés avec `details.modules` (`MODULE_REQUIS_PAR`, `MODULE_NON_INSTALLE`,
  `MODULE_NON_DESINSTALLABLE`, `MODULE_DESINSTALLE`) ; le `DELETE …/entitlements/{module}` relaie les mêmes refus.
- **Aucun fait Kafka neuf, aucun manifeste changé** : `entitlement.changed` (`REVOKED`) et `etat-publie.changed`
  (`DESINSTALLE`) disent déjà la désinstallation. **A** : types à générer du BFF (une route neuve). **C, D** : rien.

## Ce qui doit être vrai à la fin

| AC | Critère | Preuve |
|---|---|---|
| AC-1 | Désinstaller un module dont un module installé (ou en installation) dépend est refusé `409 MODULE_REQUIS_PAR`, les dépendants nommés, rien d'écrit | unitaires, socle (vrai MongoDB) |
| AC-2 | La désinstallation ne supprime rien : axe 2 `DESINSTALLE`, droit `REVOKED` avec sa version, sa configuration et ses référentiels ; l'offre et les données du module restent | unitaires, socle, recette |
| AC-3 | L'état publié passe `DESINSTALLE` ; la garde du module refuse (403 `COMPTABILITE_NOT_ENTITLED` sur la pile) | socle, recette |
| AC-4 | Réinstaller (chemin 1, un plan neuf même pour la même demande) retrouve la configuration et les référentiels du droit, et le module retrouve ses données | unitaires, socle, recette |
| AC-5 | Aucun chemin hors d'un plan ne rouvre un `REVOKED` (le `PUT` de la console) | unitaires, invariant `aucun-active-hors-du-moteur` |
| AC-6 | La console a sa route par le BFF, refus relayés avec leur code | BFF unitaires, recette (voie console) |
| AC-7 | Preuves : tests par chemin, lint, `tsc`, build, mutations ; Node 24 (étage `verification`) ; pile `grp-b-recette` | « Livraison » |

## Décisions retenues par défaut (contestables)

- **D-1192-1 — Une route du moteur** : `POST /api/v1/desinstallations`, à côté de `/offres` et `/installations`, gardée par
  `entitlement:revoke` (le droit de l'opérateur qui retirait un module). Aucun droit neuf : un droit dédié viendra avec les
  écrans de S9 si A le demande (« → D », `auth-service`).
- **D-1192-2 — Le `DELETE` d'avant le moteur passe par lui**, comme le `PUT` en STORY-945 : servi par
  `ConsoleEntitlementsController` ; un module installé (ou déjà désinstallé) se désinstalle par le moteur, mêmes refus ;
  un droit sans module installé (pas encore installé, en installation) se révoque comme avant (aucune régression).
- **D-1192-3 — `MODULE_REQUIS_PAR` compte les dépendants `INSTALLE` et `EN_INSTALLATION`** (aucun orphelin, FR-3), par les
  dépendances dures (`depends`) des manifestes en vigueur ; `enrichiPar` ne bloque pas. Les dépendants, triés, vont dans
  `modules` (le champ que le filtre et le BFF laissent passer). `409`, comme le PRD.
- **D-1192-4 — Une transaction** : la ligne de l'axe 2 (filtrée sur `INSTALLE` contre la course), le droit `REVOKED` (rien
  d'autre ne change sur lui) et son `entitlement.changed`, puis l'état publié. Si l'axe 2 a bougé entre la lecture et
  l'écriture : relu une fois, puis `409 INSTALLATION_EN_COURS`.
- **D-1192-5 — Aucun fait neuf** : `entitlement.changed` (`REVOKED`) et `etat-publie.changed` (`DESINSTALLE`) le disent ;
  les gardes le refusent déjà. Aucun manifeste ne change, aucune recopie au catalogue.
- **D-1192-6 — L'offre n'est pas touchée** : le module reste souscrit (la réinstallation passe le point de décision sans
  nouvelle souscription) ; les acquis du contrat non plus.
- **D-1192-7 — Réinstaller = chemin 1** (`POST /installations`). L'étape `OUVRIR` d'un module dont le droit est `REVOKED`
  reprend sa configuration (la calibration) et ses référentiels quand ni le plan ni le contrat n'en portent ; le palier
  payé (`dossiersMax`) passe par-dessus la configuration ; la version est celle du plan (manifeste en vigueur) ; terme et
  échéance du droit restent (le complément du contrat les remplace s'il existe).
- **D-1192-8 — La clef d'idempotence dérivée d'une réinstallation porte la désinstallation** (`<module>:<desinstallationId>`
  des modules demandés qui sortent de `DESINSTALLE`) : la même demande, après une désinstallation, est un plan neuf ;
  rejouée pendant la même désinstallation, le même plan. Sans réinstallation, la clef est celle d'avant (aucun plan
  existant ne change de clef). Une clef fournie (`cle`, `Idempotency-Key`) reste celle du client.
- **D-1192-9 — Le `PUT` de la console ne réécrit jamais un droit `REVOKED`** : une sanction sur un module désinstallé rend
  `409 MODULE_DESINSTALLE` ; un `ACTIVE` suit la voie d'un module pas installé (`INSTALLATION_PAR_LE_MOTEUR`, ou le plan
  transitoire `CONSOLE_PUT`). Un axe 2 resté `INSTALLE` sous un droit `REVOKED` (un `DELETE` d'avant 1192) n'est plus
  réécrit directement ; une désinstallation le remet d'aplomb (`DESINSTALLE`).
- **D-1192-10 — Les autres refus** : `instance` (`MODULE_NON_DESINSTALLABLE`) ; pas installé (`MODULE_NON_INSTALLE`) ; en
  installation (`INSTALLATION_EN_COURS` avec le plan à reprendre) ; déjà désinstallé : `200`, la même vue.
- **D-1192-11 — Pas de collection ni de champ neufs** (aucune migration) : l'identifiant `desinstallation:<uuid>` est rangé
  comme `planId` de la ligne de l'axe 2 ; l'auteur va au journal applicatif. `instance.journal@1` n'est pas encore émis.
- **D-1192-12 — BFF** : `POST /api/v1/admin/orgs/{orgId}/desinstallations` relaie ; l'organisation vient de l'URL ; les
  refus du moteur passent par `rethrowDecisionDuMoteur` (liste fermée + `details`), le `DELETE` aussi désormais.
- **D-1192-13 — Preuve de bout en bout sur la recette `comptabilite`** (déjà jouée sur la pile, une écriture validée) :
  désinstaller par la console, voir la garde refuser, réinstaller par un plan sans référentiel demandé, retrouver le droit
  et l'écriture.

## Livraison (2026-12-09)

- **platform-catalog-service #135** (`dev` **`f8ce638`**, `headRefOid` `4e4ae8a`) ; **prospera-admin-panel-service #51**
  (`dev` **`9267c55`**, `headRefOid` `9cd6bdf`) ; **prospera-recette #42** (`dev` **`0964abc`**, `headRefOid` `faf2ff0`) ;
  fusions en rebase, arbres identiques (le catalogue contre la branche rebasée sur `dev` `58bffc9` et éprouvée). Annonce et
  fiche avant la fusion : stories #1347 (`main` `13c59ff`).
- **Preuves** : Node 25 — catalogue 1 932/1 933 (rouges : les trois suites Kafka du poste, binding Confluent —
  `app-cablage`, `kafka-producer`, `outbox-relay`) ; `installation`, `entitlements`, `manifeste`, `openapi` 415/415 sur
  l'arbre rebasé final ; BFF 839/839 (52 suites), e2e 186/186, `tsc` 0 ; mutation manuelle 17/17 (16 au premier tour ; le
  survivant — la clef dérivée toujours étendue — tué par un test qui prouve la clef d'avant 1192 inchangée sans
  réinstallation). Node 24 (étage `verification`) : 1 943/1 944 (1 ignoré), 113/114 suites — `src/openapi.spec.ts` rouge
  **sur `dev` aussi** (il importe `test/`, que `.dockerignore` écarte de l'étage) ; le lint Node 24 a trouvé deux
  assertions inutiles dans le spec neuf (masquées en local par le bruit `␍`), corrigées (`it.each` typé) ; le build Node 24
  passe dans l'image de la pile. Socle `grp-b` (vrai MongoDB en jeu de réplicas) : intégration `installation` 10/10.
- **Recette croisée** `comptabilite` sur pile `grp-b-recette` neuve (catalogue et BFF des branches, le reste de `dev`) :
  **7/7** — les cinq d'avant, plus AC-1 → 4 (désinstallée par la console via le BFF : `201`, rejeu `200`, état publié
  `DESINSTALLE`, la garde de la comptabilité refuse `COMPTABILITE_NOT_ENTITLED`, droit `REVOKED` gardé avec ses
  référentiels ; `instance` → `409`) et AC-5 → 6 (réinstallée par un plan sans référentiel demandé : droit `ACTIVE`,
  `SYSCOHADA` retrouvé, source `moteur:<plan>`, `EN_SERVICE`, l'écriture validée d'avant est là).
- **Garde des manifestes contre `main` à jour** : rouge sur `missions` seul — 0.6.0 annoncée par la STORY-1184 de C, pas
  encore recopiée ; 1192 ne touche aucun manifeste.
- **Verrou Docker** (08/12 → 09/12) : 13:49 → 14:12 (socle, Node 24) ; 15:15 → 16:15 (pile coupée par la limite pendant
  la construction, rien d'éprouvé) ; constructions par lots 17:33 → 18:01, 22:52 → 23:13, 23:16 → 23:19, 23:50 → 23:51,
  23:58 → 00:08 ; recette 00:43 → 00:54 et 00:58 → 01:08 (la seconde passe, relancée par erreur, a repris le verrou sans
  les 3 min et avant le tour de D). Rendu, aucun conteneur `grp-b`.

## Nommé pour plus tard

- **Rejouer les migrations manquées** après une ou plusieurs versions majeures, et le refus nommé si l'une ne le permet pas
  (FR-39, point 4) : avec les migrations et interrupteurs du moteur (EPIC-151, 152).
- **Une échéance soldée ne prolonge pas un module désinstallé** (`INCHANGE`, `REVOQUE`) : réinstallé après son échéance,
  il revient avec son ancien terme (`PREAVIS` ou `LECTURE_SEULE`) si aucun acquis ne porte la période payée. Question au PO
  (Q-B-L8-4).
- **Réinstaller dans un essai effacé** (FR-33) : l'essai lit le droit `REVOKED`, l'état reste `DESINSTALLE` ; aucun refus
  nommé encore.
- **Écrans S9** (A) : désinstaller et réinstaller dans la console, par la route du BFF (débloquée).
- L'étage `verification` du catalogue n'a pas `test/` : `src/openapi.spec.ts` y est rouge (compilation et lint) depuis
  CORRECTIFS-6. À corriger dans le `Dockerfile` ou en déplaçant l'aide.
- `test/entitlements.e2e-spec.ts` du catalogue est rouge sur `dev` avant 1192 (l'injection de `PublicationDesManifestes`
  manque au module de test) : non touché.

# STORY-1343 : une installation interrompue reprend seule

Status: code (écrite par le groupe A en relais de B). Contrat approuvé par B le 2026-12-25, avant le code, avec quatre compléments ; fiche écrite le même jour.

**Complexité :** forte (écritures concurrentes sur un même plan, transactions MongoDB, cinq dépôts)

**Dépôts :** `prospera-platform-catalog-service` (le moteur), puis une petite PR dans `prospera-balance-service` (balance et conseil), `prospera-fiscal-service` (declarations), `prospera-comptabilite-service` et `prospera-bilan-service` (bilan et consolidation).
**Source :** point 13 des arbitrages du groupe B (2026-12-23). **Dépend de :** STORY-944 (le moteur), 945 (le `PUT` de la console), 1080 (les vérifications d'installation), 1192 (la réinstallation), 1137 (l'ouverture d'un essai). **Ancrage :** PRD FR-4 à FR-7, FR-39, FR-40.

---

## Pourquoi

Quand un service ne répondait pas pendant quelques secondes, l'installation d'un module s'arrêtait et attendait qu'une personne de la console la relance. Le cabinet lisait « en cours d'installation », sans fin.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Une panne passagère se rejoue seule : 6 essais (15 s, 1, 5, 15, 20, 20 min, ± 10 %) ; la liste des pannes passagères est fermée, tout le reste attend un humain | tests, mutations |
| AC-2 | Rien n'attend en mémoire : l'heure du prochain essai est au plan, le bail est rendu, un redémarrage ne perd ni ne consomme d'essai ; les autres modules du plan continuent | tests, MongoDB réel |
| AC-3 | Au sixième échec : plan `EN_ATTENTE`, ligne `INSTALLATION_INCIDENT` au journal, tête de la liste « à suivre » | tests, mutation |
| AC-4 | « Réessayer » rouvre six essais et ne rejoue que les étapes arrêtées ; une étape finie au même instant n'est jamais rejouée | tests, mutations, MongoDB réel |
| AC-5 | « Réessayer » : la console (`entitlement:grant`), ou un membre qui détient `instance:mise-a-jour:planifier`, pour sa seule organisation ; un plan d'une autre organisation est un 404 | e2e, mutations |
| AC-6 | Une réinstallation coupée pendant l'ouverture garde sa configuration et ses référentiels, avec un seul `entitlement.changed` | tests, mutation, MongoDB réel |
| AC-7 | Un droit suspendu pendant l'installation l'arrête (`DROIT_SUSPENDU`) ; seule la console lève la sanction ; une nouvelle sanction arrête de nouveau | tests, mutations, MongoDB réel |
| AC-8 | Un module sorti de l'offre et des acquis ne s'ouvre pas (`MODULE_HORS_OFFRE`) | tests, mutation |
| AC-9 | L'effacement d'un essai arrête ses plans pour de bon (`ESSAI_CLOS`) | tests, mutations |
| AC-10 | Le cabinet ne lit aucun texte technique ; l'opérateur lit la raison, le statut et le détail | tests |
| AC-11 | Une vérification qu'une panne empêche de mesurer rend 503, jamais ROUGE ni 500, dans balance, conseil, declarations, comptabilité, bilan et consolidation | tests, mutations |

## Décisions

Arbitrées par le PO (point 13) : les délais, la liste des pannes passagères, l'attente après la dernière. Tranchées par B dans le contrat :

- Le jeton du moteur indisponible n'est passager que pour `AUTH_INJOIGNABLE`, `DELAI_DEPASSE`, `HTTP_429`, `HTTP_502`, `HTTP_503` et `HTTP_504`.
- Un 500 reste un arrêt de fond : ce sont les modules qui rendent 503 sur une panne.
- `SERVICE_NON_CONFIGURE` n'est jamais relancé seul.
- Texte rouge de l'écran : « Un service de Prospera n'a pas répondu pendant une heure. Vous pouvez réessayer. »

Retenues par défaut (contestables) :

- **D-1343-1** : l'effet d'une étape (droit, axe 2, état publié) et sa fin s'écrivent dans **une seule transaction**. Coupée, l'étape n'a rien fait ; finie, elle n'est jamais rejouée. Le contrat proposait de reconnaître un droit déjà ouvert par le plan ; ce n'est plus nécessaire.
- **D-1343-2** : le plan porte une `revision`. « Réessayer », la levée et la clôture relisent et recommencent si le plan a changé entre-temps.
- **D-1343-3** : la levée d'une sanction est notée au plan avec la date du droit suspendu. `OUVRIR` relit cette date dans sa transaction. Une nouvelle sanction change la date : elle arrête de nouveau.
- **D-1343-4** : le `PUT … ACTIVE` de la console lève la sanction et attend le résultat du plan. Si le plan ne finit pas, il rend 409 `INSTALLATION_INACHEVEE` et la levée reste acquise.
- **D-1343-5** : un cabinet ne relance pas un arrêt que la console décide (`DROIT_SUSPENDU`, `MODULE_HORS_OFFRE`, `ESSAI_CLOS`) : 409 `REPRISE_PAR_LA_PLATEFORME` s'il ne reste que cela.
- **D-1343-6** : une coupure de la base est reconnue par le nom de l'erreur. S'y ajoute l'abandon d'une commande que mongoose gardait en attendant la connexion, reconnu par son message : il n'a pas de nom à lui.
- **D-1343-7** (bilan) : `consommateurs-actifs` demande d'abord à Kafka s'il répond ; sinon 503, un consommateur bloqué compris. Au retour de Kafka, l'essai suivant dit ROUGE.
- **D-1343-8** (bilan) : le registre des consommateurs garde l'heure du premier arrêt, relances ratées comprises. Hors de son groupe depuis moins de **deux minutes**, un consommateur est en train de revenir : 503. Au-delà : ROUGE. Deux minutes couvrent quatre relances au recul maximal (30 s). Le code s'y prêtait : une table de plus dans le registre.
- **D-1343-9** (declarations) : bilan injoignable, trop lent, en 429/502/503/504 ou dégradé rend 503 `BILAN_INDISPONIBLE`. Un jeton refusé, un 404, un 500 ou un corps hors contrat restent ROUGE. Limite : un consommateur de bilan bloqué pour de bon le rend aussi « dégradé » ; l'installation attend alors un humain au bout d'une heure, au lieu de tout de suite.

## Constat par module

| Module | Une panne rendait | Corrigé | Clef `planId:numero` |
|---|---|---|---|
| `balance` | 500 (MongoDB, registre des référentiels) | 503 | reçue, jamais exigée ; aucune réponse gardée |
| `conseil` (dans balance) | 500 (MongoDB) ; `gate-conseil` ne dépend de rien | 503 | idem |
| `declarations` (fiscal) | **ROUGE** si bilan ne répondait pas ; 500 (MongoDB) ; stockage des paquets déjà en 503 | 503 | idem |
| `comptabilite` | 500 (MongoDB) | 503 | idem |
| `bilan` | **ROUGE** si Kafka était coupé ; 500 (MongoDB, registre des référentiels) | 503 | idem |
| `consolidation` (dans bilan) | 500 (MongoDB) ; `gate-consolidation` ne dépend de rien | 503 | idem |

**La clef** (complément 4 de B) : aucun de ces modules ne garde une réponse sous `planId:numero`. Une vérification mesure et n'écrit rien ; rejouée, elle mesure de nouveau. Rien à corriger.

**Non lus** : les autres modules du catalogue, et ce que rend chaque service quand les clés publiques d'auth sont injoignables pendant la vérification du jeton.

`notification` (STORY-1354) : sans adresse, ou en 404, l'arrêt est de fond. Le service mis à jour et son adresse posée, « Réessayer » finit le plan.

## Contrat (catalogue, tout est additif)

| Route | Qui | Rend |
|---|---|---|
| `POST /api/v1/installations/{planId}/reprendre` | console `entitlement:grant`, ou membre `instance:mise-a-jour:planifier` de l'organisation du plan | 202, le plan |
| `GET /api/v1/installations/a-suivre` | `org:read` | les étapes arrêtées : incidents, puis arrêts de fond, puis essais programmés |
| `GET /api/v1/installations/suivi/{organisationId}` | console `org:read`, ou membre `instance:bilan:consulter` de l'organisation | par module : `voyant`, `etat`, essai et heure du prochain, `action` du module, `peutReessayer` |

`etat` : `EN_COURS`, `NOUVEL_ESSAI`, `ATTEND_UN_MODULE`, `ACTION_REQUISE`, `INCIDENT_PROSPERA`, `ATTEND_PROSPERA`, `TERMINE`.

**Refus :** `DROIT_REPRISE_REQUIS`, `DROIT_BILAN_REQUIS`, `ORGANISATION_HORS_JETON` (403) ; `PLAN_INCONNU` (404) ; `PLAN_TERMINE`, `ESSAI_CLOS`, `REPRISE_PAR_LA_PLATEFORME`, `INSTALLATION_EN_COURS` (409).
**Codes neufs des modules (503) :** `DEPENDANCE_INDISPONIBLE`, `BILAN_INDISPONIBLE` ; `REFERENTIEL_UNAVAILABLE_TRANSIENT` existait.
**Réglage :** `INSTALLATION_BALAYAGE_MS` (5 000 par défaut). Aucune migration : champs facultatifs.

## Livraison

| PR (en brouillon) | Tête | Relue par |
|---|---|---|
| catalogue #163, base `dev` | `601c4dd` | B |
| balance #228, base `dev` | `2b45b5d` | B |
| fiscal #119, base `dev` | `5e54af3` | B |
| comptabilité #90, base `dev` | `b2dcd65` | B |
| bilan #253, base `c-debit-et-kafka` (#241) | `3458d5d` | C |

**Ordre de fusion :** catalogue #160, puis catalogue #163 ; bilan #241, puis bilan #253. Balance, fiscal et comptabilité quand elles sont prêtes, avant ou après le catalogue : sans elles, une panne d'un module s'arrête comme aujourd'hui.

**Joué** avec l'outil léger, sans types ni e2e : les tests purs de la story et 41 mutations, toutes tuées (catalogue 21, bilan 8, comptabilité 5, fiscal 4, balance 3). **Pas encore joué** : types, eslint, suites complètes, e2e et builds (lots déposés) ; `test/installation.integration-spec.ts` du catalogue sur un vrai MongoDB (écrit, Docker arrêté pour maintenance).

## Reste, hors de cette fiche

- Les écrans : le cabinet (« Nouvel essai à 14 h 32 », « Réessayer »), par A ; la console et son BFF (liste « à suivre », levée d'une sanction), par D.
- Une alerte à l'opérateur (e-mail ou notification) : le catalogue n'a aucun canal. D'ici là, l'écran ne dit pas « l'équipe est prévenue ».

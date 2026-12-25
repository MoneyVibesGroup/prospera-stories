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
| AC-7 | Un droit suspendu pendant l'installation l'arrête (`DROIT_SUSPENDU`), réinstallation comprise ; seule la console lève la sanction ; une nouvelle sanction arrête de nouveau ; un `DELETE` pendant l'installation est refusé (409 `INSTALLATION_EN_COURS`) | tests, mutations, MongoDB réel |
| AC-8 | Un module sorti de l'offre et des acquis ne s'ouvre pas (`MODULE_HORS_OFFRE`) | tests, mutation |
| AC-9 | L'effacement d'un essai arrête ses plans pour de bon (`ESSAI_CLOS`) | tests, mutations |
| AC-10 | Le cabinet ne lit aucun texte technique ; l'opérateur lit la raison, le statut et le détail | tests |
| AC-11 | Une vérification qu'une panne empêche de mesurer rend 503, jamais ROUGE ni 500, dans balance, conseil, declarations, comptabilité, bilan et consolidation | tests, mutations |
| AC-12 | Un plan qui a attendu ne reprend ni un module qu'un autre plan a ouvert, ni un module désinstallé depuis sa demande | tests, mutations, MongoDB réel |
| AC-13 | Redis n'est jamais appelé dans une transaction : muet, il ne retient ni une ouverture ni une réponse à la console, ni l'ouverture d'un essai ; les tâches non posées le sont au démarrage suivant | tests, mutations |
| AC-14 | Suspendre un droit, puis lever la sanction, ne perd ni sa configuration ni ses référentiels | tests, mutations |
| AC-15 | Une installation sans objet (module désinstallé depuis, ou installé par un autre plan) sort seule de « à suivre » et reste dans l'historique avec sa raison ; elle ne cache aucune autre ligne | tests, mutations, MongoDB réel |
| AC-16 | Un module tenu par une autre installation : la ligne attend, sans « Réessayer » ; l'autre échoue, « Réessayer » reprend le module et l'ouvre | tests, mutations, MongoDB réel |
| AC-17 | « Classer » : administrateur de la plateforme seul, motif obligatoire, tracé (qui, quand, motif), sans effet sur le module ni le droit ; 409 si le plan tient un module `EN_INSTALLATION` ; un plan classé n'empêche plus un `DELETE` | tests, e2e, mutations, MongoDB réel |
| AC-18 | Un plan arrêté faute d'heure de référence paraît dans « à suivre », et en sort quand il repart | tests, mutations |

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
- **D-1343-5** : un cabinet ne relance pas un arrêt que la console décide (`DROIT_SUSPENDU`, `MODULE_HORS_OFFRE`, `ESSAI_CLOS`, puis les deux codes de D-1343-11) : 409 `REPRISE_PAR_LA_PLATEFORME` s'il ne reste que cela.
- **D-1343-6** : une coupure de la base est reconnue par le nom de l'erreur. S'y ajoute l'abandon d'une commande que mongoose gardait en attendant la connexion, reconnu par son message : il n'a pas de nom à lui.
- **D-1343-7** (bilan) : `consommateurs-actifs` demande d'abord à Kafka s'il répond ; sinon 503, un consommateur bloqué compris. Au retour de Kafka, l'essai suivant dit ROUGE.
- **D-1343-8** (bilan) : hors de son groupe depuis moins de **deux minutes**, un consommateur est en train de revenir : 503. Au-delà : ROUGE. Le registre garde l'heure du premier arrêt, et les deux minutes ne comptent que le temps où **Kafka répond** (relecture de C) : après une longue panne, le consommateur a encore deux minutes pour revenir. Tant qu'un consommateur est arrêté, le broker est interrogé toutes les 15 s, et son silence fait repartir le compte. Les relances ratées ne suffisaient pas : sans broker, un seul essai de connexion du client de Confluent 1.11 peut durer plus d'une minute.
- **D-1343-9** (declarations) : bilan injoignable, trop lent, en 429/502/503/504 ou dégradé rend 503 `BILAN_INDISPONIBLE`. Un jeton refusé, un 404, un 500 ou un corps hors contrat restent ROUGE. Limite : un consommateur de bilan bloqué pour de bon le rend aussi « dégradé » ; l'installation attend alors un humain au bout d'une heure, au lieu de tout de suite.

Après la relecture de B (25/12) :

- **D-1343-10** : le moteur n'annule jamais un geste de la console. Un module qu'un plan ouvrira encore (inscrit ou non, plan en jeu, en attente ou relançable) refuse le `DELETE` (409 `INSTALLATION_EN_COURS`, avec le plan) et accepte `PUT … SUSPENDED`, même sur un droit `REVOKED`. La sanction garde la configuration et les référentiels qu'elle ne porte pas.
- **D-1343-11** : un plan s'arrête (`MODULE_TENU_PAR_UN_AUTRE_PLAN`) si un autre plan a ouvert ou installe le module, et (`MODULE_DESINSTALLE_DEPUIS`) si le module a été désinstallé après sa demande. Un cabinet ne relance ni l'un ni l'autre.
- **D-1343-12** : à chaque `INSCRIRE` et `OUVRIR`, les dépendances sont relues dans la transaction, celles du plan et celles installées avant lui. Absente : `MODULE_DEPENDANCE_MANQUANTE` ; réinstallée, « Réessayer » finit.
- **D-1343-13** : le `detail` d'une vérification refusée porte le code et le message du module. Adresses, URL et jetons en sont retirés. Le cabinet ne lit toujours pas `detail`.
- **D-1343-14** : une réponse 200 coupée pendant sa lecture est une panne passagère ; un 401 du module aussi (le jeton gardé est oublié, l'essai suivant en présente un neuf). Un 401 d'auth reste de fond.
- **D-1343-15** : les tâches d'échéance (Redis) se posent après la validation de la transaction, sans être attendues. Un échec va au journal, sans adresse. Le démarrage les repose toutes ; un module illisible n'y arrête plus les autres.

Après la relecture de C (25/12) :

- **D-1343-16** (bilan #253, balance #229) : une seule sonde Kafka par service. `HealthModule` l'exporte, le module C13 l'importe. `/health`, la santé C13 et `consommateurs-actifs` partagent ainsi son client et sa vérification.

Seconde relecture de B (25/12), dans #163 :

- **D-1343-17** : la sanction et sa levée gardent la configuration et les référentiels que la demande ne porte pas, module installé compris. `config: {}` explicite vide la configuration. `ACTIVE` sur un droit `ACTIVE` reste un état absolu.
- **D-1343-18** : ouvrir, prolonger ou signer un essai n'attend pas Redis. L'effacement l'attend cinq secondes au plus ; le journal dit `TACHES_RETIREES` ou `TACHES_NON_RETIREES`.

Sortir de « à suivre » : textes et règles arbitrés par Fable (point 4 du PO, 25/12), conditions de B. Choix faits en écrivant :

- **D-1343-19** : la sortie automatique se **calcule à la lecture**, sur l'axe 2 et le plan qui tient le module ; rien n'est écrit sur le plan arrêté. L'axe 2 garde la date de la dernière désinstallation, même quand le module se réinstalle : une demande plus ancienne reste sans objet.
- **D-1343-20** : « redevient à réessayer si l'autre échoue » demandait un changement du moteur. Jusque-là, « Réessayer » s'arrêtait de nouveau sur `MODULE_TENU_PAR_UN_AUTRE_PLAN`. Il **reprend** maintenant le module, si l'autre plan est arrêté sur ce module et seulement après le geste d'un humain : jamais par un essai automatique, jamais à une installation qui avance. L'autre plan, relancé ensuite, trouve le module tenu.
- **D-1343-21** : si le module sans objet en portait un autre dans le même plan, cet autre ne s'ouvrira plus par ce plan. Il paraît alors à sa place (`DEPENDANCE_SANS_OBJET`), au lieu de disparaître sans être installé. Une nouvelle demande l'installe, et la ligne sort.
- **D-1343-22** : « Classer » demande le rôle `PLATFORM_ADMIN`, et non `entitlement:grant`, que porte aussi la Direction générale. Aucune permission existante ne désigne l'administrateur seul.
- **D-1343-23** : un plan qui avance encore seul ne se classe pas (409 `INSTALLATION_EN_COURS`). Classé deux fois, il garde le premier motif. Sans heure de référence, 503 : le classement ne se date pas sur l'horloge du serveur.
- **D-1343-24** : la même demande, faite après un classement et sans clef fournie, crée un plan neuf. Sinon elle rendrait le plan classé, qui ne repart plus. Avec une clef fournie, le plan classé est rendu.
- **D-1343-25** : un plan classé quitte aussi le suivi du cabinet.

Les écrans (textes tranchés par Fable, 25/12) :

- **D-1343-26** : un module dont la dépendance n'arrivera plus se lit `DEPENDANCE_NON_INSTALLEE` chez le cabinet, et non plus « attend un module ». Si une autre installation a installé cette dépendance, rien ne manque : il se lit `ATTEND_PROSPERA`, et la phrase « il lui manque un autre module » ne se dit pas.
- **D-1343-27** : la ligne `DEPENDANCE_SANS_OBJET` de « à suivre » nomme le module manquant (`dependance`), le premier de la chaîne.
- **D-1343-28** : le BFF ajoute les noms que le catalogue ne connaît pas (organisation, personne qui a classé) et retire l'identifiant de la personne. Un nom non lu est absent, et ne fait pas échouer la lecture. Une liste illisible rend 503, jamais une liste vide.
- **D-1343-29** : sur un droit suspendu, la console propose « Lever la suspension » à la place de « Réessayer », qui s'arrêterait de nouveau.
- **D-1343-30** : `arreteeDepuis`, sur chaque ligne de « à suivre », est l'heure de référence du **premier** échec de l'étape, écrite une seule fois. Ni un essai automatique ni « Réessayer » ne la changent ; une étape qui réussit la perd, et un échec suivant aurait sa propre heure. Plan d'avant ce champ : la fin de son dernier essai. `DEPENDANCE_SANS_OBJET` : l'heure où la dépendance est devenue sans objet. Aucune heure connue : champ absent, jamais une heure inventée.
- **D-1343-31** : dans chaque rang de « à suivre », la demande la plus ancienne vient en premier, pour que la coupe à 200 ne la cache pas. L'ordre des rangs ne change pas. Aucun rang ne contient de plan terminé.
- **D-1343-32** : le BFF ne rend aucun identifiant de personne d'un plan : qui a lancé (`auteurNom`), relancé (`etapes[].historique[].auteurNom`) et classé (`classement.auteurNom`), dans l'historique, le plan, et les réponses de lancer, réessayer et classer. Un membre du cabinet n'est pas un opérateur : il reste sans nom.
- **D-1343-33** : dans la console, le module à côté de `DEPENDANCE_SANS_OBJET` s'annonce « Module dont il dépend », et non « Module manquant » : il peut être installé, par une autre demande.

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
| `GET /api/v1/installations/a-suivre` | `org:read` | les étapes arrêtées : incidents, arrêts de fond, plans sans heure de référence, puis essais programmés ; par ligne `attend` (`AUTRE_INSTALLATION` et `autrePlanId`, ou `HEURE_DE_REFERENCE`), `dependance: { module, raison, le, planId }` avec `DEPENDANCE_SANS_OBJET`, `peutReessayer`, `peutClasser` |
| `POST /api/v1/installations/{planId}/classer`, corps `{ motif }` (1 à 500 caractères) | rôle `PLATFORM_ADMIN` | 200, le plan et `classement: { le, auteurId, motif }` |
| `GET /api/v1/installations/{planId}` et `?organisationId=` | `org:read` | en plus : `classement`, `sansObjet: [{ module, raison, le, planId }]`, `attendLHeure` |
| `GET /api/v1/installations/suivi/{organisationId}` | console `org:read`, ou membre `instance:bilan:consulter` de l'organisation | par module : `voyant`, `etat`, essai et heure du prochain, `action` du module, `peutReessayer` |

`etat` : `EN_COURS`, `NOUVEL_ESSAI`, `ATTEND_UN_MODULE`, `DEPENDANCE_NON_INSTALLEE`, `ACTION_REQUISE`, `INCIDENT_PROSPERA`, `ATTEND_PROSPERA`, `TERMINE`.

**Refus :** `DROIT_REPRISE_REQUIS`, `DROIT_BILAN_REQUIS`, `ORGANISATION_HORS_JETON` (403) ; `PLAN_INCONNU` (404) ; `PLAN_TERMINE`, `ESSAI_CLOS`, `PLAN_CLASSE`, `MODULE_EN_INSTALLATION` (`modules: [{ module, planId }]`), `REPRISE_PAR_LA_PLATEFORME`, `INSTALLATION_EN_COURS` (409) ; `HORLOGE_INDISPONIBLE` (503).
**Console, changé** : `DELETE /catalog/entitlements/{org}/{module}` rend 409 `INSTALLATION_EN_COURS` (`modules: [{ module, planId }]`) quand un plan ouvrira le module ; `PUT … SUSPENDED` y est accepté, même sur un droit `REVOKED`.
**Raisons neuves d'une étape arrêtée :** `MODULE_TENU_PAR_UN_AUTRE_PLAN`, `MODULE_DESINSTALLE_DEPUIS`, `MODULE_DEPENDANCE_MANQUANTE`, `DEPENDANCE_SANS_OBJET`.
**Raisons de `sansObjet` :** `MODULE_DESINSTALLE_DEPUIS`, `MODULE_INSTALLE_PAR_UN_AUTRE_PLAN`.
**BFF de la console :** `GET /admin/installations/a-suivre` (`org:read`, avec `organisationNom`) ; `POST /admin/orgs/{orgId}/installations/{planId}/classer` (`PLATFORM_ADMIN`) ; `auteurNom` à la place de chaque identifiant de personne (D-1343-32).
**Codes neufs des modules (503) :** `DEPENDANCE_INDISPONIBLE`, `BILAN_INDISPONIBLE` ; `REFERENTIEL_UNAVAILABLE_TRANSIENT` existait.
**Réglage :** `INSTALLATION_BALAYAGE_MS` (5 000 par défaut). Aucune migration : champs facultatifs.

## Livraison

| PR (en brouillon) | Tête | Relue par |
|---|---|---|
| catalogue #163, base `dev` | `62deeeb` | B |
| catalogue #165, base `MNV-1343-reprise-installation` (#163) | `1554746` | B |
| catalogue #166, base `MNV-1343-classer-et-sorties` (#165) | `c3e13f9` | B |
| BFF de la console #65, base `dev` | `0b344a0` | B |
| maquettes : prospera-stories #1960, base `main` | `96efdb2` | |
| balance #228, base `dev` | `2b45b5d` | B |
| fiscal #119, base `dev` | `5e54af3` | B |
| comptabilité #90, base `dev` | `b2dcd65` | B |
| bilan #253, base `c-debit-et-kafka` (#241) | `8d856b2` | C |
| balance #229, base `MNV-1343-panne-en-503` (#228) | `b6164fe` | C |

**Ordre de fusion :** catalogue #160, puis catalogue #163, puis catalogue #165, puis catalogue #166, puis le BFF #65 et l'écran de la console ; bilan #241, puis bilan #253 ; balance #228, puis balance #229. Balance, fiscal et comptabilité quand elles sont prêtes, avant ou après le catalogue : sans elles, une panne d'un module s'arrête comme aujourd'hui.

**Joué** avec l'outil léger, sans types ni e2e : les tests purs de la story et 172 mutations, toutes tuées (catalogue 109, BFF 36, bilan 15, comptabilité 5, fiscal 4, balance 3). **Pas encore joué** : types, eslint, suites complètes, e2e et builds (lots déposés) ; `test/installation.integration-spec.ts` du catalogue sur un vrai MongoDB (écrit, Docker arrêté pour maintenance).

## Reste, hors de cette fiche

- L'installation d'ouverture d'un essai, une fois classée, ne se relance plus par l'ordre d'ouverture (409 `PLAN_CLASSE` gardé sur l'essai) : elle se refait par `POST /installations`.
- Les écrans, par A, après accord sur les maquettes (#1960) : la console (« Installations », historique) ; le cabinet (« Bilan d'installation » de `prospera-app`, carte du module à l'accueil de l'espace cabinet).
- Une alerte à l'opérateur (e-mail ou notification) : le catalogue n'a aucun canal. D'ici là, l'écran ne dit pas « l'équipe est prévenue ».

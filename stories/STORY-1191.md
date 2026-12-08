# STORY-1191 : Superviser le parc (FR-16)

Status: done (2026-12-08) — fiche écrite le 2026-12-08 par une sous-session du groupe B juste avant de coder (lot 8, n° 25 de
B ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 25 ; identifiant réservé par le plan).

**Épic :** EPIC-148 (monter une instance sur site et la superviser) · FR-16 · AD-9 (« Alertes de silence »), AD-10
(« Sonde (SM-3) »), AD-40 (« agent muet » ≠ « centrale muette ») · SM-3
**Dépôts :** `centrale-service`, `agent-instance` ; `prospera-plateforme` (part « moteur » de B : le contrat du contact,
étiquette neuve `contrats-agent-v1.4`, ajouts seuls) · **lus, inchangés** : `prospera-notification-service` (D)
**Points :** 5 · **Dépend de :** STORY-1190 (livrée : centrale `564ea16`, agent `9d308f5`, plateforme `5424232`,
`contrats-agent-v1.3`) · **Suite :** la console (A) lit le parc ; 1193 (annonce de correctif au DSI, même route d'envoi)
**Sources :** plan du lot 8 §2.2 (n° 25) ; `epics-moteur-installation-2026-11-11.md` (EPIC-148, « Supervision ») ; spine du
moteur AD-9, AD-10, AD-40 et le schéma des flèches (« la seule flèche de la centrale vers un service de la plateforme est la
demande d'envoi à `notification-service` ») ; « Nommé pour plus tard » de 1190 (« la supervision et l'alerte J+7 »). Code
relu sur `origin/dev` : centrale `564ea16` (`src/{http,registre,emetteur,main}.ts`), agent `9d308f5`
(`src/contact/*`, `src/executeur/{main,depot,confiance,executant,promotion,versions,http,magasin}.ts`), plateforme `5424232`
(`scripts/contrats-agent.ts`), notification `6a3be8b` (route directe `POST /api/v1/service/envois`, périmètre des appelants).

---

## Pourquoi

Money Vibes doit voir son parc : qui a parlé et quand, quelle version tourne, en quelle santé, à quel niveau d'ancrage ; et
savoir **qui** se tait. Aujourd'hui la centrale garde `dernier_contact` sans le lire, l'agent ne dit rien de la santé de son
réel ni de ce qui y tourne, et un contact en échec ne laisse aucune trace : un agent éteint et une centrale injoignable se
confondent.

## Ce qui existait déjà (relu avant la fiche)

- **Centrale** : `instances.dernier_contact` écrit à chaque état voulu rendu (horloge de Money Vibes) ; témoin et anomalies
  de confiance (1134) ; dernier rapport de mise à jour (`rapports_de_mise_a_jour`, la version du réel, 1135) ; routes
  d'opérateur de simulation (1135, 1190). Aucune vue du parc, aucune alerte, aucun envoi.
- **Agent** : le contact porte déjà `versionAgent`, `confiance.niveauAncrage`, `confiance.etat`, `miseAJour.enService` ;
  l'exécutant Compose sait lire `docker compose ps` et juger la santé d'un espace (1135) ; le manifeste signé de la version
  en service donne l'empreinte de chaque image. Le processus de contact n'écrit rien de ses échecs.
- **notification-service** (D) : route directe `POST /api/v1/service/envois` (jeton de service par appelant, périmètre de
  modèles par appelant, écrit dans le dépôt) ; précédent : le catalogue et ses avis d'essai (952). `centrale-service` n'y
  est pas appelant ; aucun modèle d'alerte du moteur.

## Contrat annoncé avant le code (2026-12-08, « ⚠ Contrats » du journal de B)

Interne au moteur (B), plus **une demande à D** (modèle et appelant). Aucun fait Kafka, aucun manifeste, aucun droit.

1. **`prospera-plateforme`, étiquette `contrats-agent-v1.4`** (ajouts seuls) : `contact-requete@1` gagne l'objet facultatif
   fermé **`supervision`** = `sante` (`OK` | `DEGRADE` | `SANS_VERSION` | `NON_VERIFIEE`, `degrades` : noms de services,
   `verifieeLe`), `sonde` (`CONFORME` | `ECART` | `NON_JOUEE`, `ecarts` : `{ service, code }` avec `EMPREINTE_DIFFERENTE` |
   `SERVICE_HORS_MANIFESTE`, `raison` si non jouée, `teteJournal`, `verifieeLe`), `liaison` (`EN_ATTENTE` | `JOINTE` |
   `EN_ECHEC` | `CENTRALE_MUETTE`, `echecsConsecutifs`, `premierEchecLe`, `dernierSuccesLe`, `derniereRaison` : un code) ;
   `contact.openapi.json` 1.4.0 ; `agent-executeur.openapi.json` 1.3.0 : `GET /supervision` ; cas du contact étendus.
2. **`centrale-service`** : tables `supervision`, `alertes`, `envois_d_alerte` ; tour de supervision (`CENTRALE_SUPERVISION_MS`,
   1 h) ; routes d'opérateur de simulation `GET /api/centrale/v1/parc`, `GET /api/centrale/v1/alertes`,
   `POST /api/centrale/v1/supervision/tours` (la console les remplacera, A) ; envoi par la route directe de
   notification-service (`CENTRALE_NOTIFICATION_URL`, `CENTRALE_NOTIFICATION_JETON`, `CENTRALE_ALERTES_EMAIL`) ; le contrat
   d'une instance gagne `dsi` (`{ email, langue? }`, semis).
3. **`agent-instance`** (`agent-0.6.0`) : sonde et santé du réel (`AGENT_SONDE_MS`, 15 min), liaison jugée par l'exécuteur,
   `<echange>/liaison.json` écrit par le contact, reprise du contact après un échec (`CONTACT_REPRISE_MS`, 1 h),
   `GET /supervision` de l'exécuteur.
4. **→ D (`notification-service`)** : `centrale-service` appelant de la route directe, périmètre `['instance-silence']` ; le
   modèle système `instance-silence` (e-mail, `fr`), variables `instanceId`, `dernierContactLe`, `joursDeSilence` ; un jeton
   de service pour la centrale. Sans lui, l'envoi reste `NON_CONFIGURE` ou `REFUSE` (visible au parc) ; le ticket de Money
   Vibes (l'alerte gardée) ne dépend pas de D.

## Ce qui doit être vrai à la fin

| # | Critère | Preuve |
|---|---|---|
| AC-1 | **Le parc** (`GET /api/centrale/v1/parc`) : par instance, rôle, organisation, statut (`EN_LIGNE`, `SILENCIEUSE`, `JAMAIS_VUE`), dernier contact et jours de silence (horloge de la centrale), version de l'agent, version du réel, santé, niveau d'ancrage, état de confiance, anomalie ouverte, sonde, liaison, alertes ouvertes, voyant (`VERT`, `ORANGE`, `ROUGE`, `GRIS`) | unitaires ; Docker |
| AC-2 | **Alerte de silence à J+7** depuis le dernier contact que la centrale a vu : une alerte `AGENT_MUET` par épisode (ticket de Money Vibes), un envoi au DSI (`dsi.email`) et à Money Vibes (`CENTRALE_ALERTES_EMAIL`) par la route directe de notification-service ; levée au contact suivant ; jamais deux fois ; ni avant J+7 ni pour une instance jamais vue | unitaires ; Docker (envoi reçu par un témoin) |
| AC-3 | **« Agent muet » ≠ « centrale muette »** : la centrale lève `AGENT_MUET` (rien reçu) ; l'agent juge `CENTRALE_MUETTE` (ses contacts échouent depuis 24 h, horloge scellée), le journalise, le sert au DSI (`GET /supervision`) et le dit au contact suivant : la centrale lève alors son silence avec la cause `CENTRALE_MUETTE` et garde au ticket une alerte `CENTRALE_MUETTE` datée | unitaires ; Docker |
| AC-4 | **Sonde (SM-3)** : l'agent liste les conteneurs du projet réel et compare l'image de chacun à l'empreinte signée de la version en service ; un écart est journalisé (`SONDE_ECART`), rapporté, ligne rouge au parc et alerte `ECART_SONDE` au ticket ; levée quand la sonde redevient conforme | unitaires ; Docker (vrai `docker ps`) |
| AC-5 | **Santé** du réel (services du manifeste `running` et sains) et **version** au contact ; un agent ≤ 0.5.0 (sans `supervision`) reste servi, le parc dit `NON_VERIFIEE` | unitaires ; cas du contrat |
| AC-6 | Contrat : ajouts seuls, cas rejoués des deux côtés ; Node 24 (étage `verification`) vert dans l'agent et la centrale après copie à l'étiquette | tests ; Docker |

## Décisions retenues par défaut (contestables)

- **D-1191-1 — Ce que couvre la story.** Le parc et ses alertes dans la centrale, la sonde, la santé et la liaison dans
  l'agent, l'envoi par la route directe. La console (A), la route C13 `sante` de chaque module (AD-40 amendé), le signal
  hebdomadaire et les indicateurs de niveau 0 (1200) sont nommés plus bas.
- **D-1191-2 — Pas de fait Kafka : la route directe de notification-service.** La spine ne donne à la centrale qu'une flèche
  vers la plateforme, « la demande d'envoi à `notification-service` » ; la centrale n'a ni bus ni client Kafka, et seul le
  DSI de l'instance connaît son adresse (contrat de l'instance). Patron du catalogue (952) : `ENVOYE` ; `NON_CONFIGURE` et
  panne (réseau, 5xx) rejoués au tour suivant ; 4xx `REFUSE`, final. Clé d'idempotence par alerte et par destinataire.
- **D-1191-3 — J+7 sur l'horloge de la centrale, depuis le dernier contact qu'elle a vu** (AD-9) : un état voulu rendu ; un
  contact rejoué (même clef) ou refusé (`409`, `401`) n'en est pas un. Une alerte par épisode (`(instance, AGENT_MUET,
  dernier contact)` unique), levée au contact suivant. Une instance jamais vue n'a pas d'alerte (`JAMAIS_VUE`, voyant
  `GRIS` : son bilan de montage le dit).
- **D-1191-4 — Destinataires.** DSI : `dsi.email` du contrat (semis ; la console l'écrira) ; absent : `SANS_ADRESSE`,
  visible au parc. Money Vibes : le **ticket** est l'alerte gardée (table `alertes`, journal JSON `alerte`), plus un e-mail
  à `CENTRALE_ALERTES_EMAIL` quand elle est posée. Seule `AGENT_MUET` part par e-mail (la spine) ; `CENTRALE_MUETTE` et
  `ECART_SONDE` vont au ticket.
- **D-1191-5 — « Centrale muette » se juge chez l'agent.** Le contact écrit `<echange>/liaison.json` après chaque essai
  (essais, succès, échecs consécutifs, code de la dernière raison, jamais le message) ; l'exécuteur le lit à chaque tour et
  date sur son horloge scellée : `EN_ATTENTE` (aucun essai), `JOINTE`, `EN_ECHEC`, `CENTRALE_MUETTE` après 24 h d'échecs
  continus ; les transitions vers et hors de `CENTRALE_MUETTE` vont au journal. Après un échec, le contact réessaie à
  `CONTACT_REPRISE_MS` (1 h) au lieu d'attendre la période (un jour).
- **D-1191-6 — La sonde compare au journal ce qui tourne.** Toutes les `AGENT_SONDE_MS` (15 min), l'exécutant liste les
  conteneurs du projet `<projet>-reel` (`docker ps --filter label=com.docker.compose.project=…`, puis `docker inspect`) et
  compare l'identifiant d'image de chacun à l'empreinte signée du manifeste de la version en service (celle que la tête du
  journal a basculée ; `teteJournal` porte son rang) : `SERVICE_HORS_MANIFESTE`, `EMPREINTE_DIFFERENTE`. Sans exécutant,
  sans version, sans manifeste ou Docker illisible : `NON_JOUEE` et sa raison. Journal : `SONDE_ECART` à chaque changement de
  l'ensemble des écarts, `SONDE_CONFORME` au retour.
- **D-1191-7 — La santé** se lit sur la même liste : chaque service du manifeste en service a un conteneur `running`, sain
  ou sans vérification ⇒ `OK` ; sinon `DEGRADE` et les services nommés. Transitions au journal (`SANTE_DEGRADEE`,
  `SANTE_RETABLIE`). La route C13 `sante` des modules viendra s'y ajouter (plus tard).
- **D-1191-8 — Un seul objet `supervision`, fermé, facultatif** dans `contact-requete@1` (ajouts seuls, `contrats-agent-v1.4`) ;
  aucun nom de personne, aucune donnée métier : des codes, des noms de services, des dates. Un agent ≤ 0.5.0 n'est ni refusé
  ni jugé sur la supervision.
- **D-1191-9 — Les routes du parc sont des routes d'opérateur de simulation**, comme 1135 et 1190 (`CENTRALE_CONTACT=simulation`
  ou `CENTRALE_OPERATEUR=simulation` en environnement `test`) : aucun contrat publié tant que la console (A) ne les lit pas.
  `POST …/supervision/tours` accepte un `instant` (preuve du J+7 sans attendre sept jours), seulement là.
- **D-1191-10 — Voyant** : `ROUGE` (silencieuse, sonde en écart, anomalie de confiance ouverte) ; `ORANGE` (santé dégradée,
  liaison en échec ou centrale muette rapportée, état de confiance autre que `NORMAL`, supervision non vérifiée) ; `GRIS`
  (jamais vue) ; `VERT` sinon.

- **D-1191-11 — Les instants du contrat par motif, pas par `format: 'date-time'`** (`contrats-agent-v1.4.1`, plateforme
  #49) : l'agent et la centrale compilent les schémas avec Ajv strict **sans** `ajv-formats` ; un `format` inconnu y fait
  refuser le schéma (« unknown format "date-time" »). `INSTANT_UTC` = `^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,3})?Z$` ;
  un test de la plateforme compile désormais chaque schéma du contrat sous Ajv strict sans formats. L'étiquette
  `contrats-agent-v1.4` n'est pas déplacée ; agent et centrale sont copiés à `v1.4.1`.

## Livraison (2026-12-08)

- **prospera-plateforme #48** (`dev` `8bba39b`, `headRefOid` `98d43fc`, étiquette `contrats-agent-v1.4`) puis **#49**
  (`dev` `7b6fd11`, `headRefOid` `27d5b06`, étiquette `contrats-agent-v1.4.1`, D-1191-11) ; **agent-instance #8** (`dev`
  `73b9e5a`, `headRefOid` `30330bb`, `agent-0.6.0`) ; **centrale-service #8** (`dev` `7bd01fc`, `headRefOid` `ebe6538`) ;
  fusions en rebase, arbres identiques. Annonce et fiche avant le code : stories #1330.
- **D a servi la demande** : notification-service #106 (`dev` `087ac2a`, docs #1334) — modèle `instance-silence` (fr, en ;
  variables `instanceId`, `dernierContactLe`, `joursDeSilence`), appelant `centrale-service` de la route directe, jeton par
  une entrée `centrale-service:<jeton ≥ 32 caractères>` dans `JETONS_DE_SERVICE`. La centrale lit
  `CENTRALE_NOTIFICATION_URL`, `CENTRALE_NOTIFICATION_JETON`, `CENTRALE_ALERTES_EMAIL` (compose de simulation et README
  alignés, `ebe6538`).
- **Preuves** : Node 25 — plateforme 786/786, agent 164/164, centrale 131/131, `tsc` 0 ; Node 24 (étage `verification`) —
  agent 164/164, centrale 131/131 ; mutation manuelle 20/20 (deux cas ajoutés : un écart de sonde à deux instants, une
  liaison sans essai). Pile `grp-b` (centrale, exécuteur, contact, témoin de notification-service) :
  - AC-1 : le parc après le premier contact (`EN_LIGNE`, `VERT`, `agent-0.6.0`, santé, ancrage, sonde, liaison) ;
  - AC-2 : un tour à J+8 ouvre `AGENT_MUET` et deux envois `ENVOYE` (DSI, Money Vibes), reçus par le témoin sur
    `POST /api/v1/service/envois` (`Bearer`, clé `instance-silence-<instance>-<alerte>-<DSI|MONEY_VIBES>`, trois
    variables) ; le même tour rejoué n'ouvre ni n'envoie rien ;
  - AC-3 : centrale arrêtée, l'agent passe `EN_ECHEC` puis, l'horloge scellée avancée de deux jours, `CENTRALE_MUETTE` ;
    centrale relancée : alerte `CENTRALE_MUETTE` datée du premier échec et levée (`CONTACT_REPRIS`), `AGENT_MUET` levée
    avec la cause `CENTRALE_MUETTE`, liaison `JOINTE` ;
  - AC-4 : la sonde contre un vrai Docker (`docker ps` / `inspect` du projet) — conforme ; conteneur intrus
    `SERVICE_HORS_MANIFESTE` ; image autre `EMPREINTE_DIFFERENTE` ; service arrêté, santé `DEGRADE` ; retour `CONFORME`,
    `OK` ; journal `SONDE_ECART`, `SONDE_CONFORME`, `SANTE_DEGRADEE`, `SANTE_RETABLIE`.
  - ⚠ Le premier des trois essais de la pile (12:06) n'a pas vu l'alerte `CENTRALE_MUETTE` dans les 150 s après la
    relance de la centrale (AC-1 et AC-2 verts) ; ses sorties ont été écrasées, la cause n'est pas établie. Les deux
    essais suivants (12:24, 12:29) sont verts de bout en bout. Piste nommée pour plus tard ci-dessous.
- **Verrou Docker** (08/12) : 12:06 → 12:11, 12:24 → 12:26, 12:28 → 12:31 ; rendu, aucun conteneur `grp-b`.

## Nommé pour plus tard

- Les écrans du parc et des alertes de la console (A), sur des routes authentifiées de la centrale ; l'inscription du DSI au
  montage par la console.
- La route C13 `sante` de chaque module, un service muet et les incidents de connecteur (AD-40 amendé) ; le signal
  hebdomadaire et ses indicateurs de niveau 0 (1200) ; les métriques exposées.
- Les alertes de bifurcation et d'échec du test de restauration par e-mail (1197), l'annonce de correctif (1193).
- Une centrale muette vue **de Money Vibes** (tout le parc se tait d'un coup) : la supervision de la centrale elle-même.
- L'essai de pile qui n'a pas vu `CENTRALE_MUETTE` (Livraison) : piste à vérifier — un contact parti juste avant l'arrêt de
  la centrale, noté par elle sans que la réponse revienne, est rejoué avec la même clé d'idempotence mais une charge neuve
  (liaison `CENTRALE_MUETTE`) ; la centrale le tient pour un rejeu (AD-9) et n'en lit pas la liaison. Si c'est cela : lire
  la liaison d'un rejeu sans lever le silence, ou changer de clé quand la charge change.

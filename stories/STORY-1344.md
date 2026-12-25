# STORY-1344 : raccorder les services d'une instance installée chez un client

Status: in-progress. Contrat approuvé sous conditions par B le 2026-12-25. L1 (prospera-plateforme PR #82, complétée par #83), L2 et L3 (agent-instance PR #22, approuvée par B sous réserve de son lot) sont écrites, en brouillon, leurs lots attendent. Ce qui doit être réglé avant la première instance est dans deux PR de suite : prospera-plateforme #86 et agent-instance, branche `STORY-1344-avant-premiere-instance`. L5 n'est pas commencée.

**Complexité :** forte (quatorze services, leurs secrets, leurs bases, leurs réseaux, dans deux espaces)

**Épic :** EPIC-148 (l'instance sur site). **Dépôts :** `prospera-plateforme` (L1), `agent-instance` (L2, L3), aucun service modifié.
**Lot :** lot 10 de B, écrite par A en relais. **Dépend de :** 1190 (gabarit), 1193 (publication), 1196 et 1197 (sauvegarde, restauration), 1269 (modèle local), 1274, 1351.
**Ancrage :** FR-25, FR-40, NFR-2, NFR-7 ; AD-10, AD-16, AD-34, AD-36, amendées le 2026-12-25.
**Suites :** 1373 (clés de données dans la sauvegarde), 1374 (routes de Traefik), 1375 (images chargées), 1376 (`migrer`), 1377 (`module.installer`). 1373, 1374 et 1375 précèdent toute donnée réelle.

---

## Pourquoi

L'agent sait lancer les images d'une version, mais pas leur dire où sont la base, le bus et les fichiers, ni leur donner leurs secrets. Aucun service métier ne démarre chez un client. Pire : aucun service ne lit la variable d'espace que l'agent pose aujourd'hui, donc l'essai se croirait dans le réel et ses envois partiraient vraiment.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Livraison | Preuve attendue |
|:--:|---|:--:|---|
| AC-1 | Un service déclare ce qu'il lui faut dans **un** fichier au schéma fermé, relu dans son code ; jamais une valeur secrète | L1 | essais, un raccordement fautif par faute |
| AC-2 | Chaque service reçoit son espace, `ESSAI` ou `REEL` ; un raccordement qui ne dit pas où l'écrire est refusé à la publication **et** par l'agent (`VERIFIER`) ; l'essai prouve la valeur prise | L1, L3, L5 | garde, essais, vraie image |
| AC-3 | Une version dont une image refuse sa déclaration n'est pas signée ; aucune option ne passe la garde | L1 | images d'essai fautives, puis vraies images en L5 |
| AC-4 | Une variable qui retomberait sur une valeur connue (`minioadmin`) est exigée | L1 | garde (`REPLI_DANGEREUX`) |
| AC-5 | Aucun secret en argument, dans le Compose, dans `docker inspect` ou dans un journal | L1, L2, L5 | juge, valeur témoin cherchée partout |
| AC-6 | Un service ne voit que ses secrets : un volume par service, des fichiers en `0400` à l'utilisateur de son image, relus sous cet utilisateur | L1, L2, L5 | juge, essai, vraie image |
| AC-7 | Les secrets naissent dans l'instance, dans un conteneur sans réseau ; un secret présent est gardé ; l'essai et le réel n'en partagent aucun, clés de données comprises | L2 | essais, rejeu |
| AC-8 | Une clé de données absente alors que la base a des données, ou que la base ne se lit pas : refus `CLE_DE_DONNEES_ABSENTE`, jamais une clé neuve | L2, L3 | essais, L5 |
| AC-9 | Un projet Compose par espace : le socle, les services des modules de la licence, ceux qu'ils exigent ; un module hors licence n'est pas lancé | L3 | essais, faux Docker |
| AC-10 | Poser la première composition sur une instance où le socle tourne déjà ne supprime ni mongo, ni kafka, ni auth | L3, L5 | essai depuis le projet d'aujourd'hui, socle levé |
| AC-11 | Un service de l'essai ne joint ni le Kafka, ni le Redis, ni le Mongo, ni le MinIO du réel | L1, L5 | réseaux résolus, puis essai de connexion |
| AC-12 | Un compte Mongo et un compte MinIO par service, limités à ses bases et à ses buckets ; le journal d'audit ne se modifie pas | L3, L5 | essai sur vraie base |
| AC-13 | Une coupure à n'importe quel geste se rejoue ; un retour arrière rend l'ancienne composition sans toucher aux secrets ni aux bases | L3, L5 | coupures, mise à jour puis retour |
| AC-14 | La commande de l'image vient de l'image, écrite au raccordement ; aucune commande supposée | L1, L3 | garde, essai |

## Livraisons

| | Contenu | État |
|---|---|---|
| **L1** plateforme | quatorze raccordements, schéma, garde de publication, gabarit corrigé, juge étendu | PR #82, acceptée par B sous réserve de son lot ; complément PR #83 (préparation d'un espace) |
| **L2** agent | le poseur de secrets, les volumes par service, le lanceur, le masque des journaux | agent-instance PR #22, approuvée par B sous réserve de son lot |
| **L3** agent | la composition unique, le choix par la licence, comptes, buckets, réseaux, sondes | **fusionnée avec L2** (même PR #22), jamais l'une sans l'autre |
| **Suite** | images du gabarit à empreinte, adresse fixe de Traefik, points I1 à I5, I7 et I8 de la relecture de B, secrets d'ia et d'auth | deux PR de suite, à relire ; **avant toute instance**. I6 est dans STORY-1373 |
| **L5** preuve | vraies images sur vrai Docker, en plusieurs passes, après celles de l'expert-comptable en ligne | — |

L4 du contrat est devenue STORY-1373.

## Décisions retenues par défaut (contestables)

- **D-1344-1** : la source des raccordements est `prospera-plateforme`, pas chaque dépôt de service (B, Q1). La garde de publication est obligatoire en contrepartie.
- **D-1344-2** : auth et catalogue quittent le gabarit ; ils sont des services du manifeste comme les autres. Le gabarit ne garde que Kafka, Karapace, Mongo, Redis et MinIO.
- **D-1344-3** : tous les comptes Mongo des services sont dans la base `admin` (`authSource=admin`). Fiscal, paiement et notification l'imposent par leur validation, avec le nom de leur compte.
- **D-1344-4** : quand un service facultatif n'est pas lancé, la variable qui le nomme est omise, ou porte la valeur que le lecteur attend pour « aucun » (`-` chez bilan).
- **D-1344-5** : la garde joue la **validation** et la **configuration** de l'image, pas son démarrage. Un refus qui vient à la construction d'un module se voit en L5.
- **D-1344-6** : la publication refuse aussi une version où un service en exige un autre, absent (`DEPENDANCE_ABSENTE`), et un correctif dont le raccordement change (`RACCORDEMENT_DIFFERENT`).
- **D-1344-7** (pour L3) : les scripts de comptes de fiscal, paiement et notification **créent un compte de maintenance**. L'instance n'en garde aucun : il est créé avec un mot de passe jeté, puis supprimé dans le même conteneur.
- **D-1344-9** : `notification` est du socle, et auth l'exige : sans elle, ni mot de passe oublié, ni invitation, ni vérification d'adresse. `ORGANISATION_PLATEFORME_ID` y vaut l'organisation du client ; `ORGANISATION_PLATEFORME` de paiement est omise (le registre des encaissements de Money Vibes n'existe pas chez un client).
- **D-1344-10** : chaque variable que lit une image est posée, ou rangée dans `omises` avec sa raison ; la garde refuse le reste (`VARIABLE_NON_DECLAREE`).
- **D-1344-11** : `MAIL_HOST` et `MAIL_FROM` sont dits par le client à l'installation, qui n'est pas finie sans eux. Les services démarrent quand même.
- **D-1344-12** : `--docker` (une fausse commande pour les essais) n'est acceptée qu'avec une clé de signature de test.
- **D-1344-8** : un agent d'avant `contrats-agent-v1.16` refuse un manifeste qui porte un raccordement. Les agents se mettent à jour d'abord ; aucun client n'est installé.
- **D-1344-13** : `COMPTE_DE_MAINTENANCE=AUCUN` est posé par l'agent. Les trois services l'acceptent : paiement PR #145, fiscal #120, notification #117 (approuvée par D). Les empreintes de leurs scripts changent : ces trois PR d'abord.
- **D-1344-14** (corrige L1) : un raccordement porte une **liste** de scripts de comptes (`mongo.provisionnements`). paiement en a deux ; sans le second (l'index de son journal d'audit), il refuse de démarrer.
- **D-1344-15** : l'agent porte une copie de ces scripts, un fichier par empreinte. Une version qui en nomme un autre est refusée (`PROVISIONNEMENT_INCONNU`) : l'agent se met à jour d'abord.
- **D-1344-16** : `ia` n'est lancée que lorsqu'auth connaît l'organisation du contrat ; l'agent le vérifie à chaque tour de sonde (15 minutes) et la lève alors, à la même version.
- **D-1344-17** : les réglages de courrier vont aux **deux** espaces, et l'installation n'est finie que lorsque les deux tournent avec eux (demande de B pour STORY-1379). L'essai n'a toujours aucune sortie.
- **D-1344-18** : MinIO n'a ni sonde ni outil dans son image. L'agent emploie `mc`, l'outil officiel, copié dans son image depuis celle de Chainguard à empreinte fixée (MinIO a archivé `mc` et retiré ses images et ses binaires) : il attend MinIO (2 minutes au plus), pose les buckets et les comptes, puis liste chaque bucket sous le compte du service. Aucun secret en argument, dans le Compose ni au journal.
- **D-1344-19** : toute image du gabarit porte l'empreinte de son index multi-architecture, version lisible à côté ; un juge refuse le reste (`IMAGE_SANS_EMPREINTE`). MongoDB reste en 8.0.
- **D-1344-20** : une première **installation** en échec se rejoue seule (5, 10, 20, 40, puis 60 minutes). Une **mise à jour** en échec ne se rejoue que sur la demande de l'administrateur (`agent-montage reprendre`) ; un réel arrêté à mi-migration se restaure d'abord.
- **D-1344-21** : l'agent garde par espace les NOMS des clés de données déjà nées. Une clé qu'une version ajoute naît donc sur un service qui a des données ; une clé née puis absente, ou une liste absente, est un refus, dit dès `VERIFIER`.
- **D-1344-22** : un service « malsain » s'attend jusqu'au délai de santé ; seul un conteneur arrêté ou absent échoue tout de suite.
- **D-1344-23** : l'installation reste « à finir » tant qu'un service de la licence attend (`SERVICES_RETENUS`) ou que le courrier n'a aucune destination au contrat (`SANS_DESTINATION`). Le bilan dit tous les motifs à la fois.
- **D-1344-24** (demande de B) : `IA_JETON_SERVICE` (STORY-1361) et `ASSOCIES_JETON_IA` (STORY-1316) sont **deux** secrets partagés par ia et auth ; le même secret sous deux noms d'un service est refusé (`SECRETS_CONFONDUS`). ia veut ses trois variables de corrections, ou aucune : elles sont posées quand document est lancé.

## À prouver en L5, sur vrais Docker, MongoDB et MinIO

- **Compte de maintenance** (demande de D) : posé, puis un redémarrage avec `AUCUN` ; le compte a disparu, et le service écrit toujours. Pour notification, paiement et fiscal.
- **MinIO** : `mc` contre le MinIO du gabarit : créer un compte, le rejouer, ses droits, lister un dossier absent sans erreur, un bucket refusé à un autre service.
- **Mongo** : les comptes sous `mongosh --nodb`, les quatre scripts, la question « quelles bases ont des données ».
- **C5** : lever la version sur un socle qui tourne ne recrée ni mongo, ni kafka, ni minio.
- **Fichiers** : chacun lisible par l'utilisateur de son image, et par lui seul ; le service démarre avec ses secrets.
- **Adresse de Traefik** : fixe après un redémarrage de Traefik, puis du serveur ; un sous-réseau déjà pris chez le client se change par variable.
- **MongoDB 8.0** (demande de B) : une passe entière, avec les scripts de comptes de paiement, fiscal et notification, avant la première instance.
- **MinIO, version** : comparer celle que la pile de test a vraiment en cache avec celle du gabarit (la pile de test suit `latest`).
- **Le poseur** avec ses trois seules capacités (`CHOWN`, `DAC_OVERRIDE`, `FOWNER`) ; l'écoute `kafka-<espace>:9094` sur le réseau `raccord`.
- **Empreintes** : `docker image inspect <nom>:<version>@sha256…` après un `docker load`, qui peut perdre l'empreinte.

## Limites dites en 1.0

- Les secrets passent dans l'environnement du processus : l'administrateur du serveur peut les lire (README du gabarit).
- **Écart à D-1197-4** (accepté par B le 25/12) : après la restauration d'un réel arrêté à mi-migration, les parties A ne redémarrent pas sur leurs conteneurs, qui sont ceux de la version neuve. L'agent repose aussitôt la version de ces données.
- Kafka et Redis n'ont pas de mot de passe ; la séparation tient aux réseaux, un par espace (écart à AD-34).
- **Mémoire, à mesurer en L5** : la somme des limites est de 7 296 Mio par espace pour les quatorze services, soit 14,6 Go pour l'essai et le réel, sans Mongo, Kafka, Karapace, MinIO ni l'agent, alors que le minimum annoncé est de 16 Gio. Si la mesure ne tient pas : l'essai s'arrête hors des mises à jour, ou le minimum monte.
- Chemins des adresses publiques provisoires : ils se fixent en STORY-1374.
- **Le premier administrateur** d'une instance neuve : STORY-1379, bloquante avant la première installation.
- Un secret renouvelé sous le même nom ne relance pas les services qui le lisent (STORY-1373).
- Aucun gabarit ne pose `AGENT_BUS_KAFKA` : sur site, l'agent ne lit encore aucun indicateur (à poser avec STORY-1382, pour les deux espaces : `kafka-essai:9094` et `kafka-reel:9094`).
- Paiement sans destination déclarée : le paiement en ligne ne marche pas sur site. Le bilan de l'instance doit le dire avant qu'on vende ce module.
- L'écran (la coque) arrive avec STORY-1374. Écrans, BFF, kyc, assurance et distribution n'ont pas de raccordement : une version qui les porterait est refusée.

## À reporter dans les fiches 1373, 1374 et 1375

Écrites le 2026-12-25, dans la même PR : ces points y sont repris.

- **STORY-1373** : l'étiquette `prospera.recette` dit quels secrets lit un service, pas leur valeur. Un secret renouvelé sous le même nom ne le recrée donc pas : le renouvellement devra le faire lui-même. S'y ajoute I6 : la restauration remplace les clés, services arrêtés, refuse un jeu sans sa pièce de clés et réécrit la liste des clés nées.
- **STORY-1374** : Traefik est fixé en v3.3.7, qui date de mai 2025. Choisir une version encore corrigée avant la première instance.
- **STORY-1375** (décision transmise par B le 2026-12-25) : `minio` et `mc` seront bâtis par nous depuis les sources, à commit fixé, licence et code source joints (AGPL-3.0) ; l'image de Chainguard à empreinte ne sert qu'en développement.
  - Le `mc` copié dans l'image de l'agent est concerné aussi (`Dockerfile` d'agent-instance).
  - À chaque changement de l'un ou de l'autre : relire une **ancienne sauvegarde**, et rejouer la pose des comptes (`mc admin policy attach` doit accepter une politique déjà attachée).
  - Détail : `_passation-groupe-B/lot10-etats/arbitrage-stockage-s3.md`.

## Questions au PO, arbitrées par délégation le 2026-12-25

Perte de la clé de secours (le dire, le faire signer, vérifier une fois que le client la détient) et renouvellement d'un secret (à la demande, par l'informaticien du client). Elles se réalisent en STORY-1373. Le texte signé attend le juriste.

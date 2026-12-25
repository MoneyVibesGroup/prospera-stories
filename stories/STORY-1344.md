# STORY-1344 : raccorder les services d'une instance installée chez un client

Status: in-progress. Contrat approuvé sous conditions par B le 2026-12-25. L1 (prospera-plateforme PR #82, complétée par #83), L2 et L3 (agent-instance PR #22) sont écrites, en brouillon, leurs lots attendent ; L5 n'est pas commencée.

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
| **L2** agent | le poseur de secrets, les volumes par service, le lanceur, le masque des journaux | agent-instance PR #22, à relire |
| **L3** agent | la composition unique, le choix par la licence, comptes, buckets, réseaux, sondes | **fusionnée avec L2** (même PR #22), jamais l'une sans l'autre |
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

## À prouver en L5, sur vrais Docker, MongoDB et MinIO

- **Compte de maintenance** (demande de D) : posé, puis un redémarrage avec `AUCUN` ; le compte a disparu, et le service écrit toujours. Pour notification, paiement et fiscal.
- **MinIO** : `mc` contre le MinIO du gabarit : créer un compte, le rejouer, ses droits, lister un dossier absent sans erreur, un bucket refusé à un autre service.
- **Mongo** : les comptes sous `mongosh --nodb`, les quatre scripts, la question « quelles bases ont des données ».
- **C5** : lever la version sur un socle qui tourne ne recrée ni mongo, ni kafka, ni minio.
- **Fichiers** : chacun lisible par l'utilisateur de son image, et par lui seul ; le service démarre avec ses secrets.
- **Adresse de Traefik** : ce que voient les services après un redémarrage de Traefik. Elle se fixe en STORY-1374.

## Limites dites en 1.0

- Les secrets passent dans l'environnement du processus : l'administrateur du serveur peut les lire (README du gabarit).
- Kafka et Redis n'ont pas de mot de passe ; la séparation tient aux réseaux, un par espace (écart à AD-34).
- **Mémoire, à mesurer en L5** : la somme des limites est de 7 296 Mio par espace pour les quatorze services, soit 14,6 Go pour l'essai et le réel, sans Mongo, Kafka, Karapace, MinIO ni l'agent, alors que le minimum annoncé est de 16 Gio. Si la mesure ne tient pas : l'essai s'arrête hors des mises à jour, ou le minimum monte.
- Chemins des adresses publiques provisoires : ils se fixent en STORY-1374.
- **Le premier administrateur** d'une instance neuve : STORY-1379, bloquante avant la première installation.
- Une clé de données **nouvelle**, ajoutée par une version à un service qui a déjà des données, est refusée comme une clé perdue : il faudra le dire dans le raccordement le jour où une version en a besoin.
- L'écran (la coque) arrive avec STORY-1374. Écrans, BFF, kyc, assurance et distribution n'ont pas de raccordement : une version qui les porterait est refusée.

## Questions au PO, arbitrées par délégation le 2026-12-25

Perte de la clé de secours (le dire, le faire signer, vérifier une fois que le client la détient) et renouvellement d'un secret (à la demande, par l'informaticien du client). Elles se réalisent en STORY-1373. Le texte signé attend le juriste.

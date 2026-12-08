# STORY-1190 : Monter une instance sur site (FR-25)

Status: done — **livrée le 2026-12-08** : prospera-plateforme **#47** (`dev` `5424232`, étiquette `contrats-agent-v1.3`),
centrale-service **#7** (`564ea16`), agent-instance **#6** (`bab5b07`, `agent-0.5.0`) ; voir « Livraison ». Fiche écrite le 2026-12-07 par une sous-session du groupe B juste avant de coder (lot 8, n° 24 de
B, première story du moteur ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 24 ; identifiant réservé par le plan).
**Date du plan : montage sur site en S10 (29/01).**

**Épic :** EPIC-148 (monter une instance sur site et la superviser) · FR-25 · NFR-2, NFR-10 · AD-9, AD-10, AD-29, AD-34,
AD-36
**Dépôts :** `prospera-plateforme` (part « moteur » de B : le **gabarit Compose** de l'instance, `gabarits/instance/` ;
`contrats/agent/` ; `vecteurs/mtls/` ; étiquette neuve `contrats-agent-v1.3`), `centrale-service`, `agent-instance` ·
**lus, inchangés** : le reste de la plateforme (aucun fichier de D touché ; `package.json` inchangé)
**Points :** 8 · **Dépend de :** n° 15 du lot 7 de B (STORY-1133, l'interface de l'agent : fusionnée), 1134 (miroir,
confiance), 1135 (exécutant `docker compose`) · **Suite :** STORY-1191 (supervision du parc), 1196 (sauvegarde), 1198
(support)
**Sources :** plan du lot 8 §2.2 (n° 24) ; `epics-moteur-installation-2026-11-11.md` (EPIC-148, « Fin de l'épic ») ;
`PLAN-FEVRIER-2027-TOUT-CHARGE-2026-11-14.md` (montage S10) ; spine du moteur AD-9, AD-10 (« Montage (FR-25) »), AD-29,
AD-34, AD-36 ; PRD assurance (configuration minimale issue du test au volume, « un balayage de l'extérieur ne trouve aucun
port entrant ») ; « Nommé pour plus tard » de 1132 (contact mTLS → montage), 1133 (montage, enrôlement, contact mTLS),
1134 (`miroir: ABSENT` : le montage l'exige), 1135. Code relu sur `origin/dev` : agent `b40d965` (`src/contact/*`,
`src/executeur/{main,demarrage,miroir,horloge-scellee,confiance,magasin}.ts`, compose, Dockerfile, `vendor/`), centrale
`010bdca` (`src/{main,http,registre}.ts`), plateforme `fe278b6` (`scripts/contrats-agent.ts`, `contrats/agent/`,
`package.json`).

---

## Pourquoi

Le montage est le premier geste chez un client sur site (l'assureur, l'IMF, S10). Aujourd'hui l'agent ne parle qu'à une
centrale de **simulation**, en HTTP ; la centrale rend `503 CONTACT_MTLS_NON_LIVRE` partout ailleurs ; aucun gabarit ne dit
ce qu'une instance lance ; rien ne refuse un serveur trop petit ou un disque en clair.

## Ce qui existait déjà (relu avant la fiche)

- **Agent** : deux processus (exécuteur, contact), magasin SQLite (en clair), horloge scellée initialisée au premier
  démarrage (`initialiseeLe`, journal `HORLOGE_INITIALISEE`), miroir facultatif (`AGENT_MIROIR`), contact HTTP (`fetch`),
  exécutant `docker compose` (1135). Aucun montage, aucune clé, aucun certificat.
- **Centrale** : contact en simulation seulement ; aucune AC, aucun jeton, aucune route d'enrôlement.
- **Plateforme** : contrats de l'agent `contrats-agent-v1.2` ; **aucun gabarit Compose** ; aucun vecteur X.509.

## Contrat annoncé avant le code (2026-12-07, « ⚠ Contrats » du journal de B)

Tout est interne au moteur (B) : aucune route, aucun fait, aucun manifeste de A, C ou D ne change.

1. **`prospera-plateforme`, étiquette `contrats-agent-v1.3`** (ajouts seuls) :
   - `contrats/agent/enrolement-demande.schema.json` (`enrolement-demande@1` : `instanceId`, `jeton`, `demande` = PKCS#10
     PEM) et `enrolement-reponse.schema.json` (`enrolement-reponse@1` : `instanceId`, `certificat`, `chaine`, `serie`,
     `expireLe`) ;
   - `contact.openapi.json` **1.3.0** : `POST /api/centrale/v1/enrolements` (`201` ; `400 DEMANDE_INVALIDE` ;
     `401 JETON_REFUSE` + `motif` `INCONNU | DEJA_UTILISE | EXPIRE` ; `422 DEMANDE_REFUSEE` + `motif`
     `SIGNATURE | SUJET | ALGORITHME`) ; le contact gagne le schéma de sécurité `mutualTLS` et ses refus
     `401 CERTIFICAT_REQUIS`, `401 CERTIFICAT_INCONNU`, `403 CERTIFICAT_AUTRE_INSTANCE` ;
   - `vecteurs/mtls/` : une **AC d'enrôlement de TEST** (ECDSA P-256, `OU=test`) et le certificat TLS de TEST de la centrale
     (`centrale`, `centrale.test`, `localhost`), clés privées de test voulues (comme `vecteurs/cles/`) ;
   - **`gabarits/instance/`** (neuf) : `agent.compose.json` (projet `<instance>-agent` : Traefik, exécuteur, contact, montage),
     `espace.compose.json` (projets `<instance>-essai` et `<instance>-reel` : socle d'espace), `configuration-minimale.json`,
     `secrets.json` (les secrets déclarés d'un espace), `balayage.ts`, `README.md` ; test de conformité
     `test/gabarits-instance.test.ts`.
2. **`centrale-service`** : `CENTRALE_CONTACT=mtls` (HTTPS, certificat client exigé sur le contact) ; route d'enrôlement ;
   routes d'**opérateur de simulation** `POST /api/centrale/v1/instances/{id}/jetons-enrolement` et
   `GET /api/centrale/v1/instances/{id}/montage` (`503 OPERATEUR_NON_LIVRE` hors simulation, comme 1135 ; la console les
   remplacera, A). Tables `jetons_enrolement`, `certificats_instance`.
3. **`agent-instance`** (`agent-0.5.0`) : `node src/montage/main.ts preparer | bilan` ; le contact en mTLS
   (`CONTACT_IDENTITE`) ; l'exécuteur exige le montage quand `AGENT_MONTAGE=exige` (le gabarit le pose). Dépendance neuve
   `@peculiar/x509` (~1.14.3) dans l'agent et la centrale.

## Ce qui doit être vrai à la fin

| AC | Énoncé | Preuve |
|---|---|---|
| AC-1 | **Refus** sous la configuration minimale (processeurs, mémoire, disque libre) ou **sans disque chiffré** (chaque volume de données sur un périphérique `dm-crypt`, cherché dans `/proc/self/mountinfo` et `/sys/dev/block`) ; chiffrement invérifiable ⇒ refus ; tous les motifs nommés ; **rien d'écrit** (ni secret, ni clé, ni magasin, ni miroir) ; bilan `REFUSE`, sortie ≠ 0 | unitaires (doubles de `/proc` et `/sys`) ; Docker : refus réel sur la VM de ce poste |
| AC-2 | **Secrets générés sur place** : chaque secret déclaré par le gabarit, pour chaque espace, aléa de 256 bits (hexadécimal), fichier `0444` sur le volume de secrets de l'espace, que seuls ses services montent, en lecture (D-1190-5) ; essai et réel ont des valeurs distinctes ; jamais dans l'environnement ni dans le bilan (les noms seulement) | unitaires ; Docker |
| AC-3 | **Clé mTLS générée sur place** (ECDSA P-256, `0600`, volume de l'identité, monté par le contact et le montage seuls) ; **certificat par le jeton d'enrôlement à usage unique** : demande PKCS#10 signée par la clé (preuve de possession), sujet = l'instance ; jeton lié à l'instance, expirant (72 h), gardé par son empreinte, le dernier émis remplace les autres, consommé une fois (un rejeu : `401 JETON_REFUSE DEJA_UTILISE`) ; certificat de 30 jours signé par l'**AC d'enrôlement, distincte de la racine de signature** (AD-29) | unitaires centrale et agent ; Docker |
| AC-4 | **Contact en mTLS** (`CENTRALE_CONTACT=mtls`) : sans certificat `401 CERTIFICAT_REQUIS` ; certificat inconnu de la centrale ou expiré `401 CERTIFICAT_INCONNU` ; certificat d'une autre instance `403 CERTIFICAT_AUTRE_INSTANCE` ; le premier contact authentifié est noté (le premier signal) | unitaires (vrai serveur HTTPS) ; Docker |
| AC-5 | **État de confiance initialisé** : magasin neuf lié à l'instance, horloge scellée initialisée, journal `MONTAGE`, miroir écrit sur le second support ; un second montage sur un magasin ou un miroir existant est refusé (`DEJA_MONTEE` : c'est un ré-ancrage, AD-35) ; l'exécuteur du gabarit refuse de démarrer sans montage | unitaires ; Docker |
| AC-6 | **Bilan de montage** (`bilan-montage.json`, phases `preparer` puis `bilan`) : la configuration mesurée contre la minimale, le disque, les secrets (noms), l'identité (empreinte de la clé publique, série, échéance), l'état de confiance (tête du journal, miroir), le **premier signal confirmé** (l'état voulu de la centrale, reçu en mTLS, appliqué) et la licence ; ce qui vient plus tard est nommé (`A_VENIR`) | unitaires ; Docker |
| AC-7 | **Gabarit** : trois projets, un seul Traefik (seul à publier, le 443, lié à l'adresse du réseau local), socle d'espace sans port publié, réseaux d'espace internes ; ⛔ `privileged`, montages de l'hôte (hors le socket Docker de l'exécuteur, exception unique et nommée), `network_mode`/`pid`/`ipc`/`userns_mode` `host`, `cap_add`, `devices`, `security_opt` sans confinement **refusés par test**, chaque faute rejouée sur un gabarit fautif ; l'essai ne monte jamais les secrets du réel | `test/gabarits-instance.test.ts` |
| AC-8 | **Un balayage ne trouve aucun port entrant** : sur la pile montée par le gabarit, l'inventaire des publications de l'hôte ne porte que le 443 de Traefik sur l'adresse locale ; un balayage TCP 1 → 65535 depuis un réseau hors de l'instance ne trouve aucun port ouvert sur aucun conteneur | Docker (`balayage.ts`) |

## Décisions retenues par défaut (contestables)

- **D-1190-1 — Ce que couvre la story.** Le montage (refus, secrets, clé, enrôlement, confiance, bilan), l'AC et les
  jetons de la centrale, le contact mTLS, le gabarit et le balayage. Le reste d'EPIC-148 et d'AD-29 est nommé plus bas.
- **D-1190-2 — Configuration minimale provisoire** (`configuration-minimale.json`, `provisoire: true`) : 4 processeurs,
  16 Gio de mémoire, 200 Gio libres sur le volume des données. Les chiffres définitifs viennent du test au volume (PRD
  assurance, FR-23 / FR-234) : **question au PO** (journal), ces valeurs restent jusque-là.
- **D-1190-3 — Le disque chiffré se lit sur l'hôte, sans montage de l'hôte.** Pour chaque volume de données (magasin,
  identité, secrets), le périphérique de son système de fichiers (`/proc/self/mountinfo`) doit être un `dm-crypt`
  (`/sys/dev/block/<maj:min>/dm/uuid` commence par `CRYPT-`), directement ou sous LVM (on descend les `slaves`). Sans
  `/sys` lisible : refus `CHIFFREMENT_INVERIFIABLE` (on ne présume jamais). Sur la VM de Docker Desktop, refus réel ; le
  succès se prouve par une **sonde de simulation** (`AGENT_MONTAGE_SONDE`, un fichier), acceptée **avec la racine de test
  seulement** ; un vrai disque LUKS se prouve en recette sur site (nommé).
- **D-1190-4 — Tout ou rien.** Les vérifications passent toutes avant la première écriture ; une panne après (centrale
  injoignable, jeton refusé) laisse la clé et les secrets en place et un bilan `INTERROMPU` : `preparer` se rejoue avec
  un jeton neuf, la clé reste la même (jamais régénérée si elle existe). Le magasin n'est créé qu'après le certificat.
- **D-1190-5 — Les secrets sont des fichiers sur un volume nommé par espace** (`<instance>-essai-secrets`,
  `<instance>-reel-secrets`), montés en lecture seule par les seuls services de leur espace, jamais une variable
  d'environnement du Compose (AD-36). Fichiers `0444` : le montage n'a ni `CAP_CHOWN` ni racine, et les services lisent
  sous des comptes différents (mongo 999, MinIO non root, node 1000) ; la frontière est le volume, pas le mode du fichier.
  Hexadécimal : la clé du jeu de Mongo n'admet que l'alphabet base64. Liste fermée dans `secrets.json` du gabarit ; le montage n'en invente aucun.
- **D-1190-6 — Identité : ECDSA P-256** (accepté par toute pile TLS ; Ed25519 réservé aux signatures JWS). Certificat
  client 30 jours, série aléatoire de 128 bits, usage `clientAuth`, sujet `CN=<instanceId>`. La clé ne quitte jamais le
  volume de l'identité.
- **D-1190-7 — Jeton d'enrôlement** : 256 bits, rendu une fois, gardé par son SHA-256, lié à l'instance, valable 72 h
  sur l'horloge de la centrale, le dernier émis remplace les précédents non consommés, consommé dans la transaction qui
  inscrit le certificat. Il entre dans le montage par `AGENT_JETON_ENROLEMENT` (usage unique : sa fuite après usage ne
  vaut rien).
- **D-1190-8 — AC d'enrôlement de la centrale** (`CENTRALE_AC_CLE`, `CENTRALE_AC_CERTIFICAT`) : un certificat d'AC X.509,
  distinct de la racine de signature (Ed25519, JWS) ; son `OU` est l'environnement, refusé s'il n'est pas
  `CENTRALE_ENVIRONNEMENT`. Les vecteurs de test sont dans la plateforme (`vecteurs/mtls/`), copiés à l'étiquette.
- **D-1190-9 — Le contact mTLS** : `CENTRALE_CONTACT=mtls` sert en HTTPS (`CENTRALE_TLS_CLE`, `CENTRALE_TLS_CERTIFICAT`),
  demande le certificat client sans fermer la poignée de main (l'enrôlement s'y fait sans certificat) ; la route du
  contact juge le certificat (chaîne vers l'AC, série inscrite, non expiré, sujet = l'instance du corps) avant le corps.
  `simulation` reste tel quel (HTTP, preuves de 955 → 1135).
- **D-1190-10 — Le bilan est un fichier local** (`<echange>/bilan-montage.json`, et la sortie standard) ; la centrale
  garde sa vue (jeton, enrôlement, premier contact mTLS) sur sa route d'opérateur. Aucun contrat de bilan publié tant
  que la console (A) ne le lit pas.
- **D-1190-11 — Traefik** : route par fichiers que l'agent écrit (aucun socket pour Traefik) ; publie le 443 sur
  `${INSTANCE_ADRESSE_LAN}` (obligatoire, jamais `0.0.0.0`). « Aucun port entrant » s'entend **de l'extérieur** (PRD) :
  le 443 du réseau local reste fermé côté internet par le pare-feu du client (bilan : consigne au DSI).
- **D-1190-12 — Le socket Docker** est le seul montage de l'hôte du gabarit, sur l'exécuteur seul (AD-10, AD-36) :
  exception unique, nommée dans le test.

## Nommé pour plus tard

- Le **renouvellement** du certificat à chaque contact, la grâce de 30 jours, le ré-enrôlement par fichier, la liste de
  révocation et la rotation de l'AC (AD-29) ; le refus du renouvellement après recul → suite d'EPIC-148 / 149.
- Le **magasin chiffré** et sa clé sur le second support, le **bail** (AD-34, AD-3) → suite d'EPIC-149.
- Dans le bilan : **espaces actifs** (l'exécutant les lance : avec la première mise en place, 1135), **sauvegarde testée par
  une restauration** (1196) ; la **supervision** et l'alerte J+7 (1191) ; les écrans de montage et d'enrôlement de la
  console (A).
- La **recette sur un vrai serveur** : disque LUKS réel, balayage de l'extérieur (`nmap` depuis internet), configuration
  minimale définitive.
- Les **gabarits signés** et les images par empreinte dans le gabarit (CI de publication, 1193) ; le certificat TLS du nom
  d'hôte interne de Traefik.

## Livraison (2026-12-08)

- **prospera-plateforme #47** (`dev` **`5424232`**, `headRefOid` `761aa43`, arbres identiques ; étiquette
  **`contrats-agent-v1.3`**) : `gabarits/instance/` (agent, espace, configuration minimale, secrets, README),
  `scripts/gabarits-instance.ts` (le juge) et `test/gabarits-instance.test.ts` (30 tests : le gabarit livré sans faute, 19
  gabarits fautifs vus), `scripts/balayage-instance.ts`, `contrats/agent/` (enrôlement, `contact.openapi.json` 1.3.0),
  `vecteurs/mtls/` (AC et certificat TLS de TEST, `scripts/generer-vecteurs-mtls.ts`, `test/vecteurs-mtls.test.ts`).
  Aucun fichier commun (`package.json`, `tsconfig` inchangés) ; aucun fichier de D.
- **centrale-service #7** (`dev` **`564ea16`**, `headRefOid` `283b31a`) : `src/enrolement.ts`, `src/http.ts` (HTTPS, mTLS,
  enrôlement, routes d'opérateur), `src/main.ts`, sonde de santé de l'image en HTTPS en mTLS ; `@peculiar/x509` ~1.14.3.
- **agent-instance #6** (`dev` **`bab5b07`**, `headRefOid` `2adce26`) : `src/montage/` (`main`, `montage`, `sonde`),
  `src/contact/transport.ts`, contact en mTLS, `AGENT_MONTAGE=exige`, Dockerfile (volumes à `node`) ; `@peculiar/x509`.
- **Preuves** : Node 25 — plateforme 777/777, centrale 110/110, agent 154/154 ; `tsc` 0 (trois dépôts, deux tsconfig de la
  plateforme). Node 24 (étage `verification`, avant l'étiquette) : agent 153/154, centrale 109/110, le seul rouge étant
  « copiée à une étiquette » (copie de la branche), vert après la copie à `contrats-agent-v1.3`. Mutation manuelle 26/26 (25 au premier tour ; le survivant — un magasin sans montage — tué par un test ajouté : agent **#7**, `dev` `9d308f5`)
  (jeton, demande, certificat, mTLS, refus du montage, sonde, juge du gabarit).
- **Pile Docker** (images `runtime`, centrale en `CENTRALE_CONTACT=mtls`, gabarit de la plateforme, projets `grp-b-inst-agent`
  et `grp-b-inst-reel`) :
  - AC-1 : sonde réelle sur la VM de Docker Desktop ⇒ `REFUSE` : `MEMOIRE_INSUFFISANTE (7.5 Gio < 16 Gio)`,
    `DISQUE_NON_CHIFFRE` ×5 (`8:48 sans dm-crypt`), `JETON_ABSENT` ; **0 fichier** écrit (identité, secrets, magasin, miroir) ;
  - AC-2, AC-3, AC-5 : sonde de simulation, jeton de 43 caractères ⇒ `PREPARE` ; `cle.pem` `-rw-------`, 7 secrets
    `-r--r--r--` par espace, essai ≠ réel, clé du jeu de 768 caractères ; rejeu du jeton ⇒ `401 JETON_REFUSE DEJA_UTILISE` ;
    second montage ⇒ `DEJA_MONTEE` ;
  - AC-4, AC-6 : `up` de l'agent (Traefik `healthy`, l'exécuteur qui exige le montage `healthy`) ; le contact en mTLS
    (`"mtls": true`, la centrale journalise la série du certificat) ; `bilan` ⇒ `MONTEE`, premier signal `CONFIRME` ; la
    vue de la centrale : jeton `CONSOMME`, certificat de 30 jours, `premierContactLe` ;
  - socle d'espace du réel : Mongo en jeu de réplicas authentifié (`rs0`), `mongo-init` 0, le compte `auth` s'authentifie
    avec son secret ; Redis, Kafka sains ;
  - AC-8 : balayage — publications de trop : aucune (seul `127.0.0.1:443->8443` de Traefik) ; TCP 1 → 65535 sur 11
    adresses depuis un réseau extérieur : **aucun port** hors de l'entrée locale (le 8443 de Traefik sur `entree`, cible de
    la publication) ; témoin vu ⇒ **`AUCUN_PORT_ENTRANT`**.
  - Trois passes (00:35 → 00:46, 01:11 → 01:38, 09:56 → 10:07) : la première a vu `mongo-init` « not primary » et un
    balayage aveugle, la deuxième Kafka lent à sa santé et le témoin encore manqué — corrigés dans la plateforme (attente du
    primaire, santé de Kafka à 30 s, balayage par tranches de 400 ports à 1,5 s). Verrou rendu, aucun conteneur `grp-b`.
- **Recette sur un vrai serveur** (nommée) : un disque LUKS réel (le succès n'est prouvé ici que par la sonde de
  simulation et les doubles de `/sys`), le balayage depuis internet, la configuration minimale définitive (Q-B-L8-3).

# STORY-1196 : Sauvegarder en 3-2-1 (NFR-7)

Status: done — **livrée le 2026-12-09** : prospera-plateforme **#52** (`ad3b89a`, `contrats-agent-v1.7`), agent-instance **#11**
(`69c7679`, `agent-0.9.0`), centrale-service **#12** (`cbdcd3c`) ; voir « Livraison ». Fiche écrite le 2026-12-09 par une
sous-session du groupe B juste avant de coder (lot 8, n° 30 de B ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 30 ;
identifiant réservé par le plan).

**Épic :** EPIC-153 (sauvegarder et restaurer sans jamais reculer la confiance) · NFR-7 · AD-16 (les sauvegardes, orchestrées
par l'agent, sans jamais l'état de confiance), AD-35 (continuité de la centrale), AD-36 (exécuteur et contact ; la copie hors
machine côté contact), AD-10 (Compose), AD-4 (le miroir du second support)
**Dépôts :** `prospera-plateforme` (part « moteur » : gabarit `gabarits/instance/`, contrat de l'exécuteur, étiquette neuve
`contrats-agent-v1.7`, ajouts seuls), `agent-instance` (0.9.0 : dossier `src/sauvegardes/`), `centrale-service` (sa propre
sauvegarde, AD-35)
**Points :** 8 · **Dépend de :** STORY-1190 (le gabarit, le montage, les volumes ; livrée), STORY-1135 (l'exécutant Compose, le
plan de promotion et son verrou ; livrée), STORY-1191 (la liste des conteneurs d'un espace ; livrée)
**Suite :** STORY-1197 (restaurer sans jamais reculer la confiance, le test mensuel) — ses points d'entrée sont nommés plus bas.
**Sources :** plan du lot 8 §2.2 (n° 30) ; `epics-moteur-installation-2026-11-11.md` (EPIC-153, « Backend », « Fin de
l'épic ») ; spine du moteur AD-16, AD-35, AD-36. Code relu sur `origin/dev` : agent `166d73d` (`executant.ts`, `main.ts`,
`http.ts`, `magasin.ts`, `promotion.ts`, `supervision.ts`, `contact/`, `montage/`, README « Le volume d'échange » : `ordres/`
réservé à EPIC-153), plateforme `c6e3217` (`gabarits/instance/`, `scripts/gabarits-instance.ts`,
`contrats/agent/agent-executeur.openapi.json` 1.4.0), centrale `e19cd76` (`main.ts`, `registre.ts` : SQLite `node:sqlite`).

---

## Pourquoi

NFR-7 : règle 3-2-1, perte maximale d'une heure, remise en route en 4 heures. Une instance sur site n'a qu'un serveur : sans
sauvegarde orchestrée par l'agent, un disque perdu emporte les comptes du client. Et une sauvegarde qui ramènerait l'état de
confiance (licence, horloge scellée, compteur) ferait reculer la confiance : AD-16 l'exclut de tout jeu restaurable.

## Ce qui existait déjà (relu avant la fiche)

- **Rien de la sauvegarde** : ni dossier `sauvegardes/`, ni volume, ni route. Le README de l'agent réserve `ordres/` (volume
  d'échange) aux ordres de l'exécuteur vers le contact « avec EPIC-153 et 154 ».
- **Gabarit (1190)** : l'agent (`magasin`, `miroir`, `echange`, `identite`, `routage`, secrets des espaces) ; l'espace (Mongo 8.0
  en jeu de réplicas à un nœud, MinIO sur `minio-donnees`, Kafka, Redis) ; le juge `fautesDuGabarit` (aucun montage de l'hôte
  sauf le socket de l'exécuteur, aucun port, aucun secret dans l'environnement).
- **Exécutant (1135, 1191)** : `docker compose` sans shell, `lister` (conteneurs d'un projet) ; le plan de promotion tient le
  verrou `PROMOTION_EN_COURS`.
- **Centrale** : une base SQLite (`CENTRALE_BASE` : registre, parc, contrats, enrôlements), l'AC d'enrôlement en fichiers
  (`CENTRALE_AC_CLE`, `CENTRALE_AC_CERTIFICAT`) ; aucune sauvegarde.

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

**Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de module, aucun droit, rien au catalogue, aucun fichier commun.

- **prospera-plateforme**, étiquette **`contrats-agent-v1.7`**, ajouts seuls :
  - `gabarits/instance/sauvegardes.json` (neuf) : la politique par défaut — complète chaque jour à `heureCompleteUtc` (2),
    incrément toutes les 60 minutes, rétention 7 quotidiennes, 4 hebdomadaires, 3 mensuelles, espaces sauvegardés (`reel`),
    les stockages (Mongo, MinIO), les services jamais suspendus (le socle), les volumes **exclus** (`magasin`, `miroir`,
    `identite`, `cle-sauvegardes`, `echange`, `routage`) ; format `PSV1` (AES-256-GCM).
  - `gabarits/instance/sauvegardes.cas.json` (neuf) : les cas de l'échéance et de la rétention, rejoués par l'agent et la centrale.
  - `gabarits/instance/sauvegarde.compose.json` (neuf) : le projet `<instance>-<espace>-sauvegarde`, un service `sauvegarde`
    (`mongo:8.0`) qui écrit la capture sur sa **sortie standard** (jamais sur un disque) : `point`, `mongo-complete`,
    `mongo-increment`, `minio-complete`, `minio-increment` ; il ne monte que `minio-donnees` et les secrets de l'espace, **en
    lecture**.
  - `agent.compose.json` : volumes `sauvegardes` (exécuteur en écriture, contact en lecture), `sauvegardes-hors-machine`
    (second support, `driver_opts` du DSI : le contact seul), `cle-sauvegardes` (l'exécuteur ; le montage en lecture pour la
    clé de secours) ; variables `AGENT_SAUVEGARDES`, `AGENT_SAUVEGARDES_CLE`, `CONTACT_SAUVEGARDES`, `CONTACT_HORS_MACHINE`.
  - `espace.compose.json` : `mongod --oplogMinRetentionHours 2` (la fenêtre d'une heure, plus la marge).
  - `scripts/gabarits-instance.ts` : faute neuve `VOLUME_EXCLU` (un volume de l'état de confiance monté par la capture), et
    la capture ne monte rien en écriture.
  - `contrats/agent/agent-executeur.openapi.json` **1.5.0** : `GET /sauvegardes` (composant `Sauvegardes`).
- **agent-instance 0.9.0** : copie `v1.7` ; `src/sauvegardes/` ; `GET /sauvegardes` ; journal `SAUVEGARDE_FAITE`,
  `SAUVEGARDE_EN_ECHEC`, `SAUVEGARDE_PURGEE`, `SAUVEGARDE_HORS_MACHINE`, `CLE_DE_SAUVEGARDE_CREEE` ; `agent-montage
  cle-de-secours`.
- **centrale-service** : un tour de sauvegarde (`CENTRALE_SAUVEGARDES`, `CENTRALE_SAUVEGARDES_HORS_MACHINE`,
  `CENTRALE_SAUVEGARDES_CLE`) ; aucune route publique changée.
- **A** : rien à générer (les écrans de la console viennent avec une story d'écran). **C**, **D** : rien.

## Ce qui doit être vrai à la fin

1. Sur l'horloge scellée, une **complète chaque jour** et un **incrément chaque heure** (perte d'une heure au plus) ; la
   première sauvegarde d'une instance est une complète.
2. **Mongo et MinIO au même instant** : les services qui écrivent dans l'espace sont suspendus pendant la capture, puis
   toujours relâchés ; un incrément Mongo est la tranche d'oplog `]point précédent, point]`.
3. Chaque partie est **chiffrée** (AES-256-GCM) par l'exécuteur en flux ; aucun clair n'est écrit sur un disque ; la
   description du jeu est authentifiée.
4. Une **copie hors machine**, chiffrée, sur le second support : ordre de l'exécuteur, copie et vérification par le contact.
5. **Rétention 7, 4, 3** : ce qui sort de la politique est purgé, sur la machine et hors machine.
6. ⛔ **L'état de confiance n'entre dans aucun jeu** : la capture ne monte aucun volume de l'agent (juge du gabarit), le jeu ne
   nomme que des stockages de l'espace, `GET /sauvegardes` rend `etatDeConfiance: EXCLU`.
7. **La centrale** se sauvegarde : base (registre compris) et AC, 3-2-1, même politique, copie sur l'hôte de la plateforme.
8. Prouvé par les tests des trois dépôts, la mutation de la logique neuve, et **une capture réelle** de Mongo et MinIO dans une
   pile `grp-b` (verrou Docker, 30 minutes au plus).

## Décisions retenues par défaut (contestables)

- **D-1196-1 — Où** : `agent-instance/src/sauvegardes/` (`politique.ts` pur : échéance et rétention ; `chiffre.ts` ;
  `capture.ts` : le port et son implantation Compose ; `sauvegardes.ts` : le tour ; `hors-machine.ts` : le côté contact).
- **D-1196-2 — Le même instant** : l'agent **suspend** (`docker pause`) les conteneurs de l'espace qui ne sont pas du socle
  (`sansSuspension` de la politique : mongo, mongo-init, minio, kafka, karapace, redis), prend le point (dernier `ts` de l'oplog
  et heure du système du conteneur), capture Mongo puis MinIO, puis relâche (`unpause`), toujours (bloc `finally`, et au
  démarrage de l'exécuteur). La durée de la suspension est journalisée. Kafka et Redis ne sont pas sauvegardés : l'outbox
  est dans Mongo et l'époque (1197) rend les `eventId` neufs ; les files se rebâtissent. Nommé : une capture en deux passes
  si la suspension d'une complète dépasse ce que le test au volume tolère.
- **D-1196-3 — Complète et incrément** : complète = `mongodump --archive --gzip` (toutes les bases hors `local`) et `tar` de
  `minio-donnees` ; incrément = la tranche d'oplog `]ts précédent, ts]` et les fichiers MinIO modifiés depuis l'heure du point
  précédent (moins 2 s), avec la **liste** de tous les fichiers (les suppressions se rejouent). Si l'oplog ne remonte plus au
  point précédent, l'incrément devient une complète (`OPLOG_DEPASSE`). Une chaîne = une complète et ses incréments.
- **D-1196-4 — Chiffrement** : format `PSV1` = `PSV1` + IV (12 octets) + chiffré + étiquette GCM (16) ; la capture sort par la
  sortie standard du conteneur et l'exécuteur chiffre en flux. Clé d'exploitation de 32 octets, générée à la première
  sauvegarde dans le volume `cle-sauvegardes` (`0400`), journal `CLE_DE_SAUVEGARDE_CREEE` (empreinte seule) ; la **clé de
  secours** remise au DSI par `run --rm agent-montage cle-de-secours` (la même clé, imprimée une fois, `remise.json` écrit).
- **D-1196-5 — Le jeu** : `<sauvegardes>/<id>/jeu.json` (nature, espace, instant scellé, point, base, précédent, parties :
  nom, octets, sha256 du chiffré), authentifié par HMAC-SHA256 (clé dérivée par HKDF) ; aucune donnée métier en clair. Le
  volume se décrit seul : 1197 le relit, sur la machine ou hors machine.
- **D-1196-6 — Échéance** (horloge scellée, UTC) : complète au premier tour d'un jour sans complète, à partir de
  `heureCompleteUtc` ; la toute première tout de suite ; incrément quand le dernier point a 60 minutes ; tour toutes les
  `AGENT_SAUVEGARDE_MS` (5 min).
- **D-1196-7 — Rétention 7, 4, 3** : quotidiennes = la complète la plus récente de chacun des 7 derniers jours qui en ont une ;
  hebdomadaires = de chacune des 4 dernières semaines ISO ; mensuelles = des 3 derniers mois ; un incrément est gardé si sa
  complète est parmi les quotidiennes ; un jeu en échec est supprimé. Cas publiés (`sauvegardes.cas.json`), rejoués des deux
  côtés.
- **D-1196-8 — Hors machine** : ordre `<echange>/ordres/copier-<id>.json` (puis `purger-<id>.json`) ; le contact (tour
  `CONTACT_ORDRES_MS`, 60 s) copie les chiffrés du volume `sauvegardes` (lecture) vers `sauvegardes-hors-machine`, vérifie
  chaque empreinte, écrit `ordres/faits/` ; l'exécuteur journalise `SAUVEGARDE_HORS_MACHINE`. Le contact ne voit que du chiffré.
- **D-1196-9 — ⛔ L'état de confiance** : la capture ne monte que `minio-donnees` et les secrets de l'espace, en lecture
  (faute `VOLUME_EXCLU` du juge) ; l'agent refuse une politique dont un stockage est un volume exclu ; le jeu ne nomme que
  `mongo` et `minio`.
- **D-1196-10 — Espaces** : le réel seul (politique) ; l'essai se rejoue depuis une version.
- **D-1196-11 — Exclusion avec la promotion et la sonde** : pas de capture quand un plan est `EN_COURS` (`PROMOTION_EN_COURS`)
  ni pendant un tour de promotion ; ni promotion ni sonde pendant une capture (dans le même processus). Sans exécutant Compose,
  aucune sauvegarde (`EXECUTANT_ABSENT`). Le gel et le recul local n'arrêtent pas la sauvegarde (elle ne fait rien reculer).
- **D-1196-12 — La centrale** : tour de sauvegarde (`CENTRALE_SAUVEGARDE_MS`, 5 min), seulement si ses trois variables sont
  posées ; `VACUUM INTO` de la base (registre, parc, contrats) et les fichiers de l'AC, chiffrés `PSV1` ; l'« incrément »
  horaire de la centrale est une copie entière de la base (petite) ; copie directe dans `CENTRALE_SAUVEGARDES_HORS_MACHINE`
  (un volume sur l'hôte de la plateforme) ; même rétention (cas rejoués).

## Ce qui revient à STORY-1197 (points d'entrée laissés)

- `dechiffrer` et `lireJeu` (`src/sauvegardes/chiffre.ts`, `sauvegardes.ts`) : relire et vérifier un jeu (HMAC, empreintes).
- `chaineRestaurable(jeux, id)` (`politique.ts`) : la complète et ses incréments jusqu'au point voulu.
- Le choix « la plus récente antérieure à l'étape migrer » (plan inscrit, `promotion.ts`), la restauration (`mongorestore
  --oplogReplay`, `tar` de MinIO puis la liste), l'époque, le registre des effacements (AD-38), le test mensuel dans un projet
  jetable, le voyant orange par le signal, « sauvegarde testée » dans le bilan de montage.
- Une sauvegarde forcée juste avant `MIGRER_REEL` (aujourd'hui : la plus récente, au plus d'une heure).
- La restauration de la centrale (AD-35 : lacune de compteur journalisée, jamais sanctionnée).

## Nommé pour plus tard

- L'état des sauvegardes dans la charge du contact et la console (écran `AP-` d'EPIC-153).
- La capture en deux passes (D-1196-2) si le test au volume le demande.

## Livraison (2026-12-09)

- **prospera-plateforme #52** (`dev` **`ad3b89a`**, `headRefOid` `d28a578`, arbres identiques), étiquette **`contrats-agent-v1.7`**.
- **agent-instance #11** (`dev` **`69c7679`**, `headRefOid` `21cf079`), `agent-0.9.0`, copie `v1.7`.
- **centrale-service #12** (`dev` **`cbdcd3c`**, `headRefOid` `dfb3c9c`), copie `v1.7`.
- Fiche et annonce avant le code : stories **#1394**.

### Preuves

- Node 25 : plateforme **846/846** (`0d6a6e8`) puis `gabarits-instance` + `contrats-agent` **139/139** (`d28a578`) ; agent
  **223/223** ; centrale **183/183** ; `typecheck` verts partout. Les trois dépôts n'ont pas de workflow : commentaires
  « Preuves locales (sans CI GitHub) » sur #52, #11, #12.
- Mutation : agent **31/31** (`src/sauvegardes/`, deux survivants tués par deux cas ajoutés : `premier.i` illisible, ordre
  de purge `..`) ; centrale **18/18** (deux survivants tués : partie manquante, source retouchée ; un équivalent retiré).
- **Pile réelle `grp-b-1196`** (verrou Docker **15:25 → 15:28**, rendu, aucun conteneur ni volume restant) : le tour de
  l'agent (`Sauvegardes` + `CapteurCompose`, depuis le poste) contre le gabarit `espace.compose.json` (Mongo 8.0 en jeu de
  réplicas, MinIO) et un écrivain qui insère sans arrêt :
  - l'écrivain est `paused` pendant `point`, Mongo et MinIO, `running` après (deux captures) ;
  - **même instant** : la complète restaurée dans un Mongo jetable porte **94** documents, exactement les insertions de
    l'oplog jusqu'au point ; l'incrément porte **91** insertions, exactement celles de `]point 1, point 2]`, **0** hors tranche ;
  - MinIO : la complète a `pieces/piece-1.pdf` ; l'incrément a `piece-2.pdf` seule (et les fichiers internes modifiés de
    MinIO), et la liste `.prospera-liste` nomme les deux ;
  - copie hors machine `COPIEE` ×2 ; journal `CLE_DE_SAUVEGARDE_CREEE`, `SAUVEGARDE_FAITE` ×2 ;
  - suspension ~**24 s** par capture (trois `docker compose run`, ~8 s chacun).

### Écarts à la fiche

- **D-1196-4** : la variable du trousseau est `AGENT_SAUVEGARDES_TROUSSEAU` (un dossier, la clé y est `cle`), pas
  `AGENT_SAUVEGARDES_CLE` : le juge du gabarit tient tout nom en `_CLE` pour un secret dans l'environnement. Même chose à la
  centrale (`CENTRALE_SAUVEGARDES_TROUSSEAU`). La clé de secours est imprimée **à chaque demande** ; chaque remise est notée
  dans `remise.json` (empreinte et date du poste, jamais la clé).
- **D-1196-8** : un fait `ECHEC` met le jeu `EN_ECHEC` ; l'exécuteur réordonne la copie à son tour suivant (pas de
  nouvel essai dans le contact).
- **D-1196-12** : la centrale ne sauvegarde pas sa clé d'exécution (garde des clés, AD-28) ; la base passe en clair par un
  dossier temporaire (`tmpdir()`, un tmpfs sur l'hôte) le temps d'être chiffrée.
- `GET /sauvegardes` : `echeance` (ce qui est dû au prochain tour) plutôt que « prochaine » ; `suspensionMs` par jeu.

### Nommé pour plus tard (ajouts)

- **Une seule exécution de la capture** (point, Mongo, MinIO dans un même `compose run`) : la suspension passerait de ~24 s
  à quelques secondes ; à faire avant le test au volume (D-1196-2).
- **1197** : la sauvegarde forcée juste avant `MIGRER_REEL` ; la restauration (les points d'entrée ci-dessus) ; le voyant.

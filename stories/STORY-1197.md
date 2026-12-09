# STORY-1197 : Restaurer sans jamais reculer la confiance, et le test mensuel (NFR-7)

Status: done — livrée le 2026-12-09 (plateforme #53 (dev df47cdf, contrats-agent-v1.8), agent #12 (dev 359fb4a, agent-0.10.0), centrale #13 (dev 4428b25)) ; fiche écrite juste avant de coder (lot 8, n° 31 de B ;
`coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 31 ; identifiant réservé par le plan).

**Épic :** EPIC-153 (sauvegarder et restaurer sans jamais reculer la confiance) · NFR-7 · AD-16 (la restauration : le point
avant « migrer », l'époque, les parties A redémarrées, le test mensuel), AD-35 (continuité de la centrale : lacune journalisée,
jamais sanctionnée), AD-36 (exécuteur et contact), AD-4 (le miroir qui n'avance que), AD-9 (le signal), AD-6 (l'époque dans
les `eventId`)
**Dépôts :** `prospera-plateforme` (part « moteur » : gabarits `gabarits/instance/`, contrats `contrats/agent/`, étiquette
neuve `contrats-agent-v1.8`, ajouts seuls), `agent-instance` (0.10.0), `centrale-service` (le voyant, sa restauration)
**Points :** 8 · **Dépend de :** STORY-1196 (les jeux, `lireJeu`, `dechiffrerFichier`, `chaineRestaurable` ; livrée),
STORY-1135 (le plan enregistré et son étape `MIGRER_REEL` ; livrée), STORY-1191 (la supervision, le voyant du parc ; livrée)
**Sources :** plan du lot 8 §2.2 (n° 31) ; `epics-moteur-installation-2026-11-11.md` (EPIC-153, « Backend », « Fin de
l'épic ») ; spine du moteur AD-16, AD-35, AD-38 ; fiche de STORY-1196 (« Ce qui revient à STORY-1197 »). Code relu sur
`origin/dev` : agent `69c7679` (`src/sauvegardes/*`, `promotion.ts`, `main.ts`, `http.ts`, `magasin.ts`, `miroir.ts`,
`confiance.ts`, `supervision.ts`, `montage/`), plateforme `ad3b89a` (`gabarits/instance/`, `contrats/agent/`), centrale
`cbdcd3c` (`supervision.ts`, `sauvegarde.ts`, `temoin.ts`).

---

## Pourquoi

Une sauvegarde qu'on n'a jamais relue n'en est pas une : NFR-7 promet une remise en route en 4 heures. Et une restauration
qui ramènerait la licence, l'horloge ou le registre des consentements d'hier ferait reculer la confiance (AD-16) ; une
restauration du mauvais instant défait une migration à moitié (FR-18) ; des `eventId` rejoués après une restauration
seraient pris pour des doublons (AD-6). D'où : le point de restauration choisi par une règle, l'époque, et un test chaque
mois dans un projet qui ne touche à rien.

## Ce qui existait déjà (relu avant la fiche)

- **1196** : les jeux (`<sauvegardes>/<id>/jeu.json`, HMAC ; parties `mongo.psv1`, `minio.psv1`), `lireJeu`,
  `dechiffrerFichier` (flux, étiquette GCM vérifiée à la fin), `chaineRestaurable` (complète puis incréments), `GET
  /sauvegardes` (`restaurable` par jeu). La capture : `mongo-complete` = `mongodump --archive --gzip` (hors `local`),
  `mongo-increment` = la tranche `]précédent, point]` de `local.oplog.rs`, `minio-complete` = `tar` du volume,
  `minio-increment` = les fichiers modifiés et la liste `.prospera-liste` de tous.
- **Rien de la restauration** : ni gabarit, ni époque (aucune clé `epoque` dans le magasin ni dans le miroir), ni test, ni
  sauvegarde forcée avant `MIGRER_REEL`.
- **Le plan (1135)** : `promotionPlan` du magasin, chaque étape horodatée (`etapes[].debut`) sur l'horloge scellée,
  enregistrée avant d'être jouée et rejouée après une coupure. Un échec dans le réel d'une version `AVEC_PERTE` : `ARRETEE`,
  « seul le DSI décide » (FR-18).
- **Le voyant** est calculé par la centrale (`supervision.ts`, D-1191-10) depuis `supervision` de la charge du contact.
- **La centrale** sait déjà qu'une lacune de compteur n'est pas sanctionnée (`temoin.ts`, `LACUNE`).
- **Pas de registre d'effacements** dans le moteur (AD-38 : il vient avec l'effacement de l'essai prospect) ; **pas de
  registre des consentements** dans l'agent (EPIC-157 : STORY-1199). Restaurer ne touche pas le magasin : quand ils
  viendront, ils ne reculeront pas non plus.

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

**Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de module, aucun droit, rien au catalogue, aucun fichier commun.

- **prospera-plateforme**, étiquette **`contrats-agent-v1.8`**, ajouts seuls :
  - `gabarits/instance/restauration.compose.json` (neuf) : le projet `<instance>-<espace>-restauration`, un service
    `restauration` (`mongo:8.0`) qui lit une partie **déchiffrée sur son entrée standard** : `mongo-vider`, `mongo-complete`,
    `mongo-increment` (rejeu de l'oplog), `minio-vider`, `minio-complete`, `minio-increment` (la liste rejoue les
    suppressions), `inventaire` ; il monte `minio-donnees` **en écriture** (lui seul) et les secrets de l'espace en lecture,
    jamais un volume de l'agent.
  - `gabarits/instance/test-restauration.compose.json` (neuf) : le projet **jetable** `<instance>-<espace>-test-restauration`
    : son propre `mongo`, son propre volume `minio-donnees`, son réseau ; **rien d'externe** (aucun volume, réseau ni secret
    de l'instance) ; même script que la restauration.
  - `sauvegardes.json` : bloc `restauration` (`testMensuel`, `reessaiApresHeures` : 24).
  - `scripts/gabarits-instance.ts` : fautes neuves `TEST_NON_JETABLE` (le projet du test nomme un volume, un réseau ou un
    secret externe) et `RESTAURATION_DIVERGENTE` (le script du test n'est pas celui de la restauration) ; `VOLUME_EXCLU`
    s'applique aux deux gabarits.
  - `contrats/agent/agent-executeur.openapi.json` **1.6.0** : `GET /heure` rend `epoque` ; `GET /sauvegardes` rend `epoque`,
    `pointDeRestauration`, `test` (le dernier), `derniereRestauration` ; `GET /promotion` : attente `SAUVEGARDE_AVANT_MIGRER`.
  - `contrats/agent/contact-requete.schema.json` : `supervision.sauvegardes` (facultatif : dernière sauvegarde, dernier test,
    époque).
- **agent-instance 0.10.0** : copie `v1.8` ; `src/sauvegardes/restauration.ts` ; `agent-montage restaurer` ; journal
  `RESTAURATION_DEMANDEE`, `RESTAURATION_REFUSEE`, `RESTAURATION_COMMENCEE`, `RESTAURATION`, `RESTAURATION_EN_ECHEC`,
  `TEST_DE_RESTAURATION`, `SAUVEGARDE_AVANT_MIGRER`, `SAUVEGARDE_AVANT_MIGRER_EN_ECHEC`.
- **centrale-service** : copie `v1.8` ; voyant `ORANGE` quand le dernier test de restauration a échoué ; `sauvegardes` dans
  la ligne du parc ; `npm run restaurer` (sa restauration, AD-35). Aucune route publique neuve.
- **A** : rien à générer maintenant (l'écran de la console d'EPIC-153 lira `GET /parc` : `voyant`, `sauvegardes`). **C**,
  **D** : rien.

## Ce qui doit être vrai à la fin

1. **Le point de restauration** : le jeu restaurable le plus récent du réel **antérieur à l'étape « migrer »** du plan
   inscrit ; **jamais un autre sans décision écrite du DSI** (refus `DECISION_DSI_REQUISE`).
2. **Une sauvegarde forcée juste avant `MIGRER_REEL`** : le point de restauration d'une migration a quelques secondes, pas
   jusqu'à une heure.
3. **Restaurer** : la chaîne vérifiée entière avant de toucher quoi que ce soit ; Mongo et MinIO remis au point (les
   suppressions comprises) ; **l'époque incrémentée** ; les parties A redémarrées ; journal `RESTAURATION` (jeu, instant
   restauré, époque, décision).
4. ⛔ **Restaurer ne fait reculer ni la licence, ni l'horloge, ni le registre des consentements** : le magasin n'est jamais
   réécrit (seule l'époque monte, le journal s'allonge), le miroir garde l'époque et n'avance que.
5. **Le test mensuel**, dans un projet Compose jetable qui ne monte rien de l'instance, puis détruit (`down -v`) ; son échec
   passe le voyant de la centrale à l'**orange** par le signal.
6. **La centrale** se restaure depuis ses jeux ; une instance qui la recontacte avec un compteur plus haut est une lacune
   journalisée, jamais sanctionnée.
7. Prouvé par les tests des trois dépôts, la mutation de la logique neuve, et **une restauration réelle** de Mongo et MinIO
   dans une pile `grp-b` (verrou Docker, 30 minutes au plus) : le test mensuel et la restauration du réel.

## Décisions retenues par défaut (contestables)

- **D-1197-1 — Où** : agent `src/sauvegardes/restauration.ts` (le choix, pur ; le port `Restaurateur` et son implantation
  Compose ; la demande, la restauration du réel, le test mensuel), `src/executeur/epoque.ts` ; plateforme : les deux gabarits,
  le juge, les contrats ; centrale : `supervision.ts`, `restaurer.ts`.
- **D-1197-2 — Le point de restauration** : parmi les jeux restaurables (`chaineRestaurable`) de l'espace réel, le plus
  récent dont l'instant est **strictement antérieur au début de la première étape `MIGRER_REEL`** du plan inscrit
  (`promotionPlan`, quel que soit son statut) ; sans plan, ou sans `MIGRER_REEL` jouée : le plus récent. Un autre jeu
  (`--jeu`) n'est restauré qu'avec une **décision écrite** (`--decision`, 20 à 500 caractères, et `--par`), journalisée.
- **D-1197-3 — La demande du DSI** : `run --rm agent-montage restaurer [--jeu <id> --decision "…" --par "…"]` écrit
  `<echange>/restaurations/demande-<uuid>.json`, **authentifiée** par un HMAC sous la clé des sauvegardes (`demande@1`) : le
  contact monte l'échange mais n'a pas la clé, il ne peut pas en forger ; une demande n'est traitée qu'une fois (identifiants
  gardés au magasin). L'exécuteur répond dans `resultat-<uuid>.json` et au journal. Refus nommés : `DEMANDE_NON_AUTHENTIQUE`,
  `DEJA_TRAITEE`, `EXECUTANT_ABSENT`, `PROMOTION_EN_COURS`, `AUCUN_JEU_RESTAURABLE`, `JEU_NON_RESTAURABLE`,
  `DECISION_DSI_REQUISE`.
- **D-1197-4 — Restaurer le réel, dans l'ordre** : (1) chaque jeu de la chaîne relu (HMAC) et chaque partie re-hachée
  (sha256) **avant** de toucher quoi que ce soit ; (2) `epoque + 1` et `RESTAURATION_COMMENCEE` dans une transaction (dès que
  les données bougent, les `eventId` sont neufs) ; (3) `docker stop` des conteneurs en marche de l'espace hors socle (les
  parties A), puis de `minio` ; (4) `mongo-vider` (toutes les bases hors `admin`, `config`, `local`), puis pour chaque jeu
  `mongo-complete` ou `mongo-increment`, puis `minio-vider`, `minio-complete`, `minio-increment`… — chaque partie
  **déchiffrée en flux vers l'entrée standard** du conteneur, jamais en clair sur un disque ; (5) **toujours** `docker start`
  de `minio` puis des parties A (bloc `finally`) ; (6) `RESTAURATION` (jeu, instant restauré, époque, décision) ou
  `RESTAURATION_EN_ECHEC` (code, alerte).
- **D-1197-5 — Mongo** : la complète par `mongorestore --archive --gzip --drop`, sans `admin.*` ni `config.*` (les comptes
  viennent des secrets de l'espace, qui ne sont pas sauvegardés) ; un incrément : la tranche d'oplog chargée dans une base de
  passage (`prospera_rejeu`), débarrassée des no-op et de `config.*` / `admin.system.*`, rejouée par `mongorestore
  --oplogReplay` (depuis un `tmpfs`), puis la base de passage supprimée.
- **D-1197-6 — MinIO** : le volume vidé (minio arrêté), la complète extraite ; un incrément : ses fichiers extraits
  par-dessus, puis tout fichier absent de sa `.prospera-liste` supprimé (les suppressions), la liste retirée.
- **D-1197-7 — L'époque** : clé `epoque` du magasin (0 au départ), ajoutée aux clés de confiance du **miroir** (elle n'avance
  que, un recul local la reprend du miroir) ; servie par `GET /heure` (le port de la partie A, qui la met dans ses `eventId`
  et ses clefs d'échéance, AD-6) et `GET /sauvegardes`.
- **D-1197-8 — Le test mensuel** : dû quand aucun test n'a **réussi** dans le mois UTC de l'horloge scellée et qu'aucun essai
  n'a eu lieu depuis `reessaiApresHeures` (24) ; sur le jeu restaurable le plus récent du réel ; projet jetable
  `<projet>-reel-test-restauration` : `up -d --wait mongo`, la chaîne restaurée par les mêmes actions, `inventaire`, puis
  **toujours** `down -v`. Réussi = chaque jeu authentique, chaque empreinte et chaque étiquette GCM justes, chaque commande à
  0, la liste MinIO conforme, l'inventaire lu (bases, collections, documents, fichiers : comptes seulement). Résultat
  `sauvegardeDernierTest` du magasin, journal `TEST_DE_RESTAURATION`. Le réel n'est pas touché : l'époque ne bouge pas.
- **D-1197-9 — Le voyant** : l'agent porte `supervision.sauvegardes` (dernière sauvegarde, dernier test : statut, date, code ;
  époque) dans la charge du contact ; la centrale passe le voyant à `ORANGE` quand le dernier test est `ECHOUE` (sous le
  rouge : silence, écart de sonde, anomalie) et rend `sauvegardes` dans la ligne du parc.
- **D-1197-10 — La sauvegarde forcée avant `MIGRER_REEL`** : avant d'enregistrer la **première** étape `MIGRER_REEL` d'un plan,
  l'agent capture le réel (incrément, ou complète s'il n'y a pas de chaîne), puis horodate l'étape **après** : ce jeu est le
  point de restauration. Une étape rejouée après une coupure ne recapture pas (elle prendrait des données à moitié migrées).
  Échec de la capture : une version `AVEC_PERTE` **attend** (`SAUVEGARDE_AVANT_MIGRER`, rejouée à chaque tour : pas de migration
  sans point de retour) ; une version `SANS_PERTE` continue (son retour relance, sans restaurer), journal
  `SAUVEGARDE_AVANT_MIGRER_EN_ECHEC`. Sans sauvegardes configurées : rien.
- **D-1197-11 — Exclusion** : restauration et test passent dans le tour des sauvegardes (ni promotion ni sonde pendant) ; une
  restauration est refusée pendant un plan `EN_COURS` (un plan `ARRETEE` d'une `AVEC_PERTE` la laisse passer : c'est son cas).
- **D-1197-12 — La centrale** : `npm run restaurer [-- <id>]`, centrale arrêtée : le jeu le plus récent (sur la machine, sinon
  sur l'hôte de la plateforme) ou celui nommé, relu (HMAC, empreintes) ; la base courante gardée à côté
  (`<base>.avant-restauration-<instant>`), jamais effacée ; la base et l'AC réécrites. La lacune de compteur qui suit est
  journalisée, jamais sanctionnée (`temoin.ts`, prouvé sur une base restaurée).
- **D-1197-13 — Le bilan de montage** : `agent-montage bilan` rend `sauvegardeTestee` (`REUSSI`, `ECHOUE`, `JAMAIS` ; date,
  jeu), relu du magasin.

## Nommé pour plus tard

- **Le registre d'effacements (AD-38)** : il n'existe pas encore ; quand l'effacement de l'essai prospect viendra, l'agent le
  rejouera après toute restauration, avant de rouvrir les gardes.
- **La partie A lit l'époque** (`GET /heure`) dans ses `eventId` et ses clefs d'échéance : à la story de la partie A qui
  consomme le port.
- L'écran `AP-` de la console (EPIC-153) : état des sauvegardes et du dernier test, par instance.

---

## Livraison (2026-12-09)

- **prospera-plateforme #53** — `dev` **`df47cdf`** (`headRefOid` `39ee658`), étiquette **`contrats-agent-v1.8`** :
  `restauration.compose.json`, `test-restauration.compose.json` (projet jetable : `mongo` sain, `preparer-volume` qui rend le
  volume à 65532, puis `restauration`), juge `TEST_NON_JETABLE` et `RESTAURATION_DIVERGENTE`, bloc `restauration` de
  `sauvegardes.json`, exécuteur et contact 1.6.0, README des gabarits.
- **agent-instance #12** — `dev` **`359fb4a`** (`headRefOid` `c0234f7`), **`agent-0.10.0`** :
  `src/sauvegardes/restauration.ts`, `src/executeur/epoque.ts`, crochet de promotion, phase `restaurer` du montage,
  `sauvegardeTestee` du bilan.
- **centrale-service #13** — `dev` **`4428b25`** (`headRefOid` `98a5074`) : voyant, `sauvegardes` dans le parc,
  `src/restaurer.ts` et `npm run restaurer`.

### Preuves

- Node 25 : plateforme **864/864**, agent **244/244**, centrale **191/191** ; `typecheck` verts ; fusion sur preuves locales
  (commentaire « Preuves locales (sans CI GitHub) » sur chaque PR).
- Mutation : agent **30/30** (`restauration.ts`, `epoque.ts`, miroir, crochet de promotion, `/heure` ; trois survivants
  tués par des cas ajoutés : époque locale plus haute que le miroir, `MIGRER_REEL` rejouée sans recapture, première mise en
  place sans capture) ; centrale **15/15** (un survivant tué : base SQLite intègre mais sans registre).
- **Pile réelle `grp-b-1197`** (verrou Docker : 19:57 → 19:59, 20:11 → 20:13, 20:39 → 20:41 ; rendu à chaque fois, aucun
  conteneur ni volume restant) — Mongo 8.0 en jeu de réplicas et MinIO du gabarit `espace.compose.json`, un écrivain qui
  insère sans arrêt, complète puis incrément par l'agent :
  - **test mensuel** `REUSSI` en ~28 s dans le projet jetable : inventaire **157** documents = les insertions de l'oplog
    jusqu'au point ; projet et volumes jetables détruits (0 restant) ; le réel n'a pas bougé (écrivain en marche) ;
  - **restauration du réel** `RESTAUREE` en ~18 s, après 494 documents et une `piece-3` écrits depuis le point : les
    documents d'avant le geste sont **157** (exactement le point), `pieces/` = `piece-1`, `piece-2` (la `piece-3` ôtée),
    `.prospera-liste` retirée, fichiers à 65532 ; minio et l'écrivain redémarrés, l'écrivain écrit de nouveau ;
  - **époque 1**, l'état de confiance du magasin **inchangé** hors époque et clés des sauvegardes, journal chaîné intact.
  - Deux essais d'abord, gardés comme preuves du chemin d'échec : `MINIO_VIDER_EN_ECHEC` (pièces écrites en `root` par le
    banc), puis `MINIO_COMPLETE_EN_ECHEC` (la racine du volume réel est `0:0 777`, `tar` voulait lui rendre son heure) —
    chaque fois Mongo restauré (154, 158 = le point), minio et l'écrivain **redémarrés**, époque ouverte, alerte au journal.
    Corrigé dans le gabarit (`--no-overwrite-dir`, plateforme `39ee658`).

### Écarts à la fiche

- **D-1197-2** : après un plan **conclu** (`PROMUE` ou `REVENUE`), la règle `DEPUIS_LE_PLAN` : le jeu le plus récent depuis
  sa fin ; `PROMUE` sans jeu depuis : aucun point (les données d'avant la migration ne vont plus avec la version en
  service) ; `REVENUE` sans jeu depuis : `AVANT_MIGRER`.
- **D-1197-8** : pas de `up -d --wait` : `compose run` de `restauration` attend `mongo` sain et `preparer-volume` terminé.
- **D-1197-10** : une première mise en place (`INSTALLATION`) ne capture pas (rien à sauvegarder).
- **D-1197-11** : un tour qui a traité une demande ne lance pas aussi le test mensuel (un geste lourd par tour) ;
  `ouvrirEpoque` ne journalise pas lui-même (l'appelant, dans sa transaction).
- **D-1197-12** : pour le jeu choisi, la copie de la machine d'abord, celle de l'hôte de la plateforme si la première ne se
  vérifie pas ; la base déchiffrée est ouverte par SQLite (`integrity_check`, registre présent) avant de toucher ; la clé
  n'est jamais créée par la restauration ; le WAL de la base courante est gardé avec elle.
- **D-1197-6** : la racine du volume MinIO est gardée telle quelle (`--no-overwrite-dir`) ; un fichier qui n'appartient pas
  à 65532 fait échouer la restauration (alerte), jamais en silence.

### Nommé pour plus tard (ajouts)

- La partie A lit `epoque` (`GET /heure`) dans ses `eventId` : rien ne la consomme encore.


# STORY-1269 : `llama-server` sous l'agent — paliers P0, P1, P2 mesurés au démarrage, repli dit à l'écran

Status: in-progress (2026-12-22, tout ce qui se fait sans Docker est fait ; en file pour la passe Docker de B) — lot 10 de B, n° 13 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 13 ;
identifiant réservé par le plan). Story neuve (pas une PR du poste 2 : rien au tracker, dans `stories/` ni dans
`coordination/journal-poste-2.md` le 22/12).

**Épic :** EPIC-255 (passerelle de langage, modèle ouvert hébergé, `llama-server` sur l'instance) · FR-35, FR-41,
FR-182 · spine de l'IA commune AD-3 (différence 2), AD-10, AD-24, AD-25 ; spine du moteur AD-9 (amendement du
13/11 : écart nommé `PALIER_INSUFFISANT` au signal), AD-10 (Compose, l'agent seul aux commandes), AD-33 (`migrer`).
**Dépôts :** `prospera-plateforme` (`contrats/ia/` → `contrats-ia-v15`, la v14 étant prise par 1273 ; `contrats/agent/` → `contrats-agent-v1.14`),
`agent-instance` (mesure, palier, `llama-server` dans la composition), `centrale-service` (copie v1.14, ligne du parc),
`prospera-ia-service` (palier lu par l'adaptateur local, repli `PALIER_INSUFFISANT`, garde de l'essai, rôle MongoDB du
registre).
**Points :** 8 · **Dépend de :** 1268 (passerelle : `LLM_BASE_URL`, `LLM_MODEL`, repli « Rédigé sans modèle de
langage »), 1190 (sonde du montage), 1191 (supervision), 1135 (exécutant Compose), 1202 (modèles communs).
**Attendue par :** 1270 (modèle hébergé : même passerelle), 1274 (boucle locale), A (le motif du repli à l'écran).
**Sources :** plan §4.2, §4.4 (P1 = `Qwen2.5-7B-Instruct` Q4_K_M, licence par la fiche d'AD-25) ; EPIC-255 (« Fini
quand ») ; spine IA AD-24, AD-25 ; PRD IA FR-41 (paliers publiés et datés, mesure au démarrage, écart nommé), annexe D
(`ia.materiel.palier`, `ia.modele.licence_verifiee`) ; arbitrages du PO du 16/12 (points 3 et 5) et du 17/12 (point 10).
**Code relu avant la fiche :** `prospera-ia-service` `fec401a` (`MNV-1273-integ` : `passerelle/configuration.ts`,
`passerelle.service.ts`, `profil/`, `profil/adaptateurs/source-modele-langage.ts`, `config/env.validation.ts`,
`sante*.ts`, `capacites/index.ts`, `propositions/depot-mongo.ts`, `docker-compose.yml`, `Dockerfile`) ;
`agent-instance` `ef6c09d` (`executeur/main.ts`, `executant.ts`, `supervision.ts`, `depot.ts`, `http.ts`,
`montage/sonde.ts`, `modeles/modeles.ts`) ; `prospera-plateforme` `268f9ff` (`contrats/ia/`, `contrats/agent/
contact-requete.schema.json`, `test/contrats-ia.test.ts`) ; `centrale-service` `3e1c7fb` (`supervision.ts`).

---

## Pourquoi

Sur l'instance du client, les capacités de langage n'ont droit qu'à un modèle ouvert exécuté sur la machine même, par
`llama-server`, démarré par l'agent. Un serveur sans processeur graphique ne doit ni refuser de démarrer ni promettre ce
qu'il ne tient pas : il mesure sa machine, dit son palier (P0 sans modèle, P1 petit modèle, P2 intermédiaire), éteint en
le disant ce qu'il ne sert pas, et la capacité rend son gabarit avec « Rédigé sans modèle de langage : version
simplifiée ». Un écart entre le palier vendu au contrat et le palier mesuré remonte à la centrale, nommé.

## Ce qui existait déjà (relu avant la fiche)

- **Passerelle (1268, 1271, 1272)** : `LLM_BASE_URL` vide ⇒ inactive (P0 de fait), repli `PASSERELLE_INACTIVE` ; en
  `LOCAL`, l'adaptateur `source-modele-langage` n'admet qu'un hôte interne (`FOURNISSEUR_HORS_PROFIL`) et dit le modèle
  « sur l'instance » (la santé y passe) ; `sante` n'a de moteur `langage` que si un modèle est configuré (D-1268-8).
- **Agent** : la sonde du montage (1190) mesure processeurs, mémoire et disque, pas la mémoire graphique ; la composition
  (1135) n'écrit pour chaque service que `image`, `restart`, `PROSPERA_ESPACE` et des étiquettes ; la supervision (1191)
  attend un conteneur sain pour chaque service du manifeste ; aucune notion de palier ni de modèle de langage.
- **Plateforme** : aucun catalogue de paliers ni fiche de licence ; le signal (`contact-requete@1`, `supervision`) n'a
  pas d'objet matériel ; `redaction@1` ne connaît pas `PALIER_INSUFFISANT`.
- **Essai et registre** : `IA_CAPACITE_ESSAI=ACTIVE` monte les capacités d'essai partout (aucune notion
  d'environnement) ; le registre est en base séparée, mais sans rôle : rien n'empêche un `update` ou un `delete`.

## Contrats annoncés avant le code (« ⚠ Contrats » du journal de B, 22/12)

1. **`contrats-ia-v15`** (`prospera-plateforme/contrats/ia/` ; annoncée v14, renumérotée : la v14 est celle de 1273) :
   - `paliers-materiel.json` + schéma (`ia.materiel.palier`, version 1, daté, `provisoire: true`) : P0, P1, P2 avec
     leurs seuils (processeurs, mémoire, mémoire graphique, disque libre), le modèle par défaut du palier et le budget
     de latence ; le palier mesuré est le plus haut dont **tous** les seuils tiennent.
   - `modeles-langage.json` + schéma (`ia.modele.licence_verifiee`) : la fiche de licence, modèle par modèle (code,
     famille, taille, quantification, format GGUF, licence SPDX, `licenceVerifiee`, date et source de la vérification,
     usage commercial, palier minimal, fichiers avec octets et condensat).
   - `redaction.schema.json` : `motifRepli` admet **`PALIER_INSUFFISANT`** (ajout à une liste fermée, GABARIT seulement).
2. **`contrats-agent-v1.14`** (`contrats/agent/`) : `contact-requete@1` → `supervision.materiel` facultatif (palier
   mesuré, palier du contrat, écarts `PALIER_INSUFFISANT`, langage `ACTIF` ou `DESACTIVE` et son motif, modèle servi,
   date de mesure) ; `agent-executeur.openapi.json` : `GET /supervision` le rend aussi.
3. Aucune route, aucun fait Kafka, aucun code d'erreur neuf dans `prospera-ia-service`. Variables neuves : `IA_PALIER`,
   `IA_PALIER_CONTRAT`, `IA_ENVIRONNEMENT` (ia) ; `AGENT_IA_PALIER_CONTRAT`, `AGENT_MODELES_LANGAGE`,
   `AGENT_MATERIEL_SIMULATION` (agent).

## Ce qui doit être vrai à la fin (critères d'acceptation)

1. **Mesure au démarrage** : l'exécuteur mesure processeurs, mémoire, disque libre et mémoire graphique (NVIDIA,
   `nvidia-smi`) ; il garde la mesure et le palier tenu, le journalise (`PALIER_MESURE`) et le rend dans
   `GET /supervision` et au contact (`supervision.materiel`). Sans processeur graphique : **P0**, dit.
2. **Écart nommé** : palier mesuré sous le palier du contrat ⇒ écart `PALIER_INSUFFISANT` au signal et au journal.
3. **Licence** : un modèle n'est servi que si sa fiche dit `licenceVerifiee: true`, que son fichier GGUF est déposé et
   que son condensat sha256 est celui de la fiche ; sinon le langage est `DESACTIVE` avec un motif nommé
   (`LICENCE_NON_VERIFIEE`, `MODELE_ABSENT`, `MODELE_NON_EMPREINT`, `EMPREINTE_DIFFERENTE`) et l'instance sert en P0.
4. **`llama-server` sous l'agent** : au palier P1 ou plus, avec un modèle admis, le service `modele-langage` du
   manifeste entre dans la composition du réel et de l'essai (un seul modèle par espace, sans état), **sans port
   publié**, le dossier des modèles en lecture seule ; le service `ia` reçoit `LLM_BASE_URL=http://modele-langage:8080/v1`,
   `LLM_MODEL`, `LLM_REGION=instance`, `IA_PALIER`, `IA_PALIER_CONTRAT`. En P0, `modele-langage` est retiré de la
   composition, de la santé et de la sonde (désactivé en le disant, jamais « dégradé » à tort).
5. **Côté service, en local** : `IA_PALIER` sous `IA_PALIER_CONTRAT` ⇒ `sante` rend le moteur `langage` en `DEGRADE`
   et toute capacité de langage rend son gabarit, mention « Rédigé sans modèle de langage : version simplifiée », motif
   **`PALIER_INSUFFISANT`** (la lecture d'une pièce ne part pas non plus, D-1269-12) ; `IA_PALIER=P0` avec un modèle posé, ou un
   modèle posé sans `IA_PALIER` : le service ne démarre pas. En ligne, `IA_PALIER*` posées : le service ne démarre pas
   (différence 2 d'AD-3, le palier est une affaire d'instance).
6. **Modèle arrêté** (P1, `llama-server` tombé) : la capacité rend son gabarit (`MODELE_INDISPONIBLE`) et `sante` rend
   `DEGRADE` (acquis de 1268, rejoué contre un vrai `llama-server` à la passe Docker).
7. **Arbitrage du PO, points 3 et 10** : `IA_CAPACITE_ESSAI=ACTIVE` hors `IA_ENVIRONNEMENT` `DEVELOPPEMENT` ou
   `RECETTE` (défaut `PRODUCTION`) ⇒ le service ne démarre pas (refus de montage).
8. **Arbitrage du PO, point 5** : un rôle MongoDB `iaRegistreAjoutSeul` protège le registre : `registre` et `acces` en
   lecture et ajout seulement, `contextes` en lecture, ajout et purge (mise à jour), aucune suppression ni destruction ;
   appliqué par le point d'entrée `migrer` du service (AD-33, `MONGODB_URI_ADMIN`), idempotent ; un `update` ou un
   `delete` sur `registre` est refusé par le serveur (preuve sur un `mongod --auth`).

## Décisions retenues par défaut (contestables)

- **D-1269-1** — **Seuils des paliers** (PROVISOIRES, à mesurer avant le premier devis, FR-41) : P1 = 4 processeurs,
  16 Gio, **8 Gio de mémoire graphique** (7-8 Md en Q4_K_M, extrait de recherche §5), 20 Gio libres ; P2 = 8
  processeurs, 32 Gio, **24 Gio** (27-35 Md), 40 Gio libres. Budgets de latence p95 : P1 20 s, P2 15 s par rédaction
  (provisoires). Un serveur sans carte graphique est P0, quelle que soit sa mémoire (AD-25 : P0 est le défaut).
- **D-1269-2** — **Modèles par défaut** : P1 `qwen2.5-7b-instruct-q4_k_m` (Apache-2.0, lue le 22/12 sur les fiches
  Hugging Face `Qwen/Qwen2.5-7B-Instruct` et `-GGUF` ; le Q4_K_M officiel est en **deux fichiers**, `-00001-of-00002`
  et `-00002-of-00002`, que `llama-server` charge par le premier), P2 `qwen2.5-32b-instruct-q4_k_m` (Apache-2.0) ; `qwen2.5-3b-instruct` (licence Qwen Research,
  **non commerciale**) est inscrit `licenceVerifiee: false` : développement seulement, jamais servi sur une instance ;
  `qwen2.5-0.5b-instruct-q4_k_m` (Apache-2.0, usage `PREUVE`) sert la preuve mécanique : servi seulement avec la racine
  de `test`, où son condensat absent de la fiche est toléré (le condensat calculé est journalisé, `PALIER_MESURE`).
- **D-1269-3** — **Condensat des fichiers GGUF** : la fiche porte `condensat: null` tant que le fichier n'est pas
  empaqueté (EPIC-258 reprendra la ligne de modèles) ; l'agent refuse alors de servir (`MODELE_NON_EMPREINT`) au lieu
  de faire confiance au fichier déposé. Fixer l'empreinte = déposer le fichier choisi et inscrire son sha256 (geste de
  l'utilisateur ou de 1270).
- **D-1269-4** — **Palier du contrat** : `AGENT_IA_PALIER_CONTRAT` (dossier d'installation), défaut `P0` (défaut
  contractuel). L'état voulu le portera quand la centrale le saura (nommé pour plus tard).
- **D-1269-5** — **Mémoire graphique** : NVIDIA seulement en 1.0 (`nvidia-smi --query-gpu=memory.total`, somme des
  cartes) ; absent, en échec ou illisible ⇒ 0 Gio. Une mesure de simulation (`AGENT_MATERIEL_SIMULATION`) n'est admise
  qu'avec l'environnement `test` (même règle que D-1190-3).
- **D-1269-6** — **Noms des services** : `modele-langage` (le `llama-server` du manifeste) et `ia` (le service qui
  reçoit les variables du modèle). Commande : `--model /modeles/<fichier> --alias <code> --host 0.0.0.0 --port 8080
  --ctx-size 4096 --parallel 2 --n-gpu-layers 999` (0 sans carte), sans `--slot-save-path` (sans état, Q-3 de la spine) ;
  réservation des cartes NVIDIA seulement si la mesure est réelle et en voit une. Les modèles sont dans un **volume
  Docker externe** (`AGENT_VOLUME_MODELES`, défaut `<projet>-modeles-langage`), monté en lecture seule dans
  `modele-langage` et lu par l'agent sous `AGENT_MODELES_LANGAGE` : jamais un chemin de l'hôte (AD-36). Un manifeste
  sans `modele-langage` : `ia` reçoit `IA_PALIER=P0` (le palier SERVI, pas le mesuré).
- **D-1269-7** — **Environnement du service** : `IA_ENVIRONNEMENT` (`DEVELOPPEMENT`, `RECETTE`, `PRODUCTION`), défaut
  `PRODUCTION` (fermé : sans le dire, l'essai ne monte pas). La pile de développement pose `DEVELOPPEMENT`.
- **D-1269-8** — **Rôle du registre** : privilèges `find`, `insert`, `createCollection`, `createIndex` sur `registre`
  et `acces`, plus `update` sur `contextes` ; `readWrite` sur la base du service ; aucun `remove`, `dropCollection`,
  `dropDatabase`. Le point d'entrée `migrer` crée ou met à jour le rôle et l'utilisateur du service
  (`MONGODB_UTILISATEUR`, mot de passe par `MONGODB_MOT_DE_PASSE`), sans rien supprimer.
- **D-1269-9** — **Centrale** : copie `contrats-agent-v1.14` et la ligne du parc rend `materiel` (null pour un agent
  qui ne le porte pas) ; aucune alerte neuve (le voyant reste celui de la santé).
- **D-1269-10** — **Pile sans agent** : en local, sans `IA_PALIER` ni `IA_PALIER_CONTRAT`, aucun palier n'est dit et le
  comportement de 1268 est inchangé (pile de développement, Ollama) ; dès qu'une des deux est posée, la règle est fermée.
- **D-1269-11** — **Modèle servi sous le contrat** (P1 servi, contrat P2) : le modèle sert quand même (mieux qu'un
  gabarit) ; l'écart est dit (`sante` `DEGRADE`, signal `PALIER_INSUFFISANT`), rien n'est retiré.
- **D-1269-12** — **Lecture d'une pièce** : sous le palier, la lecture ne part pas et rend `PASSERELLE_INACTIVE` (aucun
  motif neuf) : la phrase de non-lecture vient du référentiel daté `lecture-piece-togo.json`, dont l'empreinte est
  épinglée ; un motif `PALIER_INSUFFISANT` y demanderait une version neuve du référentiel (nommé pour plus tard).

## Preuves prévues

- Sans Docker : plateforme (`contrats-ia`, `contrats-agent`), agent (`node --test`, typecheck), centrale (copie,
  `node --test`), ia-service (jest par chemin, lint, tsc, build, balayage, mutation sur la logique neuve).
- **Passe Docker (à la file de B, non lancée)** : (a) pile ia : `ia-local` avec `IA_PALIER=P0` et
  `IA_PALIER_CONTRAT=P1` ⇒ `sante` `DEGRADE`, rédaction `PALIER_INSUFFISANT` ; (b) P1 réel :
  `ghcr.io/ggml-org/llama.cpp:server` (processeur) + `qwen2.5-0.5b-instruct-q4_k_m` (≈ 0,4 Go) en service
  `modele-langage` sans port publié, `ia-local` dessus ⇒ une rédaction `LANGAGE` ; arrêt du modèle ⇒ gabarit
  `MODELE_INDISPONIBLE` et `DEGRADE` ; (c) agent en environnement `test`, mesure simulée P1, composition écrite et
  posée ; (d) rôle du registre sur `mongo:8.0 --auth` : ajout accepté, `update` et `delete` refusés ; (e) étage
  `verification` de l'image ia (= la CI), contrat HTTP des deux profils.

## Nommé pour plus tard

- Le palier du contrat dans l'état voulu signé (centrale) ; une alerte du parc sur `PALIER_INSUFFISANT`.
- Les condensats des GGUF de P1 et P2 et leur paquet signé (EPIC-258) ; cartes non NVIDIA.
- La recette d'un palier au volume (latence p95, débit, « le surplus attend ou se replie ») : 1255.

## Livraison sans Docker (22/12) — en file pour la passe Docker

- **Plateforme** : #73 fusionnée (dev `68ff7fd`), étiquettes **`contrats-ia-v15`** et **`contrats-agent-v1.14`** ;
  preuves locales Node 24 : typecheck 0, `npm test` 997/997, contrats générés à jour.
- **agent-instance** **#18** en brouillon (`3016304`) : `src/materiel/materiel.ts` (mesure, palier, licence, décision),
  composition au palier (`executant.ts`), santé et sonde au palier (`supervision.ts`), `supervision.materiel` au contact
  et dans `GET /supervision`, mesure au démarrage (`main.ts`), agent-0.16.0, copie `contrats-agent-v1.14` (plus
  `contrats/ia/paliers-materiel.json` et `modeles-langage.json`).
- **centrale-service** **#19** fusionnée (dev `023f26c`) : copie v1.14, `materiel` gardé et rendu au parc (D-1269-9) ; 220/220, tsc 0.
- **prospera-ia-service** **#39** en brouillon (`5b0de8e`, empilée sur `MNV-1273-integ`) : palier lu par l'adaptateur
  local, repli `PALIER_INSUFFISANT`, `sante` `DEGRADE` ; `IA_ENVIRONNEMENT` et refus de l'essai ; rôle
  `iaRegistreAjoutSeul` et point d'entrée `migrer` (`/usr/local/bin/migrer`) ; `modele-langage` (profil `llama`) dans la
  pile ; copie `contrats-ia-v15`.
- **Reste à la passe Docker** : (a) → (e) de « Preuves prévues » ; `test/mongo/role-registre.mongo.spec.ts` sur un
  `mongo:8.0` avec `MONGO_INITDB_ROOT_USERNAME` (`MONGODB_URI_AUTH_ADMIN`) ; puis rebase sur `dev` (après #37, 1272,
  1273), fusions, docs.

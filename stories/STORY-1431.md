# STORY-1431 : un service prévenu s'arrête de lui-même

Status: in-progress — fiche écrite le 2026-12-26 par le groupe D.

**Nature :** défaut commun à presque tous les services. **Complexité :** petite par dépôt.
**Origine :** passe Docker du groupe D du 26/12/2026, étape « Kafka coupé, chaque service s'arrête seul ».

---

## Ce qui a été mesuré

Kafka coupé, puis `docker stop -t 40` :

| Service | Durée | Résultat |
|---|--:|---|
| comptabilité | 48 s | s'arrête seule (code 0), mais bien après les 10 s que Docker laisse par défaut |
| notification | 109 s | **tué** (code 137) |
| document | 118 s | **tué** (code 137) |

## La cause (lue dans `origin/dev`)

L'image lance `node dist/main.js` : node est le premier processus du conteneur, et le noyau ignore `SIGTERM` pour lui tant que
le programme ne l'écoute pas. NestJS ne l'écoute que si on le lui demande. Le service est donc tué **à chaque arrêt, même avec
Kafka en marche**, et tout son code de fermeture (`onModuleDestroy`, `onApplicationShutdown`) ne sert jamais.

| État | Services |
|---|---|
| N'écoutent rien | admin-panel, auth, balance, bilan, croissance, document, dossier, expert-comptable (BFF), kyc, liaison-assureur, assurance, assureur-fictif, microfinance, notification, paiement, pilotage, platform-catalog, recouvrement, reseau, sinistres, terrain, ventes |
| Écoutent, mais sans limite de temps (`enableShutdownHooks`) | cabinet, comptabilité, fiscal, ia, paie |

Conséquences : à chaque mise à jour, les requêtes en cours sont coupées, et les groupes Kafka attendent la fin de leur session
avant de reprendre. Aucune perte de données attendue : un fait non parti reste dans l'outbox, un message non acquitté est relu.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Prévenu (`SIGTERM` ou `SIGINT`), le service ne prend plus de requête neuve, ferme ses consommateurs et ses bases, puis sort avec le code 0 |
| AC-2 | Kafka absent, il sort quand même avant les 10 s de Docker, et le journal le dit (`ARRET_COUPE`) |
| AC-3 | Une fermeture en échec est écrite au journal, et le service sort avec le code 1 |
| AC-4 | Le signal est écouté dès la première ligne du démarrage : un service qui attend encore MongoDB s'arrête aussitôt (relevé par B) ; un essai garde cet ordre dans `main.ts` |
| AC-5 | Prouvé sur la vraie image : `docker stop` ne finit jamais par le code 137, Kafka en marche, Kafka coupé, ou MongoDB absent au démarrage |
| AC-6 | Un seul code pour tous : le paquet commun, pas une copie par dépôt |
| AC-7 | Chaque composition écrit son délai d'arrêt (`stop_grace_period: 15s`) : celui de la machine varie (10 s sur un serveur Linux, 3 s mesurées sur Docker Desktop) |

## Le correctif

`src/arret-propre.ts` et ses essais, écrits dans `prospera-notification-service`, commit `563c7b1` : `ecouterLArret()` en première
ligne de `bootstrap()`, puis `arret.confier(app, journal)` dès que l'application existe ; limite de 8 s. Il remplace `enableShutdownHooks()` là où il est posé : les deux ensemble fermeraient deux fois.

## Preuve sur la vraie image (notification, 26/12/2026, 10 s accordées)

| Cas | Avant (`69fca18`) | Après (`563c7b1`) |
|---|---|---|
| Kafka en marche, 14 groupes | tué, code 137 | code 0 en 5,6 s |
| Kafka coupé | non joué | code 0, `ARRET_COUPE après 8000 ms` |
| MongoDB absent au démarrage | non joué | code 0 en 1,1 s |

⚠️ Sur un poste, jouer cette preuve avec `docker run --stop-timeout 10` ou `docker stop -t 10` : sans cela, Docker Desktop tue à 3 s.

## Répartition proposée

- **B :** le mettre dans le paquet commun ; comptabilité, ia, dossier, admin-panel, expert-comptable.
- **A :** auth, platform-catalog, balance, bilan, kyc, cabinet. **C :** fiscal, paie.
- **Accord du 26/12 :** B publie le paquet après la preuve sur la vraie image ; A, C et D raccordent alors leurs services, sans copie.
- **D :** notification (écrite, prouvée sur l'image), document, ventes, pilotage, microfinance.
- **Pas maintenant :** assurance, sinistres, liaison-assureur, terrain, recouvrement, croissance, reseau, assureur-fictif, paiement.

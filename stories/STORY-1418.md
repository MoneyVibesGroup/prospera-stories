# STORY-1418 : un index MongoDB refusé au démarrage se voit

Status: code (poste 2, 2026-12-31), le paquet — plateforme PR #111, non fusionnée. La pose dans les services reste à faire.

**Complexité :** petite, livrée par morceaux. **Dépôts :** `prospera-plateforme` (paquet commun), puis chaque service qui déclare des index.
**Lot :** lot 10 du groupe B pour le paquet ; chaque groupe l'ajoute à ses services.
**Dépend de :** le code du groupe D dans `prospera-notification-service`, dont le paquet est tiré.
**Hors story :** corriger les index déjà refusés (chaque service corrige les siens), supprimer ou reconstruire un index au démarrage, tout changement de `/health`.

## Pourquoi

Au démarrage, Mongoose crée les index déclarés. Quand MongoDB en refuse un, l'erreur part dans un événement du modèle que
personne n'écoute : le service démarre, `/health` est vert, et l'index manque. Une recherche devient lente ; une unicité
perdue ne se voit qu'au premier doublon. Le cas a été constaté dans plusieurs services le 26/12.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Le cœur ne dépend pas de NestJS : une fonction reçoit une connexion Mongoose et une fonction de journal, et rend la liste des index manquants | types, tests |
| AC-2 | Une ligne `INDEX_ABSENT` par index manquant : collection, code de MongoDB, clés, unique ou non | tests, vrai MongoDB |
| AC-3 | Le message de MongoDB n'est jamais recopié : il peut contenir la valeur en double. Prouvé avec une valeur témoin | vrai MongoDB |
| AC-4 | Deux refus essayés sur un vrai MongoDB : même nom avec d'autres options (code 85 ou 86), unicité refusée par un doublon (code 11000) | vrai MongoDB |
| AC-5 | Un index manquant n'arrête pas le service et ne change pas `/health` | tests |
| AC-6 | La fonction s'appelle une fois par connexion : un service à deux bases les vérifie toutes les deux | tests |
| AC-7 | Tous les index présents : aucune ligne | tests |

## Pose dans les services

- Après la fusion des chaînes en cours : aucune tête en essai ne bouge pour cette story.
- `prospera-notification-service` garde la version du groupe D, puis passe au paquet.
- Chaque groupe ajoute le paquet à ses services, avec une enveloppe NestJS de quelques lignes propre au service.

## Livraison du paquet (poste 2, 2026-12-31)

- `paquets/index-absents/` : `indexAbsents(connexion, journal)`, tiré du code du groupe D, même comportement. Recette de pose dans son `README.md`.
- **Prouvé ici** : AC-1, AC-2, AC-3, AC-4 (codes 11000, 85 et 86 sur MongoDB 7.0.14), AC-6, AC-7. Suite de la plateforme : 1 253 sur 1 253.
  Huit mutations, toutes attrapées.
- **AC-5 en partie** : la fonction n'échoue pas sur un refus, et la base reste utilisable. « Le service démarre et `/health` ne change pas » se
  prouve dans chaque service, avec son enveloppe.
- **Reste au poste 1** : relire, fusionner, poser l'étiquette `index-absents-v1`. **À chaque groupe** : la pose dans ses services.

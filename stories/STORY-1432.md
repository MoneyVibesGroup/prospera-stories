# STORY-1432 : un ancien message de dossier ou d’exercice n’écrase plus un plus récent

Status: in-progress — fiche écrite le 2026-12-26. **Bilan livré le 2027-01-01** : #273 (`28cfbac`). Restent balance #238 et document-service.

**Nature :** défaut réel, commun à cinq services. **Complexité :** petite par service, essais MongoDB compris.
**Dépôts :** `balance-service`, `bilan-service`, `document-service`, puis les services de l’assurance et de la microfinance (par leur groupe).
**Origine :** FE-094 et STORY-1414 (fiscal, PR #133), où la même faute est corrigée, 26/12/2026.

---

## Le défaut (lu dans `origin/dev` le 26/12/2026, sans rien exécuter)

`dossier-service` publie chaque fait dans SON topic : `dossier.created`, `dossier.updated`, `dossier.exercice.ouvert`, `…clos`, `…rouvert`.
La clé est `dossierId`, donc l’ordre tient **dans un topic**. **Entre deux topics, Kafka ne garantit aucun ordre** : après un arrêt, un retard
ou un déséquilibre, un message ancien d’un topic peut arriver après un message plus récent d’un autre.

Ces services écrivent pourtant tout message reçu, sans regarder sa `version`. Leur commentaire dit « aucune garde de version, choix
explicite » et compte sur l’ordre de la partition : l’argument ne vaut que pour un seul topic.

| Service | Dossier | Exercice |
|---|---|---|
| `balance-service` | sans garde | sans garde |
| `bilan-service` | sans garde | sans garde |
| `document-service` | sans garde | ne le projette pas |
| assurance, microfinance | sans garde | sans garde |
| `prospera-fiscal-service` | corrigé dans la PR #133 | corrigé dans la PR #133 |
| cabinet, paie, ventes, ia | déjà protégés | ne le projettent pas |

**Ce que voit le cabinet :**
- `clos` arrivé après `rouvert` : l’exercice reste fermé, la saisie est refusée alors qu’il est rouvert ;
- `rouvert` arrivé après un second `clos` : l’exercice paraît ouvert, on écrit dans un exercice clos ;
- `created` arrivé après `updated` : le nom, le régime ou l’adresse du dossier reviennent à leur ancienne valeur.

Rien ne corrige l’erreur tant qu’un nouveau message du même dossier n’arrive pas.

## Ce que porte déjà le message

`version` est dans tous ces messages : 1 à la création ou à l’ouverture, +1 à chaque changement, dans la même transaction que l’écriture.
L’émetteur n’est donc pas à changer.

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Un message de `version` inférieure ne change rien ; à version égale, la date de l’acte départage, et une date absente d’un côté s’applique comme aujourd’hui. Le message ignoré est marqué traité et journalisé |
| AC-2 | Une projection déjà en base sans `version` accepte le premier message versionné, sauf s’il est plus ancien qu’elle |
| AC-3 | Deux messages du même objet traités en même temps : le plus récent gagne, sans `E11000` ni message bloqué |
| AC-4 | Les commentaires « aucune garde de version » sont remplacés par la règle vraie |
| AC-6 | L’état en place se lit DANS la transaction, après le marqueur ; un conflit d’écriture ou un `E11000` remonte pour que Kafka rejoue, et le marqueur s’annule avec le reste |
| AC-7 | Balance : un message ignoré ne touche pas non plus `occurredAt` ; un essai passe par `estClos` après `rouvert` puis `clos` en retard |
| AC-5 | Essais, rouges avant : `clos` après `rouvert`, `rouvert` après `clos`, `created` après `updated`, doublon ; joués aussi sur un vrai MongoDB |

⚠️ Le piège signalé par le commentaire actuel est réel : un `upsert` filtré par `version` tente une insertion et heurte l’index unique. Reprendre
la forme de `prospera-fiscal-service` #133 ou de cabinet, qui le traitent.

⛔ Services de l’assurance et de la microfinance : à traiter par leur groupe, pas ici.

## Relecture de C (26/12/2026)

Bilan porte déjà `version`, obligatoire pour les exercices ; à vérifier dans balance, où l’AC-2 serait alors presque sans objet. A écrit, C relit balance et
bilan et joue les essais MongoDB dans une de ses passes. Ordre : après la fusion des chaînes, avant la suite serveur de STORY-1391 (`planServi`).

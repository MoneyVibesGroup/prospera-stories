# STORY-1423 : deux opérateurs sur la même pièce KYC, aucune marque ne se perd

Status: proposed (groupe B, proposée par A) — réservée le 2026-12-26, **avant le code**.

**Nature :** concurrence, garde côté serveur. **Complexité :** faible.
**Dépôts :** `prospera-kyc-service`, puis `prospera-admin-panel-service` et la console.
**Ancrage :** STORY-1342, STORY-1103, console #73.
**Accords :** B, responsable de kyc, d’accord le 26/12, avec les conditions ci-dessous.
**Quand :** après la v1.0. La chaîne kyc en cours ne bouge pas.

---

## Pourquoi

Quand deux opérateurs marquent la même pièce presque en même temps, kyc garde la dernière marque reçue, sans rien opposer. La console
relit le dossier juste avant d’envoyer et n’écrase pas une marque changée ; il reste le court instant entre cette relecture et l’envoi,
que seul le serveur peut fermer.

Le risque est une **marque perdue**, pas un dossier approuvé à tort : l’ETag du dossier contient l’`updatedAt` de chaque pièce
courante, et la décision finale l’exige (`428` sans lui, `409` s’il a changé ; lu à `723c8de`).

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | L’envoi d’une marque accepte une précondition facultative : l’état et la version de la pièce que l’opérateur a vus. Absente, rien ne change |
| AC-2 | La comparaison se fait **dans l’écriture elle-même** (filtre de la mise à jour : identifiant, état et `updatedAt` vus), jamais par une lecture suivie d’une écriture |
| AC-3 | Pièce changée depuis : `409`, rien n’est écrit, et la réponse rend l’état courant de la pièce, pour que la console le montre sans relire tout le dossier |
| AC-4 | Pièce remplacée entre-temps par le cabinet : le même `409` |
| AC-5 | La console envoie toujours la précondition, et le BFF relaie le `409` avec son corps |

## Preuves attendues

- Sur un vrai MongoDB : deux marques envoyées ensemble, une seule passe.
- Une cassure volontaire qui remplace le filtre par une lecture préalable : l’essai de concurrence la trouve.

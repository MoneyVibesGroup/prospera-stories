# STORY-1475 : accepter les grandes balances et les grands états du bilan

Status: code (poste 2, 2026-12-31) — balance PR #241, bilan PR #276, non fusionnées. Fiche écrite le 2026-12-30 **avant le code**.

**Nature :** défaut, trouvé par le relevé AC-5 de STORY-1447. **Complexité :** petite.
**Dépôts :** `prospera-balance-service` et `prospera-bilan-service`, une PR chacun, posée sur `MNV-1447`.
**Relecture :** C. **À livrer avant le premier client.**

## Pourquoi

Express refuse un corps JSON de plus de 100 Ko. Une ligne de balance ordinaire pèse environ 180 octets : une balance d'environ 580 comptes est
donc refusée par `POST /dossiers/{id}/balances`, alors que le contrat ne fixe aucun maximum. Les états du bilan admettent 5 000 soldes par
exercice et trois exercices, mais sont refusés vers 1 570 soldes.

## La règle

1. Les routes ci-dessous acceptent un corps JSON jusqu'à **2 Mo**. Toutes les autres gardent 100 Ko.
2. Au-delà : `413 CORPS_TROP_VOLUMINEUX` (STORY-1447).
3. Aucun contrat ne change : ni champ, ni borne de tableau.

| Service | Routes à 2 Mo |
|---|---|
| balance | `POST …/balances` ; `POST …/cahiers/depenses/lot` et `…/recettes/lot` ; `POST …/pieces/ocr/{lotId}/appliquer` ; remplacement des éléments d'une feuille de justification |
| bilan | `POST …/bilan/table-de-passage/dry-run` ; `POST …/bilan/etats/*/dry-run` ; `POST …/bilan/etats` et `…/etats/{id}/recalculer` |

**Pourquoi 2 Mo.** Le plus gros corps des états du bilan (15 000 soldes aux valeurs les plus longues) y tient. Une balance de 5 000 comptes
aussi. Le corps est lu avant la vérification du jeton : la limite reste donc serrée, et par route.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | Une balance de 5 000 lignes passe le lecteur de corps |
| AC-2 | Le plus gros corps que le contrat des états du bilan admet passe |
| AC-3 | Une autre route au-delà de 100 Ko, ou une route ci-dessus au-delà de 2 Mo, reçoit le 413 nommé |
| AC-4 | Le chemin reconnu est celui des vrais contrôleurs : une route renommée fait échouer l'essai |
| AC-5 | Un nom voisin (`…/balances-voisines`, une lecture, un autre verbe) garde 100 Ko |

## Hors story

`document-service` (récolement, destructions, saisie de texte) et `notification` (pièces jointes) : voir AC-5 de STORY-1447. Une feuille de
justification peut en théorie dépasser 2 Mo (200 tableaux de 500 lignes) : elle reçoit alors le 413.

## Livraison (poste 2, 2026-12-31)

- `src/common/http/taille-des-corps.ts` dans les deux services : la liste des routes, la borne, et `configurerTailleDesCorps`, posé dans `main.ts`
  **après CORS** (sinon le navigateur ne pourrait pas lire le 413).
- **Prouvé ici** : AC-1 à AC-5, par HTTP à travers le vrai lecteur de corps. Sur chaque route, 2 Mo passent et un octet de plus est refusé.
  Neuf mutations, toutes attrapées. Suite unitaire de `balance` : 6 929 verts, un rouge qui l'est aussi sans la story. `bilan` : mêmes
  fichiers rouges avec et sans la story (paquets absents du poste 2).
- **Reste au poste 1** : intégrer 1447 d'abord ; suite complète de `bilan` avec ses dépendances, e2e, `docker compose up`, et un envoi réel de
  plus de 100 Ko depuis l'écran, toute passerelle comprise.

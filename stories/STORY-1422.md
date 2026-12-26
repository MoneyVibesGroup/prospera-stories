# STORY-1422 : ne pas figer une liasse en silence quand l’impôt n’a pas été contrôlé

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-26 **avant le code**.

**Nature :** contrat, puis écran. **Complexité :** moyenne.
**Dépôts :** `prospera-bilan-service`, puis `prospera-frontend-expert-comptable` avec FE-078.
**Ancrage :** STORY-1163, STORY-1413 (contrôles nº 3 et nº 5), FE-078.
**Accords :** demandé par Fable le 26/12 par délégation de l’utilisateur ; mis à part et délimité par C, responsable de bilan (26/12).
C relit avant tout dépôt de lot.
**Quand :** après STORY-1413. ⛔ **Serveur et écran livrés ensemble** : l’écran d’aujourd’hui ne sait pas envoyer la confirmation, et le
figement répondrait `422`.

---

## Pourquoi

Quand Prospera n’a pas calculé l’impôt d’un exercice (`NON_PRODUITS`), la liasse se fige sans rien demander. La raison est gardée dans
la réponse, mais personne n’est obligé de la lire : un cabinet peut croire que l’impôt a été contrôlé.

Tous les cas ne se valent pas. Un cabinet qui n’a pas pris le module fiscal n’a pas à confirmer, à chaque liasse, l’absence d’un
service qu’il n’a pas demandé.

## La règle

**On demande une confirmation quand le contrôle aurait dû être fait. Sinon, on le dit, sans geste.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Accès fiscal présent, et impôt non calculé (paquet fiscal non publié, paramétrage incomplet) : figer demande une confirmation nominative et datée, gardée avec la liasse, **distincte** de celle du chiffre d’affaires. Sans elle : `422` avec son propre code |
| AC-2 | Cabinet sans le module fiscal, ou source non configurée : la liasse se fige sans geste, et l’écran dit que l’impôt n’a pas été contrôlé par Prospera |
| AC-3 | Les deux refus d’accès se distinguent : **le cabinet** n’a pas le module, ou **la personne** n’a pas le droit. Aujourd’hui, `ACCES_FISCAL_REFUSE` mélange les deux. Dans le second cas, l’écran dit qui peut faire le contrôle |
| AC-4 | Régime sans liquidation : inchangé, « sans objet », aucun geste |
| AC-5 | Une confirmation envoyée alors que le contrôle a pu être fait est refusée : elle ne sert jamais à passer outre un écart |
| AC-6 | Une panne de lecture bloque toujours et ne se confirme pas |
| AC-7 | L’écran relit le nom de la personne par son identifiant ; inconnu : « par un membre du cabinet », jamais un blanc |

## Textes arbitrés (Fable, 26/12)

- « Prospera n’a pas calculé l’impôt de cet exercice : ce contrôle n’a pas été fait. Faites-le vous-même avant de figer. »
- Case : « Je fige cette liasse sans le contrôle de l’impôt par Prospera. »
- Restent à arbitrer : les textes d’AC-2 et d’AC-3.

## Preuves attendues

- Un essai par motif connu de balance, et une cassure volontaire par critère.
- Sur vrai MongoDB (C) : figer avec, puis sans la confirmation ; la relire après une relecture du jeu.

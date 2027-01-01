# STORY-1422 : ne pas figer une liasse en silence quand l’impôt n’a pas été contrôlé

Status: in-progress (groupe A) — fiche écrite le 2026-12-26 avant le code. **Serveur livré le 2027-01-01** : bilan #264 (`efeb422`) et #271 (`04b3660`). Reste l'écran FE-078, à installer en même temps.

**Nature :** contrat, puis écran. **Complexité :** moyenne.
**Dépôts :** `prospera-bilan-service`, puis `prospera-frontend-expert-comptable` avec FE-078.
**Ancrage :** STORY-1163, STORY-1413 (contrôles nº 3 et nº 5), FE-078.
**Accords :** demandé par Fable le 26/12 par délégation de l’utilisateur ; mis à part et délimité par C, responsable de bilan (26/12).
C relit avant tout dépôt de lot.
**Quand :** après STORY-1413. ⛔ **Serveur et écran livrés ensemble** : l’écran d’aujourd’hui ne sait pas envoyer la confirmation, et le
figement répondrait `422`. La PR du bilan et celle de FE-078 se fusionnent et se déploient dans la même livraison, jamais l’une sans l’autre.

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
- AC-2, AC-3 et les autres motifs : arbitrés par Fable le 26/12. Dans le code, ils sont tous dans `impot-non-controle.ts` (bilan).

## Précisions acceptées par C (26/12)

- **Abonnement expiré** : une confirmation est demandée. Ce cabinet avait le calcul, le contrôle aurait dû être fait.
- **La raison reste avec la liasse** (`raisonSansImpot`, `motif`), confirmation ou non : la version figée dit d’elle-même que les contrôles
  nº 3 et nº 5 n’ont pas été faits. Une version figée avant cette story garde son empreinte et n’en porte pas.
- **Jeton absent, ou refusé par balance (`401`)** : une panne (`503`), pas un droit manquant.
- **Deux lectures refusées pour des motifs différents** : le refus le plus exigeant décide (il bloque, il se confirme, il se dit).
- **Dossier pas encore connu de balance** : confirmation demandée, et la phrase dit d’attendre quelques minutes avant de cocher.

## Correction du 29/12 : un écart ne se confirme jamais (contrôle nº 5)

**Le défaut :** sur une liasse qui ne garde pas sa balance (créée avant STORY-381), deux chiffres d’affaires différents donnaient « non
comparable ». La personne pouvait attester qu’ils étaient égaux, et figer. Trouvé en ouvrant les captures de FE-078.

**La règle, dans `prospera-bilan-service` :**

| Compte de résultat et liquidation | La liasse garde sa balance | Elle ne la garde pas |
|---|---|---|
| Deux montants égaux | concordant | non comparable : la personne confirme |
| Deux montants différents | écart, bloque | **écart, bloque** (avant : se confirmait) |
| Aucun montant au compte de résultat | **écart, bloque** (avant : se confirmait) | **écart, bloque** (avant : se confirmait) |

- Les deux montants partent dans la même déclaration : s’ils diffèrent, elle est fausse, quelle que soit la balance.
- « Aucun » ne peut pas venir d’un référentiel d’aujourd’hui : tous ceux qui ont des états fiscaux marquent leur chiffre d’affaires, et
  sans vente il vaut 0. Deux « aucun » non plus : une liquidation sans chiffre d’affaires est refusée à la lecture, et bloque.
- Le contrôle nº 3 (résultat) n’avait pas ce défaut : il compare toujours, avec ou sans balance, et un écart bloque.
- Texte de la case : « J’ai comparé les deux chiffres d’affaires sur le document d’origine : ils sont égaux. »

## Limite connue

`BALANCE_NOT_ENTITLED` sort aussi tant que l’état du module n’est pas encore arrivé chez balance. Pendant ce court moment, la phrase
« ne fait pas partie de l’abonnement de votre cabinet » peut être fausse, et la liasse se fige sans geste. La raison reste avec elle.

## Preuves attendues

- Un essai par motif connu de balance, et une cassure volontaire par critère.
- Sur vrai MongoDB (C) : figer avec, puis sans la confirmation ; la relire après une relecture du jeu.

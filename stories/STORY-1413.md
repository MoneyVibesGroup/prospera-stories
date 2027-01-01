# STORY-1413 : figer la liasse d’une balance qui porte la provision d’impôt

Status: in-progress (groupe A) — fiche écrite le 2026-12-26 avant le code. **Bilan livré le 2027-01-01** : #261 (`9a2b887`). Restent balance #233 (à installer avant ce bilan) et l'écran FE-078.

**Nature :** correction d’un défaut majeur, puis contrat pour l’écran FE-078.
**Complexité :** forte.
**Épic :** FE-EPIC-005 côté écran ; EPIC-275 côté serveur (suite de STORY-1163).
**Dépôts :** `prospera-balance-service`, puis `prospera-bilan-service`.
**Ancrage :** STORY-091, 092, 094 (D-094-1, D-094-2), 455, 457, 656, 1163 (D-1163-3 à D-1163-5), 1391.
**Accords :** conception de C, responsable de balance et de bilan (26/12) ; choix du contrôle nº 5 arbitrés par Fable le 26/12 par
délégation de l’utilisateur. C relit avant tout dépôt de lot, et joue le parcours réel. En désaccord sur un fait du serveur, C fait foi.
**Hors story :** l’écran (FE-078), le chaînage des balances dérivées, l’arrêté d’une balance (voir « Pas ici »).

---

## Pourquoi

Figer une liasse demande à balance le résultat fiscal et la liquidation, puis vérifie qu’ils sortent **de la même balance** que la
liasse (`RESULTAT_FISCAL_BALANCE`, STORY-1163). Or balance calcule toujours sur la **dernière balance de base de l’exercice** :

1. **La provision d’impôt.** Une balance provisionnée n’est jamais une base de calcul (D-094-2 : sinon l’impôt se calculerait sur
   lui-même). Sa liasse ne peut donc **jamais** être figée : `422 ETATS_FISCAUX_INCOHERENTS`. C’est pourtant la balance normale
   d’une fin d’année : base, provision, validation, liasse.
2. **Un import plus récent.** « La dernière » compte aussi les brouillons. Un brouillon arrivé après la balance de la liasse
   suffit à bloquer son figement.

Le contrôle a raison de bloquer. C’est la question posée à balance qui est fausse : il faut demander le calcul **pour la balance de
la liasse**.

## La règle

**Le fiscal d’une liasse se calcule pour la balance de cette liasse. Une balance refusée ne se remplace jamais par une autre.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| **a — balance : calculer pour une balance donnée** | |
| AC-1 | `GET …/fiscal/resultat-fiscal` et `GET …/fiscal/liquidation` acceptent `balanceId`, facultatif. Sans lui, la réponse est celle d’aujourd’hui à l’octet, hors `balanceDeCalcul`. Aucune autre route ne l’accepte (`400`) |
| AC-2 | Balance de base : le calcul est fait sur elle, même si une autre est plus récente |
| AC-3 | Balance provisionnée : le calcul est fait sur la base que nomme son `balanceSourceId`, jamais sur la dernière. `resultatComptable`, `chargeImpotComptabilisee` et `articulation` sont ceux de la balance **demandée** |
| AC-4 | Résultat avant impôt de la balance demandée ≠ celui de sa base : refus, jamais un chiffre |
| AC-5 | `balance` = celle demandée ; `balanceDeCalcul` = la base. Sans `balanceId`, les deux sont la même |
| AC-6 | La liquidation prend **la même** base pour le chiffre d’affaires et pour le résultat fiscal. L’exercice précédent (acompte théorique) ne reçoit pas `balanceId` |
| AC-7 | Un `balanceId` refusé ne retombe jamais sur la dernière balance. Balance d’un autre dossier ou d’une autre organisation : **le même refus** qu’une balance inconnue |
| **b — bilan : figer** | |
| AC-8 | Le figement envoie le `balanceId` du jeu quand il en porte un. « Même balance » et « résultat articulé » restent bloquants, tels quels |
| AC-9 | Base, provision, liasse, figement : la liasse se fige, cases 10 et 15 égales au compte de résultat provisionné. Même parcours avec un brouillon plus récent : pareil |
| AC-10 | `balanceId` envoyé et refusé (paramètre inconnu en `400`, balance introuvable, refus nommés ci-dessous) : le figement est **refusé**, `422 ETATS_FISCAUX_REFUSES`. Les refus de régime, de paquet et d’accès gardent leur sens : la liasse se fige sans états fiscaux, avec le motif |
| **c — bilan : contrôles nº 3 et nº 5** | |
| AC-11 | Une route de lecture rend les deux contrôles d’un jeu. Une seule fonction les calcule, partagée avec le figement |
| AC-12 | Nº 5 : chiffre d’affaires des postes que le référentiel marque `chiffreAffaires` (jamais un code de poste en dur) = `chiffreAffaires.montant` de la liquidation, égalité exacte, sans tolérance |
| AC-13 | Écart : bloquant, personne ne passe outre. Panne : bloquant (`503`), rien ne se confirme à la main |
| AC-14 | Jeu sans `balanceId`, montants égaux : non comparable (différents : écart, voir la correction du 29/12 dans STORY-1422). Figer exige `confirmationChiffreAffaires: true` ; le nom et la date viennent du jeton et du serveur, jamais du corps, et restent avec la liasse et au journal |
| AC-15 | Une confirmation envoyée quand la comparaison est possible ou sans objet est **refusée** |

## Les contrats

**balance** — `?balanceId=<24 hexadécimaux>` sur les deux routes ; réponse : `+ balanceDeCalcul { id, version, source, etat }`.

| Refus nouveau de balance | Code HTTP | Quand |
|---|:--:|---|
| `BALANCE_DEMANDEE_INTROUVABLE` | 404 | inconnue, d’un autre dossier ou d’une autre organisation : un seul texte |
| `BALANCE_DEMANDEE_AUTRE_EXERCICE` | 409 | elle est du dossier, mais pas de l’exercice demandé |
| `BALANCE_DEMANDEE_HORS_BASE_FISCALE` | 409 | à-nouveaux, portefeuille : aucun résultat fiscal ne s’y calcule |
| `BALANCE_SOURCE_INTROUVABLE` | 409 | provisionnée, mais sa base n’est plus lisible |
| `BALANCE_SOURCE_DIVERGENTE` | 409 | résultat avant impôt différent de celui de sa base |

**bilan** — `GET …/bilan/etats/:id/controles-fiscaux` ; `POST …/bilan/etats/:id/valider` accepte `{ confirmationChiffreAffaires: true }`.

## ⛔ L’ordre de livraison : balance déployée AVANT bilan

Une balance qui n’est pas à jour refuse un paramètre inconnu en `400`. Dans le bilan d’avant cette story, un `400` veut dire « états
fiscaux non produits » : la liasse se figerait **sans** son résultat fiscal, sans que personne le voie. L’AC-10 ferme ce trou côté
bilan, mais livré en premier il bloquerait tous les figements.

Donc : balance #231, #232, celle-ci, **déployées** ; puis la chaîne bilan, #260, celle-ci. La chaîne bilan n’attend pas.
Retour en arrière : bilan d’abord, balance ensuite.

## Un essai par danger

- Base, provision, liasse, figement ; puis le même avec un brouillon plus récent. **Rouges sans la correction.**
- Provision rejouée après un nouvel import : deux liasses, chacune suit sa propre base.
- `balanceId` d’un autre dossier, d’une autre organisation, inconnu : réponses identiques.
- Chaque refus : la dernière balance n’est **jamais** lue.
- Sans `balanceId` : réponses comparées champ par champ avec celles d’avant.
- Bilan devant une balance pas à jour (`400` sans code) : rien n’est figé.
- Confirmation : exigée, refusée quand elle n’a pas lieu d’être, nom et date jamais pris du corps.

## Qui lit ces routes

Bilan (figement), l’écran du cabinet, `fiscal-service`. Un champ de plus ne casse aucun des trois.

## Pas ici

- **L’arrêté d’une balance provisionnée** (STORY-455) constate toujours les déficits sur la dernière base, brouillons compris. Même cause,
  autre geste : à juger par C.
- L’écran FE-078 : « Réessayez » seulement sur une panne (`503`) ; les codes `ETATS_FISCAUX_*` manquent encore à ses textes.

## Reste à d’autres

- **Au fiscaliste** : l’égalité nº 5 est-elle exigée au franc près, et quel chiffre fait foi en cas d’écart ; la DSF en dispense-t-elle les
  régimes sans liquidation.
- **À un expert-comptable** : la personne qui confirme doit-elle être le signataire de la liasse.

# STORY-1438 : une liasse rouverte reprend la balance corrigée

Status: proposed — fiche écrite le 2026-12-26 par C, à relire par A. ⛔ **À livrer avant le premier client : aujourd'hui, des comptes corrigés après le figement n'entrent plus jamais dans la liasse.**

**Nature :** blocage connu depuis STORY-381 (« à ficher ») et STORY-450 (« à trancher par le PO »), jamais fiché. Retrouvé en écrivant STORY-1437. **Complexité :** moyenne.
**Dépôts :** `bilan-service`, `prospera-frontend-expert-comptable`.

---

## L'état réel (lu dans le code le 26/12/2026)

Le cabinet fige sa liasse, puis trouve une erreur dans les comptes. Il valide une balance corrigée et rouvre la liasse. Ensuite, tout est fermé :

- `POST /bilan/etats/:id/recalculer` avec la nouvelle balance : `409 BALANCE_DIFFERENTE` (`refuserSiAutreBalance`) ;
- une nouvelle liasse pour le même exercice : `409 EXERCICE_A_DEJA_UN_JEU` ;
- supprimer la liasse rouverte : `409 JEU_A_DES_VERSIONS`.

Le message du premier refus conseille même le geste que le deuxième interdit. Une seule voie passe : recalculer en nommant l'ANCIENNE balance avec les soldes de la nouvelle. La liasse déclare alors une provenance fausse.

Une déclaration rectificative après dépôt suit le même chemin, donc bute au même endroit.

## Décision

Arbitrée par Fable le 26/12/2026 pour les dates corrigées (`arbitrage-1437-balance.md`, point 3), appliquée ici au cas général : **le bilan apprend à reprendre une autre balance dans une liasse rouverte.** STORY-381 refusait le changement « en silence » ; il devient ici demandé, vérifié et tracé. Une seule liasse par exercice reste la règle.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | `recalculer` accepte une autre balance si elle est `VALIDÉE`, du même dossier et du même exercice (`exerciceId`). Autre exercice, autre dossier, brouillon ou rejetée : refus, comme aujourd'hui |
| AC-2 | Le changement se demande : le corps nomme aussi la balance remplacée (`remplaceBalanceId`). Sans ce champ, ou s'il ne nomme pas la balance actuelle du jeu : `409 BALANCE_DIFFERENTE`, rien n'est écrit |
| AC-3 | Toute la provenance suit ensemble : identifiant, version, sceau et sa version, devise, exposant, devise déclarée, dates de l'exercice, tableau des immobilisations. Jamais un mélange de l'ancienne et de la nouvelle |
| AC-4 | Le système comptable de la nouvelle balance doit rester celui de la liasse, sinon refus avant toute écriture |
| AC-5 | Les compléments saisis restent. Les reclassements validés et les contrôles fiscaux se relisent sur la nouvelle balance |
| AC-6 | Le journal garde qui, quand, ancienne et nouvelle balance, écrit dans la même transaction que le changement |
| AC-7 | Les versions déjà figées ne bougent pas. La suivante porte `balanceChangee: true` (STORY-450), jusqu'ici inatteignable |
| AC-8 | Deux demandes en même temps, ou un figement au même moment : une seule passe, l'autre relit |
| AC-9 | Le message de `BALANCE_DIFFERENTE` ne conseille plus de créer une seconde liasse |
| AC-10 | L'écran propose le geste quand la liasse est en brouillon et que la balance choisie est une autre balance validée du même exercice. Il dit ce qui change avant de confirmer. « Prévenez Money Vibes » disparaît des textes qui parlent de ce cas (`arbitrage-seconde-liasse.md`, `arbitrage-refus-figement.md`) |

## À préciser avant le code

- **Brouillon jamais figé** : permettre aussi le geste, au lieu de supprimer puis recréer ? (proposition de C : oui, un seul geste pour tous, et les compléments saisis ne se perdent plus)
- **Qui** : (proposition de C : comme le recalcul, donc tout membre affecté au dossier ; la réouverture porte déjà son motif)
- **Les soldes viennent du corps de la requête**, pas de la balance. C'est déjà vrai à la création. À vérifier : le serveur peut-il les comparer à la balance nommée ? Hors de cette story si c'est un gros travail, mais à noter.
- Textes de l'écran (bouton, aperçu, réussite) : à arbitrer.

## Ordre

Après bilan #264 et #265. **Avant STORY-1437**, qui s'appuie dessus : corriger les dates d'un exercice dont la liasse a été figée passe par ce geste.

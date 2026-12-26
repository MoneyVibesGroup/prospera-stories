# STORY-1416 : un portefeuille SFD validé n’annonce plus « balance validée »

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-26 **avant le code**. Constat lu dans le code, pas encore joué.

**Nature :** correction d’un défaut. **Complexité :** faible.
**Dépôt :** `prospera-balance-service`.
**Ancrage :** STORY-455 et STORY-1413 (l’arrêté), évènement `balance.etat.change`.
**Accords :** point signalé par C, responsable de balance (26/12), à traiter à part de STORY-1413. C relit avant tout dépôt de lot.
**Après :** STORY-1413 côté balance (#233), sur laquelle la branche est posée.

---

## Pourquoi

Un portefeuille SFD (`PORTEFEUILLE_SFD`) n’est pas la balance complète de l’exercice. Le code le sait à un endroit et l’oublie à
l’autre (`balance.service.ts`, `publierEtatExercice`, tête `fcb2e72`) :

1. La question « une balance validée existe-t-elle pour l’exercice ? » écarte bien le portefeuille, et répond non.
2. La publication ne s’arrête pourtant que pour `A_NOUVEAUX`. Faute de balance validée, elle envoie la transition du portefeuille
   lui-même : `VALIDÉE`, ou `REJETÉE` s’il est rejeté.

Dossier-service croit alors l’exercice prêt : le portefeuille du cabinet affiche « bilan en cours » et le compte dans
`bilansEnCours`, alors qu’aucune balance complète n’est validée. Un rejet peut de même faire annoncer une balance refusée qui
n’existe pas.

## La règle

**Seule une balance complète change l’état d’un exercice.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Valider une pièce dont l’origine est dans `ORIGINES_HORS_BALANCE_COMPLETE` (dont `PORTEFEUILLE_SFD`) n’envoie aucun `balance.etat.change` |
| AC-2 | La rejeter n’en envoie aucun non plus, qu’une balance complète validée existe ou non |
| AC-3 | Valider puis rejeter une balance complète : les évènements d’aujourd’hui, inchangés, même quand un portefeuille SFD validé existe sur l’exercice |
| AC-4 | La liste des origines écartées est la constante partagée, pas une seconde liste. Une origine ajoutée à la constante est écartée ici sans autre changement |
| AC-5 | La validation et le rejet du portefeuille réussissent comme avant : seule l’annonce disparaît |
| AC-6 | Les autres lecteurs de `balance.etat.change` sont relus et cités dans la livraison : aucun n’attend cette annonce pour un portefeuille SFD |

## Preuves attendues

- AC-1 et AC-2 rouges avant la correction, verts après ; mutation « s’arrêter pour `A_NOUVEAUX` seulement » tuée.
- Sur vrai MongoDB (C) : portefeuille validé seul, rien dans la boîte d’envoi ; puis balance complète validée, un seul évènement.

## Pas ici

- L’arrêté qui consommait les déficits sur un portefeuille : STORY-1413.
- La reprise des dossiers déjà mal annoncés : aucun client réel n’a utilisé les services (24/12). À revoir si cela change avant la livraison.

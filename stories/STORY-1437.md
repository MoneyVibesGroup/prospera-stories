# STORY-1437 : corriger les dates d'un exercice, puis refuser ceux qui se chevauchent

Status: proposed — fiche écrite le 2026-12-26 par C, à relire par A. ⛔ **À livrer avant le premier client : aujourd'hui, une date fausse à l'ouverture ne se corrige pas.**

**Nature :** manque trouvé en écrivant STORY-1436. **Complexité :** grande (plusieurs services lisent ces dates).
**Dépôts :** `dossier-service`, les services qui gardent les exercices (`balance-service`, `bilan-service`, `document-service`, `prospera-fiscal-service`… liste à établir), `prospera-frontend-expert-comptable`.

---

## L'état réel (lu dans le code le 26/12/2026)

- `dossier-service` sait lister, ouvrir, clore et rouvrir un exercice. Aucune route ne change ses dates ni ne le supprime.
- Deux situations courantes restent donc sans issue :
  - une faute de frappe à l'ouverture ;
  - une société qui avance sa date de clôture en cours d'année : l'exercice ouvert va jusqu'au 31/12, et doit finir le 30/06.
- Le seul chemin est de clore l'exercice faux et d'en ouvrir un autre, qui le CHEVAUCHE. Le service l'accepte. Le dossier garde alors deux exercices sur la même période, et une écriture datée peut appartenir aux deux.
- Refuser les chevauchements seul enfermerait le cabinet : il faut d'abord pouvoir corriger les dates.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Les dates d'un exercice OUVERT se corrigent, avec un motif écrit ; qui, quand, avant et après restent au journal du dossier |
| AC-2 | Refusé, avec la vraie raison, dès qu'un document figé s'appuie sur ces dates : balance validée, liasse figée ou déposée, déclaration déposée. La phrase dit quoi rouvrir d'abord |
| AC-3 | Le nom de l'exercice suit ses nouvelles dates (STORY-1436), partout où il sert de clé |
| AC-4 | Chaque service qui garde une copie de l'exercice prend les nouvelles dates, même si les messages arrivent dans le désordre (STORY-1432) ; ce qui était en brouillon est recalculé ou signalé, jamais laissé sur les anciennes dates sans le dire |
| AC-5 | Deux corrections en même temps : une seule passe, l'autre relit |
| AC-6 | Un exercice qui empiète sur un autre du même dossier est refusé, à l'ouverture comme à la correction ; la phrase nomme l'autre exercice et ses dates. Un trou entre deux exercices reste permis |
| AC-7 | Deux ouvertures en même temps ne créent pas deux exercices qui se chevauchent |
| AC-8 | L'écran des exercices propose la correction, et dit ce qu'elle change avant de la faire |

## À trancher avant le code

- Une saisie ou une pièce déjà datée hors des nouvelles dates : refuser la correction, ou la garder « hors exercice » et le dire ? (proposition de C : refuser, en donnant le nombre et la première date)
- Peut-on corriger un exercice CLOS après réouverture ? (proposition de C : oui, il redevient OUVERT)
- Supprimer un exercice ouvert par erreur et resté vide : dans cette story ou non ?
- Textes de l'écran et des refus : à faire arbitrer.

## Ordre

Après la fusion des chaînes de balance, de bilan et de fiscal, après STORY-1432 et STORY-1436. AC-1 à AC-5 avant AC-6 : jamais le refus sans la correction.

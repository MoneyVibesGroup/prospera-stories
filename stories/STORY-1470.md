# STORY-1470 : Corriger une tenue choisie par erreur, tant que rien n'est saisi

Status: proposed — demandée par A et B le 30/12/2026. **Entre dans la V1.**

**Dépôts :** comptabilité, balance-service, écran de la tenue (A). **Proposé :** C écrit, B relit.

## Le problème, lu dans comptabilité f56c907
La tenue d'un exercice (au journal ou aux cahiers) se choisit une seule fois : `TENUE_EXCLUSIVE`, et aucune route ne la change. Une erreur le premier jour ne se répare donc pas au cabinet, même si rien n'est encore saisi.

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | Tant qu'il n'y a aucune écriture d'un côté et aucun cahier de l'autre, la tenue peut être changée, avec un motif |
| AC-2 | La trace garde qui, quand, l'ancienne tenue, la nouvelle et le motif |
| AC-3 | Dès que quelque chose est saisi : refus clair, qui dit quoi. Rien n'est effacé pour permettre le changement |
| AC-4 | balance-service dit « rien de saisi » et tient ce refus pendant le changement : une saisie faite au même moment ne peut pas se retrouver du mauvais côté. S'il ne répond pas, rien ne change |
| AC-5 | L'écran dit que le choix devient définitif à la première saisie |

## Liens
STORY-1439, 1468, et la story « clore l'exercice même si le suivant change de système ou est tenu aux cahiers ».

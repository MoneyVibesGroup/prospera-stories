# STORY-1472 : Annuler une invitation partie à la mauvaise adresse

Status: proposed — demandée le 30/12/2026 en écrivant 1465 ; arbitrée par Fable le 30/12/2026, par délégation de l'utilisateur. **Entre dans la V1.**

**Dépôts :** auth-service (D), prospera-app et prospera-frontend (A). Une seule story, pour que les deux écrans disent les mêmes mots.

## Le problème
Une invitation envoyée à une mauvaise adresse ouvre l'organisation à un inconnu, jusqu'à ce que le lien expire. Ni la coque ni le cabinet ne permettent de la reprendre : aucun des deux n'offre de geste sur une personne invitée.

## Lu dans auth 1ef82c4, à prouver par un essai
- Désactiver un compte invité empêche déjà d'accepter : `activateUser` n'écrit que si le statut est encore `INVITED`.
- Le compte reste, et une adresse connue ne se réinvite pas : sans autre changement, on ne pourrait plus inviter cette personne à la même adresse.

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | Un administrateur annule une invitation pas encore acceptée. Le lien reçu ne marche plus, même ouvert au même moment |
| AC-2 | L'adresse peut être invitée de nouveau, avec un lien neuf |
| AC-3 | Une invitation déjà acceptée ne s'annule pas : refus clair, qui renvoie vers « Désactiver » |
| AC-4 | L'invitation annulée ne compte ni dans les places utilisées ni comme administrateur actif |
| AC-5 | La trace garde qui, quand et l'adresse |
| AC-6 | La coque et le cabinet offrent le même geste, avec les mêmes mots, à 1280 et à 360 |

## Textes de travail (Fable)
- Bouton : « Annuler l'invitation »
- Fenêtre : « Annuler l'invitation de {adresse} ? Le lien reçu ne marchera plus. Vous pourrez inviter cette personne de nouveau. » (la dernière phrase seulement si AC-2 est tenu)
- Réussite : « Invitation annulée. »

## Liens
STORY-1465 (désactiver un compte), STORY-1353 et 1372 (lien d'invitation), STORY-1462.

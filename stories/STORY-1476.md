# STORY-1476 : Inviter une personne depuis la coque d'une installation

Status: in-progress (réservée le 31/12/2026, arbitrée par Fable le même jour : « D-1472-2 »). **Entre dans la V1.**

**Dépôt :** prospera-app (A). Rien de neuf côté auth-service : le contrat sert déjà l'application du cabinet.

## Le problème
Chez un client qui n'est pas un cabinet, la coque est le seul endroit pour gérer les personnes. Elle sait désactiver un compte, le réactiver et
annuler une invitation, mais pas inviter : après la première personne, plus personne ne peut entrer. Chez un cabinet, l'application du cabinet
a déjà ce bouton.

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | Dans « Rôles et droits », un administrateur invite une personne : adresse e-mail, prénom, nom, administrateur ou non |
| AC-2 | L'écran dit que l'invitation est créée et que l'e-mail part, jamais qu'il est arrivé |
| AC-3 | Un e-mail qui n'est pas parti se voit dans la liste, et l'invitation se renvoie. L'écran dit que l'ancien lien ne marchera plus |
| AC-4 | Adresse déjà prise, envoi d'e-mails non réglé, droit réservé, trop de demandes : chaque refus a sa phrase, et rien n'est créé |
| AC-5 | Réponse perdue : ni « fait », ni « refusé » ; l'écran relit la liste, puis dit ce qu'il a lu |
| AC-6 | Une personne qui n'aurait encore aucun droit se voit, et l'écran mène au choix de son rôle |
| AC-7 | La fenêtre « Annuler l'invitation » dit de nouveau « Vous pourrez inviter cette personne de nouveau. » |
| AC-8 | Mêmes mots qu'au cabinet et que dans STORY-1465 et 1472, à 1280 et à 360 |

## Le contrat (auth-service, déjà servi)
- `POST /api/v1/users` `{ email, firstName, lastName, role }`, `role` : `TENANT_USER` ou `TENANT_ADMIN`.
- `POST /api/v1/users/:id/resend-invitation`, sans corps : un lien neuf, l'ancien meurt.
- `GET /api/v1/users` rend `derniereRemise` d'une personne invitée : en cours, acceptée, échouée.

## Dépend de
STORY-1472 (annuler une invitation) et STORY-1465 (désactiver un compte) : mêmes écrans, même pile de PR.

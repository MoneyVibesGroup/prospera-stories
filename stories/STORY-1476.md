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

| Réponse | Ce que dit l'écran |
|---|---|
| 201, la personne a un rôle | « Invitation créée. L'e-mail part à {adresse}. » ; la liste est relue |
| 201, `roleMetier` est `null` | « Donnez ensuite à cette personne son rôle dans les modules : sans cela, elle n'en ouvrira aucun. », et le bouton y mène |
| 409 | La personne est dans la liste : l'écran la nomme. Sinon : « Cette adresse ne peut pas être invitée ». Le service ne dit pas pourquoi, exprès |
| 422 `CANAL_PAS_PRET` | L'envoi des e-mails n'est pas réglé ; rien n'est créé ; prévenir Money Vibes, avec le numéro réglé |
| 403 `RESERVE_A_L_ADMINISTRATEUR_DE_L_INSTALLATION` | Ce rôle donne des droits sur l'installation : qui peut le donner |
| 403, 429, 400 | Seul un administrateur ; trop de demandes ; adresse ou nom refusé |
| 5xx, coupure | On ne sait pas : « Relire », puis ce que la liste a dit. Recommencer après une réponse perdue : une adresse « déjà prise » par une personne invitée est notre premier envoi |

Renvoyer : 200, l'e-mail part ; 409, elle n'attend plus d'invitation ; 422, l'ancien lien marche encore (le service vérifie avant d'écrire).

## Choix faits, confirmés par Fable le 31/12
- **D-1476-1** : à l'invitation on choisit « Membre » ou « Administrateur », ce que le service accepte. Le rôle dans les modules se choisit ensuite ;
  l'écran le demande seulement à qui n'en a aucun (lu dans auth : sans rôle, aucun droit ; au cabinet, un rôle vient d'office).
- **D-1476-2** : inviter et renvoyer sont des écritures : masqués quand l'Administration est en lecture seule, et une ligne dit pourquoi. Désactiver et annuler restent ouverts : ce sont des secours sur un accès.
- **D-1476-3** : pas de renvoi pour un client du cabinet : sa ligne dit « Son invitation se renvoie dans le dossier de l'entreprise, onglet
  « Avec le client ». » : c'est le nom de l'endroit dans l'application du cabinet, déjà dit par STORY-1472. Cet espace n'est pas livré chez un client en 1.0 : la ligne n'y paraît pas.
- **D-1476-4** : une personne sans rôle se lit « Sans rôle » dans la liste (« Administrateur » si elle administre), jamais un code.

## Limites
- Seuls le cabinet, la microfinance et l'assurance ont un rôle d'office : ailleurs, toute personne invitée passe par le choix du rôle.
- « Accepté » par le service d'envoi ne veut pas dire « reçu » : l'écran ne le dit pas.
- Le courriel d'invitation dit « votre cabinet » à tous les métiers : `invitation.service.ts` ne reçoit pas le nom de l'organisation. **Demande au groupe D** : la nommer.

## Où c'est
Coque : prospera-app, branche `STORY-1476-inviter-une-personne`, au-dessus de #42. Maquette : même nom de branche, au-dessus de #2247, onglet
« Coque · inviter, débloquer ou désactiver un membre » du prototype cumulatif.

## Dépend de
STORY-1472 (annuler une invitation) et STORY-1465 (désactiver un compte) : mêmes écrans, même pile de PR.

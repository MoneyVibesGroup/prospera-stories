# STORY-1472 : Annuler une invitation partie à la mauvaise adresse

Status: proposed — demandée le 30/12/2026 en écrivant 1465 ; arbitrée par Fable le 30/12/2026, par délégation de l'utilisateur. **Entre dans la V1.**

**Dépôts :** auth-service (D), prospera-app et prospera-frontend (A). Une seule story, pour que les deux écrans disent les mêmes mots.

## Le problème
Une invitation envoyée à une mauvaise adresse ouvre l'organisation à un inconnu, jusqu'à ce que le lien expire. La coque n'offre aucun geste sur une personne invitée.

Le cabinet en offre déjà un, « Annuler l'invitation », mais il passe par la suppression du compte (`DELETE /users/:id`) : si la personne
vient d'accepter, il la supprime. (La première version de cette fiche disait à tort que le cabinet n'avait rien.)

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
| AC-5 | La trace garde qui a annulé et quand, **sans l'adresse** : elle est libérée, et c'est peut-être celle d'un inconnu |
| AC-6 | La coque et le cabinet offrent le même geste, avec les mêmes mots, à 1280 et à 360 |

## Textes de travail (Fable)
- Bouton : « Annuler l'invitation »
- Fenêtre : « Annuler l'invitation de {adresse} ? Le lien reçu ne marchera plus. Vous pourrez inviter cette personne de nouveau. » (AC-2 est tenu par auth). **Au cabinet seulement** : la coque n'a pas encore d'écran pour inviter, elle dit « Le lien reçu ne marchera plus. » (arbitré le 31/12). L'écran pour inviter remettra la phrase.
- Réussite : « Invitation annulée. »

- L'autre bouton de la fenêtre : « Garder l'invitation ». « Annuler », à côté d'« Annuler l'invitation », se lirait à l'envers.

## Le contrat (auth, branche `STORY-1472-auth`)
`DELETE /api/v1/users/:id/invitation`, sans corps.

| Réponse | Ce que dit l'écran |
|---|---|
| 204 | « Invitation annulée. » ; la personne sort de la liste |
| 409 `INVITATION_DEJA_ACCEPTEE` | Rien n'a été changé ; la liste est relue, et la fenêtre propose « Désactiver le compte » |
| 409 `ACCES_CLIENT_A_RETIRER` | C'est un client du cabinet : son accès se retire dans le dossier de l'entreprise, onglet « Avec le client » |
| 404 | « Cette invitation n'existe plus » ; après une réponse perdue, c'est que le premier envoi avait abouti |
| 403 | Seul un administrateur peut faire ce geste |
| 5xx, coupure | Réponse perdue : ni « fait », ni « refusé ». L'écran relit la liste, puis dit ce qu'il a lu |

## Limites, écrites et acceptées
- Un droit retiré à un rôle composé de la plateforme, sans changer le rôle de la personne, reste dans son jeton 15 minutes au plus.
- Si l'invité annulé est le dirigeant enregistré, il faut en désigner un nouveau (support ou ordre de Money Vibes) pour rouvrir le droit de
  consentir. Supprimer cet invité avait déjà cet effet.

## Fait avec, au cabinet (STORY-1465)
- « Suspendre l'accès » devient « Désactiver le compte », « Suspendu » devient « Désactivé », avec l'effet dit avant de confirmer.
- Sur sa propre ligne, ni désactiver, ni supprimer : auth le refuse.
- Sur un téléphone, les actions d'un membre restent à l'écran.
- « Supprimer » dit ce qui reste et ce qui se perd (texte arbitré le 31/12) : « Supprimer {name} du cabinet ? Cette personne ne pourra plus se
  connecter, et son compte ne se réactive pas. Ce qu'elle a fait reste, mais son nom n'y sera plus toujours affiché : des écrans diront « un ancien
  membre du cabinet ». Si elle est seulement partie, désactivez plutôt son compte. »

## Le nom d'une personne supprimée, écran par écran (lu dans le code, 31/12)
- **Corrigé ici** : le journal d'un dossier montrait l'identifiant d'un responsable ou d'un contributeur supprimé. Il dit « un membre du cabinet ».
- **Reste à corriger, dans le front réuni** (ses fichiers y changent déjà) : `surcharges-journal.tsx` montre l'identifiant ;
  `dossier-detail-view.tsx` se tait sur un responsable, un contributeur ou l'auteur d'un archivage supprimés ; `dossier-exercices-panneau.tsx` se tait
  sur qui a ouvert ou clos un exercice ; `dossier-affectation-dialog.tsx` montre « Choisir un responsable » alors que l'ancien reste choisi.
- Les autres écrans disent « un ancien membre du cabinet » ou « un membre du cabinet ». L'auteur d'une ligne du journal reste nommé : le service garde son nom.
- L'identifiant reste visible, nommé comme tel, dans le « détail technique » replié du journal d'une liasse.

## Où c'est
Coque : prospera-app, branche `STORY-1472-annuler-une-invitation`, au-dessus de #40. Cabinet : prospera-frontend-expert-comptable, branche
`story-1472-annuler-une-invitation`, au-dessus de #239. Maquette : onglet « Coque · débloquer, désactiver ou ne plus inviter un membre » et
« Utilisateurs du cabinet » du prototype cumulatif. **Rien ne se livre avant l'image d'auth.**

## Liens
STORY-1465 (désactiver un compte), STORY-1353 et 1372 (lien d'invitation), STORY-1462.

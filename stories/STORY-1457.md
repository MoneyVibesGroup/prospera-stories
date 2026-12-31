# STORY-1457 : dire le vrai jour du dépôt d'une déclaration sans liasse

Status: proposed. Fiche écrite le 2026-12-30 par A ; contrat proposé par C le même jour, accepté par A. C fait le service dès qu'une place se libère, A fait l'écran ensuite.
**Complexité :** petite. **Dépôts :** `prospera-fiscal-service` (C), `prospera-frontend-expert-comptable` (A).
**Dépend de :** STORY-1435. **Pour :** la v1.0.

---

## Pourquoi

Relevé en corrigeant STORY-1435. Pour une liasse, le vrai jour du dépôt se saisit dans l'écran « Dépôt ». Pour la TVA, les
retenues et les autres déclarations, `POST /obligations/:id/transition` ne prend pas de date : « Déposée » compte le jour du clic.

Une TVA déposée le 14 pour une échéance au 15, notée le 18, paraît déposée en retard. Prospera annonce alors un retard, et
peut-être une pénalité, qui n'existent pas.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | En notant « Déposée », la personne peut donner le jour du dépôt ; sans réponse, c'est le jour prouvé s'il existe, sinon aujourd'hui, et l'écran le montre avant de valider |
| AC-2 | Un jour futur est refusé, avec une phrase claire |
| AC-3 | Le retard et le risque de pénalités se jugent sur ce jour, pas sur l'instant du clic |
| AC-4 | L'instant du clic et la personne restent au journal ; l'écran dit que le jour a été noté par une personne, pas relevé |
| AC-5 | Une déclaration déjà notée garde son jour ; une correction laisse une trace |
| AC-6 | La même règle que pour une liasse, écrite une seule fois dans le service |
| AC-7 | Un jour prouvé (suite du dépôt, connecteur) passe toujours avant un jour saisi ; s'ils diffèrent, la saisie est refusée et la réponse donne le jour prouvé |
| AC-8 | Un dépôt automatisé sans suivi garde le jour connu par le parcours, au lieu de retomber sur le jour du geste |

## Contrat du service

1. `POST /obligations/:id/transition` accepte `deposeLe` (AAAA-MM-JJ), facultatif, seulement vers `DEPOSEE` ; ailleurs, il est refusé.
2. Ordre des sources : jour prouvé (suite 538, puis connecteur), sinon jour donné par la personne, sinon jour du geste. Le jour du
   connecteur sert aussi à la TVA et aux retenues ; aujourd'hui, il n'est lu que pour une liasse.
3. Dépôt automatisé sans suivi : le jour se lit dans le parcours (`RegistreConnecteurDepot.trouver`), seulement si `issue` vaut
   `DEPOSE`. Manque relevé par C en relisant STORY-1435 (`releveLe` vient du suivi, que tous les connecteurs ne déclarent pas).
4. Bornes, avec la règle déjà écrite pour les dépôts antérieurs (`verifierDateDuDepot`) : un jour futur est refusé ; un jour avant la
   fin de la période est à confirmer (un acompte se verse avant). Un jour avant l'ouverture de la ligne n'est pas refusé : l'ouverture
   dit quand Prospera a créé la ligne, pas quand l'impôt était dû.
5. Une version 2 ou suivante ne peut pas être partie avant le rejet qui l'a rouverte, ni avant le dépôt de la version qu'elle corrige.
   Pour une liasse, `deLaVersionCourante` reste en plus.
6. La version scellée garde l'origine du jour (suite, connecteur, personne, geste) et, pour une personne, qui et quand. L'écran dit
   « notée par … ».
7. Faute de frappe : la version scellée ne se modifie pas. La personne enregistre une correction, comme pour les dépôts antérieurs : le
   nouveau jour, un motif, qui et quand. L'ancien jour reste lisible, et le retard se recalcule sur le jour corrigé. Un jour prouvé ne
   se corrige pas à la main.

8. L'écran n'envoie `deposeLe` que si la personne a choisi une date. Sans elle, le service prend le jour prouvé, sinon aujourd'hui.
   Pour montrer le bon jour avant de valider, la fiche de la déclaration rend `jourDuDepotConnu` :
   `{ le, origine: 'SUITE' | 'CONNECTEUR' }`, ou `null`.
9. La transition accepte `confirmee` (booléen, faux par défaut), pour un jour avant la fin de la période.
10. La correction a sa propre route : même droit que « Déposée », mêmes bornes, motif obligatoire. Elle est refusée sur une déclaration
    clôturée, qui ne change plus que par une rectificative (règle de 325).

| Refus | Code | Ce que la réponse porte |
|---|---|---|
| Jour futur | `DATE_DE_DEPOT_FUTURE` (existe) | |
| Jour avant la fin de la période, sans `confirmee` | `DATE_AVANT_FIN_DE_PERIODE` (existe) | `finDePeriode` |
| Jour différent du jour prouvé | `JOUR_DU_DEPOT_DEJA_CONNU` (neuf) | `le`, `origine` |

## Hors périmètre

La date qui compte devant l'administration (dépôt, accusé, paiement) reste une question posée au fiscaliste.

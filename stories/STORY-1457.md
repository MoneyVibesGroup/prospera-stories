# STORY-1457 : dire le vrai jour du dépôt d'une déclaration sans liasse

Status: proposed. Fiche écrite le 2026-12-30 par A ; contrat figé par C le même jour, après accord de A
(deux noms ont changé : `dateConfirmee`, et le jour connu, lu sur sa propre route). C fait le service, A fait l'écran
(`prospera-frontend-expert-comptable` #242).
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
   Pour montrer le bon jour avant de valider, l'écran lit `GET /obligations/:id/jour-du-depot`, même accès que
   `GET /obligations/:id/versions`. La liste des obligations ne change pas. La réponse porte : `version`, `aujourdhui` (le jour du
   service, le plus tard admis), `finDePeriode`, `auPlusTot` (la borne du point 5, ou `null`), `connu`
   (`{ le, origine: 'SUITE' | 'CONNECTEUR' }`, ou `null`) et `note` (`null` tant que la version n'est pas déposée ; sinon `le`,
   `origine`, `par`, `noteLe`, `revision`, `joursDeRetard`, `corrections`, `corrigeable`). `revision` est toujours servie. `origine` vaut `null` pour une version scellée avant cette
   story : l'écran dit alors que Prospera ne sait pas d'où vient ce jour. `joursDeRetard` : 0, à temps ; `null`, échéance inconnue, ou
   version 2 et suivantes.
9. La transition accepte `dateConfirmee` (booléen, faux par défaut), pour un jour avant la fin de la période : le nom déjà servi par les
   dépôts antérieurs. Sans `deposeLe`, il confirme le jour que le service retient. Les deux ne sont admis que vers `DEPOSEE`.
10. La correction a sa propre route, `POST /obligations/:id/jour-du-depot/correction` : même droit que « Déposée », mêmes bornes, corps
    `{ deposeLe, dateConfirmee?, motif, revision }`, réponse de la même forme que la lecture. Elle est refusée sur une déclaration
    clôturée, qui ne change plus que par une rectificative (règle de 325).

| Refus | HTTP | Code | Ce que la réponse porte |
|---|:--:|---|---|
| Jour futur | 422 | `DATE_DE_DEPOT_FUTURE` (existe) | `aujourdhui` |
| Jour avant la fin de la période, sans `dateConfirmee` | 422 | `DATE_AVANT_FIN_DE_PERIODE` (existe) | `finDePeriode` |
| Jour avant la version précédente (point 5), sans confirmation possible | 422 | `DATE_AVANT_VERSION_PRECEDENTE` (neuf) | `auPlusTot` |
| Jour différent du jour prouvé, ou correction d'un jour prouvé | 409 | `JOUR_DU_DEPOT_DEJA_CONNU` (neuf) | `le`, `origine` |
| Corriger une version pas encore déposée | 409 | `JOUR_DU_DEPOT_NON_NOTE` (neuf) | |
| Corriger un jour qu'une autre personne vient de corriger | 409 | `JOUR_DU_DEPOT_CHANGE` (neuf) | |
| Corriger sans rien changer | 422 | `JOUR_DU_DEPOT_IDENTIQUE` (neuf) | |
| Corriger une déclaration clôturée | 409 | `OBLIGATION_CLOTUREE` | |

## L'écran

Maquette : `prototypes/prospera-prototype.html`, Atelier, « Impôts et taxes », « Obligations », bloc STORY-1457.

- « Noter le dépôt » ouvre une fenêtre. Le jour retenu s'y lit avant de valider : le jour connu, qui ne se change pas, sinon aujourd'hui,
  que la personne peut changer.
- Un dépôt sort du geste groupé, comme le visa : chaque déclaration a son jour. La carte le dit.
- « Détails » d'une déclaration déposée : le jour, son origine, qui l'a noté, chaque correction avec l'ancien jour et le motif.
  « Corriger le jour » n'apparaît que si `corrigeable` est vrai et si la personne a le droit de déposer.
- Le retard se lit à côté du jour : « à temps », ou « avec 3 jours de retard ». Quand le service ne le connaît pas (`null`), l'écran
  dit « retard non calculé » : un jour sans rien à côté se lirait « à temps ». L'échéance se lit sur la même carte.
- Le jour non lu (attente, échec) se dit, avec « Réessayer » ; il n'est jamais présenté comme « aucun jour ».
- Réponse perdue en notant ou en corrigeant : l'écran dit qu'il ne sait pas si c'est enregistré, et relit le jour avant qu'on recommence.
- Déclaration introuvable : sa phrase, sans « Réessayer ».
- Une liasse, et une déclaration qui repose sur une liasse, gardent l'écran « Dépôt », seul chemin.

## Hors périmètre

La date qui compte devant l'administration (dépôt, accusé, paiement) reste une question posée au fiscaliste.

# STORY-1454 : l'écran ouvre une déclaration rectificative

Status: in-progress (groupe A) — fiche écrite le 2026-12-30 avant le code. Arbitrage de produit : Fable, 30/12/2026, par délégation de l'utilisateur.

**Nature :** manque, vu en écrivant STORY-1435. **Complexité :** petite, écran seul. **Dépôt :** `prospera-frontend-expert-comptable`.
**Au-dessus de** l'écran de STORY-1435. **Service déjà livré :** STORY-325, `POST obligations/{id}/rectificatives` `{ motif }`.
**Échéance :** avant le test de la version 1.0 par un expert-comptable.

---

## Pourquoi

Une liasse est déposée, puis corrigée et figée dans une version plus récente. Cette version ne se vise ni ne se dépose : la déclaration est « Déposée ».
Les textes parlent d'une « déclaration rectificative », mais aucun écran n'en ouvre une. La personne est dans une impasse.

## Le service du dépôt : STORY-1461

Le service ouvrait la rectificative (STORY-325), mais refusait son dépôt : `DEPOT_DEJA_ACCEPTE`. L'ouvrir aurait laissé la déclaration
« En préparation » pour toujours. STORY-1461 lève ce mur ; sa fiche porte le contrat. Ce que l'écran en lit :

| Champ ou route | Ce que l'écran en fait |
|---|---|
| `depotRectificatif` | absent ou faux : aucun geste, le texte d'attente le dit |
| `depotDejaFait` | « Déposée » sans dépôt noté : « Noter ce dépôt » |
| `dernierAccepte` | rectificative rejetée : ce qui reste accepté |
| `depots[].declaration` | à version de liasse égale, sépare le dépôt d'origine de celui de la rectificative ; absent : les dates, comme au service |
| `depots[].sansReponse`, `POST depots/:id/sans-reponse` | « Aucune réponse à ce jour » |
| `precedentId` | toujours le **dernier** dépôt de la suite |

Le contrat suivi est celui de fiscal-service #146 à `56882a65` (fiche docs #2207 à `01fedab`) :

| Champ, route ou refus | Ce que l'écran en fait |
|---|---|
| `depotANoter` `{ jeuEtatsId, version, declaration, partieSansAccuse, auPlusTot, auPlusTard }` | la rectificative est ouverte et le dépôt d'origine n'est pas noté : « Noter le dépôt d'origine » |
| `depotANoter.jeuEtatsId`, `version` | envoyés tels quels, jamais ceux de l'écran, et sans `precedentId` |
| `depotANoter.auPlusTot`, `auPlusTard` | les deux bornes du champ de date ; `auPlusTot` à `null` : pas de minimum |
| `depotANoter.partieSansAccuse` | à `true` : partie de Prospera, accusé non revenu. Jamais « n'est pas noté dans Prospera » |
| `depotANoter` à `null`, déclaration d'avant STORY-1435 | « Prévenez Money Vibes. » |
| `DEPOT_D_ORIGINE_NON_NOTE`, `ACCUSE_D_ORIGINE_NON_REVENU` | leur phrase, et ce qu'il faut noter ; sans `jeuEtatsId` ni `version` dans `details` : « Prévenez Money Vibes. » |
| `DATE_HORS_BORNES`, `details` | la borne passée, avec sa date |

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans « Dépôt », quand la déclaration est « Déposée » ou au-delà, un bouton « Ouvrir une déclaration rectificative » s'affiche. Une version plus récente de la liasse est figée : il est dans la carte. La liasse n'a pas changé de version : il est dans « Besoin de corriger après le dépôt ? » |
| AC-2 | Il ouvre une fenêtre qui dit ce qui se passe, et demande le motif (10 à 500 caractères) : « La version 2, déposée le 20 mars 2026, ne change pas. La déclaration repart en préparation pour la version 3 : il faudra la viser, puis la déposer. » Champ : « Pourquoi cette correction ? » Bouton : « Ouvrir la rectificative » |
| AC-3 | Réussite : « Déclaration rectificative ouverte. Visez la version 3 de la liasse. » Le chemin ordinaire reprend : préparer, viser, déposer, et la déclaration finit « Déposée » avec la version 3 |
| AC-4 | La version déposée d'avant reste lisible avec sa date et son accusé |
| AC-5 | Sans le droit de préparer, le bouton est grisé et l'écran dit le droit qui manque et à qui le demander |
| AC-6 | Refus en phrases : rien de déposé, déclaration désactivée ou bloquée, rectificative ouverte par une autre personne au même moment. Chacun dit que rien n'a été changé, et le dernier relit la page |
| AC-7 | Une réponse qui n'arrive pas : l'écran relit l'état avant de proposer de recommencer. Deux clics n'ouvrent qu'une rectificative |
| AC-8 | Tant que le service ne rend pas `depotRectificatif: true`, rien ne s'ouvre : « La version 3 n'est pas déposée. La déposer demande une déclaration rectificative, que Prospera ne sait pas enregistrer. Si vous la déposez auprès de l'administration, gardez votre preuve de dépôt et prévenez Money Vibes. » |
| AC-9 | Lisible et utilisable à 1280 et à 360, au clavier |
| AC-10 | La déclaration déposée et la rectificative sont côte à côte, chacune avec son nom, sa version, son état ; la rectificative montre aussi son motif, son jour et son auteur |
| AC-11 | Quand la réponse de l'administration au premier dépôt n'est pas notée, l'écran le dit, permet de la noter pour le bon dépôt, et ne laisse pas noter le second avant. Trois réponses : acceptée, rejetée, aucune réponse à ce jour. La troisième débloque le dépôt ; elle ne se dit jamais « acceptée » |
| AC-12 | Dans la page des déclarations, une rectificative en cours n'est pas « en retard » : « Déclaration rectificative en cours. La déclaration d'origine reste déposée. » |
| AC-13 | Une réponse qui arrive après le dépôt de la rectificative se note encore sur le premier dépôt. La rectificative ne bouge pas |
| AC-14 | « Déposée » sans dépôt noté : l'écran propose de noter le dépôt d'origine, avec la version visée, sa date et sa preuve, puis la rectificative peut s'ouvrir. Si le service ne le permet pas : « Prévenez Money Vibes. » |
| AC-15 | Rectificative rejetée : « La déclaration rectificative a été rejetée le {date}. La déclaration d'origine, acceptée le {date}, reste la dernière acceptée. » puis « Corrigez la liasse, figez-la, puis déposez de nouveau. » Jamais « en vigueur » |
| AC-16 | Rectificative ouverte et dépôt d'origine non noté : « Une déclaration rectificative est ouverte, mais le dépôt de la déclaration d'origine n'est pas noté dans Prospera. Notez-le d'abord, avec sa date et sa preuve. » Bouton : « Noter le dépôt d'origine ». Réussite : « Le dépôt d'origine est noté. Notez maintenant la réponse de l'administration à ce dépôt. Vous pourrez ensuite déposer la déclaration rectificative. » La rectificative, elle, n'avance pas |
| AC-17 | Déclaration d'origine partie de Prospera, accusé non revenu : « La déclaration d'origine a été envoyée depuis Prospera, mais aucun accusé n'est revenu. Notez son dépôt, avec sa date et sa preuve. » Même bouton, même envoi |
| AC-18 | Pour le dépôt d'origine, aucune date n'est proposée : la personne la lit sur sa preuve. Avant la fin de l'exercice, dans le futur, ou après l'ouverture de la rectificative : trois refus différents, et rien n'est noté |

## Choix de produit (arbitrés par Fable le 30/12/2026)

- **D-1454-1.** Le geste n'apparaît que si le service sait noter le dépôt qui suit ; sinon le texte de l'AC-8, pas un bouton grisé.
- **D-1454-2.** La réponse au premier dépôt se note avant le dépôt de la rectificative ; « aucune réponse à ce jour » en est une sortie.
- **D-1454-3.** Dès qu'une version est déposée, l'écran ne compte plus de jours, de retard ni de pénalité : « Date limite de la déclaration d'origine : {date}. Prospera ne calcule pas de délai pour une déclaration rectificative. »
- **D-1454-4.** Après une réponse perdue, une rectificative de même motif et de même auteur est tenue pour la mienne ; sinon, elle vient d'une autre personne.
- **D-1454-5.** Un dépôt « remplace » le précédent s'il a été noté après son rejet ; sinon il le « rectifie », même si le premier est rejeté plus tard.
- **D-1454-6.** « Rien n'a été changé. » répond à un geste refusé ; un encadré permanent ne le dit pas.
- **D-1454-7.** Un refus de date nomme la borne passée. Il renvoie à la preuve de dépôt quand la borne est celle du dépôt d'origine.

## Limites

- Déclaration d'avant STORY-1435 : le service ne sait pas quelle liasse était partie. L'écran ne devine pas : « Prévenez Money Vibes. »
- Rectificative sur la même version, partie le jour de son ouverture : le service la note comme le dépôt d'origine.
- Dépôt d'origine fait avec une autre liasse : la réponse de l'administration se note sur l'écran de cette liasse.
- Déclaration partie de Prospera sans accusé, puis notée à la main : l'écran dit « Dépôt fait hors de Prospera ». Le service ne distingue pas les deux cas.

## Textes à faire relire

Posés sans arbitrage :

- les refus de date après un rejet, avant le jour où la liasse a été figée, avant le jour du dépôt, après l'ouverture de la rectificative ;
- le refus de date sans borne connue ;
- le refus `ACCUSE_D_ORIGINE_NON_REVENU` (phrase du service) ;
- les deux refus sans liasse nommée.

Les derniers textes sont arbitrés par Fable le 30/12/2026, par délégation de l'utilisateur (`arbitrage-1454.md`).

## Peut attendre

La rectificative des autres déclarations, depuis la page des déclarations ; la nature « rectificative » dans les listes.

## Au fiscaliste, non tranché

Quand une rectificative est due, ses délais et ses pénalités, par pays ; ce que vaut un dépôt resté sans réponse et si l'on peut le rectifier ; quelle déclaration vaut après un rejet. L'écran n'en dit rien.

Trois questions de plus :

1. Une déclaration peut-elle être déposée avant la fin de l'exercice (cessation, exercice court) ? Le service le refuse.
2. « Rectifie » est-il le bon mot quand le premier dépôt est resté sans réponse ?
3. Un dépôt fait à temps puis rejeté est-il en retard, et depuis quand ?

## Preuves attendues

Maquette courte, essais des composants, fautes volontaires, captures ouvertes une par une, trois parcours : déposer, corriger, rectifier, viser, déposer ; la même chose sans changer la liasse ni attendre de réponse, puis la réponse tardive ; noter le dépôt d'origine, avant ou après l'ouverture de la rectificative, y compris parti sans accusé.

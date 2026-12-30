# STORY-1454 : l'écran ouvre une déclaration rectificative

Status: in-progress (groupe A) — fiche écrite le 2026-12-30 avant le code. Arbitrage de produit : Fable, 30/12/2026, par délégation de l'utilisateur.

**Nature :** manque, vu en écrivant STORY-1435. **Complexité :** petite, écran seul. **Dépôt :** `prospera-frontend-expert-comptable`.
**Au-dessus de** l'écran de STORY-1435. **Service déjà livré :** STORY-325, `POST obligations/{id}/rectificatives` `{ motif }`.
**Échéance :** avant le test de la version 1.0 par un expert-comptable.

---

## Pourquoi

Une liasse est déposée, puis corrigée et figée dans une version plus récente. Cette version ne se vise ni ne se dépose : la déclaration est « Déposée ».
Les textes parlent d'une « déclaration rectificative », mais aucun écran n'en ouvre une. La personne est dans une impasse.

## ⛔ Le mur : le service ouvre la rectificative, mais refuse son dépôt

Vérifié dans `prospera-fiscal-service` à 8dcafea4 (PR #144), `src/domain/depot/depot.ts`, `verifierTransmission`.

| Étape | Aujourd'hui |
|---|---|
| Ouvrir la rectificative, avec un motif | oui |
| Viser la version 3 | oui |
| Préparer le fichier de la version 3 | oui |
| **Noter le dépôt de la version 3** | **non** : `DEPOT_DEJA_ACCEPTE`, « Un dépôt de cette chaîne a déjà été accepté. Le dépôt rectificatif n'est pas pris en charge. » Si la réponse au premier dépôt n'est pas notée : `DEPOT_EN_COURS` |
| Revenir à « Déposée » | non, faute de dépôt |

Seul cas qui passe déjà : le premier dépôt a été rejeté.
Ouvrir une rectificative aujourd'hui laisserait donc la déclaration « En préparation » pour toujours, alors qu'elle est déposée : pire qu'avant, et sans retour.
**L'écran est donc écrit en entier, mais il ne montre le geste que si le service dit savoir noter ce dépôt.** D'ici là, la phrase d'attente de STORY-1435 reste.

### Ce qu'il faut au service (à écrire dans une fiche à part)

1. `POST depots` accepte un dépôt qui cite (`precedentId`) le dernier dépôt **accepté**, pour une version **plus récente** de la liasse, quand la déclaration a une rectificative ouverte. Un dépôt encore sans réponse reste refusé (`DEPOT_EN_COURS`) : on note d'abord la réponse.
2. `GET depots` rend `depotRectificatif: true`, sur le modèle de `depotSansFormat`. C'est ce qui ouvre le geste à l'écran.
3. L'état d'une suite de dépôts qui en contient un accepté reste « acceptée » tant que la rectificative attend sa réponse, et si elle est rejetée.
4. Le calendrier du portefeuille et les anomalies ne comptent pas « en retard » une rectificative en cours : la déclaration d'origine, elle, est déposée.
5. Une rectificative rejetée puis reprise garde son motif et son auteur : aujourd'hui `versionCourante.rectificative` devient `null`.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans « Dépôt », quand la déclaration est « Déposée » ou au-delà et qu'une version plus récente de la liasse est figée, un bouton « Ouvrir une déclaration rectificative » s'affiche |
| AC-2 | Il ouvre une fenêtre qui dit ce qui se passe, et demande le motif (10 à 500 caractères) : « La version 2, déposée le 20 mars 2026, ne change pas. La déclaration repart en préparation pour la version 3 : il faudra la viser, puis la déposer. » Champ : « Pourquoi cette correction ? » Bouton : « Ouvrir la rectificative » |
| AC-3 | Réussite : « Déclaration rectificative ouverte. Visez la version 3 de la liasse. » Le chemin ordinaire reprend : préparer, viser, déposer, et la déclaration finit « Déposée » avec la version 3 |
| AC-4 | La version déposée d'avant reste lisible avec sa date et son accusé |
| AC-5 | Sans le droit de préparer, le bouton est grisé et l'écran dit le droit qui manque et à qui le demander |
| AC-6 | Refus en phrases : rien de déposé, déclaration désactivée ou bloquée, rectificative ouverte par une autre personne au même moment. Chacun dit que rien n'a été changé, et le dernier relit la page |
| AC-7 | Une réponse qui n'arrive pas : l'écran relit l'état avant de proposer de recommencer. Deux clics n'ouvrent qu'une rectificative |
| AC-8 | Le texte d'attente posé par STORY-1435 disparaît dès que le service rend `depotRectificatif: true`. Tant qu'il ne le rend pas, ce texte reste et rien ne s'ouvre |
| AC-9 | Lisible et utilisable à 1280 et à 360, au clavier |
| AC-10 | La déclaration déposée et la rectificative sont côte à côte, chacune avec son nom, sa version, son état ; la rectificative montre aussi son motif, son jour et son auteur |
| AC-11 | Quand la réponse de l'administration au premier dépôt n'est pas notée, l'écran le dit, permet de la noter pour la bonne version, et ne laisse pas noter le second dépôt avant |
| AC-12 | Dans la page des déclarations, une rectificative en cours n'est pas « en retard » : « Déclaration rectificative en cours. La déclaration d'origine reste déposée » |

## Choix de produit, les plus prudents (à confirmer)

- **D-1454-1.** Le geste n'apparaît que si le service sait noter le dépôt qui suit.
- **D-1454-2.** La réponse au premier dépôt se note avant le dépôt de la rectificative.
- **D-1454-3.** Dès qu'une version est déposée, l'écran ne compte plus de jours ni de retard : « Date limite de la déclaration d'origine : {date}. »
- **D-1454-4.** Après une réponse perdue, une rectificative de même motif et de même auteur est tenue pour la mienne ; sinon, elle vient d'une autre personne.
- **Limite.** Une déclaration notée « Déposée » sans dépôt noté dans Prospera n'offre pas le geste : le service n'aurait aucun dépôt à rectifier.

## Peut attendre

La rectificative des autres déclarations, depuis la page des déclarations ; la nature « rectificative » dans les listes.

## Au fiscaliste, non tranché

Quand une rectificative est due, ses délais et ses pénalités. L'écran n'en dit rien.

## Preuves attendues

Maquette courte, essais des composants, fautes volontaires, captures ouvertes une par une, parcours : déposer, corriger, rectifier, viser, déposer.

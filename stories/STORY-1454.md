# STORY-1454 : l'écran ouvre une déclaration rectificative

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-30 avant le code. Arbitrage de produit : Fable, 30/12/2026, par délégation de l'utilisateur.

**Nature :** manque, vu en écrivant STORY-1435. **Complexité :** petite, écran seul. **Dépôt :** `prospera-frontend-expert-comptable`.
**Au-dessus de** l'écran de STORY-1435. **Service déjà livré :** STORY-325, `POST obligations/{id}/rectificatives` `{ motif }`.
**Échéance :** avant le test de la version 1.0 par un expert-comptable.

---

## Pourquoi

Une liasse est déposée, puis corrigée et figée dans une version plus récente. Cette version ne se vise ni ne se dépose : la déclaration est « Déposée ».
Les textes parlent d'une « déclaration rectificative », mais aucun écran n'en ouvre une. La personne est dans une impasse.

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
| AC-8 | Le texte d'attente posé par STORY-1435 disparaît |
| AC-9 | Lisible et utilisable à 1280 et à 360, au clavier |

## Peut attendre

La rectificative des autres déclarations, depuis la page des déclarations ; la nature « rectificative » dans les listes.

## Au fiscaliste, non tranché

Quand une rectificative est due, ses délais et ses pénalités. L'écran n'en dit rien.

## Preuves attendues

Maquette courte, essais des composants, fautes volontaires, captures ouvertes une par une, parcours : déposer, corriger, rectifier, viser, déposer.

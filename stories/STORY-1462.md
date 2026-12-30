# STORY-1462 : débloquer un membre qui a perdu son second facteur

Status: proposed. Fiche écrite le 2026-12-30 par A, relevée en écrivant STORY-1455. Arbitrée par Fable le même jour, par délégation
de l'utilisateur (`arbitrage-1455-1408.md`, point a).
**Complexité :** petite. **Dépôts :** `prospera-frontend-expert-comptable` (d'abord), `prospera-app` (ensuite), auth si un contrôle manque.
**Pour :** avant la première installation chez un client. Pas obligatoire pour le test de la v1.0.

---

## Pourquoi

Une personne qui a perdu son téléphone et ses codes de secours reste dehors. Le service sait réinitialiser son second facteur
(`POST /users/:id/second-facteur/reinitialisation`, et une route pour le support), mais aucun écran ne l'appelle : ni l'application du
cabinet, ni la coque, ni la console (cherché dans le code le 2026-12-30).

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans la liste des membres, un administrateur peut réinitialiser le second facteur d'un autre membre. Jamais le sien |
| AC-2 | Il redonne son propre code avant le geste. À prouver que la route l'exige ; sinon, auth est corrigé |
| AC-3 | Un motif est obligatoire. Il reste au journal, avec le nom et la date |
| AC-4 | La fenêtre dit l'effet avant de confirmer : sessions fermées, mot de passe puis nouveau second facteur, anciens codes sans valeur, personne prévenue par courriel |
| AC-5 | La personne et les autres administrateurs reçoivent un courriel, sans lien |
| AC-6 | Le seul administrateur ne peut pas se débloquer seul : l'écran dit de prévenir Money Vibes, avec le numéro |
| AC-7 | Réponse perdue : l'écran ne dit ni « fait » ni « refusé », et propose de relire |
| AC-8 | Le même écran existe dans la coque, pour les autres métiers |

Textes de la fenêtre : dans l'arbitrage, point a, sans genre deviné.

## Le seul administrateur

La route du support existe. Il faut un écran dans la console, ou une marche à suivre écrite pour Money Vibes : question posée à
l'utilisateur. B prouve que cette route se joint dans une installation chez un client.

## Hors périmètre

Activer soi-même son second facteur dans la coque, et la liste des appareils connectés : après la première installation.

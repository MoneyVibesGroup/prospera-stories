# STORY-1465 : désactiver le compte d'une personne partie, dans la coque

Status: proposed. Fiche écrite le 2026-12-30 par A, relevée en écrivant STORY-1462.
**Complexité :** petite. **Dépôts :** `prospera-app` ; auth seulement si un contrôle manque.
**Pour :** avant la première installation chez un client servi par la coque (pas un cabinet). Pas pour la v1.0.

---

## Pourquoi

Quand une personne quitte l'entreprise, son compte doit se fermer le jour même. Le service sait le faire (`PATCH /users/:id`), mais la
coque n'appelle, sur un membre, que le changement de rôle (lu dans le code le 2026-12-30). Un client installé n'aurait aucun moyen de le
faire lui-même.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans « Rôles et droits », un administrateur désactive le compte d'un autre membre, et peut le réactiver. Jamais le sien |
| AC-2 | Le dernier administrateur actif ne peut pas être désactivé : à prouver dans auth |
| AC-3 | La fenêtre dit l'effet avant de confirmer : la personne ne peut plus se connecter, ses sessions se ferment, ce qu'elle a fait reste |
| AC-4 | Les sessions ouvertes se ferment tout de suite : à prouver dans auth |
| AC-5 | Un compte désactivé se voit dans la liste, avec sa date |
| AC-6 | Réponse perdue : l'écran ne dit ni « fait » ni « refusé », et propose de relire |
| AC-7 | L'écran de STORY-1462 dit alors : « Si cette personne a quitté l'entreprise, désactivez plutôt son compte. » |
| AC-8 | Maquette dans le prototype cumulatif, images vues à 1280 et 360 |

## Dépend de

STORY-1462 (même écran).

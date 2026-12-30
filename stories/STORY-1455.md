# STORY-1455 : « Mon profil » dans la coque : changer son mot de passe et refaire ses codes de secours

Status: ready-for-dev. Fiche écrite le 2026-12-30 par A. Arbitrée par Fable le 30/12/2026, par délégation de l'utilisateur.
**Complexité :** petite à moyenne. **Dépôt :** `prospera-app` ; `prospera-auth-service` seulement si une route manque.
**Dépend de :** STORY-1453 (écrans de connexion de la coque). **Avant :** la première installation chez un client.

---

## Pourquoi

Relevé en écrivant STORY-1453 : la coque n'a aucune page de profil. Le mot de passe a un détour, « mot de passe oublié ».
Les codes de secours n'en ont aucun : une personne qui les a perdus et qui change de téléphone reste dehors.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Une personne connectée ouvre « Mon profil » depuis son nom, sur ordinateur et à 360 px |
| AC-2 | Elle change son mot de passe : l'ancien est demandé, les règles et la borne de longueur sont celles d'auth, les refus se disent en clair |
| AC-3 | Après le changement, l'écran dit ce que deviennent les autres sessions, selon ce que fait vraiment auth |
| AC-4 | Elle refait ses codes de secours : son second facteur est redemandé, les nouveaux codes se montrent une seule fois, les anciens ne valent plus |
| AC-5 | Aucun mot de passe ni code n'est écrit dans une adresse, un journal ou le stockage du navigateur |
| AC-6 | Un échec réseau ne dit jamais « enregistré » ni « refusé » : la personne vérifie avant de recommencer |

## Hors périmètre

Retirer soi-même son second facteur : c'est le geste dangereux, il reste à un administrateur.

## À prouver en l'écrivant

- Les routes d'auth existent pour les deux gestes.
- Un administrateur peut refaire l'accès d'une autre personne qui a tout perdu.

Maquette d'abord, dans le prototype cumulatif, puis code.

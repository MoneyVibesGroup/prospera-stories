# STORY-1455 : « Mon profil » dans la coque : changer son mot de passe et refaire ses codes de secours

Status: in-progress (code et maquette écrits, essais d'écran pas encore joués). Fiche écrite le 2026-12-30 par A. Arbitrée par Fable le 30/12/2026, par délégation de l'utilisateur.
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

## Où on en est (30/12/2026)

- Code : prospera-app #36 (brouillon, tête e785682, au-dessus de #35). Maquette : prospera-stories #2206 (brouillon, tête 4afcde6, au-dessus de #2192).
- Joué avec un outil léger, sans types ni lint : les essais purs et ceux des routes, verts.
- **Pas joué** : essais des écrans, images, types, eslint, fautes volontaires, build, budget, parcours dans le navigateur, parcours sur la pile. Rien ne se fusionne avant.

### Prouvé dans le code d'auth (04ec101)

- Les routes des deux gestes existent. Changer le mot de passe ferme **toutes** les sessions, celle de l'écran comprise.
- Un administrateur peut réinitialiser le second facteur d'un membre (`POST /users/:id/second-facteur/reinitialisation`), et le support aussi. **Aucun écran ne le propose encore.**

### Textes arrêtés (arbitrage de Fable, 30/12/2026, par délégation de l'utilisateur)

| Quand | Texte |
|---|---|
| À la connexion, après le changement | « Votre mot de passe est changé. Connectez-vous avec le nouveau. » |
| Réponse perdue, sur la page puis à la connexion | « On ne sait pas si votre mot de passe a été changé. Connectez-vous : essayez le nouveau, puis l'ancien. » |

AC-3 : le sort des autres appareils est dit **avant** l'envoi (« Après le changement, vous serez déconnecté de tous vos appareils, celui-ci compris. »). Le texte arrêté pour après ne le redit pas.

### Suites décidées, hors de cette story

- Avant la première installation : l'écran où un administrateur réinitialise le second facteur d'un membre, d'abord dans l'application du cabinet, puis dans la coque.
- Après la première installation : les appareils connectés d'abord, puis activer soi-même son second facteur, le nom dans le menu, le nom et le téléphone. Le courriel attend la page de son lien de changement.

# STORY-1353 : le dirigeant lit la liste des associés de son cabinet

Status: done (2026-12-26) — fusionnée sur `dev` de `prospera-auth-service` (`30d0308`), PR #109. L'image n'est pas encore livrée.

**Points :** 2 · **Dépôt :** `prospera-auth-service` (PR #109, avec les invitations par SMS)
**Dépend de :** STORY-1310 (le droit du dirigeant), STORY-1316 (la règle de l'associé), les invitations par SMS (elles fusionnent avant).
**Débloque :** FE-192 (groupe A), l'onglet « Délégation » pour un dirigeant qui n'est pas administrateur.

## Pourquoi

Le dirigeant fixe le plafond de délégation de chaque associé. L'écran prend la liste des associés dans `GET /users`, réservée à
l'administrateur du cabinet. Un dirigeant qui n'est pas administrateur ne voit donc personne, et ne peut pas fixer un premier plafond.

La story porte aussi un défaut trouvé par le groupe D dans le même module : réactiver un membre suspendu ne le disait à personne.

## Ce qui doit être vrai à la fin

1. **AC-1** — `GET /api/v1/organizations/me/associes` rend `{ organisationId, associes: [{ userId, nom }] }`, et rien d'autre.
2. **AC-2** — Le dirigeant du cabinet, et lui seul, la lit. Son droit est relu en base : l'ancien dirigeant est refusé tout de suite, même si
   son jeton porte encore le droit. Mêmes refus que `GET /organizations/me/associes/{userId}`.
3. **AC-3** — Une personne est dans la liste si, et seulement si, la route par personne la dit `ASSOCIE`.
4. **AC-4** — Aucune personne d'une autre organisation, aucun client du cabinet, ni e-mail ni téléphone.
5. **AC-5** — Le nombre de lectures en base ne dépend pas du nombre de membres.
6. **AC-6** — Réactiver un membre émet `identity.user.updated` avec le statut `ACTIVE`, une fois, dans la transaction du geste. Après une
   suspension puis une réactivation, le dernier fait du compte dit `ACTIVE`.
7. **AC-7** — Un invité qui n'a pas encore accepté n'est jamais activé par un administrateur : suspendu puis réactivé, ou passé directement à
   `ACTIVE`, il redevient `INVITED`. Son lien, ou une relance, lui permet d'entrer.
8. **AC-8** — Accepter une invitation n'écrase jamais une suspension ou une suppression passée entre-temps : même refus qu'un lien mort.

## Contrat

| Cas | Réponse |
|---|---|
| Le dirigeant du cabinet | `200`, `Cache-Control: no-store` |
| Appartenance ou compte de l'appelant inactif, jeton sans organisation | `403 APPARTENANCE_INACTIVE` |
| Associé non dirigeant, ancien dirigeant, client du cabinet, organisation qui n'est pas un cabinet | `403 DROIT_DU_DIRIGEANT` |
| Sans jeton valide | `401` |

`nom` est « Prénom Nom », ou `null`. Le champ est toujours présent.

## Décisions

- **D-1353-1 — le contrôle de l'appelant est écrit une fois**, pour les deux routes des associés.
- **D-1353-2 — une seule règle de l'associé**, celle de STORY-1316 : membre actif, compte actif, associé ou administrateur, jamais un client.
  Un membre suspendu, supprimé, ou invité qui n'est pas encore arrivé n'est pas dans la liste.
- **D-1353-3 — le dirigeant est dans la liste** : il est lui-même un associé, et il a son propre plafond.
- **D-1353-4 — une personne sans nom reste dans la liste, avec `nom: null`**, en dernier. La taire cacherait quelqu'un qui peut recevoir une
  autorité ; mettre son adresse à la place ferait sortir une coordonnée. Le cas est rare : le prénom et le nom sont obligatoires en base.
- **D-1353-5 — ordre alphabétique** du nom affiché, accents compris ; l'identifiant départage les homonymes. Pas de pagination : la
  liste ne porte que les associés.
- **D-1353-6 — une organisation d'un autre type reçoit `403 DROIT_DU_DIRIGEANT`**, comme sur la route voisine : personne n'y a ce droit.
- **D-1353-7 — le nom d'un compte s'écrit à un seul endroit** (`nomDuCompte`). La liste, `GET /moi/droits` et l'écran du support l'utilisent.
- **D-1353-8 — la réactivation réutilise `identity.user.updated`**, sans topic neuf ni champ neuf : les consommateurs le lisent déjà. Elle est
  émise même si le compte était déjà actif, car le fait porte l'état complet. Réactiver de nouveau un membre répare ainsi un
  service resté sur « suspendu ».

## L'acceptation d'une invitation

Saine, rien à corriger : `acceptInvitation` active le compte et émet `identity.user.registered` avec le statut `ACTIVE` dans la même
transaction. notification-service applique ce fait comme les autres faits du compte (relu dans son code, pas joué).

## Pour le groupe A (FE-192, PR #164 du front)

- L'écran n'appelle pas encore cette route : il lit `GET /users` si l'utilisateur est administrateur, et dit sinon que la liste n'est pas disponible.
- La route est au dirigeant seul. Un administrateur qui n'est pas dirigeant y reçoit `403` : pour lui, l'écran garde `GET /users`.
- `userId` ici, `id` dans le type `Associe` de l'écran.
- `nom` peut être `null`. L'écran afficherait alors « Ancien associé », ce qui serait faux pour une personne en place.

## Deux défauts voisins, corrigés ici

- **Un invité suspendu puis réactivé restait bloqué.** Le compte passait à `ACTIVE` sans mot de passe : son invitation était refusée (il
  n'était plus `INVITED`) et « mot de passe oublié » ne lui envoyait rien. **D-1353-9** : on reconnaît l'invité à son lien d'invitation, que
  seule l'activation retire. L'absence de mot de passe ne suffit pas : les comptes de démonstration n'en ont pas non plus. La réponse et le
  fait émis disent `INVITED`.
- **Une suspension pouvait être écrasée par une acceptation simultanée.** **D-1353-10** : la condition « encore invité, pas supprimé » est dans
  l'écriture elle-même (`activateUser`), et l'acceptation échoue si rien n'a été écrit.

## Preuves

Joué le 25/12 avec l'outil léger, qui ne vérifie pas les types : les essais des deux routes, de la règle
des associés, de la gestion des membres et de l'écran du support, verts ; l'e2e `moi-droits-dirigeant` (21/21) et l'e2e du contrat OpenAPI
(15/15), verts ; 27 mutants sur 28 tués. Le dernier (E7, l'acceptation d'une invitation) attend Jest. Après l'ajout des
AC-7 et AC-8 : gestion des membres 19/19, comptes 38/38, authentification 92/92, verts à l'outil léger.

Le 26/12, sur la tête fusionnée : types, build, lint, `openapi.json` régénéré, Jest complet et e2e complets verts ; 35 mutations sur 35 tuées, E7 comprise.
Quatre étapes rouges au premier passage (lint et essais fautifs) ont été corrigées dans les essais, puis rejouées vertes. Pas joué : la pile Docker complète.

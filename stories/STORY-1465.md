# STORY-1465 : désactiver le compte d'une personne partie, dans la coque

Status: proposed. Fiche écrite le 2026-12-30 par A, relevée en écrivant STORY-1462.
**Complexité :** petite. **Dépôts :** `prospera-app` ; auth, pour les contrôles qui manquent (plus bas).
**Pour :** la V1 (décision de l'utilisateur, 2026-12-30).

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

## Où c'est

Écran : prospera-app, branche `STORY-1465-desactiver-un-compte`, au-dessus de #39. Maquette : onglet « Coque · débloquer ou désactiver un
membre » du prototype cumulatif. L'état de la story est dans la PR de la coque.

## Le contrat

| Geste | Appel | Réponse qui le prouve |
|---|---|---|
| Désactiver | `PATCH /users/:id` `{ "status": "SUSPENDED" }` | `status: "SUSPENDED"` |
| Réactiver | `PATCH /users/:id` `{ "status": "ACTIVE" }` | `status: "ACTIVE"`, ou `"INVITED"` si l'invitation n'a jamais été acceptée |

Toute autre réponse en 2xx, un 5xx ou une coupure est une réponse perdue : l'écran relit `GET /users`.

## Ce qu'auth tient (branche `STORY-1465-auth`, `aecdf3d`, lu le 2026-12-30 ; relu par B)

**Pas encore joué sur MongoDB. Cette story ne se livre que lorsque D confirme MongoDB, les types et la suite complète.**

| Question | Réponse |
|---|---|
| Dernier administrateur (AC-2) | 409 `DERNIER_ADMINISTRATEUR`. Les gestes sur les membres d'une organisation passent un par un, et un invité ne compte plus |
| Son propre compte (AC-1) | 403 `SON_PROPRE_COMPTE`, pour désactiver, réactiver et supprimer |
| Qui fait le geste | Relu en base. Son compte est désactivé : 401. Il n'administre plus : 403 sans code. Un rôle de plateforme retiré ou changé : 401 |
| Sessions (AC-4) | Toutes fermées, dans la même transaction. **Un compte fermé garde jusqu'à 15 minutes son accès aux autres services** : ils lisent le jeton déjà donné, sans relire le compte. Dans auth, ce jeton ne sert plus |
| Réactivation | Même rôle, même mot de passe, même double authentification ; les anciennes sessions restent fermées |
| Membre de deux organisations | Le statut est celui du compte : désactivé par l'une, il l'est partout. L'invitation refuse une adresse déjà connue, donc le cas est rare |
| Date (AC-5) | `suspenduLe`, date ou `null`, dans `GET /users` et la réponse du `PATCH`. `null` aussi pour un compte désactivé avant ce champ : l'écran dit « Désactivé, date inconnue ». Absent pour un collaborateur qui lit la liste |
| Trace | Qui, quand, sur qui, quel geste |

Les 15 minutes viennent du réglage par défaut d'auth (`JWT_ACCESS_TTL`) : si une installation l'allonge, la phrase de l'écran devient fausse.

## Reste à faire, hors de cette story

- La phrase de connexion qui s'affiche est celle d'auth (`suspension.erreurs.ts`) : « Votre compte est suspendu » doit y devenir « Votre compte est
  désactivé ». La coque a changé la sienne, qui ne sert que si celle d'auth manque. **Demande 7 à D.**
- Annuler une invitation : STORY-1472.
- Signaler que la personne désactivée est le dirigeant enregistré : quand auth dira qui il est dans la liste.

## Choix faits (arbitrés par Fable, 2026-12-30)

- D-1465-1 : « désactivé » pour le compte d'une personne, partout ; « suspendu » reste pour l'organisation.
- D-1465-2 : le geste reste ouvert quand Administration est en lecture seule, comme celui de STORY-1462.
- D-1465-3 : pas de geste de désactivation sur un invité ; annuler son invitation est la STORY-1472.
- D-1465-4 : à deux administrateurs, « Vous serez ensuite la seule personne à administrer votre organisation. »
- D-1465-5 : « Sur un appareil déjà connecté, l'accès peut durer encore 15 minutes au plus. »
- D-1465-6 : désactiver le dirigeant enregistré n'est pas refusé.
- Sous le nom aussi, « Désactivé » se voit sur un téléphone, où la colonne du statut est cachée.

## Dépend de

STORY-1462 (même écran).

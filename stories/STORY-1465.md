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

## Ce qu'auth tient aujourd'hui (lu le 2026-12-30 sur `1ef82c4` et `6b2078c`, rien de joué)

| Question | Réponse |
|---|---|
| Dernier administrateur (AC-2) | Refusé (409, sans code), compté dans la transaction. **Deux trous** : deux administrateurs qui se désactivent l'un l'autre au même instant passent tous les deux ; un administrateur invité qui n'a pas encore accepté compte comme actif |
| Sessions (AC-4) | Toutes fermées, dans la même transaction ; la connexion et le renouvellement sont refusés. **Pas « tout de suite »** : un jeton déjà donné sert jusqu'à sa fin, quinze minutes au plus par défaut |
| Son propre compte (AC-1) | **Pas refusé** par auth, sauf pour qui administre l'installation. L'écran ne le propose pas |
| Qui fait le geste | Lu dans le jeton, **pas relu en base** : un administrateur désactivé peut encore agir, et se réactiver, pendant ces quinze minutes |
| Réactivation | Même rôle, même mot de passe, même double authentification ; les anciennes sessions restent fermées |
| Membre de deux organisations | Le statut est celui du compte : désactivé par l'une, il l'est partout. L'invitation refuse une adresse déjà connue, donc le cas est rare |
| Date (AC-5) et trace | **Rien** : ni date, ni auteur gardés |

## Demandes à D (auth)

1. Garder et rendre `suspenduLe` (date, ou `null`) dans `GET /users` et la réponse du `PATCH` ; ne pas la changer si le compte est déjà désactivé.
2. Relire l'auteur en base avant d'écrire : compte et appartenance actifs, rôle d'administrateur.
3. Refuser de désactiver son propre compte : 403 `SON_PROPRE_COMPTE`.
4. Dernier administrateur : code `DERNIER_ADMINISTRATEUR` sur le 409, un verrou commun pour deux gestes au même instant, et ne compter que les comptes
   actifs, pas les invités. Preuve sur MongoDB.
5. Une trace : qui, quand, sur qui, désactivé ou réactivé.
6. Un jeton déjà donné à un compte désactivé ne sert plus, au moins dans auth. L'écran retirera alors sa phrase sur les quelques minutes.

La coque marche sans ces changements : elle montre « Désactivé » sans date, et dit que l'accès peut durer encore quelques minutes.

## Choix faits

- D-1465-1 : « désactiver », le mot de l'arbitrage de STORY-1462, et non « suspendre » comme le cabinet. Ses phrases de résultat sont reprises telles quelles.
- D-1465-2 : le geste reste ouvert quand Administration est en lecture seule, comme celui de STORY-1462.
- D-1465-3 : pas de geste sur un invité, comme au cabinet.
- D-1465-4 : à deux administrateurs, la fenêtre dit qu'on restera la seule personne à administrer.
- D-1465-5 : sous le nom aussi, « Désactivé » se voit sur un téléphone, où la colonne du statut est cachée.

## Dépend de

STORY-1462 (même écran).

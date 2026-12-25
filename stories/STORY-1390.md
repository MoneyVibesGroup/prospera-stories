# STORY-1390 : auth rend le nom des opérateurs de la plateforme

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, relue et acceptée par B le même jour. Aucun code.

**Complexité :** petite dans `auth-service`, petite dans le BFF.

**Épic :** EPIC-025. **Dépôts :** `auth-service`, puis `prospera-admin-panel-service` (le BFF de la console).
**Dépend de :** BFF #65 (STORY-1343) et #66 (AP-53), pour la partie BFF. **Ordre dans auth :** après l'identité IA, #97, les SMS, 1353 et 1370.
**Aucune migration.** Aucun évènement ne change.

---

## Pourquoi

Les services gardent l'identifiant de la personne qui a agi, jamais son nom, et une personne ne doit jamais lire un identifiant. La seule lecture des noms est la liste des opérateurs (`GET /admin/users`). Elle ne suffit pas :

- elle exige `user:invite` : un opérateur qui ne fait que lire ne voit aucun nom ;
- elle rend l'e-mail et le rôle, dont l'écran n'a pas besoin ;
- elle oublie un compte supprimé, et une personne à qui le rôle a été retiré. Une piste perd alors le nom de qui a agi.

## Ce qui doit être vrai à la fin

### Dans `auth-service`

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | `GET /api/v1/admin/operateurs/noms?ids=` rend `{ operateurs: [{ id, nom, compteFerme }] }` et **rien d'autre** : ni e-mail, ni rôle, ni statut, ni date. `ids` suit la règle de `GET /admin/organizations?ids=` : 100 au plus, 400 au-delà, jamais tronqué ; un identifiant mal formé rend 400 ; un identifiant répété n'est rendu qu'une fois | e2e sur les clés exactes de la réponse ; 100, puis 101 identifiants |
| AC-2 | Ouverte à **tout opérateur** : un jeton qui porte au moins un droit de la plateforme, quel qu'il soit. Un membre de cabinet, ou un compte à l'e-mail non vérifié : 403. Un client de l'espace client : refusé. Sans jeton : 401 | e2e, un jeton par cas ; un rôle qui n'a qu'un seul droit passe |
| AC-3 | Un identifiant inconnu et celui d'un membre de cabinet sont absents **exactement de la même façon** : la réponse ne les compte pas et ne les nomme pas. Même statut, mêmes en-têtes, même corps | e2e : les deux réponses comparées entre elles |
| AC-4 | Une personne à qui le rôle de plateforme a été retiré **garde son nom**. Le compte porte une trace durable, `aEteOperateur`, posée à chaque écriture du rôle (voir Repères). Le filtre est : rôle présent **ou** trace présente. La trace ne sort d'aucune route ni d'aucun évènement | e2e : rôle donné, retiré, nom toujours rendu ; une mutation par endroit qui écrit le rôle |
| AC-5 | Retirer un rôle à un compte **qui n'en avait pas** ne pose pas la trace : sinon son nom deviendrait lisible | essai de `DELETE …/platform-role` sur un membre sans rôle, puis lecture : absent |
| AC-6 | `compteFerme` est vrai si le compte est supprimé, suspendu, ou sans rôle de plateforme. La réponse ne dit pas lequel. Un opérateur invité qui n'a pas encore accepté n'est pas fermé | un essai par cas, réponses des trois premiers identiques |
| AC-7 | Le nom est « Prénom Nom », espaces retirés aux deux bouts ; un seul des deux suffit. Compte sans nom saisi : l'opérateur est présent avec **`nom: null`**. L'e-mail ne sert jamais de repli | essai avec deux espaces pour nom ; recherche de `@` dans la réponse |

### Dans le BFF de la console

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-8 | **Un seul endroit** lit les noms : `NomsDesOperateursService` (#66). #65 s'en sert et perd sa propre boucle. La liste des opérateurs ne sert plus à nommer personne | plus aucun appel à `listPlatformUsers` hors de l'écran des opérateurs |
| AC-9 | Un nom qui ne se lit pas ne bloque jamais : la lecture ou l'écriture réussit, le nom manque. Aucun identifiant n'est montré à sa place | auth en panne, coupé, lent, 403 : même statut que sans lui |
| AC-10 | Le BFF n'envoie que des identifiants bien formés (24 caractères hexadécimaux), sans doublon, par lots de 100. Certains services rendent un texte à la place (« Équipe financement… ») : un seul ferait refuser tout le lot. Ce texte est rendu tel quel | un texte parmi des identifiants ; 101 identifiants, deux appels |
| AC-11 | **Cache court**, en mémoire, par identifiant : 5 minutes, 1 000 entrées au plus. Une panne ou un absent ne se garde pas. Le BFF contrôle le droit de l'écran avant de lire le cache | essais à l'horloge simulée |
| AC-12 | La réponse du BFF porte le nom et `compteFerme`. #66 passe donc de `noms: { id: "Nom" }` à `noms: { id: { nom, compteFerme } }`, avant FE-145 qui n'est pas encore écrit ; #65 ajoute `auteurCompteFerme` à côté de `auteurNom` | contrat OpenAPI du BFF |

## Ce que l'écran dit

| Cas | Texte |
|---|---|
| La personne connectée | « par vous », calculé par l'écran sur l'identifiant |
| Nom lu | « par Jean Sow » |
| Compte fermé | « par Jean Sow (compte inactif) » : arbitré par Fable le 25/12, par délégation de l'utilisateur |
| Nom non lu, absent ou `null` | « par un opérateur dont le nom n'a pas pu être lu » (tranché le 2026-12-25), sauf sur les installations (point 1 ci-dessous) |

Écrans qui en profitent : le référentiel social du Togo (AP-53) et les installations (STORY-1343) d'abord, puis les exigences des banques (AP-50), dont l'écran lit aujourd'hui lui-même la liste des opérateurs (`useNoms`), et le taux des prêteurs.

## Repères

Lus sur `origin/dev` d'auth, `aa2b525`.

- **Le rôle de plateforme s'écrit à six endroits**, pas quatre :

| Endroit | Ce qu'il fait |
|---|---|
| `UsersService.setPlatformRole` | donne ou retire (`$unset`), depuis `AdminPlatformMembersService` |
| `PlatformUsersService.updatePlatformUser` | change, par `UsersService.updateFields` |
| `InvitationService` | crée l'opérateur invité, par `UsersService.create` |
| `PlatformAdminSeedService` | crée l'administrateur **au démarrage du service**, par `UsersService.create` |
| `UsersService.upsertPlatformAdmin` | crée ou rétablit l'administrateur, script `seed:admin` |
| `DemoOrgSeedService.upsertProprietaire` | **retire** le rôle au propriétaire du cabinet de démonstration, écrit directement par le modèle |

- Poser la trace dans `UsersService` (`create`, `updateFields`, `setPlatformRole`, `upsertPlatformAdmin`) couvre les cinq premiers. Une garde refuse une écriture de `platformRole` hors de ce service, le semis de démonstration excepté.
- `setPlatformRole(null)` est appelé même quand le membre n'avait pas de rôle : `attribuer` ne le vérifie que pour la version des droits. C'est le piège d'AC-5.
- La suppression (`softDelete`) ne touche ni au nom ni au rôle : le filtre trouve un compte supprimé sans rien ajouter.
- Sans migration : un compte qui porte encore son rôle est trouvé par le rôle, et la trace se pose au retrait. Seul un rôle retiré **avant** la livraison reste sans nom ; il n'y a aucune donnée réelle.
- AC-2 n'a pas besoin d'un droit neuf : `@RequirePermissions` accepte l'un quelconque des droits donnés, donc tout le catalogue `Permission`. Les droits des cabinets sont dans une autre liste, disjointe, et un rôle de plateforme a toujours au moins un droit.
- Un rôle retiré reste dans le jeton 15 minutes au plus, comme partout.
- `firstName` et `lastName` sont obligatoires en base, mais un espace passe la validation : d'où `nom: null`.

## Tranché

1. **Installations** : un membre du cabinet peut relancer un plan. Il est absent de la réponse, comme un inconnu : dire « un opérateur » serait faux. Pour cet écran : « par une personne dont le nom n'a pas pu être lu ». Arbitré par Fable le 25/12, par délégation de l'utilisateur.
2. **Compte fermé** : « par Jean Sow (compte inactif) », arbitré par Fable le 25/12, par délégation de l'utilisateur.
3. **Cabinet de démonstration (B)** : le semis retire le rôle à son propriétaire. **Tranché (B, 2026-12-25)** : il retire aussi la trace, ce compte n'étant jamais un opérateur.
4. **Nom de la route et de la trace (B)** : **Tranché (B, 2026-12-25)** : `GET /admin/operateurs/noms` et `aEteOperateur`.

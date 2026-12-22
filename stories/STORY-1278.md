# STORY-1278 : Le rôle métier effectif dans toutes les réponses d'administration des membres

Status: done (2026-12-21, intégrée par le poste 1 : auth #80, dev `0f0d90a`) — poste 2 (`REGLES-DES-GROUPES.md` §1.11), prise en avance du lot 10 de B, n° 12
(`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 12 ; identifiant réservé par le plan).

**Épic :** EPIC-264 (droits et rôles) · ticket `TICKET-BACKEND-role-metier-absent-de-la-reponse-des-membres.md`
**Dépôt :** `MoneyVibesGroup/prospera-auth-service` (tenu par B).
**Points :** 3 · **Rempart :** R7 (confiance) · **Dépend de :** STORY-942 (faite), STORY-902.
**Attendue par :** FE-115 (les rôles du cabinet, groupe A), qui lit le rôle effectif au lieu de le déduire de `role`.
**Sources :** arbitrage du PO du 16/12, point 24 (« CHANGE : l'API d'administration rend le rôle effectif ») ;
`stories/STORY-942.md` ; `frontend-stories/FE-115.md`. Code relu avant la fiche : `prospera-auth-service` `origin/dev`
`58094a9` (`users.controller.ts`, `user-management.service.ts`, `rbac/tenant-roles.service.ts`,
`rbac/tenant-system-roles.ts`, `admin/admin-organizations.service.ts`, `admin/dto/organization-admin.dto.ts`,
`organization-roles/tenant-role-assignment.service.ts`).

---

## Pourquoi

Le point 24 de l'arbitrage du 16/12 reprend une note de passation (« la console affiche « sans rôle métier » pour un
membre qui reçoit le rôle par défaut du vertical ; l'API rend le `tenantRole` stocké »). Or **STORY-942 a déjà publié
`roleMetier`** (code, libellé, origine `ATTRIBUE` | `PAR_DEFAUT`, droits) dans `GET /users` et dans
`GET /admin/organizations/{id}`, par la règle unique `resoudreRoleMetier` que lit aussi le jeton. La note était
périmée sur ces deux routes ; elle ne l'est pas sur **ce que 942 a laissé de côté** (D-942-2) :

1. `PATCH /users/{id}` (changer l'accès d'un membre) rend un membre **sans** `roleMetier`, alors que changer `role`
   **change le rôle par défaut** (`TENANT_ADMIN` ⇒ `CAB_ASSOCIE`, `TENANT_USER` ⇒ `CAB_COLLABORATEUR`) : l'écran doit
   relire la liste pour savoir ce que le membre détient désormais.
2. Le **libellé** du rôle effectif vaut `null` quand la ligne du rôle manque au catalogue de la base, alors que le rôle
   du socle porte un libellé en code (`TENANT_SYSTEM_ROLES`) : « sans libellé » à l'écran pour un rôle pourtant connu.

## Ce qui doit être vrai à la fin

1. Les routes d'administration qui rendent un membre existant rendent `roleMetier` : `GET /users` et
   `GET /admin/organizations/{id}` (déjà, gardées par des tests) **et `PATCH /users/{id}`** (neuf), par la même
   règle et le même service (`TenantRolesService.rolesMetierEffectifs`).
2. Un membre `TENANT_ADMIN` d'un cabinet sans `tenantRole`, rétrogradé en `TENANT_USER` par `PATCH /users/{id}`,
   répond `CAB_COLLABORATEUR`, `PAR_DEFAUT` ; un membre qui porte un rôle attribué le garde, `ATTRIBUE`, quel que
   soit son accès.
3. Le libellé d'un rôle du socle sans ligne en base est celui de `TENANT_SYSTEM_ROLES` ; un rôle personnalisé
   inconnu reste `libelle: null`.
4. Les DTO sont décorés pour l'OpenAPI ; le cliché `openapi.json` d'auth est à jour.
5. Rien n'est renommé ni retiré : `tenantRole` (stocké) reste ; `roleMetier` s'ajoute.

## Contrat (annoncé avant le code, « ⚠ Contrats » du journal de B, 16/12)

Par ajout, sans casser l'existant :
- `PATCH /users/{id}` → `UserResponseDto.roleMetier` : `{ code, libelle, origine: ATTRIBUE | PAR_DEFAUT, droits[] }`
  ou `null` (même forme que dans `GET /users`).
- `libelle` : jamais `null` pour un rôle du socle.
- Inchangés : `GET /users`, `GET /admin/organizations/{id}`, `tenantRole`, le jeton, les événements `identity.*`.
- **Pour A** : FE-115 lit `roleMetier.code`, `libelle`, `origine` (« par défaut » / « attribué ») et `droits` ; ne
  rien déduire de `role`. Types à régénérer depuis le cliché d'auth.

## Décisions retenues par défaut (contestables)

- **D-1278-1 — Constat : la liste et le détail de la console sont déjà servis (942).** La story ne les refait pas ; elle
  ajoute des tests de non-régression sur la forme et ferme les deux manques ci-dessus.
- **D-1278-2 — `PATCH /users/{id}` rend `roleMetier`.** Le rôle par défaut dépend de `role` : sans lui, la réponse de
  l'écriture ment par omission.
- **D-1278-3 — Pas de `GET /users/{id}`.** Le ticket le nommait, la route n'existe pas et FE-115 n'en a pas besoin (la
  liste suffit). Pas de route neuve pour 3 points.
- **D-1278-4 — `POST /users` (invitation) ne rend pas `roleMetier`.** Un invité est toujours `TENANT_USER`, sans rôle
  attribué : l'écran relit la liste. Reste « absent là où la liste n'est pas calculée » (D-942-2).
- **D-1278-5 — Libellé de repli par le socle, en code.** `TENANT_SYSTEM_ROLES` est la source des libellés du socle ; la
  base ne l'emporte que si elle le porte.
- **D-1278-6 — La réponse de l'attribution (`PUT …/members/{userId}/tenant-role`) ne change pas** : elle rend déjà
  `tenantRole` et `permissions` effectives, et l'origine est `ATTRIBUE` par construction.

## Questions au PO (avec défaut ; on avance)

- **Q-PO-1278-1 — Faut-il une route `GET /users/{id}` ?** Défaut : non (D-1278-3).
- **Q-PO-1278-2 — L'invitation doit-elle rendre le rôle effectif de l'invité ?** Défaut : non (D-1278-4).

## Hors périmètre

- Les écrans (FE-115, groupe A) ; le BFF de l'espace applicatif ; le jeton (inchangé) ; les droits hors du jeton
  (STORY-949) ; les rôles de plateforme.

## Livraison (poste 2)

Code : `prospera-auth-service` **PR #77** (base `dev`, branche `MNV-1278`, tête `b8b8e05`), **non fusionnée**.

- `PATCH /users/{id}` rend `roleMetier` ; `UpdatedMember` porte le `tenantRole` stocké ; le libellé du socle se replie sur
  `TENANT_SYSTEM_ROLES` ; cliché `openapi.json` mis à jour (D-1278-1 à 6 inchangées).
- Preuves sans Docker (Node 25) : lint des six fichiers touchés 0 ; `tsc` 0 ; `nest build` 0 ; jest complet **108/112
  suites, 1705/1706 tests** (les 4 suites rouges, kafka-producer, kafka-bootstrap, outbox-relay et app-cablage,
  n'ont pas le binding natif `@confluentinc/kafka-javascript` sur ce poste Windows) ; users + rbac + admin + openapi
  **33/33 suites, 544/544** ; trois mutations rougissent sur l'assertion (réponse du PATCH sans rôle, sans repli de
  libellé, sans `tenantRole` stocké).
- Reste à prouver sur le poste 1 : `docker compose up` d'auth ; les quatre suites Kafka et le câblage ; e2e sur vrai
  MongoDB (un associé sans rôle attribué rétrogradé par `PATCH` répond `CAB_COLLABORATEUR`, `PAR_DEFAUT`) ; rebase
  sur `dev` à jour.
- Qui doit agir : le groupe B (intégration) ; A (FE-115) lit `roleMetier`, types à régénérer depuis le cliché d'auth.

## Intégration (poste 1, 21/12)

PR **auth #80** (remplace #77, rebasée sur dev `1b78320`), fusionnée en rebase : dev `0f0d90a`. Preuves : lint, tsc, build 0 ;
users + rbac + admin + openapi 545/545 ; étage `verification` jest 1730/1731 (un timeout bcrypt sous charge, vert seul),
`test:e2e` 290/292 ; auth sain sur le compose racine (vrai MongoDB), `GET /users` rend `roleMetier`.
**D-1278-7** : deux tests périmés sur dev corrigés dans la PR (`perms[]` du cabinet dans `auth.e2e-spec.ts` ; mock de
`TenantRolesService` dans `users-self-service.e2e-spec.ts`, que le `PATCH` appelle désormais). `permission.enum` et la borne du jeton inchangés.

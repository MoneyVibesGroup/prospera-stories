# STORY-1444 : un administrateur ne s'ouvre pas de droits à lui-même par le rôle qu'il reçoit par défaut

Status: in-progress, fiche écrite le 2026-12-29.

**Nature :** défaut de sécurité trouvé en écrivant l'écran « Les rôles du cabinet » (FE-115). **Complexité :** moyenne.
**Dépôt :** `prospera-auth-service` (tenu par le groupe B, qui relit ; écrit par le groupe A).
**Attendue par :** FE-115 (front #224), qui ne se livre pas avant.

## L'état réel (lu dans auth 30d0308 le 29/12/2026)

L'associé d'un cabinet n'a le plus souvent aucun rôle attribué : il reçoit `CAB_ASSOCIE` par défaut (`resoudreRoleMetier`, la règle du jeton).
Les gardes « on n'élargit pas ses propres droits » lisent le rôle **stocké** (`membership.tenantRole`), vide dans ce cas :

- `OrganizationRolesService.modifier`, `surcharger`, `retirerSurcharge` : un associé au rôle par défaut élargit `CAB_ASSOCIE`, donc ses droits, sans refus ;
- `TenantRoleAssignmentService.attribuer` : ses droits « détenus » sont lus vides, et tout rôle qu'il se donne est refusé, même plus étroit que le sien ;
- `PATCH /users/{id}` : changer son propre `role` change son rôle par défaut. Élargir `CAB_COLLABORATEUR`, puis passer soi-même `TENANT_USER`, donne les droits élargis ;
- deux administrateurs qui modifient le même rôle : le second écrase le premier sans le savoir ;
- `registre-donateurs:signer` : aucun module du catalogue ne s'appelle `registre-donateurs`. Le droit, servi par le module `bilan`, reste « non souscrit » pour tous.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Modifier un rôle, le surcharger, retirer sa surcharge : refus `TENANT_ROLE_AUTO_ESCALADE` si des droits sont gagnés par le rôle **effectif** de l'appelant, attribué ou par défaut |
| AC-2 | La garde est rejouée dans la transaction, avec l'appartenance et le vertical relus sous la même session. Vertical absent et aucun rôle attribué : refus, jamais un passage |
| AC-3 | S'attribuer un rôle se compare aux droits effectifs réellement détenus, relus dans la transaction, surcharge comprise. Égal ou plus étroit : accepté. Plus large : refusé |
| AC-4 | Changer son propre `role` ne fait gagner aucun droit : sinon, même refus, rien n'est écrit |
| AC-5 | `versionAttendue` obligatoire pour modifier un rôle, le surcharger et retirer sa surcharge (0 : jamais adapté). Dépassée : 409 `TENANT_ROLE_VERSION_DEPASSEE` avec `versionEnVigueur`, rien n'est écrit |
| AC-6 | `version` est publiée sur chaque rôle de l'organisation. Retirer une surcharge fait avancer la version, elle ne repart jamais à 0 |
| AC-7 | Chaque droit du catalogue s'ouvre par un module qui existe au catalogue des abonnements, ou est hors souscription. `registre-donateurs:signer` s'ouvre par `bilan` |
| AC-8 | Un collègue qui ne porte pas le rôle l'élargit toujours |

## Le cabinet à un seul associé

Il ne peut plus élargir son propre rôle. Ce qui existe déjà :

- inviter un second administrateur (`POST /users/invite`, « Accès : administrateur » dans la fenêtre d'invitation), ou nommer administrateur un membre actif (`PATCH /users/{id}`). Cette personne adapte alors le rôle, à son nom au journal ;
- Money Vibes attribue un rôle à un membre depuis la console (`PUT /admin/organizations/{id}/members/{userId}/tenant-role`). La console n'adapte pas un rôle : elle lit.

Le refus dit donc qu'un autre administrateur peut le faire, et comment en ajouter un. Phrase à arbitrer : `arbitrage-FE-115.md`.

## Hors de cette story

Aucune reprise de données : pas de client réel ; un rôle sans version se lit 0. Aucun nouveau geste dans la console.

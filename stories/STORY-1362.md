# STORY-1362 : les droits à la place des rôles codés en dur, partie (a)

Status: in-progress (poste 2). Fiche et contrat écrits le 2026-12-25, avant le premier commit de code.

**Complexité :** très forte (changer qui décide sans changer une seule décision, sur trois dépôts)

**Épic :** transverse sinistres (EPIC-201). **Dépôts :** `prospera-sinistres-service`, `prospera-auth-service`, `prospera-platform-catalog-service`. Aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 10 du poste 2. Sinistres : `MNV-1362` sur `MNV-1348` ; auth et catalogue : `MNV-1362` sur `origin/dev`. PR non fusionnées. **Suite :** 1363 (expertises et le reste).
**Ancrage :** FR-9, FR-10, AD-26, note d'architecture §2.3 (A et B), décision PO DP-1 (la compagnie compose ses rôles dans `auth-service`), ADR « droits hors du jeton ».

---

## Pourquoi

Les rôles sont de la **configuration** : la compagnie les compose dans `auth-service`. Le code de sinistres teste aujourd'hui des codes de rôle (`user.roles.includes('GEST')`), alors qu'en production `roles` ne vaut que `TENANT_ADMIN` ou `TENANT_USER` : un agent ne peut rien faire. C'est un défaut, corrigé à la source.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Chaque geste et chaque lecture du module `sinistres` (dossiers, files, fiche, offres, comité, contrôle, réclamations, fraude, recherche, journal, pilotage, portée) juge un **droit** ; aucun code de rôle sur un chemin d'autorisation | test de présence et sa contre-preuve |
| AC-2 | Les droits viennent de `GET /api/v1/moi/droits` (jeton de l'agent) ; `auth-service` muet, refusé ou illisible : **aucun droit**, jamais tous | tests, mutations |
| AC-3 | Un rôle **inventé** par la compagnie, muni des droits, agit sans changement de code ; le même rôle sans le droit est refusé | tests |
| AC-4 | Sous les profils par défaut, mêmes accès et mêmes refus qu'avant ; les tests existants restent verts sans changer leurs attentes | test d'équivalence contre les listes d'origine, suite complète |
| AC-5 | La séparation des pouvoirs juge l'**acte déjà fait**, pas le rôle | tests existants |
| AC-6 | Le rôle exercé reste une **donnée** (« par Prénom Nom », journal) : il doit être un des rôles de l'agent, il ne décide jamais | tests |
| AC-7 | `auth-service` : les droits `sinistres:*` et `expertises:*` sont au catalogue hors jeton, les profils par défaut du vertical assurance les attribuent, le jeton ne grossit pas | tests, borne du jeton |
| AC-8 | Les menus de la coque suivent les droits hors jeton (`droitsEffectifs` de l'état publié) | test dans `platform-catalog-service` |
| AC-9 | `machine/table.ts` inchangé | diff |

## Contrat

**Aucune route neuve, aucun fait Kafka, aucune collection.** Les corps de requête gardent `roleExerce` ; sa valeur n'est plus une liste fermée (un rôle de la compagnie est accepté par la validation, puis jugé comme les autres).

**Lu :** `GET /api/v1/moi/droits?organisationId=…` avec le jeton de l'appelant : `{organisationId, userId, dv, roleMetier: {code, origine} | null, droits[], droitsHorsJeton[], droitsPlateforme[]}`. L'union `droits` + `droitsHorsJeton` accorde ; `roleMetier.code` s'ajoute aux rôles exerçables. Gardé 60 s par (organisation, agent, `dv`). Variables : `AUTH_SERVICE_URL`, `DROITS_DELAI_MS` (2000).

**Refus :** inchangés (`DROIT_INSUFFISANT`, 403, et les codes des conditions de la machine).

**Droits (95)**, forme `sinistres:<objet>:<action>`, au plus 40 caractères, sans tiret dans l'action (schéma du manifeste) : liste et libellés dans `src/modules/sinistres/droits/droits-sinistres.ts` ; les mêmes au manifeste `sinistres` (version `1.0.0` inchangée, comme les amendements précédents) et dans `auth-service`. Les 15 droits `expertises:*` du manifeste `expertises` entrent au catalogue d'`auth-service` ; le module les lira en 1363.

**Données versionnées** (empreinte contrôlée, comme `perimetres`) :

| Fichier | Contenu |
|---|---|
| `droits/profils-2026.1.json` | profil → droits (DG DT RESP GEST GREC MED EXPI EXPE ACC NUM ARCH CPT AUD ADMIN COMITE). Sert aux tests et à l'équivalence ; la production lit `/moi/droits` |
| `droits/correspondances-2026.1.json` | colonne « rôle » des tables versionnées (transitions, files, cockpits, niveaux de signature) → droit qui l'ouvre ; les tables ne changent pas |

**Profils d'`auth-service`** (rôles par défaut du vertical `assurance-cima`, modifiables par la compagnie) : `ASS_DG`, `ASS_DT`, `ASS_RESP`, `ASS_GEST`, `ASS_GREC`, `ASS_MED`, `ASS_EXPI`, `ASS_EXPE`, `ASS_ACC`, `ASS_NUM`, `ASS_ARCH`, `ASS_CPT`, `ASS_AUD`, `ASS_ADMIN`.

## Décisions retenues par défaut (contestables)

- **D-1362-1** : un droit par **capacité métier**, pas par route : les gestes qui avaient des listes de rôles différentes ont des droits différents, sans quoi l'équivalence est impossible.
- **D-1362-2** : les droits de la requête sont posés par un intercepteur après les gardes, dans le contexte de la requête : aucune signature de contrôleur ne change.
- **D-1362-3** : les colonnes « rôle » des tables versionnées restent des données de **niveau** ; une correspondance les traduit en droits.
- **D-1362-4** : le niveau de signature d'une décision est celui que les droits du rôle exercé portent ; il est gardé à côté du rôle exercé quand ils diffèrent (contrôle des limites).
- **D-1362-5** : le premier dirigeant d'une organisation d'assurance (`TENANT_ADMIN`) reçoit `ASS_ADMIN` ; un `TENANT_USER` sans rôle métier n'a **aucun** droit.
- **D-1362-6** : le vertical `assurance-cima` devient actif (inscription toujours fermée), sans quoi ses rôles par défaut ne sont pas servis.
- **D-1362-7** : le catalogue ajoute les droits hors jeton à `droitsEffectifs` en les lisant de `/moi/droits` ; indisponible : les droits du jeton seuls.

- **D-1362-8** : un rôle exercé inconnu n'est plus une erreur de forme (400) mais un refus de droit (403) : la liste des rôles est celle de la compagnie.

## Questions au PO (défaut appliqué)

- **Q-PO-1362-1** : quel rôle reçoit un agent de compagnie sans rôle choisi ? *Défaut : aucun (D-1362-5).*
- **Q-PO-1362-2** : l'administrateur doit-il lire les dossiers ? *Défaut : non, il garde ses seuls gestes d'avant.*

## Demandes aux autres groupes

- **→ B** : relire les PR `auth-service` et `platform-catalog-service`.

## Hors story

Le module `expertises` (1363) ; l'écran des rôles (`prospera-app`) ; le paiement ; la table des transitions.

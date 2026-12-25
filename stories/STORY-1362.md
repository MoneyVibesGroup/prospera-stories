# STORY-1362 : les droits à la place des rôles codés en dur, partie (a)

Status: code (poste 2, 2026-12-25). Fiche et contrat écrits avant le premier commit de code ; PR non fusionnées.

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
- **D-1362-6** (corrigée pendant le code) : le vertical `assurance-cima` n'est **pas** activé : aucun service ne filtre les rôles par défaut sur l'état du vertical, ils sont servis tels quels.
- **D-1362-7** : le catalogue ajoute les droits hors jeton à `droitsEffectifs` en les lisant de `/moi/droits` ; indisponible : les droits du jeton seuls.

- **D-1362-8** : un rôle exercé inconnu n'est plus une erreur de forme (400) mais un refus de droit (403) : la liste des rôles est celle de la compagnie.

## Questions au PO (défaut appliqué)

- **Q-PO-1362-1** : quel rôle reçoit un agent de compagnie sans rôle choisi ? *Défaut : aucun (D-1362-5).*
- **Q-PO-1362-2** : l'administrateur doit-il lire les dossiers ? *Défaut : non, il garde ses seuls gestes d'avant.*

## Demandes aux autres groupes

- **→ B** : relire les PR `auth-service` #92 et `platform-catalog-service` #164 ; recopier le manifeste `sinistres` au
  catalogue (version inchangée, `1.0.0`).

## Hors story

Le module `expertises` (1363) ; l'écran des rôles (`prospera-app`) ; le paiement ; la table des transitions.

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). Trois PR non fusionnées : `prospera-sinistres-service` #52 (`MNV-1362`, tête `31bf675`,
base `MNV-1348`), `prospera-auth-service` #92 (tête `dff489e`, base `dev`), `prospera-platform-catalog-service` #164
(tête `406a88c`, base `dev`).

**Ce qui est livré**

- `sinistres` : intercepteur qui lit `GET /moi/droits` (60 s, relu si `dv` monte, échec fermé), 95 droits
  `sinistres:*`, tout le module (fraude comprise) jugé par droit, tables versionnées inchangées et traduites en droits,
  portée par droits `sinistres:portee:*`, variable `AUTH_SERVICE_URL`. `machine/table.ts` inchangé.
- `auth-service` : 95 droits `sinistres:*` et 15 `expertises:*` hors jeton, 14 rôles par défaut `ASS_*` (seul
  `TENANT_ADMIN` a un défaut, `ASS_ADMIN`), `MAX_DROITS_PAR_ECRITURE` à 384, `openapi.json` régénéré.
- `platform-catalog-service` : `droitsEffectifs` ajoute les droits hors jeton, filtrés par les modules ouverts.
  Contrat publié inchangé. Aucune copie à recopier dans `kyc-service` ni `admin-panel`.

**Un seul changement d'attente** : un rôle exercé inconnu donne 403 et non plus 400 (D-1362-8,
`test/dossiers.e2e-spec.ts`).

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite ; doublure Kafka hors dépôt) :

- sinistres, après le dernier commit : suite complète 2 682 passés, 0 échec, 1 sauté sur 2 683 (122 suites sur 122 exécutées, `--maxWorkers=2` ; à pleine charge, seuls des délais dépassés) ; e2e 64/64 ; équivalence avec les listes de rôles d'origine, test de
  présence et sa contre-preuve, rôle inventé qui agit ;
- auth : 116 suites, 1 817 tests verts ; aucun écart entre les attributions d'`auth-service` et celles de `sinistres` ;
- catalogue : 1 956 tests verts en suite complète, les 3 suites à binaire Kafka vertes avec la doublure ;
- mutations sur les règles neuves : toutes rouges (les survivantes de la première passe ont reçu leur test).

**Reste pour STORY-1363** : le module `expertises` juge encore par codes de rôle.

**Reste au poste 1** : `docker compose up` (câblage `DroitsModule`, `AUTH_SERVICE_URL`), `NAISSANCE_AUTH_URL` renseignée
au catalogue (sans elle, aucun menu hors jeton), lecture réelle de `/moi/droits`, rôles par défaut semés sur une base
existante, menus vérifiés dans la coque.

# STORY-1363 : les droits à la place des rôles codés en dur, partie (b)

Status: code (poste 2, 2026-12-25). Fiche et contrat écrits avant le premier commit de code ; PR non fusionnées.

**Complexité :** forte (le module `expertises` change de juge sans changer une décision ; la garde s'étend à tout `src/`)

**Épic :** transverse sinistres (EPIC-201). **Dépôts :** `prospera-sinistres-service`, `prospera-auth-service`. Aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 10 du poste 2. Sinistres : `MNV-1363` sur `MNV-1362` ; auth : `MNV-1363` sur `MNV-1362`. PR non fusionnées. **Suite :** 1364.
**Ancrage :** FR-9, FR-10, FR-61, FR-177, FR-178, AD-26, STORY-1362 (socle `peut()`, `GET /moi/droits`), décision PO DP-1.

---

## Pourquoi

Après 1362, le module `expertises` juge encore par codes de rôle : en production, `roles` ne vaut que `TENANT_ADMIN` ou `TENANT_USER` avant la lecture des droits, et un rôle composé par la compagnie est refusé. De plus, les corps de requête de `sinistres` limitent `roleExerce` à 10 caractères : un rôle de la compagnie au nom plus long (`SOUSCRIPTEUR`) reçoit 400 avant tout jugement. Les deux sont des défauts, corrigés à la source.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Chaque geste et chaque lecture d'`expertises` (experts, agrément, désignation, missions, actes) juge un **droit** | tests, présence |
| AC-2 | Sous les profils par défaut, mêmes accès et mêmes refus qu'avant ; tests existants verts sans changer leurs attentes | test d'équivalence contre les listes d'origine, suite complète |
| AC-3 | Un rôle **inventé** par la compagnie, muni des droits, agit sans changement de code ; sans le droit, il est refusé | tests |
| AC-4 | **Tout `src/`** : aucun code de rôle sur un chemin d'autorisation ; toute autre occurrence d'un code est nommée et justifiée (donnée) | test de présence et sa contre-preuve |
| AC-5 | Aucun corps de requête ne borne `roleExerce` à une liste ou à une longueur plus courte que celle d'un rôle de la compagnie (60) | tests |
| AC-6 | La portée de l'expert reste : il ne voit et n'agit que sur SES missions ; le gestionnaire ne voit que les experts désignables | tests existants |
| AC-7 | `auth-service` : 4 droits neufs hors jeton, attributions `expertises:*` des profils par défaut alignées sur le comportement, jeton inchangé | tests |
| AC-8 | `machine/table.ts` et les tables versionnées inchangées | diff, empreintes |

## Contrat

**Aucune route neuve, aucun fait Kafka, aucune collection.** `roleExerce` : chaîne de 1 à 60 caractères sur toutes les routes (au lieu de 2 à 10) ; un rôle inconnu ou sans le droit : 403 `DROIT_INSUFFISANT` (inchangé).

**Droits `expertises:*` (19)** : les 15 de 1362, plus

| Droit | Geste | Profils par défaut |
|---|---|---|
| `expertises:historique:consulter` | lire tout le référentiel et ses historiques (sans lui, `expert:consulter` ne voit que les désignables) | DG, DT, RESP, AUD |
| `expertises:mission:creer` | créer, confirmer, annuler une mission | GEST, RESP |
| `expertises:mission:consulter` | lire toutes les missions | GEST, GREC, RESP, DG, DT, AUD |
| `expertises:mission:arbitrer` | arbitrer une contestation | RESP, DG, DT |

**Qui juge quoi**

| Geste | Droit |
|---|---|
| créer, modifier, désactiver, réactiver un expert | `expertises:expert:gerer` |
| prolonger un agrément | `expertises:agrement:prolonger` |
| contrôler une désignation | `expertises:mission:designer` ou `expertises:expert:gerer` |
| `CONFIRMER`, `ANNULER`, création | `expertises:mission:creer` |
| `DESIGNER`, `TRANSMETTRE` | `expertises:mission:designer` |
| `VALIDER`, `CONTESTER` | `expertises:rapport:valider` |
| `DEMANDER_COMPLEMENT` | `expertises:complement:demander` |
| `ARBITRER` | `expertises:mission:arbitrer` |
| `ACCEPTER`, `DECLINER`, `COMMENCER`, `EXAMINER` par l'expert à compte, sur sa mission | `expertises:mission:accepter` |
| `DEPOSER_RAPPORT` par l'expert à compte, sur sa mission | `expertises:rapport:deposer` |
| les mêmes actes saisis pour un expert sans compte | `expertises:rapport:saisir` |
| lire : toutes les missions ; sinon les siennes | `expertises:mission:consulter` ; `expertises:mission:accepter` |

**Attributions corrigées** (celles de 1362 suivaient le manifeste, pas le code) : `mission:designer`, `rapport:saisir`, `rapport:valider`, `complement:demander` à GEST **et RESP** ; `mission:accepter`, `rapport:deposer` à EXPI et EXPE (plus MED).

**Données versionnées** : `expertises/droits/profils-2026.1.json` (profil → droits, pour les tests et l'équivalence) et `expertises/droits/correspondances-2026.1.json` (acte de la machine → droit). La table des missions ne change pas : ses colonnes « rôle » ne sont plus lues pour décider.

**Manifeste `expertises`** : les 4 droits ajoutés, version `1.0.0` inchangée.

## Décisions retenues par défaut (contestables)

- **D-1363-1** : un droit neuf seulement quand aucun des 15 ne couvre le même geste pour les mêmes profils.
- **D-1363-2** : `MED` perd les droits d'acte d'expert, que le service lui refusait (la mission médicale n'est pas servie).
- **D-1363-3** : `roleDuDelegant` (suppléance), la fonction d'un siège du comité et le genre d'une entrée du registre des gestionnaires restent des listes fermées : ce sont des niveaux et des genres, pas le rôle de l'appelant.
- **D-1363-4** : le test de présence porte sur tout `src/` ; il échoue sur toute forme de décision par code de rôle et sur toute occurrence d'un code non listée avec sa raison.

## Questions au PO (défaut appliqué)

- **Q-PO-1363-1** : le médecin-conseil doit-il accepter une mission et déposer un rapport comme un expert ? *Défaut : non, comme avant ; la compagnie peut cocher les droits.*

## Demandes aux autres groupes

- **→ B** : relire la PR `auth-service` de 1363 (empilée sur #92) ; recopier le manifeste `expertises` au catalogue (version inchangée).

## Hors story

L'écran des rôles (`prospera-app`) ; le paiement ; la table des transitions ; les droits d'honoraires, de suggestion et de santé des expertises, déclarés et pas encore lus (fonctions non livrées).

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). Deux PR non fusionnées : `prospera-sinistres-service` #53 (`MNV-1363`, tête `ac63fb2`, base `MNV-1362`) et `prospera-auth-service` #93 (tête `5a3a60c`, base `MNV-1362`).

**Ce qui est livré**

- `expertises` : experts, agrément, désignation, missions et actes jugés par droit ; profils et correspondance acte → droit en données versionnées.
- Tout `src/` : test de présence (`droits-presence.invariant.spec.ts`), qui échoue sur toute décision par code de rôle et sur toute occurrence d'un code non admise avec sa raison. Admis : des données (colonnes des tables, niveaux de signature, sièges, genres, propriétaires d'indicateurs) et l'appartenance du rôle exercé. `machine/table.ts` est exclue et inchangée.
- `roleExerce` : 1 à 60 caractères sur toutes les routes.
- `auth-service` : 4 droits hors jeton et les attributions `expertises:*` alignées.

**Changement de comportement assumé** : un `roleExerce` d'un seul caractère ou de 11 à 60 caractères n'est plus un 400 ; il est jugé au droit. Aucune attente de test existant n'a changé côté sinistres. Côté `auth-service`, les comptes de droits et l'empreinte des attributions sont mis à jour.

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite ; doublure Kafka hors dépôt), après le dernier commit, `--maxWorkers=2` :

- sinistres : 124 suites sur 125 exécutées, 2 696 tests verts, 1 sauté ; e2e 65/65 ; lint, types et build verts ;
- auth : 116 suites, 1 817 tests verts avec la doublure (sans elle, 4 suites ne chargent pas le binaire Kafka) ;
- équivalence contre les listes d'origine (tous les rôles, tous les actes, avec et sans compte d'expert), rôle inventé qui agit, e2e par l'intercepteur ;
- mutations sur les règles neuves : 22 sur 22 rouges (la survivante de la première passe a reçu son test).

**Reste au poste 1** : `docker compose up`, lecture réelle de `/moi/droits` avec un rôle composé, rôles par défaut semés sur une base existante (les attributions `expertises:*` changent), menus de la coque.

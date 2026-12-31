# STORY-1451 : Droits de la balance et du conseil

Status: in-progress — réservée et relevée par A le 2026-12-29, **rédigée par C** le même jour. Codés, non fusionnés : auth (#114), écrans
(#235), balance (branche `STORY-1451-droits`, sur la branche de STORY-1470). Mise en service dans cet ordre.

**Dépôts :** `auth-service`, `prospera-frontend-expert-comptable`, puis `balance-service`. **Titulaires :** auth, groupe B ; écrans, groupe A ;
balance et manifestes, groupe C.
**Ordre :** auth sert les droits, puis les écrans les lisent, puis balance pose ses gardes. Un autre ordre ferme l'Atelier à tout le monde.
**Échéance :** avant le test par un expert-comptable (version 1.0).
**Origine :** FE-052, relevé du 29/12/2026.

---

## L'état réel (lu dans le code le 29/12/2026, rien d'exécuté)

- **Un membre du cabinet qui a un dossier dans sa portée peut presque tout y écrire** : valider la balance, saisir le fiscal, reprendre les
  à-nouveaux. balance-service vérifie le rôle (`TENANT_ADMIN` ou `TENANT_USER`), l'accès au module et la portée, jamais un droit.
- Pas de fuite entre cabinets ni entre portefeuilles : un `TENANT_USER` ne trouve que les dossiers dont il est responsable ou contributeur.
- **Quelques gestes de révision sont déjà réservés**, mais au rôle `TENANT_ADMIN` : terminer le dossier, nommer un responsable, fixer les
  seuils, générer et ranger la lettre. Un cabinet ne peut donc pas les confier à un chef de mission.
- Le préparateur d'une feuille ne peut pas la revoir (`REVUE_PAR_LE_PREPARATEUR`). Cette règle existe et ne change pas ici.
- Le manifeste `balance` déclare dix droits et `conseil` trois. `auth-service` (`dev` 30d0308) n'en connaît aucun.
- `bilan-service` (`resultat-fiscal` et `liquidation`, au figement) et `fiscal-service` (`tva`, `acomptes`, `tpu`, `resultat-fiscal`,
  balances) lisent balance **avec le jeton de la personne**.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | `auth-service` sert les seize codes ci-dessous **hors du jeton** (`droitsHorsJeton` de `GET /moi/droits`), avec un libellé, et les attribue par défaut selon le tableau. Les seize arrivent dans la même version |
| AC-2 | Un cabinet peut donner ou retirer chacun de ces droits à un rôle, sans déploiement, comme les autres droits |
| AC-3 | Chaque route d'écriture de balance-service exige le droit de la table « Route et droit ». Sans lui : 403 `DROIT_INSUFFISANT` avec `details.droit`, et rien n'est écrit |
| AC-4 | **Une route d'écriture sans droit déclaré est fermée**, et un essai qui parcourt toutes les routes échoue si l'une d'elles n'en déclare pas. Un oubli ne peut pas ouvrir un geste |
| AC-5 | Les lectures de balance, exports compris, passent sans droit, avec le rôle, le module et la portée du dossier, comme en comptabilité. Bilan et fiscal lisent comme avant |
| AC-6 | Les lectures du conseil exigent `conseil:scenario:consulter` ou `conseil:justification:consulter` : le module se vend à part |
| AC-7 | Les gestes de révision réservés à `TENANT_ADMIN` passent sous `balance:revision:revoir`. L'associé les garde par défaut |
| AC-8 | Droits illisibles (auth muet, délai dépassé, réponse hors contrat) : 503 `DROITS_INDISPONIBLES`, rien n'est écrit. Une panne ne vaut jamais « tous les droits », ni « aucun droit » |
| AC-9 | Les droits se lisent par `GET /moi/droits`, jamais dans `perms[]` du jeton (ADR « droits hors du jeton »). Un changement de droit vaut dès le jeton suivant, comme en comptabilité |
| AC-10 | Les écrans grisent un geste que la personne ne peut pas faire et disent à qui le demander. Ils ne masquent rien tant qu'auth ne sert pas ces codes |
| AC-11 | Les routes d'instance et de plateforme, les jetons de service et les consommateurs d'événements ne changent pas |

## Les seize droits et leurs rôles par défaut

| Droit | Associé | Collaborateur | DAF | Comptable du distributeur |
|---|:--:|:--:|:--:|:--:|
| `balance:balance:consulter` | oui | oui | oui | oui |
| `balance:balance:importer` | oui | oui | oui | oui |
| `balance:balance:valider` | oui | non | oui | non |
| `balance:cahier:saisir` | oui | oui | oui | oui |
| `balance:rattachement:arbitrer` | oui | oui | oui | oui |
| `balance:rapprochement:realiser` | oui | oui | oui | oui |
| `balance:fiscal:calculer` | oui | oui | oui | oui |
| `balance:inventaire:realiser` | oui | oui | oui | oui |
| `balance:a-nouveaux:reprendre` | oui | non | oui | non |
| `balance:profil:administrer` | oui | non | oui | non |
| `balance:immobilisation:gerer` (neuf) | oui | oui | oui | oui |
| `balance:revision:preparer` (neuf) | oui | oui | oui | oui |
| `balance:revision:revoir` (neuf) | oui | non | oui | non |
| `conseil:scenario:consulter` | oui | oui | oui | non |
| `conseil:scenario:simuler` | oui | oui | oui | non |
| `conseil:justification:consulter` | oui | oui | oui | non |

- **Pourquoi le collaborateur a le fiscal :** il prépare déjà les déclarations et valide les écritures. L'associé garde ce qui engage : la
  balance validée part au bilan, les à-nouveaux portent l'affectation du résultat, le profil fixe le système comptable et le régime.
- `DIST_DG` et `DIST_CONTROLE_GESTION` : `balance:balance:consulter` seul. Les autres rôles du distributeur, `DIST_ADMIN` compris, l'archiviste
  et les rôles du client : aucun. Côté distributeur, ces lignes vont dans `AJOUTS_A_L_ANNEXE_B`.
- **Microfinance et assurance**, sans table d'accès : `TENANT_ADMIN` reçoit le jeu de l'associé, `TENANT_USER` celui du collaborateur, pour
  ces seize codes seulement, jusqu'à leur propre table.

## Route et droit (chemins sous `/api/v1/dossiers/{dossierId}`)

| Droit | Routes d'écriture |
|---|---|
| `balance:balance:importer` | `POST balances` ; `POST balance/import`, `balance/import/sage` ; `POST`, `PATCH`, `DELETE imports/profils` ; `POST balance/depuis-cahiers` |
| `balance:balance:valider` | `POST balances/{id}/valider`, `balances/{id}/rejeter` |
| `balance:cahier:saisir` | toutes les écritures de `cahiers/recettes`, `cahiers/depenses`, `cahiers/categories` ; `DELETE cahiers/memoire-des-choix/{id}`, et la même route au niveau du cabinet ; `POST pieces/ocr`, `pieces/ocr/{lotId}/appliquer` |
| `balance:rattachement:arbitrer` | `PUT` et `DELETE rattachement/surcharges` ; `PUT balance/comptes-ventilation` |
| `balance:rapprochement:realiser` | `POST rapprochement/lancer`, `apparier`, `ecarts/qualifier`, `appariements/{id}/confirmer` ; `DELETE appariements/{id}` ; écritures de `tresorerie/comptes` et de `releves` |
| `balance:fiscal:calculer` | toutes les écritures de `fiscal/*`, sauf `scenarios` (retraitements, déficits, acomptes, crédits, taxes, TVA, TPU, actes, provisions) |
| `balance:inventaire:realiser` | `POST inventaire/appliquer` ; `POST devises/creances-dettes` ; `DELETE devises/creances-dettes/{id}` ; `POST immobilisations/dotations/publier`, `immobilisations/{id}/reevaluation` |
| `balance:a-nouveaux:reprendre` | `POST exercices/{exercice}/ouvrir` ; `POST balance/a-nouveaux`, `balance/affectation-resultat` |
| `balance:profil:administrer` | `POST` et `PATCH profil-societe` ; `POST profil-societe/ocr`, `ocr/{id}/appliquer`, et les mêmes routes au niveau du cabinet |
| `balance:immobilisation:gerer` | `POST immobilisations`, `{id}/mise-en-service`, `{id}/cession`, `{id}/mise-au-rebut`, `{id}/annulation` |
| `balance:revision:preparer` | `PUT feuilles/{cycle}/elements`, `POST feuilles/{cycle}/preparer` ; `POST rapprochement/etat/ranger` ; `PUT revue-analytique/explications/{compte}`, `POST revue-analytique/terminer` ; `PUT controle-interne/{code}` ; `POST` et `PUT observations`, `POST observations/anomalies` ; `PUT programme/{code}` |
| `balance:revision:revoir` | `POST feuilles/{cycle}/revoir`, `feuilles/{cycle}/renvoyer` ; `PUT` et `DELETE revue-analytique/seuils`, `PUT` des seuils du cabinet ; `PUT programme/{code}/responsable`, `POST programme/terminer` ; `POST lettre`, `lettre/{version}/ranger` |
| `conseil:scenario:simuler` | `POST`, `PATCH`, `DELETE fiscal/scenarios`, `POST fiscal/scenarios/{id}/simuler` |
| `conseil:scenario:consulter` | `GET fiscal/scenarios`, `fiscal/scenarios/{id}` |
| `conseil:justification:consulter` | `GET fiscal/scenarios/{id}/comparatif`, `fiscal/dossier-justification` (JSON et PDF) |

**Quatre `POST` n'écrivent rien** et portent déjà `@LectureSeule()`. Trois restent libres comme les lectures : `imports/analyser`,
`balances/suggest-comptes`, `devises/reevaluation`. Le quatrième, simuler un scénario, exige `conseil:scenario:simuler` même sans écriture.

**Les aperçus calculés se lisent sans droit** (tranché le 30/12/2026 : choix du produit par délégation de l'utilisateur, forme par C). Cinq routes
servent l'aperçu et l'écriture, et seul `dryRun` les distingue (aperçu par défaut). L'aperçu part de ce qui est déjà enregistré et n'écrit
rien : il suit l'AC-5. L'écriture garde le droit de la table.

| Route | Où se lit `dryRun` | Droit de l'écriture |
|---|---|---|
| `POST inventaire/appliquer` | requête | `balance:inventaire:realiser` |
| `POST immobilisations/dotations/publier` | requête | `balance:inventaire:realiser` |
| `POST fiscal/provisions/appliquer` | requête | `balance:fiscal:calculer` |
| `POST balance/depuis-cahiers` | requête | `balance:balance:importer` |
| `POST balance/a-nouveaux` | corps | `balance:a-nouveaux:reprendre` |

- **La garde juge, sans route neuve.** Le décorateur de la route dit où lire `dryRun`. La garde passe avant la validation : elle lit la valeur
  telle que reçue.
- **Est un aperçu :** `dryRun` absent, ou exactement `true` (le texte `true` dans la requête, le booléen dans le corps). **Tout le reste compte
  comme une écriture** : `false`, vide, `null`, `0`, `TRUE`, une valeur répétée, le texte `"true"` dans le corps. Sans le droit : 403.
- **Les imports de fichier gardent leur droit, même en aperçu** : `balance/import`, `balance/import/sage`, `tresorerie/{compteId}/releves`.
  Leur aperçu ne sert qu'à celui qui va importer.
- Seul le droit change. La portée du dossier, l'accès au module et un abonnement en lecture seule jugent ces routes comme avant.

## Plan

1. **Manifestes (C)** : `balance` déclare les trois droits neufs, édition mineure ; `conseil` ne change pas.
2. **auth-service (B)** : codes, libellés, tables d'accès, repli de la microfinance et de l'assurance ; essai qui compare aux manifestes.
3. **Écrans (A)** : lecture de `GET /moi/droits`, gestes grisés, FE-052 compris.
4. **balance-service (C)** : module `droits` repris de la comptabilité (source HTTP, cache par `dv`, garde globale), un décorateur par route,
   essai de parcours des routes, puis contrats OpenAPI.
5. **Recettes** : les comptes d'essai qui valident une balance ou reprennent des à-nouveaux avec un rôle de collaborateur changent de compte.

## Essais

- Chaque droit : une personne qui l'a passe, une personne qui a **tous les autres** est refusée, et la base n'a pas bougé.
- Chacune des cinq routes à aperçu : sans le droit, l'aperçu répond et la base n'a pas bougé ; `dryRun=false` et chaque valeur illisible
  donnent 403. Une route qui dispense l'aperçu hors de cette liste fait échouer le parcours.
- Le parcours des routes échoue si l'on retire un décorateur, et si l'on ajoute une route d'écriture sans droit.
- Auth muet, lent, en erreur ou hors contrat : 503, rien d'écrit. Appartenance inactive : 403.
- Figement d'une liasse et calcul d'une déclaration par un collaborateur sans droit `balance:*` : lisent balance comme avant.
- Réel, avec Docker : un droit retiré par l'associé ferme le geste au jeton suivant du collaborateur, un droit rendu le rouvre.

## Choix faits (arbitrage du 29/12/2026, modifiables par chaque cabinet)

- Écarté : un collaborateur limité à consulter, importer, saisir et rapprocher, comme le proposait l'en-tête du manifeste. Le travail courant
  serait bloqué.
- Écarté : un droit par geste sur les immobilisations, et la révision rangée sous `balance:balance:valider`.
- « Terminer la revue analytique » et « ranger l'état de rapprochement » restent au collaborateur, qui les fait déjà aujourd'hui.

- **31/12/2026, C** : les deux routes du gel des cahiers (STORY-1470, écrites après cette fiche) exigent `balance:cahier:saisir`, que les
  quatre rôles ont. « Oublier une mémoire du cabinet » garde son rôle `TENANT_ADMIN`, en plus du droit.
- **31/12/2026, C** : trois calculs qui n'écrivent rien restent libres : analyser un fichier d'import, suggérer un compte, réévaluer les
  devises. Simuler un scénario n'écrit rien non plus, mais garde son droit.

## À demander à l'expert-comptable, sans bloquer

1. Dans un petit cabinet, le collaborateur valide-t-il la balance, ou toujours le signataire ?
2. Les à-nouveaux et l'affectation du résultat : geste de l'associé, ou préparé par le collaborateur puis relu ?
3. Qui saisit le profil de la société à l'entrée du dossier ?
4. Qui revoit une feuille préparée par l'associé lui-même ? Avec ces rôles par défaut, seul un autre associé le peut. Dans un cabinet d'une
   seule personne, personne ne le peut, et c'est déjà le cas aujourd'hui.
5. Céder, mettre au rebut ou réévaluer une immobilisation : faut-il l'accord de l'associé ?
6. Le collaborateur peut-il lire et simuler les scénarios fiscaux ?

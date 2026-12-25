# STORY-1367 : les états trimestriels T1 et T2

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le 2026-12-25 : assurance PR **#33** (`MNV-1367`, tête `bffad3e`, base `MNV-1380`), non fusionnée.

**Complexité :** moyenne (historique des statuts à reconstruire depuis les faits ; premiers droits fins du service)

**Épic :** EPIC-216 — **Dépôt :** `prospera-assurance-service` (module `assurance`).
**Lot :** poste 2, lot 10. **Dépend de :** 991 (`sinistres.dossier.changed@1`), 1337 (consommation du fait), 1339 (état daté et export), 1362 (patron des droits). Empilée sur 1380 (`MNV-1380`).
**Ancrage :** FR-266 (amendement du 25/12, §4), FR-189, FR-192 ; CIMA art. 422-2, 425-2 ; règlement 010/2024 ; FR-269 (marquage « carte brune », sans story) ; AD-2, AD-3, AD-11, AD-16, AD-26.
**Hors story :** `paiement` (aucun fait consommé), le marquage carte brune (FR-269), la compagnie adverse d'un recours, la remise électronique à la CRCA, tout écran, tout fichier Docker.

---

## Pourquoi

La compagnie remet chaque trimestre les états T1 (sinistres ouverts, clos, prestations payées) et T2 (recours entre compagnies, carte brune, stock et flux), dans le mois qui suit. Prospera produit les **données de base** de ce qu'il suit, sans jamais inventer un zéro.

## Les faits qui disent « ouvert » et « clos » (vérifié sur `sinistres`, `MNV-1366`)

`sinistres.dossier.ouvert@1`, `.cloture@1` et `.rouvert@1` sont déclarés au manifeste mais **jamais émis** (absents de `SinistresTopic`). Seul `sinistres.dossier.changed@1` l'est : état absolu (`statut`, `volet`, `branche?`, `survenuLe`, `modifieLe`, `versionEtat`). `assurance` n'en gardait que le dernier état (1337) : il faut l'historique. **Aucun fait neuf.**

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | `assurance` garde l'historique des statuts de chaque dossier (groupe neuf `assurance.etats-dossier`, depuis le début) ; un fait rejoué ou en désordre ne compte pas deux fois ; un message illisible est écarté | tests, mutations |
| AC-2 | Période : un trimestre civil `AAAA-T1` à `AAAA-T4` (UTC) ; mal formé : `TRIMESTRE_INVALIDE` ; pas commencé : `TRIMESTRE_A_VENIR` ; en cours : état marqué `provisoire` | tests, mutations |
| AC-3 | T1 : par branche et volet, en nombre : stock au début, ouverts, rouverts, clos (`CLOTURE`, `REJETE`, `SANS_SUITE`), stock à la fin ; stock fin = stock début + ouverts + rouverts − clos ; le volet `RECOURS` n'est pas un sinistre et n'y est pas | tests, e2e, mutations |
| AC-4 | T1 : les prestations payées sont `NON_DISPONIBLE` avec leur raison, jamais 0 | tests, mutations |
| AC-5 | T2 : les recours entre compagnies (par compagnie, montants) et la carte brune sont `NON_DISPONIBLE`, chacun avec sa raison ; les dossiers de volet `RECOURS` suivis par Prospera sont donnés à part, en stock et flux, sans être présentés comme des recours entre compagnies | tests, e2e, mutations |
| AC-6 | Aucun fait de dossier reçu à la fin du trimestre : les comptes sont `NON_DISPONIBLE` (jamais 0) ; historique commencé en cours de trimestre : `couverture.partielle` avec sa date ; dossier vu pour la première fois à une version > 1 : compté et signalé (`datesDOuvertureIncertaines`) | tests, mutations |
| AC-7 | Chaque état porte l'échéance (dernier jour du mois qui suit le trimestre), son statut (`A_VENIR`, `EN_COURS`, `DEPASSEE`) et les jours restants | tests, mutations |
| AC-8 | Chaque production (lecture ou export) est datée, garde son auteur (identifiant, rôle exercé) et l'empreinte des données, en ajout seul ; la liste des productions se lit | tests, e2e, mutations |
| AC-9 | Droits par `peut()`, sans nom de rôle dans le code : `assurance:etats:consulter` et `assurance:etats:exporter` ; refus `DROIT_INSUFFISANT_ETATS` ; `GET /moi/droits` muet : refus (échec fermé) | tests, e2e, mutations |
| AC-10 | Export CSV (UTF-8 avec BOM, `;`), aucune cellule interprétée comme formule, auteur, date, échéance et raisons en tête | tests, e2e |

## Décisions retenues par défaut (contestables)

- **D-1367-1** : « ouvert » = entrée du dossier dans Prospera (première version connue), comme l'inscription au registre « dès la connaissance du sinistre » (FR-265) ; pas le statut `OUVERT`.
- **D-1367-2** : « clos » = passage à un statut terminal de la table (`CLOTURE`, `REJETE`, `SANS_SUITE`), ventilé par statut ; `LITIGE` et `FRAUDE_SUSPECTEE` restent en stock. Un retour à un statut non terminal est une réouverture.
- **D-1367-3** : la date d'un passage est `modifieLe` de la version qui le porte ; les trimestres sont lus en UTC (fuseau de Lomé).
- **D-1367-4** : historique dans `assurance_etats_dossiers` (un document par dossier, versions en tableau) ; consommateur dans un groupe neuf, pour relire les faits déjà passés.
- **D-1367-5** : aucun état figé : il se recalcule des faits ; chaque production garde l'empreinte SHA-256 des données, qui dit si elles ont changé depuis.
- **D-1367-6** : premiers droits fins d'`assurance` : le socle de droits de `sinistres` (1362) est repris, posé sur le seul contrôleur des états (les routes existantes ne changent pas).
- **D-1367-7** : profils par défaut : `DG`, `DT`, `RESP`, `AUD` consultent et exportent ; `CPT` consulte.
- **D-1367-8** : l'auteur porte son identifiant et son rôle ; `nom: null` (le jeton n'en porte pas ; demande à `auth-service` de 1385).
- **D-1367-9** : une lecture est journalisée comme un export (règlement 010/2024).

## Questions au PO (défaut appliqué)

- **Q-PO-1367-1 — Un sinistre « ouvert » au sens du T1 est-il le dossier inscrit ou le dossier passé au statut `OUVERT` ?** Défaut : inscrit.
- **Q-PO-1367-2 — Un refus et un classement sans suite comptent-ils comme « clos » ?** Défaut : oui, ventilés.
- **Q-PO-1367-3 — Un dossier de volet `RECOURS` est-il un recours entre compagnies ?** Défaut : non affirmé ; donné à part.
- **Q-PO-1367-4 — Le comptable exporte-t-il les états ?** Défaut : non, il les consulte.

## Contrat

| Route (`/api/v1`) | Droit | Effet |
|---|---|---|
| `GET /assurance/etats/t1?trimestre=2026-T4` | `consulter` | état T1 |
| `GET /assurance/etats/t1/export?trimestre=` | `exporter` | CSV |
| `GET /assurance/etats/t2?trimestre=` | `consulter` | état T2 |
| `GET /assurance/etats/t2/export?trimestre=` | `exporter` | CSV |
| `GET /assurance/etats/productions?trimestre=` | `consulter` | les productions (500 au plus) |

Refus : `TRIMESTRE_INVALIDE`, `TRIMESTRE_A_VENIR` (400), `DROIT_INSUFFISANT_ETATS` (403), plus ceux de la garde.
Collections : `assurance_etats_dossiers` (unique `{organisationId, dossierId}` ; `{organisationId, premiereLe}`), `assurance_etats_productions` (`{organisationId, trimestre, produitLe}`).
Réglages neufs : `AUTH_SERVICE_URL` (sans lui, les états sont refusés), `DROITS_DELAI_MS`.

---

## Livraison (poste 2)

**Base :** `origin/MNV-1380` (tête de la pile assurance). Référence avant le code : 138 suites, 2 638 tests (module Kafka natif doublé hors dépôt).

**Prouvé (sans Docker) :** `tsc` 0, lint 0, `nest build` ; unitaires 139 suites, 2 696 tests ; e2e 18 suites, 432 tests (dont `assurance-etats-trimestriels`, OpenAPI des cinq routes comprise) ; 35 mutations sur 35 rouges ; `DepotEtatsMongo` sur un mongod 7.0.14 local en jeu de répliques (rejeu, premières versions concurrentes, borne stricte, journal cloisonné : 7/7, essai jetable hors dépôt) ; démarrage réel de `dist/main.js` (cinq routes montées, 401 sans jeton) ; mongod arrêté.

**Écarts**

- T1 et T2 comptent des dossiers, en nombre : aucun montant n'y figure.
- Les dossiers de recours sont donnés en stock et flux à part ; ils ne valent pas « recours entre compagnies » (Q-PO-1367-3).
- L'auteur porte `nom: null` (D-1367-8).
- Les invariants du service sont complétés (10 consommateurs, dix-sept contrôleurs, exception de portée dossier `assurance/etats`).

**Reste au poste 1 :** rebase de la pile 1337 → 1340 → 1380 → 1367 ; `AUTH_SERVICE_URL` (et `DROITS_DELAI_MS`) dans `docker-compose.yml` ; droits `assurance:etats:*` dans `auth-service`, et `GET /moi/droits` joué avec un jeton d'audience `assurance-service` ; `docker compose up` ; suites Kafka sans doublure ; relecture depuis le début par le groupe neuf sur une base existante ; e2e sur la pile ; mesure à volume (les dossiers sont parcourus un à un à chaque production).

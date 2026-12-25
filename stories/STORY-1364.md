# STORY-1364 : les délais CIMA 004/2021 en nouvelle version datée

Status: code (poste 2, 2026-12-25). Fiche et contrat écrits avant le premier commit de code ; PR non fusionnée.

**Complexité :** forte (le choix de version change, des dossiers ouverts sont recalculés)

**Épic :** EPIC-205 (sinistres). **Dépôt :** `prospera-sinistres-service`. Aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 10 du poste 2. `MNV-1364` sur `MNV-1363`, PR non fusionnée. **Suite :** 1349.
**Ancrage :** FR-14, FR-85, FR-141 ; AD-12, AD-18, AD-27 ; amendement `prd-assurance-2026-11-13/amendement-2026-12-25-recherche-cima.md` §1 ; J-47.

---

## Pourquoi

Le serveur juge avec une édition du Code antérieure au règlement 004/CIMA/PCMA/PCE/2021 : un dossier est dit « dans les temps » alors qu'il est en retard de plusieurs mois, pénalité comprise.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Référentiel des échéances `2026.2` (tableau ci-dessous) et paramètres des délais légaux `2026.2` ; `2026.1` inchangés d'un octet | empreintes |
| AC-2 | Un sinistre survenu **avant** la date d'effet garde les anciens délais ; **ce jour-là ou après**, il reçoit les nouveaux | un test par ligne, au jour près |
| AC-3 | La date d'effet est un **réglage** : la changer déplace la frontière, sans code | tests |
| AC-4 | Décès : l'offre est due au plus proche de « 6 mois après le décès » et « 1 mois après toutes les pièces » ; une seule pénalité | tests pièces tôt et tard |
| AC-5 | La pénalité estimée court à partir du nouveau terme | tests |
| AC-6 | Les dossiers **ouverts** jugés avec l'autre version sont recalculés au démarrage, tracés (auteur « système »), anciennes échéances gardées ; rejouer ne change rien | tests |
| AC-7 | Une échéance de 15 jours ou d'un mois porte son propre seuil d'alerte | tests |
| AC-8 | `machine/table.ts` et les tables versionnées inchangées | diff |

## Contrat

**Aucune route neuve, aucun fait Kafka neuf, aucune collection.**

**Référentiel `2026.2`** (date d'effet : réglage, défaut `2023-08-01`, **à confirmer par un juriste**) :

| Code | `2026.1` | `2026.2` | Alerte propre |
|---|---|---|---|
| `OFFRE_INDEMNITE` | 12 mois | 6 mois | — (45 j) |
| `OFFRE_DECES` | 8 mois | 6 mois | — (45 j) |
| `OFFRE_DECES_PIECES` (neuve, seulement s'il y a décès) | — | 1 mois après toutes les pièces | 10 j |
| `OFFRE_PROVISIONNELLE` | 6 mois | 6 mois | — |
| `OFFRE_DEFINITIVE_CONSOLIDATION` | 6 mois | 2 mois | — |
| `REPONSE_DEMANDE_MOTIVEE` | 30 jours | 15 jours | 5 j |
| `DENONCIATION_TRANSACTION` | 15 jours | 15 jours | 5 j |
| `PAIEMENT_SOMMES_CONVENUES` (art. 236) | 1 mois | 15 jours | 5 j |
| `PROCES_VERBAL_ACCIDENT` | 3 mois | 2 mois | — |

**Réglage** : variable d'environnement `SINISTRES_DATE_EFFET_CIMA_2021` (`AAAA-MM-JJ`), absente : la date écrite dans la version (`2023-08-01`). Prise au démarrage.

**Dossier** : champ `recalculs[]` en ajout seul `{ le, par: 'systeme', de, vers, dateEffet, anciennes: échéances }` ; ligne d'audit `COMMANDE` / `RECALCULER_ECHEANCES`, acteur `systeme`, rôle `SYSTEME` ; `dossier.changed@1` republié (`versionEcheances` = version neuve, champ déjà au contrat).

**Chronomètre légal** : une ligne de plus, `OFFRE_DECES_PIECES` ; `versionReferentiel` et `versionParametres` valent `2026.1` ou `2026.2`.

## Décisions retenues par défaut (contestables)

- **D-1364-1** — Choix de version : parmi les versions dont la date d'effet est atteinte, la **dernière publiée** ; sinon la **première publiée**. Le tri par date d'effet est retiré : `2026.1` est datée du 01/01/2026 (date du logiciel, pas du droit), elle aurait repris les accidents de 2026.
- **D-1364-2** — Le mois « après toutes les pièces » part du dernier des trois : dossier complet, décès, dernière pièce demandée reçue. Une pièce demandée et non reçue : il n'a pas commencé.
- **D-1364-3** — Des deux lignes du décès, la plus proche est due, l'autre est « remplacée » : la pénalité n'est comptée qu'une fois.
- **D-1364-4** — Recalcul : au démarrage du service, dossiers non terminaux (ni `CLOTURE`, ni `REJETE`, ni `SANS_SUITE`) ; les termes des échéances déjà arrêtées sont recalculés aussi (le droit suit la date de l'accident) ; les dates de départ, d'arrêt et les suspensions sont gardées. La dernière action d'un agent n'est pas touchée.
- **D-1364-5** — Le recalcul vaut dans les deux sens : reculer la date d'effet ramène les dossiers concernés en `2026.1`, avec la même trace.
- **D-1364-6** — Défaut corrigé au passage : la rectification d'un décès ou d'une consolidation ne déplaçait que le chronomètre ; elle déplace aussi l'échéance rangée et ses jalons.
- **D-1364-7** — Une pièce demandée **après** l'ouverture de la ligne « pièces complètes » ne la fait pas repartir : elle suspend (art. 249 et 250).

## Questions au PO (défaut appliqué)

- **Q-PO-1364-1** : date d'effet exacte du règlement 004/2021 (« premier jour du mois suivant la publication ») ? *Défaut : 01/08/2023 (presse), à confirmer par un juriste (J-47) ; modifiable sans code.*
- **Q-PO-1364-2** : les dossiers déjà clos survenus après la date d'effet doivent-ils être rejugés ? *Défaut : non.*

## Demandes aux autres groupes

Aucune. Le délai de paiement est une échéance du module `sinistres` : rien chez `paiement`.

## Hors story

L'arrêt du suivi du procès-verbal (STORY-1368) ; la prescription à 5 ou 10 ans (art. 256, J-48, non calculée aujourd'hui) ; le paiement ; l'écran.

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). PR non fusionnée : `prospera-sinistres-service` #54 (`MNV-1364`, tête `52ed158`, base `MNV-1363`).

**Délais livrés** (date d'effet 01/08/2023, réglable, à confirmer par un juriste) : le tableau du contrat, plus les paramètres des délais légaux `2026.2` (la ligne « pièces complètes » entre dans la pénalité).

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite ; doublure Kafka hors dépôt), après le dernier commit, `--maxWorkers=2` :

- 128 suites sur 129, 2 771 tests verts, 1 sauté ; e2e 65/65 ; lint, types et build verts ;
- chaque ligne du tableau la veille et le jour de la date d'effet ; la date réglée autrement déplace la frontière ; recalcul rejoué sans effet, aller-retour sur MongoDB réel ;
- mutations sur les règles neuves : 28 sur 28 rouges (quatre survivantes à la première passe ont reçu leur test).

**Attentes de tests changées, voulues** : les suites de 989 attendent les termes de `2026.2` ; les critères de 1294 se jouent explicitement sur `2026.1`.

**Reste au poste 1** : rebase de la pile, `docker compose up`, suites Kafka et de câblage sans doublure, recalcul au démarrage sur une base existante et reprise des jalons sur vrai Redis (un jalon déjà constaté n'est pas reposé).

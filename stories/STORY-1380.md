# STORY-1380 : la provision à zéro quand la fraude est confirmée

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le 2026-12-25 : assurance PR **#32** (`MNV-1380`, tête `3b33b5c`, base `MNV-1340`), contrat plateforme PR **#85**, non fusionnées.

**Complexité :** moyenne à forte (première écriture de provision par le système ; idempotence et ordre d'arrivée entre deux topics ; cession et coassurance recalculées ; exception du corporel)

**Épic :** EPIC-215 — **Dépôt :** `prospera-assurance-service` (module `assurance`).
**Lot :** poste 2, demande de STORY-1350. **Dépend de :** 994 (mouvements), 1337, 1338 (cession, coassurance), 1339 (PSAP), 1340 (export), 1350 (le fait).
**Ancrage :** FR-133, FR-121 (art. 237), AD-11, AD-16.
**Contrats :** `sinistres.fraude.confirmee@1` (plateforme PR #84) ; `assurance.provision.changed@1` amendé (motif `FRAUDE_CONFIRMEE`, origine `SYSTEME` ; plateforme PR #85).
**Hors story :** `paiement` (aucun fait consommé, aucune ligne modifiée), la notification de la direction (B), l'acte d'arbitrage d'un corporel, tout écran.

---

## Pourquoi

Une fraude confirmée laisse aujourd'hui sa provision dans la PSAP et dans les cessions. Par AD-11, seul `assurance` peut l'écrire.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | `assurance` consomme `sinistres.fraude.confirmee@1` (groupe `assurance.sinistres-fraude`) ; un message illisible est écarté, jamais levé | tests, contrat copié à l'octet |
| AC-2 | Dossier non corporel avec une provision : un mouvement daté ramène la provision à 0, motif `FRAUDE_CONFIRMEE`, origine `SYSTEME`, auteur `systeme:assurance`, rattaché à l'`eventId` du fait ; sans provision, aucun mouvement | tests, mutations |
| AC-3 | **Idempotent** : le fait rejoué ne crée ni second mouvement ni seconde cession | tests, mutations |
| AC-4 | La cession aux réassureurs et la part des coassureurs sont recalculées par le point unique de 1337/1338, dans la même écriture | tests, mutations |
| AC-5 | `CORPOREL` : provision intouchée ; le dossier est signalé « à arbitrer » dans l'état PSAP (liste, colonne de la ligne et du CSV) et dans la réponse de l'export comptable | tests, e2e, mutations |
| AC-6 | La PSAP à une date antérieure à la remise à zéro garde l'ancienne provision et ne porte aucun signal | tests, e2e, mutations |
| AC-7 | L'export comptable propose la reprise de provision et la reprise de cession, libellées | tests |
| AC-8 | **Ordre d'arrivée** : une proposition antérieure à la confirmation qui arrive après le fait est rejetée (`ANTERIEURE_A_LA_FRAUDE`), une décision du `RESP` sur elle aussi (`PROPOSITION_PERIMEE`) ; une proposition postérieure s'écrit | tests, mutations |

## Décisions retenues par défaut (contestables)

- **D-1380-1** : `dateValeur` = `confirmeeLe` ; `effectiveLe` = l'instant d'enregistrement (comme tout mouvement, D-1339-3).
- **D-1380-2** : la confirmation est gardée dans `assurance_provisions_fraudes` (une par dossier), écrite avec le mouvement dans une transaction.
- **D-1380-3** : deux topics, aucun ordre entre eux : la confirmation gardée juge les propositions qui arrivent en retard.
- **D-1380-4** : une proposition postérieure à la confirmation reste (une personne l'a proposée) ; le système ne l'écrase pas, même si le fait arrive après elle.
- **D-1380-5** : la remise à zéro ne compte pas dans le seuil glissant (D-994-3) : le cumul repart d'elle.
- **D-1380-6** : le signal d'un corporel reste tant que sa provision à la date lue n'est pas nulle.
- **D-1380-7** : le signal est dans la réponse JSON de l'export, pas dans son CSV d'écritures (un fichier importé en comptabilité).

## Questions au PO (défaut appliqué)

- **Q-PO-1380-1 — Un corporel peut-il être remis à zéro, et par quel geste ?** Défaut : jamais par le système ; la direction le fait par une révision ordinaire proposée dans `sinistres`.
- **Q-PO-1380-2 — Une proposition de provision postérieure à la confirmation ?** Défaut : écrite (défaut de la demande de 1350).
- **Q-PO-1380-3 — Le volet `RECOURS` est-il remis à zéro ?** Défaut : oui (tout ce qui n'est pas `CORPOREL`).

---

## Livraison (poste 2)

**Préalable :** sur `origin/MNV-1340`, module Kafka natif doublé hors dépôt : 137 suites, 134 vertes, 2 544 tests verts, 55 rouges (fins de ligne CRLF du poste Windows). Corrigé à la source par `.gitattributes` (LF) : 137/137, 2 599 verts ; le même fichier ramène le lint de 66 111 erreurs à une, une assertion inutile de `traite.ts` (STORY-1337), retirée.

**Prouvé (sans Docker) :** `tsc` 0, lint 0, `nest build` ; unitaires 138 suites, 2 638 tests ; e2e 17 suites, 414 tests (dont `assurance-fraude`) ; 34 mutations sur 34 rouges sur le comportement ; le dépôt Mongo sur un mongod 7.0.14 local en jeu de répliques (transaction confirmation + mouvement + fait, séquence prise, lecture à date, deux écritures simultanées : 4/4, essai jetable hors dépôt), arrêté ensuite. Plateforme : 1 029 tests, typecheck 0.

**Écarts**

- Le contrat `assurance.provision.changed@1` avait des listes fermées : motif `FRAUDE_CONFIRMEE` et origine `SYSTEME` ajoutés (plateforme #85). Le lecteur de `sinistres` écarte aujourd'hui ces valeurs : demande au journal, à livrer **avant** le déploiement.
- Le signal d'un corporel est dans la réponse JSON de l'export, pas dans son CSV d'écritures (D-1380-7).
- Sans provision, la confirmation est gardée : une ouverture antérieure qui arrive ensuite est rejetée (`ANTERIEURE_A_LA_FRAUDE`).
- La direction n'est pas notifiée : elle lit le signal dans l'état PSAP et l'export (notification : demande à B).

**Reste au poste 1 :** plateforme #84 puis #85 et recaler `ORIGINE-DES-SCHEMAS.json` sur `dev` ; `npm run schemas:enregistrer` ; `docker compose up` ; suites Kafka sans doublure ; rejeu d'une base existante (le groupe neuf lit depuis le début) ; rebase de la pile 1337 → 1340 → 1380 (et 1367, même base, si elle arrive avant).

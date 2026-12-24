# STORY-1340 : l'export pour la comptabilité des provisions et des cessions

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code** ; code rendu le 2026-12-24 : assurance PR **#31** (`MNV-1340`, tête `95039e4`, base `MNV-1339`), non fusionnée, à intégrer par le poste 1 après #28, #29 et #30.

**Complexité :** forte (des mouvements proposés depuis les mouvements de provision et de cession ; une idempotence par clé d'origine tenue par un index unique ; débits = crédits ; une table de comptes de la compagnie)

**Épic :** EPIC-215 — **Dépôt :** `prospera-assurance-service` (module `assurance`, dossier `export-comptable/` ; la comptabilité CIMA éteinte n'est jamais importée, AD-3).
**Lot :** poste 2, lot 7 groupe 1 suite, n° 4 de 4. **Dépend de :** 994 (mouvements de provision), 1337 (cessions), 1338 (cession après coassurance), 1339 (format CSV).
**Ancrage :** FR-193 (part d'`assurance` : provisions et cessions), AD-11, AD-3, AD-12, AD-18, annexe C flux C-19, annexe D `compta.table_comptes`.
**Hors 1340 :** règlements, honoraires, recours encaissés et leur rapprochement (`paiement`, AD-11) ; l'état de liquidation et l'état mensuel de FR-193 (ils demandent les montants réglés) ; la part des coassureurs ; l'accusé de réception de la comptabilité (C-19) ; tout écran ; toute écriture au grand livre.

---

## Pourquoi

La comptabilité de la compagnie reste hors de Prospera. Elle a besoin que Prospera lui **propose** les mouvements de ce que le circuit a fait sur les provisions et les cessions, sans jamais les passer deux fois.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **Des propositions, jamais une écriture** : l'export lit les mouvements de provision et de cession et n'écrit que ses propres collections ; aucun fait, aucun grand livre | revue, tests |
| AC-2 | **Dotation et reprise** : chaque mouvement de provision de la période donne `après − avant` (avant absent = 0) : positif = `DOTATION_PROVISION`, négatif = `REPRISE_PROVISION`, nul = aucune ligne | tests purs, mutation |
| AC-3 | **Cession** : chaque mouvement de cession donne la **variation** de la part cédée du dossier par rapport à sa cession précédente lisible : positive = `CESSION_DOTATION`, négative = `CESSION_REPRISE`, nulle = aucune ligne. Une provision brute à 0 ramène la part cédée à 0 | tests purs, mutation |
| AC-4 | ⛔ **Jamais cédé à zéro en silence** : « sans traité », contexte attendu ou clé illisible avec une provision non nulle ne reprennent rien ; le dossier est rendu dans `aVerifier` | tests purs, mutation |
| AC-5 | ⛔ **Idempotent par clé d'origine** (`PROVISION:<référence>:<n>`, `CESSION:<référence>:<n>`) : une clé n'est exportée qu'une fois pour toujours (index unique) ; redemander la même période sans rien de neuf rend le dernier export de cette période (`rejoue: true`) ; avec du neuf, un nouvel export ne porte que le neuf ; une course est rejouée | tests de service, e2e, mutation |
| AC-6 | ⛔ **Débits = crédits** : chaque mouvement donne deux lignes de même montant ; un export déséquilibré n'est pas produit (`EXPORT_DESEQUILIBRE`) | tests purs, mutation |
| AC-7 | **Chaque ligne** porte date, journal, compte, libellé, débit, crédit, pièce ; l'export porte un numéro (suite par organisation), une période, un auteur | tests, e2e |
| AC-8 | **Table nature → compte** : une table de démonstration figée et **marquée** (`demonstration: true`, comptes préfixés `DEMO-`) tant que la compagnie n'a pas saisi la sienne ; la sienne est versionnée en ajout seul ; les quatre natures exactement ; un export produit garde les comptes d'alors | tests de service, e2e, mutation |
| AC-9 | **CSV** au format de 1339 (BOM, `;`, formules neutralisées), rejouable à l'identique | tests purs, e2e |
| AC-10 | **Période** `du`/`au` en `AAAA-MM-JJ`, jours UTC entiers, `du` ≤ `au` ≤ aujourd'hui ; au-delà de la borne de mouvements, refus `EXPORT_TROP_LARGE` (jamais un export tronqué) | tests |
| AC-11 | **Rôles** : produire et saisir la table : `CPT` ; lire : `CPT`, `DT`, `DG`, `AUD` ; sinon `DROIT_INSUFFISANT_EXPORT_COMPTABLE` ; gate `ASSURANCE_NOT_ENTITLED` ; rôles lus de `user.roles` | tests de service, e2e |

## Décisions retenues par défaut (contestables)

- **D-1340-1 — La date d'un mouvement est son instant d'enregistrement** (`effectiveLe`, `calculeeLe`), comme à l'état PSAP (D-1339-3) : un mouvement ne peut pas entrer après coup dans une période déjà close.
- **D-1340-2 — La cession s'exporte en variation** : la ligne de cession de 1337 est un niveau (la part cédée de la provision), la comptabilité reçoit ce qui a changé.
- **D-1340-3 — Une cession devenue illisible ne reprend rien** (sauf provision à 0) : elle est listée `aVerifier` ; reprendre serait « céder à zéro ».
- **D-1340-4 — Une clé d'origine sort une seule fois, toutes périodes confondues** : des périodes qui se chevauchent ne doublent rien.
- **D-1340-5 — Rien de neuf** : la même période rend son dernier export ; une période jamais exportée sans mouvement est refusée (`EXPORT_SANS_MOUVEMENT`).
- **D-1340-6 — La table de la compagnie se saisit par `CPT`** (`POST table`), une version entière à la fois ; les comptes de démonstration ne ressemblent volontairement à aucun plan (`DEMO-…`).
- **D-1340-7 — CSV seul**, pas de section comptable propre dans l'annexe C au-delà de C-19 (champs repris : numéro d'export, période, date, journal, compte, libellé, débit, crédit, pièce).
- **D-1340-8 — La pièce** d'une ligne est la pièce du mouvement de provision, à défaut la référence du mouvement (`MVT-…`, `CES-…`).

## Questions au PO (défaut appliqué)

- **Q-PO-1340-1 — La part des coassureurs doit-elle être proposée à la comptabilité ?** Défaut appliqué : non (FR-193 ne nomme que les cessions) ; la provision exportée est brute.
- **Q-PO-1340-2 — Qui produit l'export ?** Défaut appliqué : `CPT` seul.
- **Q-PO-1340-3 — Une cession devenue illisible doit-elle être reprise ?** Défaut appliqué : non, `aVerifier`.

## Contrat

**Routes** (préfixe `/api/v1/assurance/export-comptable`, `@FonctionDuCircuit`, gate `ASSURANCE_NOT_ENTITLED`, aucune `@Roles(TENANT_*)`) : `POST /` `{ du, au }` (`CPT`) → 201 l'export, 200 `rejoue: true` ; `GET /` la liste ; `GET /:numero` ; `GET /:numero/csv` ; `GET table` ; `POST table` (`CPT`) `{ natures:[{ nature, journal, compteDebit, compteCredit }] }`.
**Refus :** `DROIT_INSUFFISANT_EXPORT_COMPTABLE` 403, `EXPORT_PERIODE_INVALIDE` 400, `TABLE_DES_COMPTES_INVALIDE` 400, `EXPORT_INCONNU` 404, `EXPORT_SANS_MOUVEMENT` 409, `EXPORT_TROP_LARGE` 409, `EXPORT_DESEQUILIBRE` 409, `ECRITURE_CONCURRENTE_EXPORT` 409.
**Collections :** `assurance_compta_exports` (unique `(organisationId, numero)`), `assurance_compta_export_lignes` (unique `(organisationId, cleOrigine, sens)`), `assurance_compta_tables` (ajout seul, unique `(organisationId, version)`).
**Aucun fait neuf**, rien de `paiement`.

---

## Livraison (poste 2)

**Préalable (dette de 1339) :** suite complète rejouée sur `origin/MNV-1339` (`2d79ed6`) avant tout code, module Kafka natif doublé hors dépôt : 135 suites, 132 vertes ; 2510 tests verts, 55 rouges, dans les trois seules suites CRLF connues (`provisions.service.spec` pour un test d'empreintes de schémas, `referentiel-assets-coherence`, `bundled-artifact-source`). Rien à corriger de 1339. Sans la doublure, quatre suites d'invariants ne se chargent pas (pas de binaire Kafka win32).

**Prouvé (sans Docker) :** `tsc --noEmit` et `npm run build` verts ; ESLint sur les fichiers touchés (hors `␍`) ; deux suites unitaires neuves dans `export-comptable/` (26 tests) ; e2e neuf `assurance-export-comptable` 11/11 et les sept suites e2e d'assurance 198/198 ; suite complète : 137 suites, 134 vertes, 2544 tests verts, 55 rouges dans les trois mêmes suites CRLF (un premier passage avait rougi `devise-absente` par la devise en dur de mes deux specs : lue des règles depuis). **Dix-sept mutations rougies** : niveau cédé au lieu de la variation, « sans traité » cédé à zéro, brut nul sans reprise, `avant` ignoré, reprise lue comme dotation, dossier illisible non signalé, clés déjà exportées reprises, crédit déséquilibré, contrôle sur le seul total, `DT` produit, période à venir, export tronqué, fin de période à minuit, table de la compagnie ignorée, table identique reversionnée, même compte au débit et au crédit, formule non neutralisée.

**Décisions** : D-1340-1 → 8 (ci-dessus) ; en plus, **D-1340-9** : le fichier CSV n'a aucune ligne de total (il s'importe en comptabilité ; les totaux sont dans la réponse JSON) ; au-delà de 20 000 mouvements de provision ou de cession, la période est refusée ; deux index de lecture ajoutés (`mouvements_par_periode`, `cessions_par_periode`). Q-PO-1340-1 → 3 : défauts appliqués. Aucun fait neuf, aucun schéma copié, aucun manifeste changé, rien de `paiement`.

**Reste au poste 1** : `docker compose up` ; e2e sur vrai MongoDB (transaction export + lignes, index uniques `un_numero_par_export`, `une_fois_par_cle_d_origine`, `une_ligne_par_rang`, `une_version_par_table`, `distinct` des clés exportées, temps d'un export au volume de H-201, moins de 2 minutes) ; rebase de la pile sur #28, #29 et #30. **À la mise en service** : la compagnie saisit son plan (`POST table`). **Demandes** : aucune.

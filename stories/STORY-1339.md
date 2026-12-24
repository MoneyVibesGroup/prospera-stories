# STORY-1339 : l'état des provisions (PSAP) à une date d'arrêté choisie

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code** ; code rendu le 2026-12-24 : assurance PR **#30** (`MNV-1339`, tête `2d79ed6`, base `MNV-1338`), non fusionnée, à intégrer par le poste 1 après #28 et #29.

**Complexité :** forte (un état reconstruit des mouvements de provision et de cession, sans recalcul ; un total qui doit tomber au franc près ; un exercice de survenance jamais pris ailleurs ; une colonne IBNR qui n'est jamais calculée ; un export tableur)

**Épic :** EPIC-215 — **Dépôt :** `prospera-assurance-service` (module `assurance`, dossier `psap/` ; la comptabilité CIMA éteinte n'est jamais importée, AD-3).
**Lot :** poste 2, lot 7 groupe 1 suite, n° 3 de 4 (1337 → 1340). **Dépend de :** 994 (mouvements de provision), 1337 (cessions, contexte du dossier), 1338 (coassurance rangée dans la cession).
**Débloque :** 1340 (l'export comptable lit les mêmes mouvements).
**Ancrage :** FR-189 (sans le triangle, le boni/mali ni la note de synthèse), FR-190, FR-191, AD-11 (reconstruction des mouvements, ajout seul, francs entiers), AD-12, AD-3, AD-16, J-22 (IBNR hors Prospera), §6.8 (exercice de survenance), art. 237 / 334-12 (risque de pénalité).
**Hors 1339 :** triangle de liquidation, taux de liquidation, coût moyen, boni/mali, note de synthèse, revue mensuelle, parapheur (ils demandent les montants payés de `paiement`) ; données CRCA (FR-192) ; l'estimation de l'IBNR (hors Prospera) ; tout écran ; l'export comptable (1340).

---

## Pourquoi

À la clôture d'un exercice, la direction technique doit sortir « ce que la compagnie doit encore » dossier par dossier : brut, part cédée, part des coassureurs, net, classé par exercice de survenance. Le contrôleur (CRCA, commissaire aux comptes) peut demander l'état d'**une date passée** : il doit se reconstruire des mouvements, pas du calcul du jour.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **L'état se reconstruit des mouvements** à la date d'arrêté choisie : la provision d'un dossier est son dernier mouvement de provision enregistré au plus tard à l'arrêté (fin de journée UTC) ; la cession est la dernière ligne de cession calculée au plus tard à l'arrêté. **Aucun recalcul** avec les paramètres, les traités ou la clé du jour | tests purs, de service, mutation |
| AC-2 | ⛔ **Par exercice de survenance** : l'exercice est l'année UTC de la date de survenance du dossier (contexte de `sinistres`), jamais celle de la déclaration, de l'ouverture de la provision ni d'un import ; un dossier dont la survenance est inconnue est rangé à part (`SURVENANCE_INCONNUE`), jamais deviné | tests purs, mutation |
| AC-3 | ⛔ **Par dossier** : référence, exercice, branche, sous-catégorie (le volet du dossier), brut, part cédée, part des coassureurs, net, date du dernier mouvement, motif du dernier mouvement ; les dossiers dont la provision est nulle à l'arrêté sont comptés à part (`soldes`) et ne figurent pas dans les lignes | tests purs, e2e |
| AC-4 | ⛔ **Le total est la somme des dossiers au franc près** : pour chaque exercice et pour l'état, brut, cédé, coassureurs et net sont les sommes des lignes ; l'égalité est un test (propriété), pas une affirmation | test de propriété |
| AC-5 | ⛔ **Aucun zéro silencieux** : un dossier « sans traité », au contexte attendu ou à clé de coassurance illisible n'a **pas** de part cédée ni de net chiffrés (absents, `null` à l'export), son statut est lu ; ces dossiers sont totalisés à part (`brutSansDecomposition`) ; le total cédé ne les compte pas à zéro : `brut = cédé + coassureurs + net` ne vaut que pour les lignes décomposées | tests purs, mutation |
| AC-6 | ⛔ **La cession doit correspondre à la provision** : si le brut de la dernière cession à l'arrêté diffère de la provision du dernier mouvement (cession en retard), la cession est écartée (`CESSION_DECALEE`), jamais mélangée | test pur |
| AC-7 | ⛔ **Colonne IBNR importée ou renseignée, jamais calculée (J-22)** : `DT` ou `CPT` pose une valeur par exercice et date d'arrêté (`POST ibnr`, source `RENSEIGNE` ou `IMPORTE`, pièce de référence obligatoire pour `IMPORTE`) ; ajout seul, version n+1, auteur ; absente ⇒ `null`, jamais 0 ; l'IBNR n'entre dans **aucun** total des dossiers (total séparé) | tests de service, mutation |
| AC-8 | ⛔ **Le corporel VTM non payé à obligation légale active reste non nul** : l'état ne fait que lire les mouvements ; un dossier corporel dont la provision est nulle alors que son statut est « rejeté », « sans suite » ou « clôturé » est signalé (`CORPOREL_A_VERIFIER`, dossiers d'avant le rejet) et compté ; un dossier corporel à provision non nulle après un refus reste dans l'état avec elle | tests purs |
| AC-9 | **Le motif « risque de pénalité 5 % » est visible** : le motif du dernier mouvement est rendu avec son libellé ; un mouvement de motif `RISQUE_PENALITE` est marqué `risquePenalite: true` et libellé « Risque de pénalité 5 % » ; le motif n'existe pas encore dans le fait `sinistres.provision.revisee@1` (demande à `sinistres`) | tests purs |
| AC-10 | **Export tableur** : `GET psap/export?arrete=` rend un CSV (UTF-8 avec BOM, séparateur `;`, nombres entiers, cases absentes vides) — le dépôt ne produit aujourd'hui ni XLSX ni autre tableur ; une cellule qui commence par `=`, `+`, `-`, `@` est neutralisée (injection de formule) | tests purs, e2e |
| AC-11 | **Rôles** : lecture de l'état et de l'IBNR par `DT`, `DG`, `CPT`, `AUD` ; écriture de l'IBNR par `DT`, `CPT` ; `GEST`, `RESP`, `ADMIN` : `DROIT_INSUFFISANT_PSAP` ; gate `ASSURANCE_NOT_ENTITLED` ; rôles lus de `user.roles` | tests de service, e2e |
| AC-12 | **Arrêté** : une date `AAAA-MM-JJ` ; absente ⇒ `ARRETE_INVALIDE` ; une date dans le futur ⇒ `ARRETE_INVALIDE` (aucun état d'avance) | tests |
| AC-13 | **Aucun fait neuf**, aucun fait de `paiement` consommé, aucune donnée personnelle ; l'état est borné (`LIMITE_DES_DOSSIERS`) et dit s'il est tronqué (jamais un total faux sans le dire) | revue, e2e |

## Décisions retenues par défaut (contestables)

- **D-1339-1 — Sous-catégorie = le volet du dossier** (`CORPOREL`, `MATERIEL`, `RISQUES_DIVERS`, `RECOURS`), lu de `sinistres.dossier.changed` (le contexte du dossier le retient désormais), avec la branche à côté. Le fait ne porte pas d'autre sous-catégorie.
- **D-1339-2 — « Date d'arrêté » = la fin de la journée UTC choisie** (Lomé est à l'heure UTC) ; un mouvement de ce jour compte.
- **D-1339-3 — La provision et la cession sont lues à l'**instant d'enregistrement** (`effectiveLe`, `calculeeLe`), pas à la `dateValeur`** : l'état d'une date passée doit rendre ce que la compagnie **savait** alors, sinon un mouvement saisi après coup changerait un état déjà remis.
- **D-1339-4 — Les dossiers à provision nulle ne sont pas listés**, mais comptés (`soldes`) : « chaque dossier ouvert » (FR-189). Les dossiers corporels soldés après rejet sont, eux, signalés (AC-8).
- **D-1339-5 — L'exercice est jugé sur le contexte tenu aujourd'hui** (la date de survenance d'un dossier ne change pas ; une correction de `sinistres` se lit partout, avec la version d'état).
- **D-1339-6 — L'IBNR est une valeur par (arrêté, exercice)**, en francs entiers, saisie ou importée par lot de 200 lignes au plus ; il ne se ventile pas par dossier ; la devise est celle des provisions.
- **D-1339-7 — « Risque de pénalité » : le motif attend `sinistres`.** L'état sait le montrer dès que le motif existe dans le fait ; aucun motif n'est inventé ici et aucune pénalité n'est calculée par `assurance` (art. 233, FR-85 : calcul à `sinistres`).
- **D-1339-8 — Export CSV seul** (aucune bibliothèque de tableur dans le dépôt) ; il s'ouvre dans Excel.

## Questions au PO (défaut appliqué)

- **Q-PO-1339-1 — L'état de la fin d'un exercice doit-il figer ses valeurs ?** Défaut appliqué : non, il se reconstruit toujours des mouvements ; un mouvement tardif enregistré après l'arrêté ne le change pas (D-1339-3). Un état « remis » signé est une story ultérieure.
- **Q-PO-1339-2 — Qui saisit l'IBNR ?** Défaut appliqué : `DT` et `CPT`.
- **Q-PO-1339-3 — Faut-il un XLSX ?** Défaut appliqué : CSV, à remplacer si la compagnie l'exige.

## Contrat

**Routes** (préfixe `/api/v1/assurance/psap`, `@FonctionDuCircuit`, gate `ASSURANCE_NOT_ENTITLED`, aucune `@Roles(TENANT_*)`) : `GET etat?arrete=AAAA-MM-JJ` → l'état JSON ; `GET export?arrete=` → CSV ; `POST ibnr` (`DT`, `CPT`) `{ arrete, lignes:[{ exercice, montant, source, pieceId? }] }` → 201 les versions rangées ; `GET ibnr?arrete=` → les valeurs en vigueur et leurs versions.
**Refus :** `DROIT_INSUFFISANT_PSAP` 403, `ARRETE_INVALIDE` 400, `IBNR_INVALIDE` 400, `ECRITURE_CONCURRENTE_IBNR` 409.
**Collection :** `assurance_psap_ibnr` (ajout seul, unique `(organisationId, arrete, exercice, version)`). `assurance_dossiers_contexte` gagne `volet` et `statut` (optionnels).
**Aucun fait neuf.** **Demandes :** à `sinistres` : motif `RISQUE_PENALITE` dans `sinistres.provision.revisee` (additif) ; à `sinistres` encore : le statut du dossier est déjà porté par `dossier.changed` (lu).

## Reste (hors 1339)

- Triangle, boni/mali, note de synthèse, parapheur (montants payés) ; CRCA ; 1340 (export comptable).

---

## Livraison (poste 2)

**Prouvé (sans Docker) :** `tsc --noEmit` et `npm run build` verts ; ESLint sur les fichiers touchés (hors `␍` des fichiers CRLF) ; deux suites unitaires neuves dans `psap/` (25 tests : exercice de survenance, reconstruction à une date passée malgré un traité et un mouvement postérieurs, propriété « total = somme des dossiers » sur 200 tirages, aucun zéro silencieux, cession décalée écartée, IBNR ajout seul et jamais calculé, rôles, arrêté invalide, export CSV et formules neutralisées) ; e2e neuf `assurance-psap` 11/11 (module Kafka natif doublé par un stub hors dépôt) ; invariants du service mis à jour (15 contrôleurs gardés, portée `assurance/psap`, devise lue des règles). Suite complète rejouée : 2508 verts, 5 suites rouges — les trois d'avant la pile (`provisions.service.spec`, `referentiel-assets-coherence`, `bundled-artifact-source`, fins de ligne CRLF de ce poste) et deux que cette story avait fait naître (invariant de portée de `assurance/psap`, constante de devise dans une spec), corrigées puis rejouées vertes seules. **Quinze mutations rougies** : exercice pris à l'ouverture, cession décalée acceptée, arrêté ignoré (état recalculé du dernier mouvement), coassureurs ignorés, IBNR absent valant 0, dossiers soldés listés, IBNR importé sans pièce, `AUD` renseigne l'IBNR, formule CSV non neutralisée, version d'IBNR écrasée, arrêté à venir accepté, « sans traité » cédé à zéro, risque de pénalité invisible, `GEST` lit l'état, total brut sans les dossiers non décomposés.

**Décisions** : D-1339-1 → 8 (fiche : sous-catégorie = volet ; arrêté = fin de journée UTC ; lecture à l'instant d'enregistrement ; soldés comptés pas listés ; exercice du contexte tenu ; IBNR par exercice ; motif de pénalité attendu de `sinistres` ; CSV seul). Q-PO-1339-1 → 3 : défauts appliqués. En plus : une ligne de cession d'avant la story 1338 (sans champ `coassurance`) vaut « 100 % compagnie » (0 coassureur), jamais un manque. Aucun fait neuf, aucun schéma copié, rien de `paiement`.

**Reste au poste 1** : `docker compose up` ; e2e sur vrai MongoDB (les agrégations `$group`/`$last` de `DepotProvisions.alArrete`, `contextesDe`, l'index unique `une_version_par_ibnr`, les champs `volet` et `statut` du contexte) ; rebase de la pile 1339 → 1340 sur #28 et #29. **Demandes** : à `sinistres`, ajouter le motif `RISQUE_PENALITE` à l'énumération de `sinistres.provision.revisee` (additif) pour que l'état montre le « risque de pénalité 5 % » ; à `paiement`, rien (les montants payés du triangle et du boni/mali restent hors lot).

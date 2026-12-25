# STORY-1366 : le registre des sinistres

Status: in-progress (poste 2) — fiche et contrat écrits le 2026-12-25 **avant le code**.

**Complexité :** moyenne (un numéro neuf au dossier, une lecture et un export)

**Épic :** EPIC-212 / EPIC-216. **Dépôt :** `prospera-sinistres-service`. Aucune modification du paiement, de Docker, d’`assurance`, d’`auth-service` ni de la table des transitions.
**Lot :** poste 2, lot 10, PR empilée sur `MNV-1365`. **Dépend de :** 988 (dossier, série `DEC-`), 1013 (évaluations), 1324 (journal), 1362 (droits), 1381 (historique de la provision), 1365 (tête de pile).
**Ancrage :** FR-265 (amendement du 25/12 §3), précise FR-192 ; art. 415, 416 du Code CIMA ; règlement 010/2024 ; AD-6, AD-17, AD-26.

---

## Pourquoi

La compagnie doit tenir un registre des sinistres : numéro continu, inscription dès la connaissance du sinistre, par exercice de survenance, évaluations successives, paiements, recours et actions en justice. La série `DEC-` ne le fait pas : elle suit l’année de **déclaration** (un accident de décembre déclaré en janvier y change d’exercice).

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Toute déclaration enregistrée reçoit, dans la même transaction, un numéro de registre de son exercice de survenance ; il ne change plus | tests, vrai MongoDB |
| AC-2 | Des déclarations simultanées n’ont ni le même numéro ni de trou ; un abandon ne consomme aucun numéro | tests, vrai MongoDB, mutations |
| AC-3 | Les dossiers d’avant sont inscrits au démarrage et à la lecture, dans l’ordre de leur connaissance, une seule fois | tests |
| AC-4 | Le registre montre toutes les évaluations arrêtées et les mouvements de provision, avec date et auteur ; aucune n’est remplacée | tests |
| AC-5 | Liste annuelle (exercice de survenance) et liste mensuelle (inscriptions du mois) ; numéros manquants signalés | tests |
| AC-6 | L’export tableur dit son auteur, sa date et son périmètre | tests, e2e |
| AC-7 | Payé (principal, frais), recours et actions en justice : « non disponible » avec la raison, jamais 0 | tests, mutations |
| AC-8 | Chaque consultation et chaque export du registre, refus compris, est journalisé | tests, mutations |
| AC-9 | Sans le droit, refus ; la portée réseau s’applique et les lignes hors portée sont comptées | tests, contre-preuve |

## Décisions retenues par défaut (contestables)

- **D-1366-1 : on numérote à la déclaration (`DEC-`), pas à l’ouverture.** L’art. 415 inscrit le sinistre dès sa connaissance ; l’ouverture vient après, et une déclaration refusée ou classée avant ouverture manquerait au registre.
- **D-1366-2 : une série neuve**, `AAAA-NNNNNN`, par organisation et par **exercice de survenance** (année du jour de survenance dans le fuseau de la compagnie). `DEC-` reste la référence du dossier. Compteur à part, pris dans la transaction de création : ni doublon, ni trou.
- **D-1366-3 : les dossiers d’avant** sont inscrits dans l’ordre de leur création ; `inscritLe` est la date de création (la connaissance), `rattrapeLe` dit quand le numéro a été posé.
- **D-1366-4 : les évaluations successives** sont les évaluations arrêtées du dossier et les mouvements de provision reçus d’`assurance` (historique en ajout seul). Rien n’est recalculé ni recopié.
- **D-1366-5 : la liste mensuelle** est celle des sinistres **inscrits** dans le mois, tous exercices ; la liste annuelle celle d’un **exercice de survenance**.
- **D-1366-6 : droits neufs** `sinistres:livre:consulter` et `sinistres:livre:exporter` (« registre » désigne déjà celui des gestionnaires). Profils par défaut `2026.3` : DG, DT, RESP, AUD. La provision n’est montrée qu’avec `sinistres:provision:consulter`.
- **D-1366-7 : aucune donnée de santé en clair** : ni victime, ni circonstances, ni motif. Le nom de l’assuré et la police y sont. Le montant d’un dossier corporel est journalisé comme donnée de santé.
- **D-1366-8 : « actions en justice » est « non disponible »** (aucune saisie des actes de justice) ; les litiges constatés au dossier sont montrés avec leur date.

## Questions au PO (défaut appliqué)

- **Q-PO-1366-1 (= Q-PO-AM-1) : registre officiel ?** Défaut : Prospera produit le registre des dossiers qu’il suit, sans se dire officiel ; l’écran et l’export le disent.
- **Q-PO-1366-2 : la liste mensuelle doit-elle aussi montrer les sinistres anciens réévalués dans le mois ?** Défaut : non, les inscriptions du mois seulement.
- **Q-PO-1366-3 : qui d’autre lit le registre (gestionnaire, comptabilité) ?** Défaut : personne hors DG, DT, RESP, AUD ; la compagnie compose ses rôles.
- **Q-PO-1366-4 : une date de survenance corrigée déplace-t-elle le sinistre d’exercice ?** Défaut : non, le numéro est attribué une fois pour toutes (aucune route ne la corrige aujourd’hui).

## Contrat

- `GET /api/v1/sinistres/livre?exercice=AAAA` **ou** `?mois=AAAA-MM`, `page?`, `limite?` (≤ 500). Réponse : `mention`, `perimetre` (`type`, `exercice`/`mois`, `horsPortee`), `total`, `numerotation[]` (`exercice`, `dernier`, `manquants[]`), `lignes[]` (`numero`, `exercice`, `rang`, `inscritLe`, `reference`, `numeroOfficiel?`, `survenuLe`, `statut`, `branche?`, `volet`, `typeSinistre?`, `police?`, `assure?`, `evaluations[]`, `provision`, `payePrincipal`, `payeFrais`, `recours`, `actionsEnJustice` = `{ etat: NON_DISPONIBLE, raison }`, `litiges[]`).
- `GET /api/v1/sinistres/livre/export?exercice=|mois=` : CSV `;` ; en tête « Produit par », « Le », « Périmètre », la mention et les raisons des « non disponible ».
- Refus : `400 PERIODE_EXIGEE`, `400 PERIODE_INVALIDE`, `403 DROIT_INSUFFISANT`, `409 EXPORT_TROP_VOLUMINEUX` (> 20 000 lignes).
- Droits au manifeste `sinistres` (version inchangée) ; journal : écrans `LIVRE`, `LIVRE_EXPORT`.
- Mongo : champ `registre { exercice, numero, inscritLe, rattrapeLe? }` du dossier, index unique `{organisationId, registre.exercice, registre.numero}` (partiel) ; collection `sinistres_compteurs_registre`, unique `{organisationId, exercice}`. Aucun fait.

## Hors story

Paiements, frais, recours (modules non branchés), saisie des actes de justice, états T1/T2 (1367), écran `prospera-app`.

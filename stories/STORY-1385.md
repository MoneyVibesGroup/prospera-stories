# STORY-1385 : les données dont les écrans de la maquette ont besoin

Status: in-progress (poste 2) — fiche écrite le 2026-12-25 **avant le code**.

**Épic :** EPIC-213 (retrouver un dossier) — **Dépôt :** `prospera-sinistres-service` — **Groupe :** C (poste 2).
**Branche :** `MNV-1385`, base `MNV-1366` (PR #59), PR `[poste 2]` non fusionnée.
**Demandes :** fiches PRA-100 et PRA-101 (`frontend-stories/`), journal du poste 2.
**Amende :** STORY-1323, AC-12 (le nom de l'assuré entre dans les lignes de résultat et les files).
**Hors périmètre :** le paiement ; `journal/mon-historique` (numéro, assuré, statut : non demandé à cette story) ; historique mensuel des ouvertures et clôtures ; liste des dossiers suspendus avec provision ; lire le rôle exercé de la session.

## Ce qui doit être vrai à la fin

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | La ligne de résultat de `GET sinistres/recherche` porte : assuré (tel qu'écrit à la déclaration), date du sinistre, immatriculation, libellé de la dernière action et nom de son auteur, pièces obligatoires reçues sur attendues, nom du gestionnaire, `suspendu` | un test par champ |
| AC-2 | Les noms à côté des identifiants (gestionnaire, auteur) dans la recherche, les files, la fiche et le dossier. Source : registre des gestionnaires, sinon nom porté par une affectation du dossier, sinon **absent**. Aucun appel à `auth-service` | tests |
| AC-3 | Les lignes des files portent : assuré, montant selon l'étape, échéance du prochain délai (déjà là), `suspendu`. Un montant inconnu est « non encore évalué » ou « non disponible », `montant: null`, **jamais 0** ni le montant d'une autre étape | tests, mutation |
| AC-4 | `GET sinistres/echeancier` : les échéances non arrêtées, datées, d'un agent (`gestionnaireId`), d'une équipe (`volet`) ou de la portée, avec les compteurs dépassées, sous 48 h, sous 7 jours | tests des droits et de la portée |
| AC-5 | La charge par gestionnaire : `GET sinistres/gestionnaires` porte en plus `ouverts`, `horsDelai`, `aValider` | tests |
| AC-6 | Un dossier suspendu se signale par `suspendu: true` et « Dossier suspendu », sans aucun mot de fraude | test sur la réponse entière |
| AC-7 | Téléphone : jamais dans une ligne ; santé : selon le droit ; fraude : sans `sinistres:fraude:consulter`, ni libellé ni nom d'auteur d'un acte de fraude | contre-preuves |
| AC-8 | Les schémas de réponse de ces routes sont publiés dans l'OpenAPI et les réponses réelles les respectent, sans champ non déclaré | validation `ajv` contre le document généré |
| AC-9 | La recherche reste sous 5 s au 95e centile sur le volume de STORY-1323, enrichissement compris | `npm run mesure:recherche -- --mongo` |

## Décisions (défaut appliqué)

- **D-1385-1** — Les champs neufs sont lus au moment de la question, pour les seules lignes rendues (100 au plus) : dossiers et dernière ligne d'audit. L'index ne change pas : aucune reconstruction, aucun nom recopié.
- **D-1385-2** — La dernière action est la dernière ligne d'audit acceptée d'une personne dont la date est celle de la dernière action du dossier ; sinon pas de libellé.
- **D-1385-3** — Montant d'une file : proposé à `OFFRE_ENVOYEE` ; validé après l'accord (`ORDRE_EMIS`, `CHEQUE_A_REMETTRE`, `REGLE`, `CLOTURE`) ou quand la validation est acquise ; au litige ou suspendu, le plus avancé connu ; évalué avant. La nature du montant est dite.
- **D-1385-4** — Aucun droit neuf. Échéancier : le sien avec `sinistres:file:corbeille` ; celui d'un autre agent ou de toute la portée avec `sinistres:file:responsable` ; d'un volet avec `sinistres:file:service`. Charge : `sinistres:registre:consulter`.
- **D-1385-5** — L'échéancier porte les échéances du référentiel (réglementaires, internes, suivi), comme les files et le cockpit.

## Questions au PO

- **Q-PO-1385-1** — Faut-il tracer au journal les lignes de recherche et de files qui montrent un nom ? Aujourd'hui seuls les refus et l'ouverture d'un résultat sont tracés (D-1324-7). Défaut : inchangé.

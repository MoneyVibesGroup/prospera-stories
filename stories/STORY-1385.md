# STORY-1385 : les données dont les écrans de la maquette ont besoin

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le même jour : `prospera-sinistres-service` #60 (base `MNV-1366`), non fusionnée, à intégrer par le poste 1.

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
| AC-5 | La charge par gestionnaire : `GET sinistres/gestionnaires` porte en plus `horsDelai`, `aValider` (les dossiers ouverts y étaient déjà : `dossiers`) | tests |
| AC-6 | Un dossier suspendu se signale par `suspendu: true` et « Dossier suspendu », sans aucun mot de fraude | test sur la réponse entière |
| AC-7 | Téléphone : jamais dans une ligne ; santé : selon le droit ; fraude : sans `sinistres:fraude:consulter`, ni libellé ni nom d'auteur d'un acte de fraude | contre-preuves |
| AC-8 | Les schémas de réponse de ces routes sont publiés dans l'OpenAPI et les réponses réelles les respectent, sans champ non déclaré | validation `ajv` contre le document généré |
| AC-9 | La recherche reste sous 5 s au 95e centile sur le volume de STORY-1323, enrichissement compris | `npm run mesure:recherche -- --mongo` |

## Ajout du 25/12 : la fiche d'appel (demande de PRA-102, transmise en cours de story)

| # | Critère | Preuve |
|:--:|---|---|
| AC-10 | La fiche et son impression portent `volet`, `urgenceCorporelle` (quand le dossier la porte), `suspendu` (indicateur neutre) | un test par champ |
| AC-11 | `sinistre{survenuLe, lieu, declareLe}` ; le lieu est **absent** quand la santé est masquée | contre-preuve accueil / responsable |
| AC-12 | `police{produit, echeanceLe}`, lus d'`assurance` à l'ouverture avec le jeton de l'agent ; absents sans blocage (2 s) | port testé, refus et panne compris |
| AC-13 | `derniereAction{libelle, par.nom}` ; ni libellé ni nom d'un acte de fraude sans le droit | contre-preuve |
| AC-14 | `identite.telephoneMasque` avec l'indicatif (« +228 •• •• •• 94 »), deux chiffres du numéro au plus | tests |

Hors périmètre : enregistrer un appel ou une visite reçus (« Noter l'appel »), story à réserver.

## Décisions (défaut appliqué)

- **D-1385-1** — Les champs neufs sont lus au moment de la question, pour les seules lignes rendues (100 au plus) : dossiers et dernière ligne d'audit. L'index ne change pas : aucune reconstruction, aucun nom recopié.
- **D-1385-2** — La dernière action est la dernière ligne d'audit acceptée d'une personne dont la date est celle de la dernière action du dossier ; sinon pas de libellé.
- **D-1385-3** — Montant d'une file : proposé à `OFFRE_ENVOYEE` ; validé après l'accord (`ORDRE_EMIS`, `CHEQUE_A_REMETTRE`, `REGLE`, `CLOTURE`) ou quand la validation est acquise ; au litige ou suspendu, le plus avancé connu ; évalué avant. La nature du montant est dite.
- **D-1385-4** — Aucun droit neuf. Échéancier : le sien avec `sinistres:file:corbeille` ; celui d'un autre agent ou de toute la portée avec `sinistres:file:responsable` ; d'un volet avec `sinistres:file:service`. Charge : `sinistres:registre:consulter`.
- **D-1385-5** — L'échéancier porte les échéances du référentiel (réglementaires, internes, suivi), comme les files et le cockpit.
- **D-1385-6** — La police se lit par la route existante `GET assurance/polices/{numero}` (celle des signaux et de la déclaration rapide) ; `sinistres` n'en garde que le libellé du produit et l'échéance, rien n'est recopié en base.
- **D-1385-7** — Sans indicatif reconnu (numéro écrit sans `+` ni `00`), le masque reste « ••••••94 » : aucun indicatif inventé.
- **D-1385-8** — `urgenceCorporelle` est un signal de priorité, pas une donnée de santé : rendue à qui lit la fiche, comme la vue du dossier la rend déjà.

## Questions au PO

- **Q-PO-1385-1** — Faut-il tracer au journal les lignes de recherche et de files qui montrent un nom ? Aujourd'hui seuls les refus et l'ouverture d'un résultat sont tracés (D-1324-7). Défaut : inchangé.
- **Q-PO-1385-2** — L'urgence corporelle doit-elle suivre le droit de santé ? Défaut : non (D-1385-8).
- **Q-PO-1385-3** — L'assuré s'affiche tel qu'écrit à la déclaration (un seul champ). Faut-il deux champs NOM et prénom à la saisie ? Défaut : tel qu'écrit.

## Livraison (poste 2)

**Code :** `prospera-sinistres-service` #60, `MNV-1385` (`f2a8111`) sur `MNV-1366`, non fusionnée. Manifeste : `GET /api/v1/sinistres/echeancier` ajoutée aux routes en lecture seule (prospera-stories #1971).

**Preuves (sans Docker) :** `tsc` 0, lint 0, build ; suite complète sur `mongod` local : 143 suites, 3 090 verts, 1 sauté (avant la story : 2 983 verts, 1 sauté) ; e2e 16 suites, 93 verts ; mutations des règles neuves 47 sur 47 rouges (une survivait à la première passe : test renforcé) ; schémas OpenAPI générés et les réponses réelles validées par `ajv`.

**Volume :** 40 000 dossiers et 120 000 lignes de piste, 52 500 lignes d'index, 200 questions par critère, MongoDB 7.0.14 à un nœud : pire 95e centile 240 ms (seuil 5 s). Le script de mesure ne compilait plus depuis STORY-1366 (`compteurDuRegistre`) : corrigé.

**Écarts :** un nom inconnu du registre et des affectations reste absent ; les lignes reprises et les polices du LC n'ont pas d'assuré sur la ligne ; l'échéancier ne porte ni le chronomètre légal de STORY-1294 ni les dates de relance ; les listes ne sont pas journalisées (Q-PO-1385-1) ; `journal/mon-historique` inchangé ; l'écran PRA-102 remasque le téléphone et perd l'indicatif (à ajuster dans `prospera-app`).

**Reste au poste 1 (Integration Gate) :** pile jusqu'à `MNV-1366` puis `MNV-1385` ; `ASSURANCE_URL` configurée pour la police ; droits d'`auth-service` (journal) ; suites Kafka réelles ; recette des écrans PRA-100 à PRA-102 sur vrai backend. Branches parallèles sur `MNV-1366` : conflits possibles dans `dossiers.service.ts`.

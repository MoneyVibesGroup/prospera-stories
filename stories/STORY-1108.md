# STORY-1108 : Les conditions préalables à lever et le décaissement

Status: done (2026-12-02, groupe C, lot 8, n° 14 ; bilan #208, `dev` `d3ffbde`) — **créée le 2026-11-21** à la demande de l'utilisateur, après validation de la maquette de FE-140
(PR #741). Non slottée : à placer au prochain plan.

**Service :** `prospera-bilan-service`, module `financement` · **Points :** 3
**Dépend de :** STORY-1107 (le suivi et l'offre retenue), STORY-1104 (le contrat des documents).
**Débloque :** FE-155.
**Écran :** FE-155 (étape 7 « Le suivi », fin du parcours).
**Suite :** aucune dans ce parcours.

---

## Pourquoi

Une banque qui accorde un prêt ne verse pas l'argent tout de suite : l'offre est assortie de **conditions préalables** (l'apport
est versé sur le compte, le gage est enregistré, les assurances sont souscrites). Tant qu'une condition reste ouverte, le
décaissement ne peut pas avoir lieu. Le cabinet suit chacune, y joint la pièce qui le prouve, puis note le décaissement : sa date,
son montant, et la première échéance du client.

## Ce qui est attendu

1. **Les conditions de l'offre retenue**, levées **une à une**, chacune avec sa pièce.
2. **Le décaissement bloqué** tant qu'une condition reste ouverte.
3. **L'état « Décaissé »** : date, montant, première échéance.

## Décisions retenues par défaut (contestables)

- **D-1108-1 — Une condition préalable** : `{ id, libelle (3 à 300), levee (booléen), leveeLe, document, sansPieceMotif }`. Elle naît
  avec l'offre (STORY-1107, `offre.conditionsPrealables`) ou s'ajoute ensuite (`POST /suivi/{banqueId}/conditions`, valider, tant
  que la banque est `OFFRE_RETENUE`). **Valeurs de la maquette** pour l'offre d'Orabank Togo : « Apport de 6 250 000 FCFA versé sur
  le compte » ; « Gage du camion enregistré » ; « Assurances souscrites (décès-invalidité, camion) ». Le libellé de l'apport
  reprend le montant du projet (STORY-1104).
- **D-1108-2 — Lever une condition** (`POST /suivi/{banqueId}/conditions/{conditionId}/lever`, préparer) : `leveeLe` (pas dans le
  futur, après la date du choix du client, sinon 422 `DATE_INCOHERENTE`) et **une pièce** (document de STORY-1104, cible
  `CONDITION`) **ou** un `sansPieceMotif` de 10 à 300 caractères ; ni l'un ni l'autre : 422 `PIECE_OU_MOTIF_REQUIS`.
  `DELETE …/lever` (valider, motif) rouvre une condition tant que rien n'est décaissé.
  **Téléversement réel et « Voir »** : la pièce se téléverse avec le sélecteur de fichier et le glisser-déposer du contrat de
  STORY-1104 (D-1104-9), se voit en aperçu dans l'application, se remplace en gardant l'historique.
- **D-1108-3 — Le décaissement** (`POST /suivi/{banqueId}/decaissement`, valider) : `date` et `montant` (entier FCFA).
  - Refus tant qu'une condition est ouverte : 409 `CONDITIONS_OUVERTES` (`details.conditions` : les libellés restants).
  - La banque doit être `OFFRE_RETENUE` (409 `ETAT_BANQUE_INTERDIT` sinon).
  - `montant` ≤ montant accordé (422 `MONTANT_DECAISSE_SUPERIEUR`) ; `date` pas dans le futur et après le choix du client (422
    `DATE_INCOHERENTE`).
  - Effets **en une écriture conditionnelle** : la banque passe `DECAISSE` ; le dossier passe `DECAISSE` (état final, STORY-1107) ; le
    **choix du client est verrouillé** (STORY-1107, D-1107-7).
- **D-1108-4 — La première échéance** est calculée par l'échéancier de STORY-1084 sur le capital décaissé, avec le taux, la durée
  et le différé de l'offre retenue : la 1re échéance tombe une période (un mois) après la date de décaissement (règle du jour du
  mois de D-1084-5) ; pendant un différé, ce sont les intérêts seuls. **Référence (maquette)** : Orabank Togo, offre 22 000 000 à
  11,5 %, 48 mois, sans différé ; décaissement du **01/04/2026**, **22 000 000** ⇒ première échéance le **01/05/2026**,
  **573 958**. Le décaissement publie `premiereEcheance: { date, montant }`.
- **D-1108-5 — Les routes** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :

  | Route | Droit | Effet |
  |---|---|---|
  | `GET /suivi/{banqueId}/conditions` | consulter | les conditions, avec leur pièce |
  | `POST /suivi/{banqueId}/conditions` | valider | ajoute une condition (201) |
  | `POST /suivi/{banqueId}/conditions/{conditionId}/lever` | préparer | lève |
  | `DELETE /suivi/{banqueId}/conditions/{conditionId}/lever` | valider | rouvre |
  | `POST /suivi/{banqueId}/decaissement` | valider | décaisse |

  Refus : 404 `CONDITION_INTROUVABLE`, 409 `CONDITIONS_OUVERTES`, `ETAT_BANQUE_INTERDIT`, `DECAISSEMENT_FAIT` (rouvrir une condition
  après décaissement), `CONFLIT_CONCURRENT`, 422 `PIECE_OU_MOTIF_REQUIS`, `MONTANT_DECAISSE_SUPERIEUR`, `DATE_INCOHERENTE`.
- **D-1108-6 — Piste d'audit** : `FINANCEMENT_SUIVI_BANQUE` (STORY-1107) avec `geste` = `CONDITION_LEVEE`, `CONDITION_ROUVERTE`,
  `DECAISSEMENT`. Le manifeste M49 passe en 0.3.0 avec la lecture des conditions en lecture seule.

## Décisions du groupe C avant le code (2026-12-02, lot 8) — D-1108-7 → 18

STORY-1107 a posé le suivi par banque (D-1107-12 → 26) ; ces décisions recalent la fiche sur lui, sans en changer
l'esprit.

- **D-1108-7 — Le stockage, sans migration** (comme D-1107-12). Les conditions vivent dans le suivi de la banque
  (`suiviBanques[].conditions`), sous le compteur `revisionSuivi` (deux gestes en même temps : `409 CONFLIT_CONCURRENT`).
  **Absentes ⇒ lues depuis l'offre** (`offre.conditionsPrealables`, STORY-1107), identifiants `offre-1`, `offre-2`… dans
  l'ordre de l'offre ; la première écriture les range telles quelles. Une condition ajoutée reçoit un identifiant neuf.
  Le libellé est celui que le cabinet a saisi (les valeurs de la maquette vivent dans les tests) : rien n'est généré
  depuis le projet. 20 conditions au plus par banque (`422 CONDITIONS_TROP_NOMBREUSES`, `details.max`).
- **D-1108-8 — Les dates** (`AAAA-MM-JJ`, D-1107-20) : `leveeLe` et la date du décaissement ne sont jamais dans le futur
  ni avant **la date de la réponse de la banque retenue** (le choix du client n'a pas de date saisie : c'est l'instant
  de son écriture) ; le décaissement n'est pas non plus avant la dernière condition levée. Sinon `422 DATE_INCOHERENTE`
  (`details.champ`, `details.auPlusTot`).
- **D-1108-9 — La pièce** : elle se dépose par `POST …/documents` (contrat de 1104 et de l'adaptateur de 1104 bis :
  rangée chez document-service), cible `CONDITION`, `cibleId` = la condition d'une banque retenue (`OFFRE_RETENUE` ou
  `DECAISSE` ; sinon `404 CIBLE_INTROUVABLE`) ; un second dépôt fait passer le premier `REMPLACE` (historique). Lever :
  corps `{ leveeLe, documentId?, sansPieceMotif? }` ; `documentId` doit être le document courant de cette condition
  (`404 DOCUMENT_INTROUVABLE` sinon) ; sans pièce, un `sansPieceMotif` de 10 à 300 caractères ; ni l'un ni l'autre :
  `422 PIECE_OU_MOTIF_REQUIS`. La pièce gagne quand les deux sont donnés (le motif n'est pas gardé). La lecture rend
  `document` (la pièce retenue à la levée) et `piece` (le document courant de la cible, avec son nom, son type et sa
  taille), pour voir la pièce remplacée sans perdre la preuve.
- **D-1108-10 — Lever une condition déjà levée, rouvrir une condition ouverte** : rien ne change (200), comme un
  complément déjà fourni (D-1107-16). Rouvrir : `DELETE …/lever { motif }` (10 à 500, `422 MOTIF_REQUIS`).
- **D-1108-11 — Où l'on écrit** : ajouter, lever, rouvrir et décaisser exigent la banque `OFFRE_RETENUE` (`409
  ETAT_BANQUE_INTERDIT`, `details.depuis`, `details.vers`), donc un dossier `ACCORDE` (D-1107-8 sinon :
  `DOSSIER_NON_PRET`, `DOSSIER_NON_MODIFIABLE_SUIVI`). **Après le décaissement**, tout geste sur les conditions et tout
  second décaissement répondent `409 DECAISSEMENT_FAIT` (jugé avant `DOSSIER_NON_MODIFIABLE_SUIVI`) ; la pièce reste
  remplaçable (historique gardé, la levée ne bouge pas).
- **D-1108-12 — Le choix verrouillé** (D-1107-7, D-1107-19) : annuler le choix répond `409 CHOIX_VERROUILLE` dès
  qu'une condition de la banque retenue est levée (`details.conditionsLevees`), comme après le décaissement ; le geste
  `ANNULER_CHOIX` n'est alors plus proposé.
- **D-1108-13 — Le décaissement** (`POST /suivi/{banqueId}/decaissement { date, montant }`, valider), jugé dans cet
  ordre : dossier, banque, conditions ouvertes (`409 CONDITIONS_OUVERTES`, `details.conditions` = les libellés
  restants), montant (`422 MONTANT_DECAISSE_SUPERIEUR`, `details.accorde`), dates. Effets **en une écriture
  conditionnelle** : la banque passe `DECAISSE` avec `decaissement: { date, montant, premiereEcheance }` ; le dossier
  passe `ACCORDE` → `DECAISSE` (effet, `FINANCEMENT_ETAT_CHANGE` avec `effetDeBanque`, ligne dans `transitions[]`) ;
  `accord` ne change pas.
- **D-1108-14 — La première échéance** (D-1108-4) : l'échéancier de 1084 (échéances constantes, mensuel) sur le montant
  décaissé, avec le taux, la durée et le différé de l'offre retenue, début = la date du décaissement ; sa première
  ligne : `{ date, montant, interets, capital, differe }`. Référence : 01/04/2026, 22 000 000 à 11,5 %, 48 mois ⇒
  01/05/2026, **573 958**.
- **D-1108-15 — La piste d'audit sans fichier commun** (amende D-1108-6, comme D-1107-17) : chaque geste est un pas du
  suivi de la banque (`CONDITION_AJOUTEE`, `CONDITION_LEVEE`, `CONDITION_ROUVERTE` : `depuis` = `vers` =
  `OFFRE_RETENUE` ; `DECAISSEMENT`), écrit `FINANCEMENT_MODIFIE` avec `projet: 'SUIVI_BANQUE'`, `geste`, `banque`,
  `conditionId` ; `audit.enums.ts` (commun) ne change pas.
- **D-1108-16 — La lecture** : `GET /suivi/{banqueId}/conditions` rend `{ financementId, banqueId, etat, conditions[],
  ouvertes, decaissement }`, chaque condition `{ id, libelle, origine (OFFRE ou AJOUTEE), levee, leveeLe, leveePar,
  document, sansPieceMotif, piece }` ; une banque sans offre rend une liste vide. `GET /suivi` rend aussi, par banque,
  `conditions` et `decaissement` ; les gestes permis gagnent `AJOUTER_CONDITION`, `LEVER_CONDITION`,
  `ROUVRIR_CONDITION`, `DECAISSER`.
- **D-1108-17 — Les droits** (D-1108-5) : lire = `consulter` ; lever = `preparer` ; ajouter, rouvrir, décaisser =
  `valider`. Aucun droit neuf.
- **D-1108-18 — Le contrat** : les routes de D-1108-5 ; refus neufs : 404 `CONDITION_INTROUVABLE` ; 409
  `CONDITIONS_OUVERTES`, `DECAISSEMENT_FAIT` ; 422 `PIECE_OU_MOTIF_REQUIS`, `MONTANT_DECAISSE_SUPERIEUR`,
  `CONDITIONS_TROP_NOMBREUSES` ; repris : `ETAT_BANQUE_INTERDIT`, `CHOIX_VERROUILLE`, `CONFLIT_CONCURRENT`,
  `DATE_INCOHERENTE`, `MOTIF_REQUIS`, `DOCUMENT_INTROUVABLE`, `CIBLE_INTROUVABLE`. La cible `CONDITION` des documents
  est résolue. Manifeste M49 **0.12.0** (et non 0.3.0) : `GET /suivi/{banqueId}/conditions` dans `routesLectureSeule` ;
  aucun droit neuf, aucun fait. Fichiers communs (D-L8-1) : la copie du manifeste et `ORIGINE.json` ; aucune dépendance,
  aucune migration, aucune collection neuve, aucun contrôleur neuf.

## Critères d'acceptation

- **AC-1** : tant qu'une des trois conditions de la maquette est ouverte, le décaissement répond `CONDITIONS_OUVERTES` avec les
  libellés restants ; les trois levées, il passe.
- **AC-2** : la valeur de référence est reproduite au franc : décaissement du 01/04/2026, 22 000 000, première échéance le
  01/05/2026 de 573 958, écrite en dur dans le test.
- **AC-3** : le décaissement passe la banque et le dossier `DECAISSE` en une seule écriture ; le choix du client ne s'annule plus ;
  mutation sur le contrôle des conditions.
- **AC-4 (upload et voir)** : la pièce d'une condition se téléverse (vrai fichier, refus `FORMAT_NON_ACCEPTE`,
  `FICHIER_TROP_VOLUMINEUX`, `FICHIER_ILLISIBLE`), se **voit** en aperçu dans l'application, se remplace en gardant l'ancienne ;
  lever sans pièce ni motif est refusé.
- **AC-5** : un décaissement supérieur au montant accordé est refusé ; rouvrir une condition après décaissement est refusé.
- **AC-6** : droits (lever = préparer ; ajouter, rouvrir, décaisser = valider) et portée comme 1083 ; contrat publié, typé dans
  l'OpenAPI, annoncé dans « ⚠ Contrats » avant le code.

## Livraison (2026-12-02) — groupe C, lot 8, n° 14

`prospera-bilan-service` #208 (`dev` `d3ffbde`, départ `fdda198`), deux commits rejoués, arbres identiques ; annonce
« ⚠ Contrats » et « ⚠ Communs » avant le code (docs #1228, `main` `1cd7feb`).

- **Conforme à D-1108-1 → 18.** Précisions :
  - **D-1108-19** (amende D-1108-7) — l'identifiant d'une condition née avec l'offre fait 24 caractères hexadécimaux,
    tirés de la banque et du rang (empreinte SHA-256 de `<banqueId>:offre:<rang>`), et non `offre-1`. La règle des
    `cibleId` des documents (24 hexadécimaux ou un code) l'accepte sans toucher le DTO, et elle est unique dans le
    dossier : la pièce d'une condition ne peut pas glisser vers la banque choisie ensuite.
  - **D-1108-20** — ajouter, lever et rouvrir rendent les conditions de la banque (`ConditionsBanqueDto`, la forme de
    `GET …/conditions`) ; le décaissement rend le suivi entier (`SuiviDto`), avec `banques[].decaissement`.
  - **D-1108-21** — la première échéance publie aussi ses intérêts, son capital et `differe` :
    `{ date, montant, interets, capital, differe }` (référence : 210 833 d'intérêts et 363 125 de capital).
  - **D-1108-22** — le décaissement juge la date contre la plus tardive de la réponse de la banque et de la dernière
    levée. Une levée plus ancienne que la réponse, venue de données anciennes, ne fait pas reculer la borne.
- **Preuves** :
  - unitaires neufs :
    - `suivi/conditions-decaissement.spec.ts` (28) : la première échéance de la maquette, en dur (01/05/2026,
      573 958 ; différé ; capital décaissé) ; les conditions lues depuis l'offre ; les gestes permis ; la cible
      `CONDITION` ; le décaissement en une écriture conditionnelle ; chaque refus à ses deux bords ; la levée avec sa
      pièce courante ou avec un motif ; la réouverture ; l'ajout jusqu'au plafond ; le choix verrouillé ; la lecture
      avec la pièce courante ;
    - `suivi.spec.ts` : la machine par banque passe à dix-neuf lignes ;
  - e2e (`financement-dossier-banque.e2e-spec.ts`), deux tests :
    - les trois conditions de la maquette : pièce téléversée, format refusé, vue, remplacée avec son historique ;
      motif ; choix verrouillé ; montant refusé ; décaissement au franc ; `DECAISSEMENT_FAIT` ; piste d'audit ;
    - réouverture, condition ajoutée, droits ;
    - plus le contrat OpenAPI (trois chemins, quatre schémas) ;
  - Node 24 (image `verification` de `0cb9518`) :
    - e2e : 53 suites (4 062) ;
    - unitaires : 1/2, 203 suites (8 043 réussis, 6 sautés) ; 2/2, 203 suites (7 243 réussis, 3 sautés) ;
    - invariant de portée 7/7 ;
    - le second commit ne touche qu'une spec, rejouée sous Node 25 : 1 791 tests du dossier `suivi` ;
  - mutations 35/35 tuées :
    - deux survivantes de la passe (une seule condition ouverte ; la pièce effacée à la réouverture), tuées par des
      tests ajoutés ;
    - huit mutations qui ne compilaient pas, réécrites pour compiler puis tuées ;
    - une équivalente écartée : deux documents `COURANT` pour une même cible n'existent pas ;
  - **pile grp-c** : bilan (image de la branche), le VRAI document-service (95a9466) et Mongo réel ; **23/23**
    contrôles OK :
    - un suivi de 1107 lu sans migration, identifiants stables ;
    - `CONDITIONS_OUVERTES` avec les trois libellés ;
    - la pièce rangée chez D, vue, relue à l'identique, remplacée en gardant la preuve de la levée ;
    - `CHOIX_VERROUILLE`, `PIECE_OU_MOTIF_REQUIS`, `MONTANT_DECAISSE_SUPERIEUR`, `DATE_INCOHERENTE` ;
    - deux décaissements simultanés : un seul passe (l'autre `DECAISSEMENT_FAIT`) ;
    - la première échéance au franc ; le dossier `DECAISSE` ; `DECAISSEMENT_FAIT` à la réouverture ;
    - la piste d'audit en base ; aucun jeton de service dans les journaux.
- **Verrou** : 04:52 → 05:03 (e2e et unitaires 1/2), 05:19 → 05:30 (unitaires 2/2, invariant et pile). D est passé
  entre les deux passes. Rendu par `trap`, aucun conteneur `grp-c`.
- **Fichiers communs** : la copie du manifeste 0.12.0 et `ORIGINE.json`, comme annoncé.
- **Ouvert** :
  - → B : recopie de 0.12.0 au catalogue (groupée, SHA envoyé) ;
  - → A (FE-155) : les formes de D-1108-9, D-1108-16, D-1108-20 et D-1108-21.

## Correctif du 2026-12-23 (trouvé en codant FE-155) — l'auteur d'une pièce

Codé dans `prospera-bilan-service`, branche `c-financement-fe155` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1108-23** — `piece` d'une condition porte `deposePar` (l'identifiant du membre), dans `GET /suivi` et `GET …/conditions`.

## Hors périmètre

- L'enregistrement de l'emprunt décaissé comme dette existante du client dans les dossiers suivants : à nommer plus tard.
- L'inscription du gage, la souscription des assurances, le versement de l'apport : faits hors de Prospera ; le cabinet n'en
  note que la preuve.
- Les décaissements échelonnés (plusieurs tranches) : un seul décaissement par offre.

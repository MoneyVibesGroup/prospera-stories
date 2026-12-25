# STORY-1349 : la revue humaine de la fraude

Status: code (poste 2). Fiche et contrat écrits le 2026-12-25, avant le premier commit de code ; code rendu le 2026-12-25 : sinistres PR **#55** (`MNV-1349`, base `MNV-1364`), non fusionnée, à intégrer par le poste 1 après #54.

**Complexité :** forte (séparation des fonctions, cycle de revue, file priorisée ; aucune écriture au dossier)

**Épic :** EPIC-212 (le recours et la fraude). **Dépôt :** `prospera-sinistres-service` (dossier neuf `revue/`). Aucune modification du paiement, de Docker, de la table des transitions ni d'`auth-service`.
**Lot :** lot 9 du poste 2, n° 5, PR empilée sur `MNV-1364`. **Dépend de :** 1348 (score), 1362 à 1364 (droits, délais), 1345 (cockpit), 1346 (plan), 1003 (actes de partie).
**Ancrage :** FR-129, FR-131, FR-133, FR-149, FR-7 (ligne 16), H-099, H-100, H-106, AD-17.

---

## Pourquoi

Le score n'accuse personne : il ouvre une revue. Un humain la prend, le contrôle interne écrit son avis, la direction conclut avec un texte. Sans cela, un dossier bloqué ne peut ni être levé ni être refusé.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Une revue `NON_REVU` s'ouvre quand le score est `SUSPECT` ou `BLOQUE`, ou quand le dossier est signalé (`FRAUDE_SUSPECTEE`) ; rien en `NORMAL` ou `ATTENTION` | tests, mutations |
| AC-2 | `NON_REVU → EN_REVUE → ECARTE \| CONFIRME` ; chaque changement est tracé (auteur, rôle, heure, texte), en ajout | tests |
| AC-3 | Prendre : un porteur d'un des trois droits de revue ; avis : `sinistres:fraude:revoir` ; écarter : `sinistres:fraude:ecarter` ; confirmer : `sinistres:fraude:confirmer`. Sous les profils : écarter par `GEST` ou `AUD`, confirmer par `RESP` ou `AUD` : `DROIT_INSUFFISANT` | tests, e2e, mutations |
| AC-4 | Conclusion ou avis sans texte d'au moins 10 caractères : `MOTIF_ECRIT` | tests, mutations |
| AC-5 | Confirmer, ou écarter un blocage `BLOQUE`, sans avis écrit : `AVIS_AUD_REQUIS` ; l'auteur d'un avis ne conclut pas | tests, mutations |
| AC-6 | Ni le gestionnaire du dossier, ni un ancien titulaire ne prend, n'avise ni ne conclut ; lever un `BLOQUE` : ni affecté, instruit, évalué, contrôlé, validé ni siégé : `SEPARATION_DES_TACHES` | tests, mutations |
| AC-7 | Une revue conclue ne se réécrit pas ; une nouvelle s'ouvre quand le niveau change vers `SUSPECT` ou `BLOQUE` après un écartement, ou sur un nouveau signalement ; le même niveau ne rouvre rien | tests, mutations |
| AC-8 | File : exposition, puis score, puis ancienneté d'ouverture ; argent versé « non disponible » ; tranches 7, 30, 90 en paramètre ; taux de prise en charge sur une période | tests, mutations |
| AC-9 | `BLOQUE` non conclu depuis plus de 3 jours ouvrés : `enRetard` (file, cockpit, plan) | tests, mutations |
| AC-10 | La file est au cockpit (`REVUES_DE_FRAUDE`), aux files du contrôle interne et au plan (`REVUE_BLOCAGES`) | tests |
| AC-11 | Lecture et gestes réservés aux porteurs d'un droit de revue, dans leur portée, tracés au journal ; `GEST`, assuré, courtier : refus | tests, e2e |
| AC-12 | **Aucun effet sur le dossier** (statut, constats, `signauxBloquants`, audit, fait, message) : c'est STORY-1350 | invariant, tests |

## Décisions retenues par défaut (contestables)

- **D-1349-1** : la revue vit dans sa collection `sinistres_revues_de_fraude`, un document par cycle, historique et avis en ajout.
- **D-1349-2** : elle s'ouvre et se met à jour après chaque calcul du score (écriture du dossier, nuit, demande), par un port de la détection ; les dossiers antérieurs sont rattrapés la nuit.
- **D-1349-3** : aucun droit neuf. `sinistres:fraude:revoir`, `:ecarter`, `:confirmer`, déjà au catalogue et aux profils, suffisent ; rien à déclarer dans `auth-service`.
- **D-1349-4** : « blocage `BLOQUE` » = le cycle a atteint `BLOQUE` au moins une fois, ou le dernier score est `BLOQUE` : une baisse du score n'allège pas la levée.
- **D-1349-5** : la confirmation exige toujours l'avis écrit (FR-133) ; l'auteur d'un avis ne conclut pas le même cycle (« `AUD` ne conclut pas »).
- **D-1349-6** : on ne conclut qu'une revue `EN_REVUE` ; une autre personne habilitée peut la reprendre, tracé. Un avis sur `NON_REVU` la prend.
- **D-1349-7** : après `CONFIRME`, le score seul ne rouvre pas ; un nouveau signalement (dossier rouvert puis resignalé) oui.
- **D-1349-8** : exposition = le plus grand du montant évalué et du montant validé engagé ou en cours ; « à payer » non disponible.
- **D-1349-9** : « non revu » = non conclu (`NON_REVU` ou `EN_REVUE`), compté depuis le premier `BLOQUE` du cycle, en jours ouvrés de la compagnie : « plus de 3 » = à partir du 4e.
- **D-1349-10** : tranches et délai en données versionnées (`revue-2026.1.json`, empreinte).
- **D-1349-11** : les gestes de revue se jugent sur la portée de lecture (le contrôle interne n'écrit pas au dossier).

## Questions au PO (défaut appliqué)

- **Q-PO-1349-1** : celui qui a signalé peut-il conclure la revue ? *Défaut : oui (FR-129 ne l'interdit pas).*
- **Q-PO-1349-2** : « non revu depuis 3 jours » vise-t-il la prise en charge ou la conclusion ? *Défaut : la conclusion (D-1349-9).*
- **Q-PO-1349-3** : une descente de `BLOQUE` à `SUSPECT` après un écartement rouvre-t-elle ? *Défaut : oui, tout changement de niveau vers `SUSPECT` ou `BLOQUE`.*

## Contrat

Routes sous `/api/v1/sinistres/fraude/revues`, `roleExerce` obligatoire, `Cache-Control: no-store`.

| Route | Droit | Rend ou fait |
|---|---|---|
| `GET ?etat&tranche&du&au` | un des trois droits de revue | la file (défaut : non conclues), tranches, prise en charge sur `du`/`au`, blocages levés, « non disponible » |
| `GET {dossierId}` | idem | les cycles de revue du dossier, signaux du dernier score |
| `POST {dossierId}/prise` `{roleExerce}` | idem | `EN_REVUE` |
| `POST {dossierId}/avis` `{roleExerce, texte}` | `sinistres:fraude:revoir` | ajoute l'avis |
| `POST {dossierId}/conclusion` `{roleExerce, decision: ECARTE\|CONFIRME, conclusion}` | `:ecarter` ou `:confirmer` | conclut |

**Refus :** `DROIT_INSUFFISANT`, `SEPARATION_DES_TACHES` (403), `DOSSIER_INTROUVABLE`, `REVUE_INTROUVABLE` (404), `MOTIF_ECRIT` (400), `REVUE_CLOSE`, `REVUE_NON_PRISE`, `AVIS_AUD_REQUIS`, `ETAT_PERIME` (409).

**Collection :** `sinistres_revues_de_fraude`, index unique `(organisationId, dossierId, numero)`, `(organisationId, etat)`.
**Journal des consultations :** écran `REVUE_FRAUDE`. **Cockpit :** indicateur `REVUES_DE_FRAUDE`, onglet `FRAUDE`. **Plan :** test `REVUE_BLOCAGES`. **Aucun fait Kafka.**

## « Non disponible »

Argent versé (tête de la file), « paiements sans revue », montant à payer : attendus de `paiement`.

## Hors story

`signauxBloquants`, constats `REVUE_ECARTE` / `REVUE_CONFIRME` / `AVIS_AUD_REQUIS`, escalade, « dossier suspendu », conservation longue, alerte LBC, « indu à examiner », messages (1350) ; écrans ; graphe des liens ; paiement.

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). Sinistres PR #55 (`MNV-1349`, tête `183bb55`, base `MNV-1364`), non fusionnée.

**Ce qui est livré** (`src/modules/sinistres/revue/`) : le cycle de revue et ses gardes, l'avis, la conclusion, la file et
ses indicateurs, cinq routes, la collection `sinistres_revues_de_fraude`. Hors du dossier neuf : le port `SuiteDuScore`
de la détection (la revue suit chaque calcul), l'indicateur `REVUES_DE_FRAUDE` et l'onglet `FRAUDE` au cockpit (DG, DT,
RESP, AUD, seulement pour qui a un droit de revue), le test `REVUE_BLOCAGES` au plan de contrôle, le résumé aux files du
contrôle interne, l'écran `REVUE_FRAUDE` au journal, le manifeste (prospera-stories `335e834c`).

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite ; doublure Kafka hors dépôt) :

- au départ, sur `MNV-1364` : 128 suites sur 129 exécutées, 2 771 tests verts, 1 sauté ; e2e 65/65 ;
- à la fin : 133 suites sur 134 exécutées, 2 810 tests verts, 1 sauté (`--maxWorkers=2`) ; e2e 67/67 ;
- MongoDB réel : les revues comme en mémoire, cycle unique, écriture périmée refusée ;
- mutations des règles neuves : 70 sur 70 rouges (la survivante de la première passe, les signalements comptés pendant la
  revue, a reçu son test) ;
- `tsc` 0 erreur, lint 0, `nest build`.

**Reste au poste 1** : `docker compose up` (câblage `RevueController`, `RevueService`, `DepotRevuesMongo`,
`SuiviDesRevues` injecté dans `FraudeService`, `DepotRevues` dans le cockpit et le contrôle), suites Kafka et de câblage
sans doublure, rattrapage des revues sur une base existante par le balayage de nuit (vrai Redis), rebase de la pile.

**Limites**

- Les auteurs sont gardés par identifiant et rôle exercé : le jeton ne porte pas de nom ; le nom est à résoudre à l'affichage.
- La revue s'ouvre après le calcul du score, que la commande n'attend pas.


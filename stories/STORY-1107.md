# STORY-1107 : Le suivi banque par banque — remise, compléments, comité, réponse, offres comparées, choix du client

Status: done — **livrée le 2026-12-02** (groupe C, lot 8, n° 13) : `prospera-bilan-service` #207 (`dev` `fdda198`) ;
contrat annoncé avant le code (docs #1221). Créée le 2026-11-21 à la demande de l'utilisateur, après validation de la
maquette de FE-140 (PR #741).

**Service :** `prospera-bilan-service`, module `financement` · **Points :** 8
**Dépend de :** STORY-1105 (les banques et leur identifiant), STORY-1086 amendée (le dossier figé de chaque banque), STORY-1083
et 1084 (livrées). Le coût d'une offre réutilise l'échéancier de STORY-1084.
**Débloque :** STORY-1108 (conditions et décaissement), FE-155.
**Écran :** FE-155 (étape 7 « Le suivi »).
**Suite :** STORY-1108.

---

## Pourquoi

STORY-1083 suit **un seul parcours** pour toute la demande : `PRET` → `REMIS` → `ACCORDE` ou `REFUSE`. Dans la vraie vie, chaque
banque a son rythme : remise à son chargé d'affaires, compléments demandés, passage en comité, puis réponse — accord, refus ou
**contre-proposition**. Le client reçoit parfois deux offres différentes (montant, taux, durée, frais, assurance) : le cabinet
doit les **comparer sur le coût total** et le client **choisit**. Les autres banques passent « non retenues ».

## Ce qui est attendu

1. **Un suivi par banque**, avec sa propre machine à états.
2. **La remise** (date, interlocuteur), les **compléments** demandés puis fournis, le **passage en comité**.
3. **La réponse** : accord, refus (motif) ou contre-proposition, avec **l'offre détaillée**.
4. **La comparaison** des offres : coût total de chacune et coût pour 1 000 000 empruntés.
5. **Le choix du client**, qui range les autres banques en « non retenue ».
6. **Le dossier global suit** : il passe `REMIS`, `ACCORDE` ou `REFUSE` tout seul, selon les banques.

## La machine à états (refonte de FR-1, amendée le 21/11)

**Par banque** (`suivi[banqueId].etat`) :

| De | Vers | Geste | Droit |
|---|---|---|---|
| `A_REMETTRE` | `REMIS` | remettre (date, interlocuteur) | valider |
| `REMIS` | `COMPLEMENTS_DEMANDES` | noter un complément demandé | valider |
| `EN_COMITE` | `COMPLEMENTS_DEMANDES` | noter un complément demandé après le comité (D-1107-28) | valider |
| `COMPLEMENTS_DEMANDES` | `REMIS`, ou `EN_COMITE` si le comité est noté (D-1107-28) | tous les compléments fournis | préparer |
| `REMIS` | `EN_COMITE` | noter le passage en comité (date) | valider |
| `REMIS`, `COMPLEMENTS_DEMANDES` (D-1107-28), `EN_COMITE` | `ACCORD`, `REFUS`, `CONTRE_PROPOSITION` | noter la réponse | valider |
| `CONTRE_PROPOSITION` | `ACCORD` | accepter (la contre-proposition devient l'offre) | valider |
| `CONTRE_PROPOSITION` | `DECLINEE` | décliner (motif) | valider |
| `REMIS` | `REMIS` | corriger la remise (D-1107-29) | valider |
| `ACCORD`, `CONTRE_PROPOSITION`, `REFUS` | `ACCORD`, `CONTRE_PROPOSITION`, `REFUS` | corriger la réponse (D-1107-29, D-1107-32) | valider |
| `ACCORD` | `OFFRE_RETENUE` | le client choisit cette offre | valider |
| toute banque non finale, hors celle choisie | `NON_RETENUE` | effet du choix | — |
| `OFFRE_RETENUE` | `DECAISSE` | décaissement (STORY-1108) | valider |

États finaux : `REFUS` (sauf correction, D-1107-32), `DECLINEE`, `NON_RETENUE`, `DECAISSE`. Toute autre transition : 409 `ETAT_BANQUE_INTERDIT`
(`details: { depuis, vers }`).

**Pour le dossier global** (états de 1083 conservés, un état de plus) : `BROUILLON`, `PRET`, `REMIS`, `ACCORDE`, `REFUSE`,
`ABANDONNE` et **`DECAISSE`** (final, STORY-1108).
- `PRET` → `REMIS` : **effet** de la première remise à une banque (`dateRemise` = la plus ancienne remise).
- `REMIS` → `ACCORDE` : **effet** du choix du client (`accord` = montant, taux, durée de l'offre choisie, forme de 1083).
- `REMIS` → `REFUSE` : **effet** quand toutes les banques sont dans `REFUS` ou `DECLINEE` (motif : « Toutes les banques ont
  refusé »).
- `BROUILLON` → `PRET`, `PRET` → `BROUILLON` et → `ABANDONNE` restent des gestes manuels (valider).
- Les transitions manuelles vers `REMIS`, `ACCORDE` et `REFUSE` répondent désormais 409 `TRANSITION_PAR_BANQUE` : on passe par
  le suivi de chaque banque.
- Annuler le choix (D-1107-7) ramène `ACCORDE` → `REMIS` : transition interne, pas un geste de la route `transitions`.

## Décisions retenues par défaut (contestables)

- **D-1107-1 — Le suivi est rangé dans le contenu de la version du dossier** (archivé avec elle). La correction d'un dossier
  `REMIS` (`POST …/versions`, 1083) archive la version n avec son suivi ; la version n+1 reprend les banques et **repart d'un suivi
  vide** (`A_REMETTRE`), puisque le contenu corrigé n'a pas encore été remis.
- **D-1107-2 — La remise** exige : le dossier `PRET`, une **version figée non périmée** pour cette banque (STORY-1086 amendée :
  sinon 409 `VERSION_FIGEE_ABSENTE` ou `VERSION_FIGEE_PERIMEE`), aucun pro forma expiré (409 `PROFORMA_EXPIRE`, STORY-1104). Corps :
  `dateRemise` (pas dans le futur, sinon 422 `DATE_INCOHERENTE`), `interlocuteur: { nom (2 à 120), fonction (0 à 120) }`.
  Référence : BOA Togo, remis le 16/02/2026 à Mme Ama Dogbé, chargée d'affaires PME ; Orabank Togo, remis le 16/02/2026 à
  M. Kodjo Agbeko, chargé d'affaires PME.
- **D-1107-3 — Les compléments** : `{ id, demandeLe, objet (3 à 500), fournisLe, fournisPar }`. Référence : BOA Togo, demandés le
  23/02/2026 : « relevés bancaires des 12 derniers mois », fournis le 26/02/2026. Fournir un complément = noter la date ; les
  pièces elles-mêmes se téléversent par le contrat de STORY-1104 (cible `PIECE_EXIGENCE`). Passage en comité : `dateComite`
  (03/03/2026 pour BOA Togo).
- **D-1107-4 — La réponse et l'offre.** `reponse: { type, date, motif }` ; `offre` (obligatoire pour `ACCORD` et
  `CONTRE_PROPOSITION`) :
  `{ montant (entier FCFA), tauxAnnuelPct (0 à 100, quatre décimales), dureeMois, differeMois, fraisDossier (entier FCFA, 0 par
  défaut), assurance: { description, tauxAnnuelPct, montantTotal }, garantiesExigees[] (textes, 20 au plus),
  conditionsPrealables[] (STORY-1108) }`.
  - `mensualite` est **calculée** par l'échéancier de STORY-1084 (échéances constantes, mensuel, début = date d'acquisition du
    projet), jamais saisie. Référence : 22 000 000 à 11,5 %, 48 mois ⇒ **573 958** ; 20 000 000 à 12 %, 36 mois ⇒ **664 286**.
  - `assurance.montantTotal` : saisi s'il est connu ; sinon **estimé** = montant × `assurance.tauxAnnuelPct` ÷ 100 × durée en
    années, taux par défaut **0,30 %** par an (valeur de démonstration, paramètre du référentiel AP-50, à confirmer). Référence :
    22 000 000 sur 4 ans ⇒ 264 000 ; 20 000 000 sur 3 ans ⇒ 180 000 (`estime: true` tant qu'elle n'est pas saisie).
  - `REFUS` exige un `motif` de 10 à 500 caractères (référence : « capacité de remboursement jugée insuffisante au regard des dettes
    en cours », BOA Togo, 12/03/2026). `ACCORD` et `CONTRE_PROPOSITION` sans offre complète : 422 `OFFRE_INCOMPLETE`
    (`details.champs`).
  - La lettre de la banque se téléverse (cible `REPONSE_BANQUE`, contrat de STORY-1104 : upload réel et « Voir »).
- **D-1107-5 — La comparaison** (`GET /suivi/comparatif`) : pour chaque banque en `ACCORD`, `CONTRE_PROPOSITION` ou `OFFRE_RETENUE` :
  - `totalInterets` : somme des intérêts de l'échéancier de l'offre ;
  - `coutTotal` = `totalInterets` + `fraisDossier` + `assurance.montantTotal` ;
  - `coutPourUnMillion` = `coutTotal` × 1 000 000 ÷ `montant`, arrondi au franc (demi vers le haut) ;
  - `resteAFinancer` = montant demandé du dossier − `offre.montant` ;
  - `laMoinsChere` : la banque au plus petit `coutPourUnMillion` (le coût pour 1 000 000 compare ce qui n'a pas le même montant).

  **Valeurs de référence (maquette)** :

  | | Orabank Togo (accord) | BOA Togo (contre-proposition) |
  |---|---:|---:|
  | Montant | 22 000 000 | 20 000 000 |
  | Taux annuel / durée | 11,5 % / 48 mois | 12,0 % / 36 mois |
  | Mensualité | 573 958 | 664 286 |
  | Total des intérêts | 5 549 992 | 3 914 306 |
  | Frais de dossier | 220 000 | 300 000 |
  | Assurance estimée (0,30 %/an) | 264 000 | 180 000 |
  | **Coût total du crédit** | **6 033 992** | **4 394 306** |
  | Coût pour 1 000 000 | 274 272 | **219 715** (la moins chère) |
  | Reste à financer | 3 000 000 | 5 000 000 |

  (la maquette met en avant « la moins chère » ; elle ne choisit pas : le choix est celui du client.)
- **D-1107-6 — Le choix du client** (`POST /suivi/choix { banqueId }`, valider) : la banque doit être en `ACCORD`
  (409 `AUCUNE_OFFRE_A_CHOISIR` sinon) ; un seul choix à la fois (409 `CHOIX_DEJA_FAIT`). Effets, **en une écriture
  conditionnelle** (D-1083-11) : la banque passe `OFFRE_RETENUE` ; toute autre banque non finale passe `NON_RETENUE` (en gardant
  son état d'avant, `etatAvantNonRetenue`) ; le dossier passe `ACCORDE` avec l'`accord` de l'offre choisie. Référence : Orabank
  Togo retenue ; BOA Togo et Ecobank Togo « non retenues » (« le client a choisi une autre offre »).
- **D-1107-7 — Annuler le choix** (`DELETE /suivi/choix`, valider, motif de 10 à 500) : permis tant qu'**aucune condition
  préalable n'est levée** et que rien n'est décaissé (STORY-1108) ; sinon 409 `CHOIX_VERROUILLE`. Les banques `NON_RETENUE`
  retrouvent `etatAvantNonRetenue`, le dossier repasse `REMIS`.
- **D-1107-8 — Les routes** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :

  | Route | Droit | Effet |
  |---|---|---|
  | `GET /suivi` | consulter | le suivi de chaque banque, état, dates, offre, prochain geste permis |
  | `GET /suivi/comparatif` | consulter | D-1107-5 |
  | `POST /suivi/{banqueId}/remise` | valider | remet |
  | `POST /suivi/{banqueId}/complements` | valider | note un complément demandé (201) |
  | `POST /suivi/{banqueId}/complements/{complementId}/fourni` | préparer | note la date de fourniture |
  | `POST /suivi/{banqueId}/comite` | valider | note le passage en comité |
  | `POST /suivi/{banqueId}/reponse` | valider | note la réponse et son offre |
  | `POST /suivi/{banqueId}/contre-proposition/accepter` | valider | accepte |
  | `POST /suivi/{banqueId}/contre-proposition/decliner` | valider | décline, avec `motif` |
  | `POST /suivi/choix` · `DELETE /suivi/choix` | valider | D-1107-6, D-1107-7 |

  L'écriture se fait dans les états `PRET`, `REMIS` et `ACCORDE` (le suivi commence après le figement) ; un dossier `BROUILLON`
  répond 409 `DOSSIER_NON_PRET`, un dossier `ABANDONNE`, `REFUSE` ou `DECAISSE` 409 `DOSSIER_NON_MODIFIABLE_SUIVI`.
- **D-1107-9 — Refus** : 404 `SUIVI_BANQUE_INTROUVABLE`, `COMPLEMENT_INTROUVABLE` ; 409 `ETAT_BANQUE_INTERDIT`, `DOSSIER_NON_PRET`,
  `VERSION_FIGEE_ABSENTE`, `VERSION_FIGEE_PERIMEE`, `PROFORMA_EXPIRE`, `AUCUNE_OFFRE_A_CHOISIR`, `CHOIX_DEJA_FAIT`,
  `CHOIX_VERROUILLE`, `TRANSITION_PAR_BANQUE`, `CONFLIT_CONCURRENT` ; 422 `OFFRE_INCOMPLETE`, `DATE_INCOHERENTE` (une date antérieure à
  l'étape qui la précède : réponse avant remise, comité avant remise), `MOTIF_REQUIS`.
- **D-1107-10 — Migration et compatibilité de 1083.** Aucun dossier `REMIS`, `ACCORDE` ni `REFUSE` n'existe hors des jeux d'essai
  (D-1083-9 : ces états n'étaient pas atteignables) ; les dossiers `PRET` reçoivent un suivi `A_REMETTRE` par banque (migration
  idempotente, comme D-1105-6). `ETATS_FINANCEMENT` gagne `DECAISSE` (ajout à l'énumération OpenAPI ; la table 6 × 6 de 1083
  devient 7 × 7, éprouvée couple par couple). Les champs `dateRemise` et `accord` du dossier restent, **dérivés** du suivi. Les
  versions archivées gardent leur forme.
- **D-1107-11 — Piste d'audit** : un type neuf d'`AuditType`, `FINANCEMENT_SUIVI_BANQUE` (`banque`, `geste`, `depuis`, `vers`,
  `motif`), lu par `GET /dossiers/{id}/bilan/audit` ; les changements d'état du dossier gardent `FINANCEMENT_ETAT_CHANGE` avec
  `effetDeBanque: true`. Le manifeste M49 passe en 0.3.0 (`GET /suivi`, `GET /suivi/comparatif` en lecture seule).

## Décisions du groupe C avant le code (2026-12-02, lot 8) — D-1107-12 → 24

Le module a avancé depuis la fiche (1104 → 1106, 1109 → 1111, 1085, 1086 livrées) : ces décisions la recalent, sans en
changer l'esprit.

- **D-1107-12 — Le stockage, sans migration** (amende D-1107-10). Le dossier courant porte `suiviBanques[]` (un suivi
  par banque) et un compteur `revisionSuivi` (deux gestes en même temps : `409 CONFLIT_CONCURRENT`) ; la correction
  d'un dossier `REMIS` archive `suiviBanques` avec la version n (D-1107-1) et ouvre n+1 avec un suivi vide. **Absent ⇒
  chaque banque de la demande est `A_REMETTRE`** : la migration des dossiers `PRET` de D-1107-10 devient une lecture par
  défaut (comme D-1086-15). Aucune collection neuve, aucune migration : rien à confirmer avec B.
- **D-1107-13 — Les montants lus des états passent en francs** (réponse de B du 02/12 : la liasse, l'historique,
  l'analyse et le prévisionnel du Bilan sont en **unités mineures**, × 10^`EXPOSANT_RENDU`, `bilan/export/montant.ts`,
  D-490-5 ; `EXPOSANT_APPLIQUE` = 2 dans balance-service). Le module `financement` les lisait tels quels. Correction :
  **une seule unité de conversion** (`modules/financement/unites-des-etats.ts`, qui importe `EXPOSANT_RENDU`, jamais
  100 en dur), appelée par les quatre ports qui lisent le Bilan — l'historique validé, l'analyse (indicateurs `MONTANT`
  seulement), le prévisionnel du dossier, l'atelier des aides (emprunts et hypothèses passés en unités mineures à
  l'entrée du moteur, prévisionnel rendu en francs). Les montants saisis par le cabinet (pro forma, frais, apport,
  garanties, montant demandé, emprunts, offres) ne changent pas d'unité. Les jeux de test qui sèment des états passent
  en unités mineures ; les références en FCFA de 1084 → 1111 et 1086 restent. Routes dont les montants changent : listées
  à la livraison.
- **D-1107-14 — Les transitions manuelles** : `POST …/transitions` vers `REMIS`, `ACCORDE`, `REFUSE` ou `DECAISSE`
  répond `409 TRANSITION_PAR_BANQUE` **quel que soit l'état de départ** (ces états ne s'atteignent que par le suivi) ;
  restent manuels `BROUILLON` → `PRET`, `PRET` → `BROUILLON`, `BROUILLON`/`PRET`/`REMIS` → `ABANDONNE`. Les effets du
  suivi : `PRET` → `REMIS`, `REMIS` → `ACCORDE`, `REMIS` → `REFUSE`, `ACCORDE` → `REMIS` (annulation du choix),
  `ACCORDE` → `DECAISSE` (STORY-1108). La table 7 × 7 classe chaque couple : manuel, effet ou interdit.
- **D-1107-15 — La version figée, banque par banque** (D-1086-8 passé par banque) : la remise à une banque exige que la
  dernière version figée **de cette banque** soit à jour (`409 VERSION_FIGEE_ABSENTE`, `VERSION_FIGEE_PERIMEE`,
  `details.banques[]` réduit à elle) ; le port `VersionsFigees` reçoit la banque et n'assemble qu'elle. Générer et figer
  le dossier d'une banque restent permis dans un dossier `REMIS` **pour une banque encore `A_REMETTRE`** (sinon une
  banque figée après la première remise ne s'atteindrait que par une correction, qui vide le suivi de toutes).
- **D-1107-16 — Les compléments** : corps `{ demandeLe, objet }` (3 à 500) ; un second complément se note aussi dans
  `COMPLEMENTS_DEMANDES` (la banque y reste) ; `…/fourni { fournisLe }` (droit `preparer`) note la date et l'auteur ; la
  banque repasse `REMIS` quand **le dernier** est fourni ; fournir un complément déjà fourni ne change rien (200).
- **D-1107-17 — La piste d'audit sans fichier commun** (amende D-1107-11) : les gestes du suivi s'écrivent
  `FINANCEMENT_MODIFIE` avec `projet: 'SUIVI_BANQUE'` (`geste`, `banque`, `depuis`, `vers`, `motif`), comme les gestes du
  dossier de banque (D-1086-16) ; `audit.enums.ts` (commun) ne change pas. Les effets sur le dossier gardent
  `FINANCEMENT_ETAT_CHANGE`, avec `effetDeBanque` = l'identifiant de la banque, et une ligne dans `transitions[]`
  (`banqueId`). Le manifeste M49 passe en **0.11.0** (et non 0.3.0 : il est à 0.10.0).
- **D-1107-18 — L'offre calculée** : l'échéancier de 1084 (échéances constantes, mensuel), début = date d'acquisition
  du projet, à défaut la date de la réponse ; `differeMois` 0 par défaut (strictement inférieur à la durée, sinon
  `OFFRE_INCOMPLETE`) ; l'assurance estimée = montant × taux × durée en mois ÷ 1 200, arrondie au franc demi vers le
  haut (taux par défaut 0,30 %, `estime: true`).
- **D-1107-19 — Annuler le choix** d'un dossier qui n'est pas `ACCORDE` : `409 AUCUN_CHOIX` (code neuf) ;
  `CHOIX_VERROUILLE` quand la banque choisie est `DECAISSE` (STORY-1108 y ajoutera les conditions levées).
- **D-1107-20 — Les dates** sont des jours `AAAA-MM-JJ`, jamais dans le futur, jamais avant l'étape qui les précède
  (complément demandé ≥ remise ; fourni ≥ demandé ; comité ≥ remise ; réponse ≥ comité, à défaut ≥ remise) : sinon
  `422 DATE_INCOHERENTE` (`details.champ`, `details.auPlusTot`). `dateRemise` du dossier = la plus ancienne remise.
- **D-1107-21 — Une banque inconnue** de la demande : `404 SUIVI_BANQUE_INTROUVABLE` ; un complément inconnu : `404
  COMPLEMENT_INTROUVABLE`. Le port `SuiviDesBanques` de 1105 a son implémentation réelle : une banque est « suivie »
  dès qu'elle a quitté `A_REMETTRE` dans la version courante.
- **D-1107-22 — La lecture** (`GET /suivi`) rend l'état du dossier, la banque choisie, et par banque : état, remise,
  compléments, comité, réponse, offre calculée (mensualité, intérêts, assurance, coût total, coût pour 1 000 000, reste à
  financer), `etatAvantNonRetenue`, les gestes permis et la suite des pas (geste, depuis, vers, auteur, date, motif).
- **D-1107-23 — La lettre de la banque et les pièces des compléments** se déposent avec la cible `REPONSE_BANQUE`,
  `cibleId` = la banque (remise faite : sinon `404 CIBLE_INTROUVABLE`) ; elles restent ouvertes après le brouillon
  (cibles de suivi, 1104). `PIECE_EXIGENCE` reste fermée après le brouillon : elle changerait le dossier figé.
- **D-1107-24 — Le contrat** : les routes de D-1107-8 ; refus neufs : 404 `SUIVI_BANQUE_INTROUVABLE`,
  `COMPLEMENT_INTROUVABLE` ; 409 `ETAT_BANQUE_INTERDIT`, `DOSSIER_NON_PRET`, `DOSSIER_NON_MODIFIABLE_SUIVI`,
  `AUCUNE_OFFRE_A_CHOISIR`, `CHOIX_DEJA_FAIT`, `CHOIX_VERROUILLE`, `TRANSITION_PAR_BANQUE`, `AUCUN_CHOIX` ; 422
  `OFFRE_INCOMPLETE`, `DATE_INCOHERENTE` ; repris : `VERSION_FIGEE_ABSENTE`, `VERSION_FIGEE_PERIMEE`, `PROFORMA_EXPIRE`,
  `MOTIF_REQUIS`, `CONFLIT_CONCURRENT`. `EtatFinancement` gagne `DECAISSE` (OpenAPI). Manifeste 0.11.0 : `GET /suivi` et
  `GET /suivi/comparatif` dans `routesLectureSeule` ; aucun droit neuf, aucun fait. Fichiers communs (D-L8-1) : la copie
  du manifeste et `ORIGINE.json`, les comptes de contrôleurs gardés ; aucune dépendance, aucune migration.

## Critères d'acceptation

- **AC-1** : chaque ligne de la machine par banque est éprouvée (permise et interdite) ; la table du dossier 7 × 7 aussi ; mutation
  sur la garde de chaque effet (première remise, choix, refus général).
- **AC-2** : les valeurs de référence de D-1107-5 sont reproduites au franc (mensualités 573 958 et 664 286, intérêts 5 549 992
  et 3 914 306, coûts totaux 6 033 992 et 4 394 306, coûts pour 1 000 000 274 272 et 219 715), écrites en dur dans le test.
- **AC-3** : un choix range les autres banques en `NON_RETENUE` et ouvre `ACCORDE` en **une seule écriture** ; deux choix
  simultanés : un seul passe (`CONFLIT_CONCURRENT`) ; annuler le choix restitue les états d'avant.
- **AC-4** : la première remise fait passer le dossier `REMIS` ; aucune transition manuelle vers `REMIS`, `ACCORDE`, `REFUSE` n'est
  acceptée ; toutes les banques refusées font passer le dossier `REFUSE`.
- **AC-5** : sans version figée à jour de la banque, ou avec un pro forma expiré, la remise est refusée avec le code nommé.
- **AC-6 (upload et voir)** : la lettre de réponse d'une banque se téléverse (cible `REPONSE_BANQUE`, contrat D-1104-9), se **voit**
  en aperçu dans l'application, se télécharge.
- **AC-7** : la migration est rejouable ; les versions archivées se relisent telles qu'elles étaient ; droits (remettre, répondre,
  choisir = valider ; fournir un complément = préparer) et portée comme 1083 ; contrat publié, typé dans l'OpenAPI, annoncé dans
  « ⚠ Contrats » avant le code.

## Livraison (2026-12-02) — groupe C, lot 8, n° 13

`prospera-bilan-service` #207 (`dev` `fdda198`, départ `599f723`), quatre commits rejoués ; annonce « ⚠ Contrats » et
« ⚠ Communs » avant le code et la fusion (docs #1221, `main` `7aa7602`).

- **Conforme à D-1107-1 → 24.** Précisions :
  - **D-1107-25** — le schéma OpenAPI de la comparaison s'appelle `ComparatifOffresDto` (`ComparatifDto` est déjà celui
    des états consolidés : la garde d'unicité des schémas l'a relevé sous Node 24).
  - **D-1107-26** — l'annulation du choix juge l'état du dossier avant la banque retenue : un dossier qui n'est pas
    `ACCORDE` répond `AUCUN_CHOIX`, même si une banque y était retenue (données incohérentes).
  - **D-1107-13, en chiffres** — deux trésoreries du prévisionnel gagnent le franc des arrondis, parce que le moteur
    calcule désormais au centime et n'arrondit au franc qu'à la sortie : la trésorerie centrale de 2027 passe de
    4 891 155 à **4 891 156**, et la prudente de 2028 de −3 679 017 à **−3 679 018**. Les autres références ne bougent
    pas : 765 910, 2 772 076, 2 006 166, 250 000 / 731 891 / 7 239 405, soutenable 22 284 000. La devise du
    prévisionnel servie par `GET …/indicateurs` porte l'exposant 0, puisque ses montants sont en francs. Les textes
    d'avertissement du moteur gardent leurs montants en unités mineures : seuls les nombres sont convertis. Une
    version figée avant le déploiement passera « périmée », parce que l'empreinte de ses données change.
  - **Les routes du financement dont les montants changent** (sous `…/financements/{financementId}`, montants tirés
    des états du Bilan, désormais en francs) :
    - `GET hypotheses/suggestions` ;
    - `POST projection/depuis-historique` (le jeu créé est rangé en unités mineures) ;
    - `GET hypotheses/credibilite` ;
    - `GET montant-soutenable`, `POST` et `DELETE montant-soutenable/appliquer` ;
    - `POST simulations/differe` ;
    - `POST projection/prudent`, `GET scenarios/comparaison` ;
    - `GET indicateurs` (projection, dette, apports, `detteBase`, plan de financement) ;
    - `GET tresorerie-mensuelle`, `POST tresorerie-mensuelle/export` ;
    - `POST documents-generes/{type}`, `GET documents-generes/{docId}`, `POST documents-generes/{docId}/rendus` ;
    - `GET banques/{banqueId}/dossier`, `POST …/generer` et `…/figer`, `GET …/pdf` et `…/xlsx` (historique, analyse
      `MONTANT`, prévisionnel, aides).

    Ne changent pas : les saisies du cabinet (projet, emprunts, garanties, banques, exigences, offres des banques).
- **Preuves** :
  - unitaires neufs :
    - `suivi/suivi.spec.ts` (1 366) : la machine par banque, triplet par triplet ; le choix et son annulation ;
      chaque effet sur le dossier, aux deux bords ; les valeurs de la maquette écrites en dur (573 958 et 664 286 ;
      5 549 992 et 3 914 306 ; 6 033 992 et 4 394 306 ; 274 272 et 219 715) ; les arrondis demi vers le haut ; les
      gestes permis ;
    - `suivi/suivi-financement.service.spec.ts` (34) ;
    - `financement.etats.spec.ts` : la table 7 × 7, chaque couple manuel, effet ou interdit ;
    - `unites-des-etats.spec.ts` (17) : la liste des 20 chemins non convertis d'une vraie projection, figée ;
  - e2e : le suivi sur le vrai assemblage du dossier pour la banque. Cinq tests : banque par banque, le parcours
    entier avec le comparatif au franc, la lettre téléversée, vue et relue, le choix et son annulation ; toutes les
    banques refusent ; la correction archive le suivi ; les droits. Plus le contrat OpenAPI. La table 7 × 7 est
    éprouvée par HTTP dans `financement.e2e-spec.ts`. Les états sont semés en centimes et sortent en francs dans
    l'historique, l'analyse, les aides et le dossier pour la banque ;
  - Node 24 (image `verification`) :
    - e2e : 53 suites (4 040) sur `eba9968` ;
    - unitaires : 1/2 à 203 suites, avec la garde d'unicité des schémas en échec, corrigée par D-1107-25 et rejouée ;
      2/2 à 202 suites (6 852 réussis, 3 sautés) ;
    - e2e rejouées : 5 suites (888) ; invariant de portée 7/7 ;
    - rejeu final sur `58b7340` : e2e 4 suites (922), unitaires 1/2 203 suites (8 043 réussis, 6 sautés) ;
  - mutations 34/34 tuées : 33 de la passe, dont 5 réécrites parce qu'elles ne compilaient pas, plus les deux
    survivantes M24 et M30b, tuées par des tests ajoutés. L'unité des montants compte 25/25 mutations tuées ;
  - **pile grp-c** : bilan (image de la branche), le VRAI document-service (95a9466) et Mongo réel. **26/26**
    contrôles OK :
    - un suivi lu sans migration ;
    - `DOSSIER_NON_PRET` ;
    - les quatre `TRANSITION_PAR_BANQUE` ;
    - `VERSION_FIGEE_ABSENTE` pour cette banque seule ;
    - la lettre refusée avant la remise ;
    - un dossier d'avant 1107, sans compteur : complément, fourni, comité, accord et contre-proposition ;
    - le comparatif au franc ;
    - la lettre rangée chez D, vue et relue à l'identique ;
    - le choix, le dossier `ACCORDE` avec son accord, l'annulation ;
    - deux choix simultanés : un seul passe (`CHOIX_DEJA_FAIT`) ;
    - la piste d'audit en base ;
    - aucun jeton de service dans les journaux.
- **Verrou** : 03:28 → 03:39 (Node 24, passe 1), 03:41 → 03:55 (passe 2 et pile), 04:03 → 04:14 (rejeu final et
  pile). Rendu par `trap`, aucun conteneur `grp-c`. Le verrou était libre à chaque prise.
- **Ouvert** :
  - → B : recopie de 0.11.0 au catalogue (groupée, SHA envoyé).
  - → A : les montants des états sont désormais en francs dans les routes listées ci-dessus (FE-142, FE-152 → 157).

## Correctif du 2026-12-23 (trouvé en codant FE-155) — la pièce d'un complément, la saisie corrigée, compléments et comité

Codé dans `prospera-bilan-service`, branche `c-financement-fe155` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1107-27 — La pièce d'un complément a sa place** (amende D-1107-23) : cible `COMPLEMENT`, `cibleId` = le complément, acceptée dès
  qu'il existe, quel que soit l'état de la banque (`404 CIBLE_INTROUVABLE` sinon) ; un seul fichier courant. `GET /suivi` rend `piece`
  (nom, type, taille, version, date et auteur du dépôt) sur chaque complément. Avant, elle remplaçait la lettre de la banque.
  `REPONSE_BANQUE` reste la lettre (AC-6). Les pièces déjà déposées dessous n'ont pas bougé et se lisent : rien ne dit à quel
  complément elles répondent, aucune reprise ne le devine.
- **D-1107-28 — Compléments et comité** (amende la table, D-1107-16, D-1107-20) : `EN_COMITE` → `COMPLEMENTS_DEMANDES` ;
  `COMPLEMENTS_DEMANDES` → `ACCORD`, `REFUS`, `CONTRE_PROPOSITION` (le complément reste non fourni). Le dernier complément fourni ramène la
  banque à `EN_COMITE` si le comité est noté, à `REMIS` sinon. Demandé après le comité, un complément ne le précède pas ; la réponse
  ne précède ni la remise, ni le comité, ni le dernier complément demandé.
- **D-1107-29 — Corriger une saisie** (droit `valider`, corps et contrôles des `POST`) : `PUT …/suivi/{banqueId}/remise` tant que la banque
  est `REMIS` ; `PUT …/suivi/{banqueId}/reponse` tant qu'elle est `ACCORD`, `CONTRE_PROPOSITION` ou `REFUS`. Même type : l'état ne bouge pas
  (une contre-proposition acceptée reste `ACCORD`) ; autre type : la banque passe à ce type, avec les effets de D-1107-14. Un pas
  `REMISE_CORRIGEE` ou `REPONSE_CORRIGEE` porte `correction: { avant, apres }`, son auteur et sa date. Rien de changé : 200, aucun pas. La
  remise corrigée ne dépasse pas le premier complément demandé ni le comité (`422 DATE_INCOHERENTE`, `details.auPlusTard`).
  L'offre retenue ne se corrige pas (`409 ETAT_BANQUE_INTERDIT`) : une condition levée et un décaissement en dépendent.
- **D-1107-30 — Les conditions suivent l'offre corrigée** : un libellé gardé garde sa condition (identifiant et pièce), un neuf reçoit un
  identifiant neuf, les conditions ajoutées restent ; 20 au plus (`422 CONDITIONS_TROP_NOMBREUSES`).
- **D-1107-31 — Un visa posé depuis la saisie ferme sa correction** : `409 CORRECTION_VERROUILLEE` (`details.raison: VISA`, `version`,
  `viseLe`) quand le visa le plus récent de cette banque est postérieur à la remise ou à la réponse qui se corrige. Un visa
  d'avant la remise, le cas ordinaire (STORY-1241), ne porte pas sur la réponse de la banque : il ne bloque rien. L'écriture vérifie
  aussi qu'aucun visa n'est passé depuis la lecture. `gestesPermis` gagne `CORRIGER_REMISE` et `CORRIGER_REPONSE`, absents quand la
  correction serait refusée.
- **D-1107-32 — Un refus noté par erreur se corrige** (amende « États finaux » et D-1107-8 ; aucun critère d'acceptation ne dit le
  contraire) : `REFUS` → `REFUS` (motif, date), `ACCORD`, `CONTRE_PROPOSITION`, par la même route, avec le même pas `REPONSE_CORRIGEE`. La
  demande `REFUSE` parce que toutes les banques refusaient redevient `REMIS` dès que l'une ne refuse plus (transition écrite, motif
  « Le refus d'une banque, noté par erreur, a été corrigé. ») ; c'est la seule écriture admise dans une demande `REFUSE`. Si le client a
  retenu l'offre d'une autre banque : `409 CORRECTION_VERROUILLEE` (`details.raison: CHOIX`), annuler d'abord le choix.
  `DECLINEE` reste sans sortie : c'est une décision du cabinet, pas la saisie d'une réponse.
- **AC-8** : la pièce d'un complément ne touche pas la lettre de la banque ; chaque ligne neuve de la machine est éprouvée ; une
  correction garde l'ancienne et la nouvelle valeur ; après un visa posé depuis la saisie, une offre
  retenue ou un décaissement, elle est refusée ; un refus corrigé rouvre la demande `REFUSE`.

## Hors périmètre

- Les conditions préalables et le décaissement (STORY-1108).
- La transmission à la banque par Prospera : jamais (D-SC-2) ; le cabinet remet le dossier lui-même.
- Le rappel automatique d'une banque qui ne répond pas, la relance du client : à nommer plus tard.
- Le moteur de négociation (contre-contre-proposition) : une contre-proposition s'accepte ou se décline.

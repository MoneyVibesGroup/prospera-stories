# STORY-1348 : les signaux de fraude et le score à quatre niveaux

Status: code (poste 2). Fiche et contrat écrits le 2026-12-25, avant le premier commit de code.

**Complexité :** forte (dire ce qui n'a pas pu être calculé, paramétrer sans code, ne rien changer au dossier)

**Épic :** EPIC-212 (le recours et la fraude). **Dépôt :** `prospera-sinistres-service` (dossier neuf `fraude/`). Aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 9 du poste 2, n° 4, PR empilée sur `MNV-1347`. **Dépend de :** 988 (dossier), 1000 (déclaration), 1001 (recevabilité), 1013 (évaluation), 1293 (offres), 1004 (portée), 1324 (journal).
**Ancrage :** FR-127, FR-128, H-098, AD-4, AD-8.

---

## Pourquoi

La détection est un filet, pas un juge : le serveur calcule un score et l'explique ; il ne refuse rien et ne suspend rien. La revue humaine (1349) et la suspension (1350) viennent après.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Les neuf signaux de FR-127 avec leurs poids ; chacun a code, libellé, poids, détail chiffré, source (police, journal, portefeuille) | tests, mutations |
| AC-2 | Trois états : présent, absent, **non calculé** avec sa raison ; une source illisible n'est jamais « absent » ; le score dit `partiel` | tests, mutations |
| AC-3 | Score = somme des poids présents, plafonnée à 100 ; `NORMAL` < 20 ≤ `ATTENTION` < 45 ≤ `SUSPECT` < 70 ≤ `BLOQUE` (44, 45, 69, 70 prouvés) | tests, mutations |
| AC-4 | Poids, seuils et signaux sont des paramètres : changer un seuil ou un poids change le score ; un signal ajouté ou retiré par la compagnie vaut sans changement de code | tests, e2e |
| AC-5 | Recalcul après chaque écriture du dossier (et des dossiers qui partagent police, immatriculation, téléphone ou bénéficiaire), chaque nuit sur les dossiers vivants, et à la demande ; chaque calcul garde sa date ; l'historique garde chaque changement | tests, mutations |
| AC-6 | Lecture : `GEST`, `RESP`, `DG`, `DT`, `AUD`, dans leur portée ; personne d'autre (assuré, courtier, accueil, comptabilité) ; lecture tracée, refus tracé | tests, e2e, mutations |
| AC-7 | **Aucun effet sur le dossier** : ni statut, ni version, ni `signauxBloquants`, ni audit, ni fait Kafka ; aucun message sortant | tests, invariant, mutations |

## Décisions retenues par défaut (contestables)

- **D-1348-1** : un signal est une **règle paramétrée** parmi six types : `CONTRAT_NON_ACTIF`, `DELAI_ENTRE`, `ORDRE_DES_DATES`, `REPETITION`, `MONTANT_ATYPIQUE`, `VALEUR`. La compagnie publie une nouvelle version de ses paramètres par une route (`DG`, `DT`, motif écrit, ajout seul) ; sans version propre, `fraude-2026.1.json`. Un type de règle neuf demande du code ; un signal neuf d'un type connu n'en demande pas.
- **D-1348-2** : contrat. « Pas en vigueur » se lit d'abord dans la recevabilité du dossier (calculée par `assurance`), sinon dans la lecture de la police. La date de prise d'effet n'est lue que par `GET /api/v1/assurance/polices/{numero}` avec le jeton de l'agent, lors d'un **recalcul demandé** ; la lecture est gardée avec sa date et resservie aux calculs automatiques. Jamais lue : `SINISTRE_PRECOCE` « non calculé ».
- **D-1348-3** : le portefeuille compté est celui des dossiers de Prospera de l'organisation, dossier jugé compris, **tous statuts** (un dossier rejeté ou sans suite compte). Les sinistres connus du seul logiciel de la compagnie ne sont pas comptés (ils n'ont qu'une empreinte).
- **D-1348-4** : coût moyen de la branche = moyenne des évaluations arrêtées des **autres** dossiers de la branche ; sous 5 évaluations (paramètre), « non calculé ». Déclenchement strictement au-delà de 4 fois.
- **D-1348-5** : « plus de 45 jours » : 46 déclenche, 45 non ; « 0 à 30 jours » : bornes comprises ; jours calendaires au fuseau de la compagnie.
- **D-1348-6** : donnée absente du dossier (police, immatriculation d'un sinistre automobile, téléphone, bénéficiaire, évaluation) : « non calculé ». Sans véhicule sur un sinistre non automobile : « absent ».
- **D-1348-7** : historique en **ajout seul** quand le résultat change (score, niveau, état ou détail d'un signal, version des paramètres) ; un calcul identique met seulement à jour la date de dernier calcul.
- **D-1348-8** : « dossiers vivants » = tous les statuts non terminaux, `REGLE` compris. La nuit : 02 h au fuseau de la compagnie.
- **D-1348-9** : le détail d'un signal ne porte que des comptes, des jours et des montants : ni nom, ni téléphone, ni référence d'un autre dossier, aucune donnée de santé.
- **D-1348-10** : le fait `sinistres.fraude.signalee@1`, déclaré au manifeste, n'est pas publié : son schéma n'existe pas et personne ne le lit avant la revue (1349).

- **D-1348-11** : les clés rapprochées sont tenues dans une collection à la détection (`sinistres_fraude_traits`) ; avant tout compte à l'unité, les dossiers jamais indexés le sont. Après une écriture, au plus 100 dossiers liés sont recalculés tout de suite ; la nuit reprend le reste.
- **D-1348-12** : le recalcul après écriture passe par le port de planification des échéances (`PlanificationAvecSignaux`) : `dossiers/` n'est pas modifié pour cela. La commande n'attend pas le calcul.

## Questions au PO (défaut appliqué)

- **Q-PO-1348-1** : un dossier `SANS_SUITE` ou `REJETE` compte-t-il dans les répétitions ? *Défaut : oui (D-1348-3).*
- **Q-PO-1348-2** : un téléphone de courtier partagé par ses assurés doit-il être écarté de `TELEPHONE_PARTAGE` ? *Défaut : non, la règle de FR-127 s'applique telle quelle.*
- **Q-PO-1348-3** : le gestionnaire voit-il le détail chiffré des signaux ? *Défaut : oui (FR-128 : le niveau et le score sont visibles du gestionnaire ; seul le détail de la revue lui est fermé).*
- **Q-PO-1348-4** : qui change les paramètres ? *Défaut : `DG` et `DT`.*

## Contrat

Routes sous `/api/v1/sinistres/fraude`, `roleExerce` obligatoire et présent dans le jeton, `Cache-Control: no-store`.

| Route | Rôles | Rend |
|---|---|---|
| `GET dossiers/{dossierId}` | `GEST` `RESP` `DG` `DT` `AUD` | `{dossierId, reference, calcule, actuel?: {score, niveau, partiel, calculeLe, declencheur, versionDesParametres, contratLuLe?, signaux: [{code, libelle, poids, source, etat: PRESENT\|ABSENT\|NON_CALCULE, detail}]}, historique: [{depuis, calculeLe, declencheur, score, niveau, versionDesParametres, presents[], nonCalcules[]}]}` |
| `POST dossiers/{dossierId}/recalcul` `{roleExerce}` | les mêmes | la même vue, après lecture de la police avec le jeton |
| `GET parametres` | `RESP` `DG` `DT` `AUD` | `{enVigueur: {version, niveaux, populationMinimale, signaux, publieLe?, par?, motif?}, versions[]}` |
| `POST parametres` `{roleExerce, motif, niveaux, populationMinimale, signaux}` | `DG` `DT` | la version publiée (`org-<n>`) |

**Refus :** `DROIT_INSUFFISANT` (403), `DOSSIER_INTROUVABLE` (404, hors portée compris), `PARAMETRES_INVALIDES`, `MOTIF_ECRIT` (400), `ETAT_PERIME`, `PERIMETRE_TROP_VASTE` (409).

**Collections neuves** (préfixe `sinistres_fraude_`) :

| Collection | Contenu | Index |
|---|---|---|
| `sinistres_fraude_traits` | les clés rapprochées d'un dossier (police, immatriculation, téléphone, noms normalisés, dates, montant), la lecture de la police | unique `(organisationId, dossierId)` ; `(organisationId, cles.police)`, `…immatriculation`, `…telephone`, `…beneficiaire`, `(organisationId, branche)` |
| `sinistres_fraude_scores` | un score par changement | unique `(organisationId, dossierId, rang)` |
| `sinistres_fraude_parametres` | les versions de la compagnie | unique `(organisationId, numero)` |

**File BullMQ :** `sinistres-fraude` (balayage de nuit). **Journal des consultations :** écran `FRAUDE`. **Manifeste :** les deux lectures en lecture seule. **Aucun fait Kafka.**

## Demandes et « non disponible »

| Donnée | Demande à |
|---|---|
| date de prise d'effet sans action d'un agent : publier `assurance.police.changed@1` (déclaré au manifeste, sans schéma) ou la rendre dans la recevabilité | groupe C (`assurance`) |
| sinistres connus du seul LC (police, immatriculation, téléphone) | `liaison-assureur` / reprise |

## Hors story

La revue humaine et sa file (1349) ; `signauxBloquants`, suspension, escalade (1350) ; bandeau de la fiche et écrans (`prospera-app`) ; graphe de liens (FR-132) ; publication du fait.

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). Sinistres PR #51 (`MNV-1348`, tête `5bb2aea`, base `MNV-1347`), non fusionnée.

**Ce qui est livré** (`src/modules/sinistres/fraude/`) : les neuf signaux en règles paramétrées, le score plafonné et ses
quatre niveaux, l'historique, les quatre routes, la version des paramètres par compagnie, la lecture de la police, le
balayage de nuit, le recalcul après écriture, trois collections. Hors du dossier neuf : module, manifeste (`4c7f67d3`),
écran `FRAUDE`, file `sinistres-fraude`, `DepotDossiers.organisationsAvecDossiers()`.

**Trouvé et corrigé à la source pendant le code :**

- le rattrapage du portefeuille indexait le dossier neuf avant la comparaison de ses clés : ses voisins n'étaient pas
  recalculés ;
- la conversion implicite de la validation transformait chaque signal publié en tableau : la route refusait tout
  (vu par l'e2e seul, `@Type(() => Object)`).

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite) :

- suite complète après le dernier correctif, avec une doublure hors dépôt du module Kafka natif : 2 577 passés, 0 échec,
  1 sauté sur 2 578 (119 suites sur 119 exécutées) ; e2e avec la même doublure : 60/60 ;
- 87 tests neufs dans `fraude/*.spec.ts` (MongoDB compris) et 3 dans `test/fraude.e2e-spec.ts` ; la suite en compte 192
  de plus, car trois de ces fichiers importent `recherche.spec` et rejouent ses 35 tests ;
- sur MongoDB réel, les scores sont identiques à ceux calculés en mémoire ; balayage de 200 dossiers en 2,0 s ;
- après le dernier commit (commit du manifeste cité) : 2 576 passés, 1 en échec, 1 sauté ; l'échec est un délai dépassé de
  `dossiers.service.spec` sous charge, rejouée seule : 300/300 ;
- 62 mutations, 62 rouges (trois survivaient à la première passe : détail changé à score égal, refus d'`assurance`,
  heure de nuit ; leurs tests sont ajoutés) ;
- `tsc`, eslint, prettier sur les fichiers touchés et `nest build` propres.

Sans la doublure (`npm test`, sous charge), 4 suites rouges : les 2 de câblage (module Kafka absent sous win32) et
`dossiers.service.spec` et `recherche.mongo.spec` (délais dépassés ; vertes dans la passe avec doublure).

**Reste au poste 1** : `docker compose up` (câblage `FraudeController`, `FraudeService`, `BalayageDeNuit`,
`PlanificationAvecSignaux`, trois modèles, la file `sinistres-fraude`) ; suites de câblage et Kafka sans doublure ; le
balayage sur un vrai Redis ; un recalcul avec une police lue chez `assurance` ; mesure à volume ; rebase de la pile
jusqu'à #50 puis #51 (l'empreinte du manifeste change).

**Limites**

- Sans recalcul demandé par un agent, la prise d'effet n'est pas connue : `SINISTRE_PRECOCE` reste « non calculé ».
- `MONTANT_ATYPIQUE` des autres dossiers d'une branche ne bouge qu'à la nuit.
- Au-delà de 50 000 dossiers, la détection ne compte plus (refus `PERIMETRE_TROP_VASTE`, journalisé).
- La santé de la file `sinistres-fraude` n'est pas suivie par la sonde (seule `sinistres-echeances` l'est).


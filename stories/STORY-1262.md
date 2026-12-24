# STORY-1262 : SYCEBNL, budget par projet et par ligne, engagements, tableau d'exécution budgétaire

Status: done — 2026-12-19 (fiche écrite le 2026-12-17 **avant le code**, docs #1535 ; codée par le poste 2,
`REGLES-DES-GROUPES.md` §1.11 ; intégrée par le poste 1 : bilan-service #231 → `dev` `dcbf0e5`). La réserve de Fable sur
Q-PO-1237-1 est appliquée ici (voir « Livraison (poste 1) ») : `valider` refuse sur `figeable.ok`, et le tableau est scellé
dans la liasse figée et joint à l'export.

**Épic :** EPIC-284 (`epics-sycebnl-2026-12-09.md`). **Points :** 8. **Lot :** 10 (plan §5.3, n° 35, prise en avance).
**Dépôt :** `bilan-service` seul, module `ebnl` (D-L9-4). **Dépend de :** STORY-1234 (projets de développement ; bilan-service
#225, `dev` `bfe0ef8`, fusionnée) ; STORY-1235 (patron du module `ebnl`) ; lit les jeux d'états de STORY-1232 à 1234.
**Débloque :** FE-189 (écran « Exécution budgétaire » du projet, « Budget et exécution » de l'association), STORY-1237
(liasse figée : elle fige et exporte l'état), STORY-1238 (recette). **Hors 1262 :** 1263 (bailleurs), 1264 (contributions
en nature), 1237 (gel de la liasse).

**Sources** (`prospera-stories/referentiels/`) : `acte-sycebnl-articles.json` (**art. 4** : le tableau d'exécution
budgétaire fait partie du jeu des projets, « un tout indissociable » ; **art. 12** : « le budget de l'exercice, les
décaissements, les engagements non encore payés, les réalisations, le crédit disponible du budget et l'exécution du budget
en valeur relative ») ; `etats-sycebnl-projets-smt.json` (JO OHADA du 22 février 2023, **p. 399** le tableau, repris en
**note 24 p. 429** : colonnes 1 « Budget de l'exercice », 2 « Décaissement », 3 « Engagement », 4 = 2 + 3 « Réalisation »,
5 = 1 − 4 « Crédit disponible », 6 = 4 / 1 « Exécution budget (%) » ; lignes libres « suivant la nomenclature budgétaire du
projet », ligne `TOTAL` sans code ; **le JO n'imprime aucune correspondance comptes → colonnes 1, 2, 3**) ;
`sycebnl-amorce.json` (`tableauExecutionBudgetaire` : formules du guide d'application p. 36, application 22, **non
confirmées par le JO**) ; maquette FE-188 / FE-189 et arbitrages de Fable du 16/12 (Q-PO-189-1 → 4) ; tableau
emplois-ressources de 1234 (table des comptes par poste, `etats-sycebnl-projets-1.0.json`).

## Pourquoi

L'art. 4 donne à un projet de développement un tableau d'exécution budgétaire ; 1234 a servi les autres états du jeu et
laissé celui-ci, qui demande un budget saisi. Le bailleur lit là ce qui était voté, ce qui a été payé, ce qui est engagé
sans l'être encore et ce qui reste. Une association en tient aussi un (note 35) quand elle a un budget. Aujourd'hui, ni
budget ni engagement n'existent dans Prospera.

## Décisions retenues par défaut (contestables)

- **D-1262-1 — Deux collections dans `ebnl`, une route de lecture de l'exécution.** `ebnl_budgets` (un document par
  exercice et par version, **append-only** : la version courante est la plus haute, les précédentes restent, avec leur
  auteur) et `ebnl_engagements`. Routes sous `/api/v1/dossiers/:dossierId/ebnl/…`, gardées comme le registre des
  donateurs (jeton, rôle `TENANT_ADMIN` ou `TENANT_USER`, accès au bilan, portée du dossier). Un dossier qui n'est pas
  `EBNL` (ou inconnu du read-model) → `409 BUDGET_HORS_EBNL`. Les deux familles ont un budget : le projet (note 24), l'association
  (note 35). Les deux collections entrent aux plans C13 d'effacement et d'export. **Aucun droit neuf** : les rôles du
  registre suffisent (le collaborateur saisit ; le gel reste le geste de l'associé, 1237).
- **D-1262-2 — Le budget : des lignes, chacune portant ses comptes (Q-PO-189-1, confirmée par Fable).**
  `PUT …/budgets/{exercice}` remplace le budget par une version complète : `lignes: [{ code, libelle, comptes, montant }]`.
  `exercice` est le libellé d'exercice des jeux d'états (`jeu.exercice`). Règles, refus `422 BUDGET_LIGNE_INVALIDE` avec
  `details: [{ index, champ, raison }]` : `code` unique dans le budget (`^[A-Z0-9][A-Z0-9._-]{0,19}$`, jamais préfixé `SANS-`,
  réservé aux lignes déduites de D-1262-5) ; `libelle` 1 à 120 caractères ; `montant` entier ≥ 0 (même unité que les états :
  unités mineures × 100) ; `comptes` : 1 à 20 racines, chacune **un numéro du plan SYCEBNL**, des **classes 2, 6 et 8
  seulement** (Fable) ; **un compte ne porte qu'une ligne** : deux racines égales ou emboîtées (`62` et `6252`), dans la
  même ligne ou dans deux lignes, sont refusées (Fable) ; au plus 200 lignes. Une ligne qui porte des engagements ne se
  retire pas (`LIGNE_ENGAGEE`). Version courante `n` → `n + 1` (index unique `(exercice, version)` : une course perdue →
  `409 BUDGET_CONCURRENT`). `GET` rend `{ exercice, lignes: [{ code, libelle, comptes, poste, montant }], version,
  modifieLe, modifiePar }` ; aucun budget → `404 BUDGET_INTROUVABLE` (état « aucun budget » de l'écran).
- **D-1262-3 — Le poste d'une ligne se déduit des comptes (Q-PO-189-1).** Chaque compte du plan a une destination au
  tableau emplois-ressources de 1234 (`FE`…`FL` immobilisations, `FM`…`FS` fonctionnement). Le `poste` d'une ligne est le
  poste unique de ses comptes ; à cheval sur plusieurs postes (ou sur aucun) → `poste: null`, accepté, contrôlé au total
  (Fable). La table est une constante du module, **gardée par une spec qui la compare au paquet** `etats-sycebnl-projets@1.0`
  (classes 2, 6 et 8 des lignes `EMPLOI`, dans les deux sens) : un écart de l'un à l'autre fait rougir la spec.
- **D-1262-4 — Les engagements (Q-PO-189-4, changée par Fable).** `{ id, exercice, piece, date, tiers, ligneCode, nature:
  CONTRAT | BON_DE_COMMANDE, montant, soldeLe | null }`. `GET …/engagements?exercice=` ; `POST` ; `PATCH …/{id}` (dont
  `soldeLe`, le jour où l'engagement est facturé) ; `DELETE …/{id}`. `422 ENGAGEMENT_INVALIDE` : ligne inconnue du budget de
  l'exercice, montant non entier ou ≤ 0, date ou `soldeLe` hors `AAAA-MM-JJ`, `soldeLe` avant `date`, champ vide ;
  `404 ENGAGEMENT_INTROUVABLE`. Un engagement ne se saisit que sur une ligne du budget de **son** exercice.
- **D-1262-5 — Le tableau d'exécution : les colonnes 1 → 6, lues sur le serveur.** `GET …/execution-budgetaire?jeuEtatsId=`
  lit le jeu d'états (ses soldes N et N-1 sont ceux du jeu, quel que soit son statut), le budget et les engagements de
  l'exercice du jeu. Pour chaque ligne :
  1. **Budget** = le `montant` voté.
  2. **Décaissement** = pour chaque compte du plan rattaché à la ligne par sa racine, `Δ` comme au tableau emplois-ressources
     (1234, D-1234-4) : classe 2 (hors `28`, `29`) : solde net (débit − crédit) N − N-1 ; classes 6 et 8 : solde net N ;
     seuls les comptes que le tableau emplois-ressources range en **emploi** comptent (donc ni `603`, `68`, `69`, `659`,
     `679`, `839` : dotations, variation de stocks, non-valeurs). Sans balance N-1 : ouverture supposée nulle, comme 1234.
  3. **Engagement** = Σ des engagements de la ligne **non soldés à la clôture** (`soldeLe` vide, ou après la fin de
     l'exercice du jeu). Un engagement soldé est dans le solde fournisseur (ligne suivante), il ne compte pas deux fois.
  4. **Réalisation** = 2 + 3 ; 5. **Crédit disponible** = 1 − 4 (négatif tel quel) ; 6. **Exécution** = 4 / 1 en **dixièmes
     de pour cent** (`executionDixiemes`, arrondi au dixième le plus proche, entier : 963 = 96,3 %), `null` quand le budget
     vaut 0 (jamais une division par zéro).
  Un **dépassement** (réalisation > budget) est montré tel quel et ne bloque rien (Q-PO-189-3, art. 12) : `depassement: true`.
  - **Fournisseurs, non ventilé** (Q-PO-189-4) : `40` (hors `409`), `481` et `409` ne portent jamais une ligne
    budgétaire ; ils vont sur une rangée des totaux, `fournisseursNonVentiles: { decaissement, engagement }` :
    décaissement = (solde créditeur N-1 − N) de `40` (hors `409`) et `481`, plus (solde débiteur N − N-1) de `409` (guide
    p. 36) ; engagement = solde créditeur N de `40` (hors `409`) et `481`. Le total de chaque colonne les compte.
  - **Décaissements non rattachés** : un compte de classe 2, 6 ou 8 décaissé et sous aucune racine du budget n'est jamais
    perdu ni réparti d'office : il forme une ligne **déduite** `SANS-<poste>` (`budget: null`, `executionDixiemes: null`,
    `depassement: false`) par poste du tableau emplois-ressources, listée dans `lignesSansBudget` (les codes), et
    `decaissementsNonRattaches: { montant, comptes: [{ compte, poste, montant }] }` les détaille.
  - **Totaux** : `{ budget, decaissement, engagement, realisation, disponible, executionDixiemes, fournisseursNonVentiles }`
    (le décaissement et l'engagement comptent les lignes, les lignes déduites et le non ventilé).
  - **Contrôle** `controleEmplois` : face à l'emploi total (`GU`) du tableau emplois-ressources de la même liasse quand elle
    en a un (projet au système normal) : `{ emploisTableau, decaissementTotal, ecart, ok }` ; **l'écart est nommé, jamais
    absorbé** (les tiers `42`, `43`, `44`, `47`, que 1234 range dans les emplois et que la formule du guide ignore, le
    font apparaître). Informatif. Absent sans tableau emplois-ressources (association, projet au SMT).
- **D-1262-6 — La note 24 (projet) ou 35 (association) dit son état.** `note: { numero: 24 | 35, statut: SERVIE |
  A_COMPLETER | SANS_OBJET }` : `SERVIE` quand un budget existe et que rien n'est non rattaché ; `A_COMPLETER` quand
  `lignesSansBudget` n'est pas vide, ou, pour un **projet**, quand il n'y a aucun budget ; `SANS_OBJET` pour une
  association sans budget (Q-PO-189-2). **`figeable: { ok, motifs }`** (`AUCUN_BUDGET`, `DECAISSEMENTS_NON_RATTACHES`) dit si
  la liasse peut se figer pour ce motif : projet sans budget ou avec décaissement non rattaché → `ok: false` ; association :
  seul le non rattaché bloque, et seulement si un budget existe. **1262 ne refuse pas `valider`** (ce geste est dans le
  moteur de la liasse, STORY-1237) : il fournit le verdict, que 1237 applique.
- **D-1262-7 — Budget figé = lecture seule (`409 BUDGET_FIGE`).** Quand un jeu d'états de l'exercice (même libellé) est
  `VALIDE` ou `DEPOSE`, `PUT` du budget et `POST` / `PATCH` / `DELETE` des engagements sont refusés. La liasse figée et son
  exécution restent reproductibles : mêmes soldes (ceux du jeu), mêmes lignes, mêmes engagements. Une réouverture
  (`BROUILLON`) rouvre la saisie.
- **D-1262-8 — Contrat (annoncé au journal de C).** Six routes neuves (ci-dessus) ; deux collections neuves ; refus neufs
  `409 BUDGET_HORS_EBNL`, `404 BUDGET_INTROUVABLE`, `422 BUDGET_LIGNE_INVALIDE`, `409 BUDGET_FIGE`, `409 BUDGET_CONCURRENT`,
  `422 ENGAGEMENT_INVALIDE`, `404 ENGAGEMENT_INTROUVABLE`, `409 EXECUTION_HORS_SYCEBNL` (le jeu n'est pas sous
  `sycebnl`), `404 JEU_ETATS_INTROUVABLE` (existant). Montants entiers en unités mineures × 100. **Aucun DTO existant ne
  change** : `LiasseDto` n'est pas touchée (voir Q-PO-1262-1).
- **D-1262-9 — L'auteur est gardé (« par Prénom Nom partout »).** Chaque version de budget et chaque engagement garde
  `modifiePar` (le `sub` du jeton) et l'instant ; le backend ne stocke que l'identifiant, l'écran résout le nom.
- **D-1262-10 — Hors 1262.** Les états par bailleur et `FB` (1263) ; les contributions en nature (1264) ; le refus de `valider`
  sans budget, la liasse figée, son export PDF et XLSX (1237) ; les écrans (FE-189) ; une saisie de budget par import de
  tableur ; la clé de répartition des fournisseurs.

## Questions au PO (défauts appliqués, on avance)

- **Q-PO-1262-1 — L'exécution est une route à part, pas un champ de la liasse.** FE-189 écrit « dans le jeu d'états :
  `executionBudgetaire` ». Mais le module `bilan` ne peut pas lire le budget du module `ebnl` (`EbnlModule` importe
  `BilanModule` : un cycle), et le moteur de la liasse est pur (aucune lecture de base). *Défaut* : route
  `GET …/ebnl/execution-budgetaire?jeuEtatsId=` ; le champ `LiasseDto.projetEbnl.executionBudgetaire` n'existe pas ;
  1237 décide comment le geler (voir plus bas). Alternative : un jeton d'extension dans `bilan` (touche `bilan.module.ts`).
- **Q-PO-1262-2 — Le décaissement se lit des soldes, pas des mouvements.** La balance ne porte que des soldes ; le guide
  parle de « mouvement débit N ». *Défaut* : la grandeur de 1234 (solde net N pour les classes 6 et 8, variation pour la
  classe 2) ; un crédit sur un compte de charge (reprise, annulation) vient en déduction. À faire valider par l'expert.
- **Q-PO-1262-3 — `4811` et `4813`, `42`, `43`, `44`, `47`.** *Défaut* : tout `481` va au non ventilé (comme `40`) ; les
  tiers `42`, `43`, `44`, `47` ne sont pas dans la formule du guide : leur effet est l'écart nommé de `controleEmplois`.
- **Q-PO-1262-4 — Un engagement soldé après la clôture compte encore à la clôture.** *Défaut* : oui (`soldeLe` > fin de
  l'exercice) ; sans bornes d'exercice connues (`RAPPROCHEMENT_SANS_PERIODE` du registre), seul `soldeLe` vide compte.
- **Q-PO-1262-5 — La formule des colonnes 2 et 3 n'est pas dans le JO** (seuls 4, 5 et 6 y sont imprimées) : tout vient du
  guide d'avril 2023 (auteur non indiqué). La fiche l'écrit ; l'artefact garde sa mise en garde.

## Critères d'acceptation

1. **Hors EBNL** : un dossier `ENTREPRISE` (ou inconnu) reçoit `409 BUDGET_HORS_EBNL` sur chaque route ; rien n'est écrit.
2. **Saisie du budget** : une version complète s'enregistre (version 1, puis 2…) ; `GET` rend la dernière avec son auteur ;
   code en double, montant négatif ou non entier, compte hors plan, compte de classe 1, 3, 4, 5 ou 7, racines emboîtées
   (même ligne ou deux lignes), ligne sans compte → `422 BUDGET_LIGNE_INVALIDE` avec `index`, `champ`, `raison` ; retirer
   une ligne engagée → `422` `LIGNE_ENGAGEE` ; sans budget → `404 BUDGET_INTROUVABLE`.
3. **Engagements** : saisie, lecture par exercice, solde (`soldeLe`), suppression ; ligne inconnue, montant ≤ 0,
   `soldeLe` avant `date` → `422 ENGAGEMENT_INVALIDE` ; introuvable → `404`.
4. **Exécution (colonnes)** : le cas de la maquette : budget 154 750 000, réalisé 149 100 000 (96,3 %), une ligne en
   dépassement (crédit disponible négatif, `depassement: true`, ne bloque rien) ; la réalisation vaut décaissement +
   engagement, le crédit disponible budget − réalisation, l'exécution en dixièmes ; budget 0 : exécution `null`.
5. **Décaissement lu des balances** : classe 2 par variation (N − N-1), classes 6 et 8 par solde N ; une dotation `68` ou une
   variation de stock `603` ne compte pas ; sans N-1, ouverture nulle ; deux racines de la même ligne s'additionnent.
6. **Fournisseurs** : une dette `401` de 3 M n'entre sur aucune ligne ; elle est en engagement de la rangée « non ventilé » ;
   la dette payée entre l'exercice suivant en décaissement de cette rangée ; une avance `409` en décaissement.
7. **Non rattaché** : un compte décaissé sous aucune racine → ligne `SANS-<poste>`, `lignesSansBudget`, note `A_COMPLETER`,
   `figeable.ok: false` ; jamais réparti d'office.
8. **Engagements soldés** : un engagement soldé avant la clôture sort de la colonne 3 ; soldé après, il y reste.
9. **Note et gel** : projet sans budget → `A_COMPLETER`, `AUCUN_BUDGET` ; association sans budget → `SANS_OBJET`, figeable ;
   budget complet → `SERVIE`, figeable. Jeu `VALIDE` ou `DEPOSE` de l'exercice → `409 BUDGET_FIGE` sur PUT, POST, PATCH,
   DELETE.
10. **Contrôle** : projet au système normal : `controleEmplois` face à `GU`, écart nommé ; association : absent.
11. **Auteur** : chaque version et chaque engagement gardent `modifiePar` et l'instant.
12. **Cohérence** : la table des postes budgétaires égale celle du paquet (dans les deux sens) ; OpenAPI typée (`openapi.json`
    régénéré) ; plans C13 d'effacement et d'export, liste blanche des exports et invariant de portée à jour.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

`bilan-service`, **six routes neuves** sous `/api/v1/dossiers/{dossierId}/ebnl` : `GET|PUT /budgets/{exercice}`,
`GET|POST /engagements` + `PATCH|DELETE /engagements/{id}`, `GET /execution-budgetaire?jeuEtatsId=` ; deux collections
neuves (`ebnl_budgets`, `ebnl_engagements`, plans C13) ; refus nommés ci-dessus. Aucun topic, aucun paquet, aucun DTO existant
ne change. **→ A (FE-189, porté par C)** : l'exécution se lit à `GET …/ebnl/execution-budgetaire`, pas dans la liasse
(Q-PO-1262-1) ; `executionBudgetaire` ≙ `{ exercice, jeuEtatsId, lignes, lignesSansBudget, decaissementsNonRattaches, totaux,
controleEmplois | null, note, figeable }`.

## Rempart : aucun

## Preuves attendues

Specs pures (règles du budget, déduction du poste, colonnes de l'exécution, fournisseurs, non rattaché, engagements soldés,
taux en dixièmes), spec de cohérence avec le paquet, spec du service (dépôt simulé : hors EBNL, gel, versions, concurrence,
droits d'accès, auteur), spec du contrôleur ; invariants (plans C13, liste blanche, portée, OpenAPI) ; mutations des règles
neuves rouges sur l'assertion. Poste 2 : aucun Docker ; le MongoDB réel (index uniques, course de versions) reste à prouver
sur le poste 1.

## Ce que 1237 doit savoir

- **L'exécution n'est pas dans `LiasseDto`** (Q-PO-1262-1). Elle se reproduit exactement pour une liasse figée : mêmes soldes
  (ceux du jeu), budget et engagements verrouillés par `BUDGET_FIGE`. La fonction pure `produireExecutionBudgetaire`
  (`src/modules/ebnl/budget/execution-budgetaire.ts`) ne dépend d'aucun service Nest : entrées = soldes N et N-1, budget,
  engagements, fin d'exercice, tableau emplois-ressources facultatif. 1237 peut la joindre à l'export figé par un port
  (jeton fourni par `EbnlModule`), ou la lire par la route ; elle ne doit **pas** importer `EbnlModule` dans `BilanModule`
  (cycle).
- **Le refus de figer** (Q-PO-189-2) est à poser dans `valider` (1237) à partir de `figeable.ok` : projet sans budget ou
  avec décaissement non rattaché → `422`. 1262 ne touche pas `valider`.
- Le jeu d'états se retrouve par son **libellé d'exercice** (`jeu.exercice`), comme le budget : un budget par exercice du
  libellé, pas par jeu.
- La note 24 (projet) ou 35 (association) de la liasse figée est vide de tableau tant que 1237 ne l'y met pas ; la note 2,
  zone B (« écarts budget / réalisation », Q-PO-189-3) reste une zone libre de commentaire.

### Réserve de Fable sur Q-PO-1237-1 (17/12), à traiter ici

Fable a confirmé Q-PO-1237-1 (un seul geste de gel), avec une réserve pour 1262 :
- `valider` refuse un projet sans budget (refus sur `figeable.ok`, comme Q-PO-189-2) ;
- le tableau d'exécution budgétaire est joint à l'export figé, par un port, sans importer `EbnlModule` dans `BilanModule`.

1237 (bilan #230) ne pose ni l'un ni l'autre. Source : la fiche STORY-1237, section « Arbitrages de Fable (17/12) ».

## Livraison (poste 1, intégration du 19/12/2026)

**bilan-service #231 fusionnée** (rebase) → `dev` `dcbf0e5` ; titre sans `[poste 2]` ; commentaire « Preuves locales (sans CI
GitHub) » sur la PR. Rebase sur `dev` `8b34b8d` (1237 et ses correctifs #233/#235, la 2.7, 1241, 1239) en
`git -c core.autocrlf=false`.

- **Conflits résolus à la source** : plans C13 d'effacement (`indicateurs_gardes` de 1239 et les deux collections du budget :
  les deux côtés) ; **comptes de contrôleurs gardés** (leçon de 1239) : `BudgetController` arrive après
  `IndicateursGardesController`, donc **45ᵉ contrôleur, 39ᵉ niché** à `dossier-scope.invariant` et **39 contrôleurs, 27 hors
  consolidation** à l'e2e `bilan-dossier-portee-collaborateur` (au lieu de 44/38 et 38/26 de la PR). `openapi.json` pris de
  `dev` puis régénéré : +1032 lignes, les six routes, aucun retrait.
- **Réserve de Fable sur Q-PO-1237-1 appliquée (corrigé à la source dans #231)** : port `PortExecutionBudgetaire`
  (`src/modules/bilan/jeu-etats/execution-budgetaire/`), fourni et exporté par `BilanModule`, sans dépendance ;
  `ExecutionBudgetaireService` y branche sa source au démarrage (`onModuleInit`) — `BilanModule` n'importe pas `EbnlModule`.
  `valider` lit le tableau au gel sur les soldes **du jeu** (famille du paquet scellé `etatsEbnl`, fin de l'exercice du jeu)
  et refuse en `422 LIASSE_NON_VALIDABLE` quand `figeable.ok` est faux (`AUCUN_BUDGET : note 24, …`,
  `DECAISSEMENTS_NON_RATTACHES : note 24|35, … (comptes …)`, Q-PO-189-2) ; sinon le tableau est rangé dans la liasse figée
  (`LiasseProduite.executionBudgetaire`, couvert par l'empreinte ; **hors `LiasseDto`**, Q-PO-1262-1 tient) et l'export figé
  l'imprime (métadonnée « Tableau d'exécution budgétaire », section colonnes 1 → 6 + « Fournisseurs, non ventilé » + total,
  contrôle face aux emplois). Port non branché (module `bilan` seul) ou liasse hors SYCEBNL : le gel d'avant. Annoncé au
  « ⚠ Contrats » du journal de C avant la fusion (docs #1637). « Ce que 1237 doit savoir » ci-dessous est donc servi ici.
- **Q-PO-189-4 (Fable) vérifiée dans le code** : `40` (hors `409`), `481` et `409` vont à `totaux.fournisseursNonVentiles`
  (décaissement = dette N-1 − N + avances N − N-1 ; engagement = dette N), jamais sur une ligne ; un engagement soldé
  (`soldeLe` ≤ fin d'exercice) sort de la colonne 3. Q8 de Fable (1264) n'est pas traitée ici.
- **Preuves (SHA `8989678` ; `6551c43` = même code, seul le scénario `.mjs` du gate change)**, Node 24, binaire Kafka natif
  chargé sur le poste : lint 0, `tsc` 0, build 0 ; **unitaires 448/448 suites, 15 958 verts, 6 sautés** (dont
  `dossier-scope.invariant` sur un arbre en LF, `app-cablage`, `bilan.module.*`, `read-models.module.graphe`) ; **e2e 54/54 suites, 4 141/4 141**
  (dont `instance-c13`, onze objets, et `portee-collaborateur`) ; **MongoDB réel** (`mongo:7`, sous verrou) : 7 suites, 35/35,
  dont `test/mongo/budget-ebnl.mongo-spec.ts` 5/5 (index, dix saisies simultanées → versions continues, perdantes en `409
  BUDGET_CONCURRENT`, E11000 en base, isolation par dossier et organisation) ; **`docker compose up`** (pile `grp-c-1262`,
  image de production, jeu de répliques, Kafka) : Nest démarré, 0 erreur de dépendance, **`gate-1262` 24/24** (OpenAPI servie,
  hors EBNL, versions et auteur, refus nommés, course de cinq saisies, engagements soldés, isolation, index en base).
  Tests neufs : gel (5), export (1), source au gel (3), graphe d'injection réel d'`EbnlModule` (4) ; **mutations 6/6 rouges**
  (refus retiré, tableau non scellé, famille inversée, source jamais branchée, export sans tableau, garde hors SYCEBNL).
- **Défauts trouvés** : la réserve de Fable absente de la PR (corrigée ci-dessus) ; les comptes de contrôleurs de la PR
  périmés après 1239 (corrigés) ; aucun autre. Défaut de moteur connu, non traité ici : un poste présent en N-1 mais absent de
  la balance N perd son comparatif au TFT.
- **Reste** : FE-189 (écran de C, lot 10) lit `GET …/ebnl/execution-budgetaire` et mène au budget quand le gel refuse
  `AUCUN_BUDGET`. STORY-1264 (bilan #236) était empilée sur `MNV-1262` : reciblée sur `dev` le 19/12 avant la suppression de la
  branche, à rebaser par `git rebase --onto origin/dev 741c189` à son intégration. L'expert qui valide le paquet relit Q-PO-1262-2 et Q-PO-1262-3.

## Livraison (poste 2, 2026-12-17)

**bilan-service #231** (`[poste 2]`, base `dev`, tête `741c189`, **non fusionnée**), module `src/modules/ebnl/budget` ;
`src/modules/bilan/**` n'est pas touché (Q-PO-1262-1) ; `openapi.json` régénéré (+1032 lignes).

- **Livré** : budget par exercice (versions append-only, auteur et instant gardés), engagements (saisie, solde, réouverture,
  suppression), tableau d'exécution budgétaire (colonnes 1 → 6, fournisseurs non ventilés, lignes déduites `SANS-<poste>`,
  contrôle face à `GU`, note 24 / 35, `figeable`), `409 BUDGET_FIGE` sur un jeu `VALIDE` ou `DEPOSE` de l'exercice. Une seule
  classe de contrôleur (`BudgetController`) ; aucun droit neuf. Collections `ebnl_budgets` et `ebnl_engagements` aux plans C13
  d'effacement et d'export (l'export passe à onze objets).
- **Écarts à la fiche** : le budget et les engagements sont aussi **exportés** (plan d'export), pas seulement effacés ;
  `GET budgets/{exercice}` rend `fige` (lecture seule) en plus du contrat de FE-189 ; chaque détail de `422
  BUDGET_LIGNE_INVALIDE` porte `code` en plus de `index`, `champ`, `raison` ; chaque ligne de l'exécution porte `deduite`.
- **Prouvé sans Docker** : `tsc` 0, `nest build` 0, eslint 0 ; 8 suites et 99 tests verts sur `src/modules/ebnl` (règles, exécution,
  service avec dépôt simulé, contrôleur, cohérence de la table avec le paquet) ; **mutations 17/17 rouges sur l'assertion** ;
  suite unitaire complète : 422 suites vertes sur 436, 15 522 tests verts, 14 suites rouges sans lien avec la story (13 par
  le binding natif Kafka absent de ce poste, 1 par le checkout en CRLF : `dossier-scope.invariant`, test du littéral
  `ApiParam({`). Plans C13 et compteurs de contrôleurs (44 / 38) à jour.
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `BudgetController`, `ExecutionBudgetaireService` dans
  `EbnlModule` ; `app-cablage.invariant`, `bilan.module.*`, `read-models.module.graphe`) ; e2e sur vrai MongoDB (index
  `ebnl_budgets_par_version`, course de deux saisies, isolement par dossier et organisation, ajouter une `*.mongo-spec.ts`) ;
  `test/instance-c13.e2e-spec.ts` et `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` (mis à jour, non lancés) ;
  `dossier-scope.invariant.spec` sur un checkout en LF ; `openapi.json` à régénérer après rebase ; **conflit probable avec
  bilan #227** sur `instance-c13/plan-d-effacement.ts`, `plan-d-export.ts` et leurs specs (garder les deux côtés) ; l'expert
  qui valide le paquet relit Q-PO-1262-2 (soldes au lieu de mouvements) et Q-PO-1262-3.

## Amendement du 24/12/2026 : version attendue du budget, retrait, refus d'un engagement par champ

Écrit par A pour C, à la demande de C, en écrivant l'écran FE-189. bilan-service #251 (`c-ebnl-suivi-corrections`,
**brouillon** : lot de tests déposé, résultat non connu ; vrai MongoDB et recette réelle à jouer par C). C remet la PR sur
`dev` après #250 et régénère `openapi.json`. L'écran (front #162) se fusionne après elle.

- **Le défaut** : `remplacer` relisait la version puis rejouait. La seconde saisie écrasait donc la première sans le dire.
- **`PUT …/budgets/{exercice}`** porte `versionAttendue` (entier ou `null`, obligatoire ; `null` : aucun budget vu, jamais saisi
  ou retiré). Différente de la version en vigueur, ou course en base (E11000) : `409 BUDGET_CONCURRENT`, `details:
  { versionAttendue, versionCourante }`. Rien n'est rejoué.
- **`DELETE …/budgets/{exercice}?versionAttendue=n`** → `204`. Rien n'est effacé : la version n + 1, marquée retirée, porte
  l'auteur et l'instant. Une version retirée vaut « aucun budget » partout (lecture, exécution, gel, engagements).
  `409 BUDGET_FIGE | BUDGET_CONCURRENT`, et `409 BUDGET_ENGAGE { exercice, engagements }` s'il reste des engagements.
- **Une liste vide est refusée** : `422 BUDGET_LIGNE_INVALIDE`, détail `AUCUNE_LIGNE`. Elle valait « un budget existe », et
  une association ne pouvait plus figer sa liasse.
- **`422 ENGAGEMENT_INVALIDE`** rend tous les refus d'un coup, `details: [{ champ, code, raison }]`. `details.raison` disparaît.
- Les phrases de montant du budget et de l'engagement parlent de francs.
- **Limite connue** : un engagement saisi à l'instant même du retrait peut passer entre le contrôle et l'écriture, comme pour
  une ligne retirée.

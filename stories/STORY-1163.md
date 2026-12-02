# STORY-1163 : Le jeu d'états produit le résultat fiscal et la liquidation de l'IS

Status: done — **livrée le 2026-12-02** : bilan **#212** (`dev` `cb4f08a`, avec `7e0ad35`) ; fiche et contrat annoncés
avant la fusion (stories **#1280**, `main` `f33ebd1`). Lot 8 de B, n° 21,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 21 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-275 (la seule story) · **Points :** 5 · **Dépôt :** `bilan-service`, dossier de B seulement (plan §1.2 :
le jeu d'états et sa part « résultat fiscal » ; `modules/financement`, `modules/bilan/projection/` et la zone franche sont
à C). **Lit :** `balance-service`, `GET /api/v1/dossiers/{d}/fiscal/resultat-fiscal` (STORY-091) et `GET …/fiscal/
liquidation` (STORY-092), au jeton du membre qui fige. **Sources :** `epics-comptabilite-complements-2026-11-26.md`
(STORY-1163, AC-1 → AC-4) ; D-1151-11 (fiche STORY-1151) ; D-1152-7 (fiche STORY-1152). Code relu sur `origin/dev` de
bilan **`04b2765`**, de balance (module `fiscal`) et de `fiscal-service` (gabarit `tg-dsf-1.0`, lecture de la liasse).
Aucune fiche FE ne porte cet épic.

---

## Pourquoi

La liasse figée par le cabinet est celle que `fiscal-service` lit pour préparer le dépôt. Elle porte le bilan, le compte
de résultat, le TFT et les notes, mais pas le passage du résultat comptable au résultat fiscal ni l'impôt dû : le
collaborateur les recopie à la main depuis l'écran fiscal, et rien ne vérifie que le résultat de départ est celui du
compte de résultat figé.

## Ce qui existait (relu avant d'écrire) — AC-1

- **`fiscal-service` ne remplit pas ces feuilles.** Son gabarit `tg-dsf-1.0` classe « Résultat fiscal » et « Liquidation
  IS_IR_MP » en `NON_MODELISEE` (« le référentiel déclare des postes RESULTAT_FISCAL, mais la liasse figée ne les produit
  pas ») et ses contrôles de cohérence E18 (résultat du compte de résultat = `'Résultat fiscal'!D6`) et E21 (résultat
  fiscal = liquidation) n'ont aucun contrôle produit. De `balance-service`, il ne lit que `totalDeficitsImputes` (une
  anomalie, STORY-327). La story ne se réduit donc pas à « servir » : la liasse doit porter les deux états.
- **`balance-service` calcule tout** : `GET …/fiscal/resultat-fiscal` rend le résultat comptable (net), la charge d'impôt
  déjà comptabilisée (89x), les réintégrations et déductions par code du paquet (`postesDsf` : la grille complète, à 0
  quand rien ne l'alimente), les déficits imputés, le résultat fiscal et la balance retenue (`id`, `version`) ;
  `GET …/fiscal/liquidation` rend la grille A → L (`postesLiquidation`, code du paquet → grandeur), l'IS de droit commun,
  le minimum forfaitaire, l'impôt dû, les acomptes, les crédits, le solde et son sens. Les deux exigent le régime réel
  (`409 REGIME_INCOMPATIBLE` sinon).
- **`bilan-service`** : le référentiel (`syscohada-revise@2.x`, `zone-franche-togo@1.x`) déclare 23 postes
  `RESULTAT_FISCAL` (10 → 170) et 12 `LIQUIDATION_IS` (A → L). Le figement (`POST …/{id}/valider`) scelle la liasse dans
  `snapshots_liasse` (empreinte sur `liasse`, D-452) ; `GET …/versions/{v}/contenu` (556) dit, dans la description de
  `etats`, que ces deux états ne sont pas produits. Bilan n'appelait pas `balance-service` en HTTP ; le patron d'un
  appel au jeton du membre existe (`MouvementsBancairesDeLaComptabilite`, C, D-1106-23).

## Ce qui doit être vrai à la fin

1. Au figement, la liasse lit `balance-service` et porte `etatsFiscaux` : les postes `RESULTAT_FISCAL` et
   `LIQUIDATION_IS` du référentiel, une synthèse (résultat comptable, réintégrations et déductions par code, déficits
   imputés, résultat fiscal, IS, minimum forfaitaire, impôt dû, acomptes, crédits, solde) et la source (balance, paquet).
2. Le résultat comptable de l'état fiscal égale le résultat net du compte de résultat ; sinon `422
   ETATS_FISCAUX_INCOHERENTS`, avec le contrôle nommé.
3. Une version figée sert ses états fiscaux sans relire `balance-service` ; la note de la DTO du contenu est retirée.
4. Un référentiel sans ces états n'en porte aucun ; un dossier où le calcul n'a pas de sens (TPU, paquet absent) fige
   sa liasse avec `NON_PRODUITS` et le motif.

## Décisions retenues par défaut (contestables)

- **D-1163-1 — Lu au figement seulement, au jeton du membre** (AC-2, AC-4) : deux lectures en parallèle, sans bornage
  volontaire, sur les bornes de l'exercice de la liasse (ou l'année civile de `exercice`). Le brouillon n'en lit rien ;
  la liasse figée ne les relit jamais ; une réouverture puis un nouveau figement en relisent une nouvelle version.
- **D-1163-2 — Rangés DANS la liasse figée** (`liasse.etatsFiscaux`) : l'empreinte les couvre sans changer la liste de
  ses sept champs (D-452) ; les versions figées avant n'en portent pas et restent vérifiables.
- **D-1163-3 — La grille** : `LIQUIDATION_IS` recopiée par code depuis `postesLiquidation` (la grille vient du paquet ;
  `nonCalcule` ⇒ `null`) ; `RESULTAT_FISCAL` : les cases de retraitement depuis `postesDsf` par code, les cases de
  synthèse depuis les grandeurs de balance — 10 résultat comptable, 145 résultat avant déficits, 150 déficits imputés,
  160 et 170 résultat fiscal ; 15 = case 15 + impôt comptabilisé (la base part du résultat avant impôt, D-094-1 : le
  formulaire le réintègre ici) ; un poste sans case du référentiel va en 80 (réintégration) ou 125 (déduction) ; 155 et
  165 (amortissements réputés différés, régimes dérogatoires) ne sont pas produits (`null`). La table de ces cinq cases
  est écrite dans bilan, pour le formulaire DSF que déclarent les deux référentiels ; la mettre en données du paquet de
  référentiel est une story à part (fichiers communs, empreintes).
- **D-1163-4 — Contrôles du figement** (catégorie de la batterie, servis au contenu) : `RESULTAT_FISCAL_BALANCE` (même
  balance et même version que la liasse), `RESULTAT_FISCAL_ARTICULE` (case 10 = résultat net du compte de résultat :
  AC-3, E18 du classeur), `RESULTAT_FISCAL_ADDITION` (10 + réintégrations − déductions = 145), `RESULTAT_FISCAL_LIQUIDE`
  (170 = E : E21 du classeur) sont **bloquants** ⇒ `422 ETATS_FISCAUX_INCOHERENTS` ; `IMPOT_COMPTABILISE` est
  **informatif** (D-1163-8).
- **D-1163-5 — Non produits, la liasse se fige quand même** : référentiel sans ces états ⇒ aucun bloc ; source non
  configurée (`BALANCE_SERVICE_URL=-`), exercice indéterminé, refus nommé de balance (`409` : régime TPU, paquet absent,
  paramétrage ; `404` ; `401`/`403`) ⇒ `statut: NON_PRODUITS` et le motif. **Injoignable, 5xx, délai dépassé, réponse hors
  contrat ⇒ `503 ETATS_FISCAUX_INDISPONIBLES`** : une panne passagère ne fige pas une liasse amputée.
- **D-1163-6 — Contenu** (`GET …/versions/{v}/contenu`) : `etats.RESULTAT_FISCAL` et `etats.LIQUIDATION_IS`
  (`montantN`), les cinq contrôles dans `controles`, un bloc `etatsFiscaux` (statut, motif, synthèse, source). La note
  « ne sont PAS produits » est retirée (AC-4). Ajouts seulement.
- **D-1163-7 — Déductibilité des provisions (D-1151-11)** : les cases 20 (provisions non déductibles) et 90 (reprises
  antérieurement taxées) sont celles que `balance-service` alimente — retraitements saisis avec leur justification. La
  règle (Art. 102 CGI, en prose dans le paquet) n'est pas transcrite et aucun report automatique du registre des
  provisions vers ces cases n'est fait ici : il toucherait la comptabilité et balance (nommé pour plus tard, à valider
  par un expert).
- **D-1163-8 — L'impôt passé (D-1152-7)** : l'écran transmet à la comptabilité l'impôt liquidé ; la liasse figée compare
  la charge d'impôt comptabilisée (89x, lue par balance) à l'impôt dû : `IMPOT_COMPTABILISE` en anomalie informative si
  elles diffèrent (impôt pas encore passé, ou passé sur un autre montant). Jamais bloquant.
- **D-1163-9 — Aucune conversion** : les montants de balance sont en unités mineures, comme les soldes de la liasse ;
  ils sont recopiés (entiers sûrs exigés). `export/montant.ts` reste le seul diviseur.
- **D-1163-10 — Adresse** : `BALANCE_SERVICE_URL` (défaut `http://balance-service:3007/api/v1`, `-` : aucune source),
  `BALANCE_SERVICE_DELAI_MS` (5 000). La source est facultative à l'injection : un module de test qui ne la fournit pas
  fige sans états fiscaux (`SOURCE_NON_CONFIGUREE`).

## Contrat touché (annoncé avant la fusion)

OpenAPI de bilan, ajouts seulement : `LiasseDto.etatsFiscaux` (facultatif) ; `ContenuLiasseResponseDto.etatsFiscaux`
(facultatif), `etats` porte `RESULTAT_FISCAL` et `LIQUIDATION_IS` ; deux refus de `POST …/{id}/valider` :
`422 ETATS_FISCAUX_INCOHERENTS`, `503 ETATS_FISCAUX_INDISPONIBLES`. Aucun droit, aucun fait, manifeste `bilan`
inchangé (il dépend déjà de `balance`).

## Livraison (2026-12-02)

- **bilan #212** rejouée sur `dev` : `7e0ad35` (le jeu d'états produit les deux états) et `cb4f08a` (l'adaptateur reçoit
  le `ClsService` en facultatif : les specs de graphe de `BilanModule` le montent sans `ClsModule`) ; `headRefOid`
  `cdebf5c`, arbres identiques ; aucune PR de C ou D en vol sur bilan, `dev` n'avait pas bougé depuis `04b2765`.
- Code : `src/modules/bilan/jeu-etats/etats-fiscaux/` (types, assemblage pur, port, adaptateur HTTP, DTO publiés) ;
  `JeuEtatsService.valider` (lecture avant la transaction, liasse scellée avec `etatsFiscaux`) ; contenu adressé
  (`etats`, `controles`, bloc `etatsFiscaux`) ; `configuration.ts` (`balanceService`) ; `bilan.module.ts` (port).
- **Preuves** :
  - Node 24 (étage `verification`, sur `cdebf5c`) : unitaires 411/411 suites (206 + 205), 15 387 tests (9 sautés) ;
    e2e 53/53 suites, 4 066 tests (sur `5e81aa8`), puis `bilan-jeu-etats` et `openapi-contract` rejouées sur
    `cdebf5c` : 689/689 ;
  - unitaires neufs : assemblage 27, adaptateur 30, service 12, contenu 6, configuration 4 ; e2e de la route 4 (vrai
    adaptateur sur un `fetch` doublé : figée et servie par code sans relire balance, 422 nommé, 503, TPU) ;
  - mutation : 27 mutants, 27 tués (assemblage 16, adaptateur 5, service 4, contenu 2) ;
  - `compose up` sain sur l'image `runtime` (pile `grp-b` neuve, sans surcharge de développement) : routes montées
    (`valider` et `contenu` 401 sans jeton, `health` 200), adresse par défaut `http://balance-service:3007/api/v1` ;
  - lint des fichiers touchés, `tsc` 0. Le premier tour Node 24 a rougi sur `bilan.module.ecarts.spec` (23 tests) :
    `ClsService` absent du graphe isolé de `BilanModule` — corrigé par `cdebf5c` (D-1163-11).
- **Verrou Docker** 16:07 → 16:14 et 16:26 → 16:49 ; rendu, aucun conteneur `grp-b`.

## Décision ajoutée au code

- **D-1163-11 — `ClsService` facultatif à l'injection de l'adaptateur** : `BilanModule` est monté seul par ses specs de
  graphe (sans `ClsModule`, global en production) ; le contexte se lit alors par `ClsServiceManager`. Hors requête, pas
  de jeton : `ACCES_FISCAL_REFUSE`, jamais un appel anonyme.
- Précision de D-1163-3 : `synthese.totalReintegrations` est la somme des cases du formulaire (impôt comptabilisé
  compris en 15), pas le `totalReintegrations` de balance.

## Nommé pour plus tard

- **`fiscal-service` (C)** : remplir les feuilles « Résultat fiscal » et « Liquidation IS_IR_MP » du gabarit `tg-dsf-1.0`
  depuis `etats.RESULTAT_FISCAL` / `etats.LIQUIDATION_IS` du contenu, et rattacher E18 à `RESULTAT_FISCAL_ARTICULE`, E21
  à `RESULTAT_FISCAL_LIQUIDE` (« → C », journal de B).
- La grille des cases de synthèse en données du paquet de référentiel (D-1163-3) ; 155 et 165 quand balance les
  calculera ; les acomptes et crédits en cases du formulaire (« Gestion déficits-Crédit et A »).
- Déductibilité des provisions : report du registre (comptabilité, 1151) vers les cases 20 / 90 de balance (D-1163-7),
  à valider par un expert.
- Un aperçu des états fiscaux sur le brouillon ; l'export PDF / Excel de la liasse (états fiscaux non imprimés).
- Une preuve sur pile avec un vrai `balance-service` (balance validée et paquet fiscal semés) : à la recette.

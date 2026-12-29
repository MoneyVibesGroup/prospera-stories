# STORY-1111 : Les aides à la décision — hypothèses tirées de l'historique, crédibilité, montant soutenable, différé, scénario prudent

Status: done — **livrée le 2026-12-01** (groupe C, lot 8, n° 9) : `prospera-bilan-service` #202 (`dev` `afcc941`) ; contrat
annoncé avant le code (#1167, #1171), décisions D-1111-10 → 23 — **créée le 2026-11-21** à la demande de l'utilisateur, après validation de la maquette de FE-140
(PR #741). Non slottée : à placer au prochain plan.

**Service :** `prospera-bilan-service`, module `financement` et moteur du prévisionnel · **Points :** 13
**Dépend de :** STORY-1104 (coût, apport, pro forma), STORY-1084 (échéanciers, indicateurs, scénario retenu), STORY-071 (la
comparaison de deux jeux d'hypothèses, livrée), STORY-1105 (le profil pour les repères).
**Débloque :** STORY-1085 (la règle « contrats si le chiffre d'affaires est à justifier »), STORY-1109 (projection et risques),
STORY-1086 (couverture centrale et prudente, points de vigilance), FE-157.
**Écran :** FE-157 (étape 4 « Les chiffres »).
**Suite :** STORY-1085.

---

## Pourquoi

STORY-1084 sait **calculer** les indicateurs de dette d'un scénario déjà construit. Mais dans la vraie vie, le cabinet doit d'abord
**construire** la projection : il n'a pas le temps de ressaisir ce que ses exercices validés disent déjà ; il se demande si ses
hypothèses **tiennent** devant un banquier ; il veut savoir **combien** la banque peut raisonnablement prêter, ce que changerait
un **différé**, et si le dossier **résiste** à un scénario prudent. Cette story sert ces cinq aides, **sans écrire** tant que le
cabinet ne le demande pas.

## Ce qui est attendu

1. **Des hypothèses suggérées** depuis l'historique validé, chacune avec sa source, et **« créer la projection depuis l'historique »**.
2. **La crédibilité** de chaque hypothèse face à l'historique (repères vert, ambre, rouge).
3. **Le montant soutenable** : le plus grand prêt que la projection supporte.
4. **La simulation d'un différé**, sans rien enregistrer.
5. **Le scénario prudent** côte à côte avec la projection retenue.

## Décisions retenues par défaut (contestables)

- **D-1111-1 — Les hypothèses suggérées** (`GET /{id}/hypotheses/suggestions`, consulter) : pour l'activité actuelle, chacune avec
  `valeur`, `source` (texte en clair, nom de l'exercice et chiffres) et `statut` ∈ `DEPUIS_HISTORIQUE`, `PAR_DEFAUT`,
  `A_COMPLETER` (propre au projet). **Valeurs de référence (Ets Kossi, exercices 2023 à 2025)** :

  | Hypothèse | Valeur reprise | D'où ça vient |
  |---|---|---|
  | Croissance du CA de l'activité actuelle | +0,3 % par an | moyenne annuelle composée des exercices 2023 à 2025 (15 900 000 → 16 000 000) |
  | Marge brute de l'activité actuelle | 27,2 % | exercice 2025 : marge 4 350 000 sur 16 000 000 de CA |
  | Charges fixes de l'activité actuelle | 3 210 000 en 2025, +8,2 % par an | exercices 2024 et 2025 |
  | Besoin en fonds de roulement | 3,9 % du CA (14 jours) | BFR constaté en 2025 : 630 000 |
  | Impôt sur les sociétés | 27 % | paquet fiscal Togo 2026 |
  | Investissements de maintenance | 1 500 000 / 2 000 000 / 2 000 000 | valeur par défaut, `PAR_DEFAUT`, **à confirmer** |

  Le projet apporte trois hypothèses `A_COMPLETER` : chiffre d'affaires du camion (3 années), marge sur l'activité du camion, charges
  d'exploitation du camion. **Écart avec la maquette** : la maquette propose des « brouillons » chiffrés (24 000 000 / 32 000 000 /
  34 000 000 ; 55 % ; 3 000 000 / 4 200 000 / 4 400 000). **Par défaut, le serveur n'invente aucun chiffre** : ces brouillons ne
  sortent que d'un modèle de projet du référentiel (AP-50, par type de matériel) ; sans modèle, le cabinet saisit. La maquette
  garde ces valeurs comme valeurs de démonstration (écart nommé dans le journal).
  Les exercices **importés** (reprise de données) comptent comme l'historique, avec leur origine dite dans la source ; un exercice
  absent n'est pas inventé (`INCALCULABLE`, `EXERCICE_MANQUANT`).
- **D-1111-2 — « Créer la projection depuis l'historique »** (`POST /{id}/projection/depuis-historique`, préparer, `BROUILLON`) : le
  cabinet envoie les trois hypothèses du projet (et peut modifier chaque hypothèse suggérée) ; le serveur **crée un jeu d'hypothèses du
  prévisionnel** (nom : « Avec le camion », origine `HISTORIQUE`), y **injecte** le projet (investissement TTC amorti sur 5 ans, à
  partir du mois d'acquisition ; apport du client en apport des associés ; emprunts de STORY-1084), et le **retient d'office**
  (`scenarioRetenu`, `PATCH` de 1083). Pour une **jeune société**, l'origine est `QUESTIONNAIRE` (huit réponses de STORY-1109,
  hypothèses déduites) au lieu de l'historique. Aucune duplication : le jeu appartient au prévisionnel.
  **Référence** (données de D-1111-1 + CA du camion 24 000 000 / 32 000 000 / 34 000 000, marge 55 %, charges 3 000 000 /
  4 200 000 / 4 400 000) :

  | | 2026 | 2027 | 2028 |
  |---|---:|---:|---:|
  | Chiffre d'affaires | 40 048 000 | 48 096 144 | 50 144 432 |
  | Résultat net | 2 634 057 | 3 362 973 | 4 330 443 |
  | Capacité d'autofinancement | 8 181 557 | 10 472 973 | 11 440 443 |
  | Couverture du service de la dette | **1,76** | **1,56** | **1,65** |
  | Trésorerie au 31/12 | 2 772 076 | 5 049 374 | 8 089 985 |

  dotations 2026 : 4 687 500 pour le camion (31 250 000 sur 5 ans, 9 mois) + 860 000 existantes ; intérêts d'emprunt et capital
  remboursé de l'échéancier (1 934 033 d'intérêts en 2026, dette existante comprise). Un dossier dont le jeu est déjà retenu : 409
  `PROJECTION_DEJA_RETENUE` (le cabinet repasse par le brouillon). Sans exercice validé : 422 `HISTORIQUE_INSUFFISANT`.
- **D-1111-3 — La crédibilité** (`GET /{id}/hypotheses/credibilite`, consulter) : pour chaque hypothèse clé, `retenu`, `historique`,
  `repere` ∈ `VERT` (« Dans l'historique »), `AMBRE` (« À justifier »), `ROUGE`, `message` (phrase fixe, sans IA), `action`
  (`VOIR_PIECE_EXIGEE` quand la pièce correspondante s'ouvre, STORY-1085). Ce sont des **avertissements** : rien ne bloque.
  Règles par défaut (contestables ; le référentiel AP-50 les porte ensuite, par banque) :

  | Hypothèse | Vert | Ambre | Rouge |
  |---|---|---|---|
  | Croissance du CA de l'activité actuelle | écart ≤ 2 points avec la croissance historique | ≤ 5 points | > 5 points |
  | Marge brute de l'activité actuelle | écart ≤ 1 point avec la dernière marge constatée | ≤ 3 points | > 3 points |
  | Charges fixes de l'activité actuelle | croissance retenue à ≤ 2 points de l'historique | ≤ 5 points | > 5 points |
  | Marge sur l'activité nouvelle (camion) | écart ≤ 5 points avec la marge actuelle | ≤ 30 points | > 30 points |
  | CA de l'activité nouvelle | — (jamais vert : aucun historique) | **toujours « À justifier »**, tant que ≤ 200 % du CA du dernier exercice | > 200 % du CA du dernier exercice |
  | Apport du client | ≥ bas du repère (20 % société établie, 30 % jeune société) | ≥ bas du repère − 10 points | en dessous |

  **Valeurs de la maquette** : croissance retenue +0,3 % pour +0,3 % historique ⇒ vert ; marge brute 27,2 % pour 27,2 % ⇒ vert ;
  charges fixes +8,2 % pour +8,2 % ⇒ vert ; apport 20 % ⇒ vert pour une société établie ; **CA du camion 24 000 000 la 1re
  année = 150 % du CA 2025 (16 000 000), sans historique ⇒ ambre « À justifier »** (l'écran de la maquette écrit « +150 % » :
  à corriger en « 150 % du CA 2025 ») ; **marge du camion 55 % contre 27,2 % (écart de 27,8 points) ⇒ ambre « À justifier »**.
  Une hypothèse de **chiffre d'affaires** ambre ou rouge porte `aJustifier: true` : c'est elle qui rend exigibles les contrats ou
  lettres d'intention (STORY-1085).
- **D-1111-4 — Les verdicts des trois indicateurs de dette** (STORY-1084) reçoivent un mot, tiré de seuils par défaut (repères
  indicatifs, **remplacés par ceux de la banque** quand STORY-1085 les connaît) : couverture du service de la dette ≥ 1,20 :
  « Solide » ; sous 1,20 : « Fragile » ; capacité d'endettement résiduelle négative : « Aucune marge », sinon « Marge » ;
  autonomie financière ≥ 33 % : « Correcte », sinon « Faible ». Chaque verdict porte la formule de D-1084-10.
- **D-1111-5 — Le montant soutenable** (`GET /{id}/montant-soutenable`, consulter, **aucune écriture**) : le **plus grand montant
  demandé, au millier de FCFA près**, tel que, **en gardant le coût du projet** (l'apport grandit quand le prêt diminue) et les
  mêmes taux, durée et différé :
  1. la couverture du service de la dette est **≥ 1,20 chaque année** des trois exercices, **et**
  2. les **dettes financières ne dépassent pas les capitaux propres à la clôture de la 1re année** (capacité d'endettement
     résiduelle ≥ 0).
  Recherche par dichotomie sur des multiples de 1 000 entre 0 et le montant demandé ; le moteur du prévisionnel rejoue la
  projection **en mémoire** à chaque essai (STORY-1084, D-1084-9) ; le résultat est le dernier montant qui vérifie les deux
  conditions **et** dont le montant suivant (+1 000) ne les vérifie pas (test de monotonie localisé). Aucun montant n'est soutenable :
  `soutenable: null`, motif `AUCUN_MONTANT_SOUTENABLE`. Réponse : `demande` et `soutenable`, chacun avec `montant`, `apport`
  (montant et pourcentage du coût), `mensualite`, `couvertureMinimale`, `capaciteEndettementPremiereAnnee`.
  **Valeurs de référence** (coût 31 250 000) :

  | | Demande actuelle | Montant soutenable |
  |---|---:|---:|
  | Montant | 25 000 000 | **20 492 000** |
  | Apport | 6 250 000 (20 %) | 10 758 000 (34,4 %) |
  | Mensualité | 658 346 | 539 633 |
  | Couverture minimale sur 3 ans | 1,56 | 1,87 |
  | Capacité d'endettement résiduelle, 2026 | −8 653 352 | 466 |

  La condition qui mord ici est la seconde (la couverture de la demande, 1,56, est déjà au-dessus de 1,20).
  **Ajuster la demande** : `POST /{id}/montant-soutenable/appliquer` (préparer, `BROUILLON`) pose `montant` (`montantSource =
  SAISI`) et l'apport au montant nouveau, met à jour l'emprunt lié au projet (STORY-1104) et garde l'état d'avant
  (`ajustement.avant`) ; `DELETE …/appliquer` revient à la demande initiale (« Revenir à la demande initiale »).
- **D-1111-6 — La simulation d'un différé** (`POST /{id}/simulations/differe`, consulter, **ne modifie rien**) : corps `{ differeMois }`
  (multiple de la période, strictement inférieur à la durée, sinon 400 `DIFFERE_INVALIDE`, comme D-1084-4). Réponse : sans différé /
  avec différé, la mensualité pendant le différé (intérêts seuls) et après, le total des intérêts, la couverture de la 1re
  année, la trésorerie de l'exercice le plus bas du **scénario prudent**. **Valeurs de référence**, 6 mois de différé sur 25 000 000, 12 %, 48
  mois : mensualité pendant le différé **250 000** (contre 658 346), puis **731 891** sur 42 mois, total des intérêts
  **7 239 405** (contre 6 600 601), couverture de 2026 **2,95** (contre 1,76), trésorerie prudente de 2027 **687 296** (contre
  −754 142). Le cabinet applique ensuite le différé par le `PATCH` ordinaire de 1083 (rien ne s'écrit par la simulation).
- **D-1111-7 — Le scénario prudent.** Le dossier porte un second jeu d'hypothèses, `scenarioPrudent: { hypothesesId }`
  (`PATCH /{id}` et correction d'un `REMIS`, contrôlé comme D-1084-8 : 422 `SCENARIO_INTROUVABLE`). Deux voies : choisir un jeu
  existant (« Prudent 2026 » du prévisionnel), ou **le créer** : `POST /{id}/projection/prudent` (préparer, `BROUILLON`) à partir du
  jeu retenu avec les paramètres par défaut **activité actuelle en baisse de 5 % par an** et **camion à 75 % de l'activité
  prévue** (modifiables, enregistrés avec le jeu). La **comparaison** réutilise STORY-071
  (`GET …/bilan/previsionnel/comparaison`) : `GET /{id}/scenarios/comparaison` rend, pour les trois exercices, les trois lignes
  couverture, trésorerie au 31/12, résultat net, en central et en prudent.
  **Valeurs de référence** :

  | | 2026 | 2027 | 2028 |
  |---|---:|---:|---:|
  | Couverture central / prudent | 1,76 / 1,31 | 1,56 / 1,12 | 1,65 / 1,16 |
  | Trésorerie au 31/12 central / prudent | 2 772 076 / 464 414 | 5 049 374 / **−754 142** | 8 089 985 / −1 557 835 |
  | Résultat net central / prudent | 2 634 057 / 56 755 | 3 362 973 / −243 452 | 4 330 443 / 436 122 |

  **Avertissement** `TRESORERIE_NEGATIVE_PRUDENT` quand une trésorerie prudente est négative (ici 2027 et 2028) : « prévoyez un
  différé ou plus d'apport ». Couverture minimale prudente : **1,12** (sous 1,20 ⇒ point de vigilance du dossier, STORY-1086).
- **D-1111-8 — Les routes** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes, portée et droits que 1083 ;
  les lectures et simulations sont ouvertes à `consulter`, **sans état** ; les écritures en `BROUILLON` seulement) :

  | Route | Droit | Effet |
  |---|---|---|
  | `GET /hypotheses/suggestions` | consulter | D-1111-1 |
  | `POST /projection/depuis-historique` | préparer | D-1111-2 |
  | `GET /hypotheses/credibilite` | consulter | D-1111-3 |
  | `GET /montant-soutenable` | consulter | D-1111-5 |
  | `POST /montant-soutenable/appliquer` · `DELETE …` | préparer | ajuste, ou revient |
  | `POST /simulations/differe` | consulter | D-1111-6 |
  | `POST /projection/prudent` | préparer | crée le scénario prudent |
  | `GET /scenarios/comparaison` | consulter | D-1111-7 |

  Refus : 409 `PROJECTION_DEJA_RETENUE`, `DOSSIER_FINANCEMENT_NON_MODIFIABLE`, `CONFLIT_CONCURRENT` ; 422 `HISTORIQUE_INSUFFISANT`,
  `SCENARIO_NON_RETENU` (soutenable ou crédibilité sans projection : `INCALCULABLE` avec ce motif, comme 1084), `SCENARIO_INTROUVABLE`,
  `AUCUN_MONTANT_SOUTENABLE`, `DIFFERE_INVALIDE`, `DUREE_HORS_PERIODICITE`. Piste d'audit : `FINANCEMENT_MODIFIE` avec `geste` =
  `PROJECTION_CREEE`, `MONTANT_AJUSTE`, `PRUDENT_CREE`. Le manifeste M49 passe en 0.3.0 : les lectures **et la simulation** (qui ne
  modifie rien) entrent dans `routesLectureSeule`.
- **D-1111-9 — Effacement C13** : les jeux d'hypothèses vivent dans le prévisionnel (déjà au plan) ; le champ `scenarioPrudent` et
  l'état d'avant l'ajustement vivent dans `dossiers_financement`. Rien de neuf.

## Critères d'acceptation

- **AC-1** : le tableau de D-1111-2 est reproduit au franc (couvertures 1,76 / 1,56 / 1,65, trésorerie 2 772 076 / 5 049 374 /
  8 089 985), écrit en dur dans le test ; la projection créée est retenue d'office ; le jeu appartient au prévisionnel, sans copie.
- **AC-2** : chaque règle de D-1111-3 est éprouvée à ses deux bornes (vert/ambre, ambre/rouge) ; les huit valeurs de la maquette
  tombent dans les repères annoncés ; un CA sans historique n'est jamais vert.
- **AC-3** : le montant soutenable de référence est **20 492 000** ; à **20 493 000** au moins une des deux conditions échoue, à
  20 492 000 les deux tiennent (test de monotonie localisé) ; mutation sur chacune des deux conditions.
- **AC-4** : la simulation du différé de 6 mois rend 250 000 / 731 891 / 7 239 405 / 2,95 / 687 296 et **n'écrit rien** (le dossier
  est inchangé octet pour octet).
- **AC-5** : le scénario prudent de référence rend les couvertures 1,31 / 1,12 / 1,16 et la trésorerie −754 142 en 2027 ;
  l'avertissement `TRESORERIE_NEGATIVE_PRUDENT` est publié ; « Prudent 2026 » se rattache sans copie.
- **AC-6** : sans exercice validé, aucune valeur n'est inventée (`HISTORIQUE_INSUFFISANT`, `INCALCULABLE`) ; droits et portée comme
  1083 ; contrat publié, typé dans l'OpenAPI, annoncé dans « ⚠ Contrats » avant le code.

## Mise à jour du 2026-12-01 (groupe C, lot 8) — ce que le code fait, décidé avant le code

État hérité : 1104, 1105, 1106 et 1110 livrées (bilan `dev` `88bad83`, manifeste 0.6.0, recopié au catalogue par B :
catalogue #106). Le jeu d'hypothèses du prévisionnel n'a que des agrégats (croissance des produits, taux de marge, charges
fixes, par exercice) : rien n'y sépare l'activité actuelle du projet. La trésorerie mensuelle sert
`ventilationExploitation: EXERCICE_ENTIER` en attendant cette story (D-1110-12).

- **D-1111-10 — Le découpage** : une seule PR de code, relisible par dossier : `modules/financement/aides/` (unités pures :
  `historique`, `construction`, `credibilite`, `soutenable`, `verdicts` ; le service ; deux ports), un contrôleur niché neuf
  `FinancementAidesController` (les huit routes de D-1111-8), et dans le moteur du prévisionnel (`modules/bilan/projection/`,
  dossier de C) un **simulateur** : `ProjectionService.simulateurAvecEmprunts` charge le jeu, sa base et la fiscalité **une
  fois** et rejoue la projection avec les emprunts du dossier **en mémoire**, autant de fois qu'il faut, avec un ajustement
  des hypothèses (un apport plus grand) ; `projeterAvecEmprunts` (1084, 1110) en est le cas sans ajustement, au franc près.
- **D-1111-11 — L'historique** : les jeux d'états `VALIDE` ou `DEPOSE` du dossier client, un par exercice (le dernier
  modifié l'emporte), lus dans leur dernier snapshot (ce que la banque voit dans la liasse) ; les produits annualisés comme
  le moteur les ancre (durée tirée des bornes du jeu d'états). Un exercice importé est un jeu d'états comme un autre : le
  jeu d'états ne porte pas son origine, la source dit « exercice 2025 » sans « importé » (écart nommé, à servir quand la
  reprise de données marquera l'origine).
- **D-1111-12 — Les grandeurs suggérées** (D-1111-1 précisée) : croissance = moyenne annuelle composée du chiffre
  d'affaires du premier au dernier exercice validé ; marge = marge brute ÷ CA du dernier ; **charges fixes = marge brute −
  excédent brut d'exploitation** (solde `XD`) du dernier, leur croissance entre les deux derniers ; BFR = BFR constaté
  (`bfrReel`) ÷ CA, et en jours (× 360) ; pourcentages à une décimale. Impôt : le taux d'IS du **paquet fiscal** de la
  base (`PAR_DEFAUT`), `INCALCULABLE` `IMPOT_NON_PUBLIE` sans paquet. **Investissements de maintenance : `A_COMPLETER`**,
  sans valeur — la fiche proposait 1 500 000 / 2 000 000 / 2 000 000 `PAR_DEFAUT`, mais rien dans les états ne les dit
  (D-1111-1 : le serveur n'invente aucun chiffre) ; ce sont des valeurs de démonstration de la maquette. Motifs fermés :
  `HISTORIQUE_INSUFFISANT`, `EXERCICE_MANQUANT`, `CHIFFRE_AFFAIRES_ABSENT`, `MARGE_ABSENTE`, `EXCEDENT_BRUT_ABSENT`,
  `BFR_ABSENT`, `IMPOT_NON_PUBLIE`.
- **D-1111-13 — La construction et sa compilation** : le dossier range les **deux activités séparées** (`aides.construction`) ;
  le jeu créé dans le prévisionnel en est la **compilation** : croissance et marge **par exercice** telles que le moteur
  (`P(n) = round(P(n−1) × (1+g))`, `marge = round(P × taux)`) retombe **au franc** sur la somme des deux activités ;
  charges variables 0 ; charges fixes = celles de l'activité actuelle (croissance composée) + les charges de l'activité
  nouvelle ; délai clients = les jours de BFR (fournisseurs et stocks 0) ; investissements = maintenance + le coût du
  projet l'exercice d'acquisition ; financement = l'apport du projet ce même exercice, sans emprunt (les emprunts du dossier
  s'injectent à la projection, D-1084-9) ; amortissement sur 5 ans ; taux de repli du découvert = celui du prêt lié (12 %
  sinon). Le chiffre d'affaires du camion de la 1re année est **saisi tel quel** (déjà au prorata du mois d'acquisition).
- **D-1111-14 — La projection créée** (`POST …/projection/depuis-historique`, 201) : corps `{ nom?, activiteActuelle?
  (surcharges des suggestions), activiteNouvelle: { chiffreAffaires[3], tauxMargePct, charges[3] }, investissementsMaintenance? }`
  ; nom par défaut « Avec le projet — <objet> » (64 caractères ; un nom pris : 409 `HYPOTHESES_EXISTE` du prévisionnel) ;
  le jeu est **retenu d'office** et la construction rangée. Refus : 409 `PROJECTION_DEJA_RETENUE` (un jeu déjà retenu :
  le retirer par `PATCH scenarioRetenu: null`), 422 `HISTORIQUE_INSUFFISANT` (`details.manques` : ce que l'historique ne
  dit pas et que le cabinet n'a pas saisi), `DATE_ACQUISITION_ABSENTE`, `ACQUISITION_HORS_HORIZON`. Réponse : le jeu, la
  construction, les deux activités par exercice, la synthèse avec les emprunts du dossier (produits, résultat net, CAF,
  couverture, capacité d'endettement, trésorerie au 31/12), l'avertissement `MAINTENANCE_NON_SAISIE`. Une **jeune
  société** (origine `QUESTIONNAIRE`, huit réponses) arrive avec **STORY-1109** ; d'ici là, sans exercice validé, 422. Le
  jeu est créé avant l'écriture du dossier : un conflit concurrent laisse un jeu non retenu dans le prévisionnel (visible,
  supprimable) — nommé.
- **D-1111-15 — La crédibilité** : calculée sur la construction rangée quand elle est celle du jeu retenu ; un jeu retenu
  à la main n'a pas d'activités séparées : ses cinq lignes d'hypothèses sont publiées sans repère, motif
  `PROJECTION_NON_CONSTRUITE` (l'apport garde la sienne). Chaque borne est **incluse dans la couleur favorable** (écart de
  2,0 points ⇒ vert), comparée en dixièmes de point ; le CA nouveau rapporté au CA du dernier exercice (une décimale) ; le
  repère d'apport est celui du profil (20 % ou 30 %) ; `aJustifier` pour les deux hypothèses de chiffre d'affaires.
- **D-1111-16 — Le montant soutenable** : le prêt varié est le **prêt lié au projet** (`lieAuProjet`) ; les autres emprunts
  restent ; l'apport grandit de la différence l'exercice d'acquisition. Une couverture **incalculable faute de service de la
  dette** ne contraint pas l'exercice ; incalculable pour une autre raison, elle ne tient pas. La demande qui tient est
  soutenable telle quelle. Dichotomie sur les multiples de 1 000 ; la réponse publie aussi `suivant` (+1 000, qui ne tient
  pas : le test de monotonie). `INCALCULABLE` : `SCENARIO_NON_RETENU`, `PRET_DU_PROJET_ABSENT`, `ACQUISITION_HORS_HORIZON`,
  les motifs du prévisionnel ; `AUCUN_MONTANT_SOUTENABLE` avec `soutenable: null`. La mensualité est l'échéance après le
  différé.
- **D-1111-17 — Ajuster, revenir** : `POST …/montant-soutenable/appliquer` (**200** : rien ne se crée) pose le montant
  (`SAISI`), l'apport en montant (coût − soutenable) et le prêt lié par la synchronisation de 1104, garde l'état d'avant
  (`aides.ajustement.avant` ; ajuster deux fois garde le premier avant) ; `DELETE` rétablit montant, source et apport ;
  409 `AUCUN_AJUSTEMENT` sans ajustement. Piste : `MONTANT_AJUSTE`, `MONTANT_RETABLI` (geste neuf, même type d'audit).
- **D-1111-18 — Le différé simulé** (`POST …/simulations/differe`, **200**, rien ne s'écrit) : sur le prêt lié (sinon le
  premier prêt `DEMANDE`) ; 400 `DIFFERE_INVALIDE` hors multiple de la période ou à la durée ; réponse `sansDiffere` et
  `avecDiffere` : `mensualitePendantDiffere` (intérêts seuls), `mensualiteApres`, `totalInterets`,
  `couverturePremiereAnnee` (1er exercice projeté), `tresorerieMinimalePrudente` (l'exercice le plus bas du prudent, `null`
  sans prudent).
- **D-1111-19 — Le prudent** : créé depuis la construction (`POST …/projection/prudent`, 201) — activité actuelle à
  croissance `−baisse`, chiffre d'affaires nouveau × part, charges, investissement et apport inchangés ; paramètres rangés
  avec lui (`aides.prudent`) ; 422 `PROJECTION_NON_CONSTRUITE` sans construction (un jeu existant se rattache par `PATCH
  scenarioPrudent`, 422 `SCENARIO_INTROUVABLE` comme 1084) ; nom par défaut « Prudent — <jeu retenu> ». **La comparaison
  projette les deux jeux avec les emprunts du dossier** (le central égale `…/indicateurs`) au lieu de la comparaison de
  STORY-071, qui ne les injecte pas (écart nommé avec D-1111-7) ; motif `SCENARIO_PRUDENT_ABSENT` sans prudent.
- **D-1111-20 — La trésorerie mensuelle** (1110) : quand le jeu retenu est celui de la construction, l'exploitation de
  l'activité nouvelle (ventes, achats = ventes − marge, charges) se répartit **du mois d'acquisition à décembre**, puis
  sur douze mois, bornée à ce que la projection porte ; l'impôt et le BFR restent à l'activité ;
  `ventilationExploitation: PROJET_DES_L_ACQUISITION`. Chaque décembre reste égal au plan annuel ; les invariants de 1110
  (765 910, 2 772 076, 2 006 166) tiennent sur leur propre jeu (sans construction).
- **D-1111-21 — Les verdicts** (D-1111-4) : chaque valeur de `…/indicateurs` porte `verdict: { mot, seuil }` (`null` si
  incalculable) — champ ajouté, rien ne change par ailleurs.
- **D-1111-22 — Contrat, communs** : manifeste M49 **0.7.0** — quatre lectures et la simulation (`POST`, qui n'écrit rien)
  dans `routesLectureSeule` ; aucun droit neuf, aucun fait ; `scenarioPrudent` au `PATCH`, à la création et à la correction
  d'un `REMIS` (D-1111-7). **Aucune migration** (champs neufs absents ⇒ `null`), aucune dépendance. Communs (D-L8-1) :
  `bilan.module.ts` exporte `JeuHypothesesService` (créer un jeu du prévisionnel) ; les gardes de compte des contrôleurs
  nichés ; la copie du manifeste et `ORIGINE.json`.
- **D-1111-23 — La référence** : les valeurs de la fiche viennent de la maquette, pas du moteur. Le test rejoue le **vrai
  moteur** (impôt du paquet togolais) sur Ets Kossi (exercices 2023 → 2025, camion 31 250 000 acquis le 01/04/2026, prêt
  25 000 000 à 12 % sur 48 mois, dette existante) : chiffres d'affaires **40 048 000 / 48 096 144 / 50 144 432**, différé de
  6 mois **250 000 / 731 891 / 7 239 405** — identiques à la fiche, au franc ; les autres valeurs (couvertures, trésorerie,
  soutenable, prudent) sont recalculées par le moteur et publiées à la livraison (la maquette se corrige, comme en 1110).

## Livraison (2026-12-01) — groupe C, lot 8, n° 9

- **Code** : `prospera-bilan-service` **#202** (`dev` **afcc941** : `98b0e8f`, `d32899b`, `afcc941` ; head `8a08ed8`, départ
  `88bad83` inchangé jusqu'à la fusion, arbre identique). Dossiers de C : `src/modules/financement` (`aides/`,
  `financement-aides.controller.ts`, `dto/aides*.dto.ts`, le `verdict` de `indicateurs-dette.ts`, `scenarioPrudent` et `aides`
  du dossier, la part du projet dans `tresorerie/`, `SansEcritureFinancement` de la garde, les codes de `financement.refus.ts`)
  et `modules/bilan/projection/projection.service.ts` (le simulateur). Communs annoncés (#1167, #1171) : `bilan.module.ts`
  (export de `JeuHypothesesService`), les gardes de compte (36 contrôleurs, 31 nichés ; e2e de portée 31, hors consolidation
  19), `src/openapi-schemas-uniques.invariant.spec.ts` (`verdict`), la copie à l'octet du manifeste 0.7.0 (`ac02bb8e…`) et son
  `ORIGINE.json` (`04f8bdc`). Aucune migration, aucune dépendance.
- **La référence recalculée** (D-1111-23 ; Ets Kossi sur le vrai moteur, impôt du paquet togolais) :

  | | 2026 | 2027 | 2028 |
  |---|---:|---:|---:|
  | Chiffre d'affaires (= fiche) | 40 048 000 | 48 096 144 | 50 144 432 |
  | Résultat net | 1 876 364 | 3 453 497 | 4 151 720 |
  | Capacité d'autofinancement | 8 426 364 | 10 403 497 | 11 501 720 |
  | Couverture du service de la dette | **1,8094** | **1,5206** | **1,608** |
  | Trésorerie au 31/12 | 2 897 678 | 4 891 155 | 7 746 604 |
  | Couverture prudente | 1,258 | **1,0227** | 1,0447 |
  | Trésorerie prudente au 31/12 | 43 267 | **−2 006 976** | −3 679 017 |
  | Résultat net prudent | −1 292 294 | −719 086 | −434 062 |

  Montant soutenable **22 284 000** (apport 8 966 000, 28,7 % ; mensualité 586 823 ; couverture minimale 1,6852 ; capacité
  2026 **150**), à 22 285 000 la capacité tombe à −1 764 : la seconde condition mord, comme dans la fiche (demande : capacité
  −5 213 638). Différé de 6 mois : **250 000 / 731 891 / 7 239 405** (= fiche), couverture 2026 3,0282 (sans : 1,8094),
  trésorerie prudente la plus basse −2 885 655 en 2028 (−2 885 656 depuis D-1110-22, plus bas) (sans : −3 679 017). Crédibilité : les six repères de la maquette
  (trois verts, marge du camion et CA du camion ambre, apport vert). Trésorerie mensuelle : `PROJET_DES_L_ACQUISITION`,
  avril 2026 = 1 337 333 + 2 666 666 de ventes, décembre égal au plan (2 897 678).
- **Preuves** :
  - unitaires (Node 25, par chemin) : `aides/regles-aides.spec.ts` 20 (chaque repère à ses deux bornes et dans les deux sens,
    motifs de l'historique, compilation, prudent, les deux conditions du soutenable, dichotomie, verdicts),
    `aides/aides-decision.service.spec.ts` 18 sur le **vrai moteur** (AC-1 au franc, compilation exacte, AC-2, AC-3 et la
    monotonie, aucune écriture pendant les essais, ajuster puis revenir, AC-4 octet pour octet, AC-5, la trésorerie
    mensuelle) ; `indicateurs-dette.spec.ts` mis à jour (verdict) ;
  - e2e `test/financement-aides.e2e-spec.ts` **9/9** (vraies gardes, vrais services, vrai `ProjectionService` ; le dossier par
    l'API ; AC-1 → AC-6, `LECTURE_SEULE` : la simulation passe, la création est refusée 403 `ABONNEMENT_EXPIRE`, l'OpenAPI) ;
  - Node 24 (image `verification`, archive LF de `c3da993`) : unitaires **391 suites (13 246 réussis, 9 sautés, 1 rouge :
    l'invariant des schémas OpenAPI, qui ne connaissait pas `verdict` — corrigé au commit `d32899b`)**, e2e **50 suites
    (3 846/3 846)** ; les suites touchées ensuite rejouées sous Node 24 sur `eb69479` puis `8a08ed8` : 3 suites, 46/46 ;
  - mutations : **37/38 tuées** ; une **équivalente**, justifiée : retirer `if (haut × 1 000 ≥ demande) haut −= 1` ne change
    rien, l'essai de la demande est mémorisé (il a échoué) et la dichotomie l'écarte de même ; deux survivantes de la première
    passe tuées par des tests ajoutés (un CA ambre rend les pièces exigibles ; la construction ne vaut que pour son jeu) ;
  - `docker compose -p grp-c up` de bilan depuis l'image de HEAD (§1.5 : module Nest changé) : sain (healthy, /health mongodb
    et kafka up) ; les huit routes 401 sans jeton et dans l'OpenAPI ; verrou pris trois fois (13:08 → 13:23, 13:39 → 13:41,
    13:47 → 13:52), rendu, aucun conteneur `grp-c` restant ;
  - lint des fichiers touchés, `tsc` vert.
- **Ouvert** : recopie de `financement` 0.7.0 au catalogue → **B** (SHA `afcc941` envoyé à la fusion) ; à **A** (FE-157) : les
  formes de D-1111-12 → 19, la référence recalculée ci-dessus, les investissements de maintenance de la maquette sont des
  valeurs de démonstration (`MAINTENANCE_NON_SAISIE`), « 150 % du CA 2025 » au lieu de « +150 % » ; la jeune société
  (origine `QUESTIONNAIRE`) → **STORY-1109** ; les seuils par banque → STORY-1085.

## Correction du 2026-12-29 — la demande modifiée après l'ajustement, le prêt demandé (groupe C)

Six défauts trouvés à l'écriture et à la relecture de FE-157, corrigés dans bilan (branche `c-financement-aides`, sur bilan #268).

- **D-1111-24 — Revenir n'efface jamais une saisie.** L'ajustement compte tant que la demande est celle qu'il a écrite :
  montant, apport et capital du prêt demandé. Dès que le cabinet change l'un des trois, `ajustement` vaut `null` dans
  `GET …/montant-soutenable` et `DELETE …/montant-soutenable/appliquer` répond **409 `DEMANDE_MODIFIEE_DEPUIS_AJUSTEMENT`**,
  sans rien écrire. `details` = `{ demandeAjustee, demandeActuelle }`, chacune
  `{ montant, apport: { saisie, montant, pourcentage }, capitalDuPret }` (`capitalDuPret: null` si le prêt a été retiré).
  Exemple : demande de 25 000 000 ajustée à 22 284 000, puis montant saisi à 21 000 000. Avant : revenir remettait
  25 000 000 en silence. Maintenant : refus, et 21 000 000 reste.
- **D-1111-25 — Ajuster de nouveau après une saisie** garde cette saisie comme demande d'avant, pas la toute première.
- **D-1111-26 — Sans date d'acquisition**, le motif est `DATE_ACQUISITION_ABSENTE` (dans `motif` en lecture, 422 en
  ajustant), jugé avant le prêt. Avant : `PRET_DU_PROJET_ABSENT`, qui envoyait le cabinet au mauvais endroit.
- **D-1111-27 — Une seule règle pour le prêt demandé** : le prêt lié au projet, sinon le premier de nature `DEMANDE`. Elle
  sert aux aides, aux documents générés et au dossier pour la banque. Un prêt modifié à la main n'est plus lié (D-1104-19) :
  son montant soutenable se calcule quand même, ajuster ne change que son capital, revenir le rétablit.
- **D-1111-28 — Toute projection porte le projet actuel du dossier.** Un jeu d'hypothèses garde le coût et l'apport du jour
  de sa création ; seuls les emprunts venaient du dossier. Ajuster 25 000 000 à 22 284 000 baissait donc le prêt sans
  ajouter les 2 716 000 d'apport : le montant soutenable tombait ensuite à 20 869 000, et les indicateurs, la comparaison,
  le différé, le plan mensuel et le dossier pour la banque étaient faux. Maintenant :
  - jeu construit depuis l'historique, et son prudent : coût, apport et exercice d'acquisition sont ceux du dossier, que le
    changement vienne d'un ajustement ou d'une saisie ; le résultat égale, au franc, une projection recréée de zéro ;
  - jeu fait à la main : il suit l'apport à partir d'un ajustement, rien d'autre (`aides.jeuxSuivis` : le jeu, l'exercice
    d'acquisition, le financement qu'il portait et l'apport du dossier à ce moment-là). Revenir à la demande d'avant ne
    l'efface pas ; si la date d'acquisition change d'exercice, l'écart d'apport la suit ;
  - jeu repris à la main dans le prévisionnel (il ne porte plus les montants d'origine) : lu tel quel, sinon l'apport
    compterait deux fois. Dans tous les cas le jeu lui-même n'est jamais modifié.
- **Ancienne forme** : un ajustement rangé avant cette correction ne dit ni l'apport écrit ni le capital d'avant. Il est lu
  comme absent (`ajustement: null`, 409 `AUCUN_AJUSTEMENT`), sans migration.
- Référence changée d'un franc (D-1110-22) : trésorerie prudente la plus basse avec 6 mois de différé, −2 885 656 en 2028.
- L'écriture de l'ajustement et du retour porte la demande lue (montant, prêt et capital) : une saisie faite entre-temps
  donne `CONFLIT_CONCURRENT`, elle n'est pas écrasée.

## Hors périmètre

- Les seuils propres à chaque banque (STORY-1085, AP-50).
- Une aide à l'écriture des hypothèses du projet par IA (option à décider, PRD assistant IA FR-IA07 et FR-IA09).
- Plus de deux scénarios côte à côte.
- L'optimisation automatique (choisir le différé ou la durée « idéale ») : le cabinet essaie, rien ne se choisit seul.
